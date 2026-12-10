"""Shared role-assignment operations.

Two explicit modes keep the ordinary role-administration path unchanged while
allowing the system-administrator grant workflow to add the built-in Admin role
without replacing a user's existing roles or revoking their sessions.

``REPLACE_SET`` is used by ``UserService.assign_roles`` and preserves the Slice 1
behaviour exactly: full replacement, session revocation when the set changes,
Admin-grant restriction, and last-Admin protection.

``ADD_SINGLE`` is used only by ``SystemAdminGrantService``. It cannot run
without a locked, pending grant request whose target and role match, so it
cannot be used to bypass the authorised grant workflow.
"""

import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.clock import utcnow
from app.core.errors import AppError
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import (
    Permission,
    Role,
    RoleVersionPermission,
    User,
    UserRole,
)

ADMIN_CODE = "ADMIN"


class RoleAssignmentService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def resolve_roles(
        self,
        role_ids: list[uuid.UUID],
        *,
        allow_admin: bool = False,
        current_admin_role_ids: set[uuid.UUID] | None = None,
    ) -> list[Role]:
        unique_ids = list(dict.fromkeys(role_ids))
        if not unique_ids:
            return []
        roles = list(self.db.scalars(select(Role).where(Role.id.in_(unique_ids))))
        if len(roles) != len(unique_ids):
            raise AppError(422, "ROLE_NOT_FOUND", "One or more roles do not exist.")
        already_held = current_admin_role_ids or set()
        for role in roles:
            if role.status != "ACTIVE":
                raise AppError(409, "ROLE_INACTIVE", f"Role {role.name} is not active.")
            if (
                role.code == ADMIN_CODE
                and not allow_admin
                and role.id not in already_held
            ):
                raise AppError(
                    400,
                    "ADMIN_GRANT_REQUIRED",
                    "The built-in Admin role is granted only through the "
                    "system-admin grant flow.",
                )
        return roles

    def _require_business_approval_reason(
        self, roles: list[Role], reason: str | None
    ) -> None:
        business_approval_roles = []
        for role in roles:
            version = repo.current_role_version(self.db, role)
            if version is None:
                continue
            has_business_approval = self.db.scalar(
                select(RoleVersionPermission.permission_id)
                .join(Permission, Permission.id == RoleVersionPermission.permission_id)
                .where(
                    RoleVersionPermission.role_version_id == version.id,
                    Permission.kind == "BUSINESS_APPROVAL",
                )
                .limit(1)
            )
            if has_business_approval:
                business_approval_roles.append(role.code)
        if business_approval_roles and not (reason and reason.strip()):
            raise AppError(
                422,
                "REASON_REQUIRED",
                "A reason is required when assigning a role with "
                "business-approval permissions.",
                [{"field": "reason", "message": "Reason is required."}],
            )

    def replace_set(
        self,
        *,
        actor_user_id: uuid.UUID,
        user: User,
        role_ids: list[uuid.UUID],
        reason: str | None,
    ) -> tuple[list[Role], bool]:
        """Replace a user's active roles. Does not commit or revoke sessions."""
        existing_roles = repo.active_user_roles(self.db, user.id)
        current_admin_role_ids = {
            link.role_id
            for link in existing_roles
            if link.role.code == ADMIN_CODE
        }
        roles = self.resolve_roles(
            role_ids, current_admin_role_ids=current_admin_role_ids
        )

        current_admin = any(link.role.code == ADMIN_CODE for link in existing_roles)
        new_admin = any(role.code == ADMIN_CODE for role in roles)
        if current_admin and not new_admin:
            repo.lock_identity_guard(self.db)
            if repo.count_active_admins(self.db) <= 1:
                raise AppError(
                    409,
                    "LAST_ADMIN",
                    "The last active Admin cannot lose the Admin role.",
                )

        self._require_business_approval_reason(roles, reason)

        changed = {link.role_id for link in existing_roles} != {
            role.id for role in roles
        }
        now = utcnow()
        for existing in existing_roles:
            existing.revoked_at = now
            existing.revoked_by = actor_user_id
        for role in roles:
            self.db.add(
                UserRole(
                    user_id=user.id,
                    role_id=role.id,
                    assigned_by=actor_user_id,
                    reason=reason.strip() if reason else None,
                )
            )
        return roles, changed

    def add_single_admin(
        self,
        *,
        actor_user_id: uuid.UUID,
        user: User,
        role: Role,
        reason: str,
        grant_request_id: uuid.UUID,
    ) -> UserRole:
        """Add the Admin role to a user through an approved grant request.

        The request row must already be locked by the caller. This method
        re-verifies the request binding, target and role so that it cannot be
        repurposed to grant Admin outside the authorised workflow.
        """
        if role.code != ADMIN_CODE:
            raise AppError(
                409,
                "GRANT_ROLE_INVALID",
                "Only the built-in Admin role can be granted through this workflow.",
            )
        if role.status != "ACTIVE":
            raise AppError(409, "ROLE_INACTIVE", "The Admin role is not active.")

        request = repo.lock_grant_request(self.db, grant_request_id)
        if request is None:
            raise AppError(
                409, "GRANT_REQUEST_NOT_FOUND", "That grant request does not exist."
            )
        if request.request_type != "USER_ROLE":
            raise AppError(
                409, "GRANT_REQUEST_TYPE_INVALID", "That grant request has the wrong type."
            )
        if request.target_user_id != user.id:
            raise AppError(
                409,
                "GRANT_REQUEST_TARGET_MISMATCH",
                "The grant request does not belong to this account.",
            )
        if request.status != "PENDING":
            raise AppError(
                409,
                "GRANT_REQUEST_NOT_PENDING",
                "That grant request has already been decided.",
            )

        request_role = repo.get_grant_request_role(
            self.db, grant_request_id, for_update=True
        )
        if (
            request_role is None
            or request_role.role_id != role.id
            or request_role.role_code != ADMIN_CODE
        ):
            raise AppError(
                409,
                "GRANT_REQUEST_ROLE_MISMATCH",
                "The grant request does not match the requested role.",
            )

        if repo.user_has_role_code(self.db, user.id, ADMIN_CODE):
            raise AppError(
                409, "TARGET_ALREADY_ADMIN", "That account already has Admin access."
            )

        assignment = UserRole(
            user_id=user.id,
            role_id=role.id,
            assigned_by=actor_user_id,
            reason=reason,
            grant_request_id=grant_request_id,
        )
        self.db.add(assignment)
        return assignment
