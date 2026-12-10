"""System-administrator grant workflow (Slice 2A, ordinary two-Admin path).

The request, decision and resulting role assignment are separate transactions.
Approval re-checks the request, the separation-of-duties rules, the target
account and the active-Admin count while holding the ``identity_guard`` lock.
Audit events are emitted only after the database transaction commits.

G4 single-Admin exception behaviour, independent review and FND-02 durable
audit persistence are deliberately out of scope.
"""

import logging
import uuid
from typing import Any

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.clock import utcnow
from app.core.errors import AppError
from app.modules.identity.application.audit import AuditEventPort, audit_port
from app.modules.identity.application.role_assignment import RoleAssignmentService
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import (
    SystemAdminGrantRequest,
    SystemAdminGrantRequestPermission,
    SystemAdminGrantRequestRole,
    User,
)

logger = logging.getLogger("niranjan.identity.grants")

ADMIN_CODE = "ADMIN"


class SystemAdminGrantService:
    def __init__(self, db: Session, audit: AuditEventPort | None = None) -> None:
        self.db = db
        self.audit = audit or audit_port

    # ---------- helpers ----------

    def _commit(self, events: list[tuple[str, dict[str, Any]]]) -> None:
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise AppError(
                409,
                "GRANT_CONFLICT",
                "That grant change conflicts with existing data.",
            ) from exc
        except Exception:
            self.db.rollback()
            raise
        for event_type, kwargs in events:
            try:
                self.audit.emit(event_type, **kwargs)
            except Exception:  # never turn a committed business result into a failure
                logger.exception("audit_emission_failed event_type=%s", event_type)

    def _require_decider_eligible(
        self, *, actor: User | None, request: SystemAdminGrantRequest
    ) -> User:
        if actor is None or actor.status != "ACTIVE":
            raise AppError(403, "ADMIN_REQUIRED", "An active Admin must decide this request.")
        if not repo.user_has_role_code(self.db, actor.id, ADMIN_CODE):
            raise AppError(403, "ADMIN_REQUIRED", "An active Admin must decide this request.")
        if actor.id == request.requested_by:
            raise AppError(
                409,
                "SELF_DECISION_FORBIDDEN",
                "You cannot decide a grant request you created.",
            )
        if actor.id == request.target_user_id:
            raise AppError(
                409,
                "BENEFICIARY_DECISION_FORBIDDEN",
                "You cannot decide your own Admin grant.",
            )
        return actor

    def _decide(
        self,
        *,
        actor_user_id: uuid.UUID,
        request_id: uuid.UUID,
        decision_reason: str | None,
        approve: bool,
    ) -> SystemAdminGrantRequest:
        # Lock order: identity_guard -> grant request -> target user row.
        repo.lock_identity_guard(self.db)
        request = repo.lock_grant_request(self.db, request_id)
        if request is None:
            raise AppError(
                404, "GRANT_REQUEST_NOT_FOUND", "That grant request does not exist."
            )
        if request.status != "PENDING":
            raise AppError(
                409,
                "GRANT_REQUEST_NOT_PENDING",
                "That grant request has already been decided.",
            )

        actor = self._require_decider_eligible(
            actor=repo.get_user(self.db, actor_user_id), request=request
        )
        now = utcnow()
        events: list[tuple[str, dict[str, Any]]] = []

        if approve:
            target = repo.lock_user(self.db, request.target_user_id)
            if target is None:
                raise AppError(404, "USER_NOT_FOUND", "That user account does not exist.")
            if target.status != "ACTIVE":
                raise AppError(
                    409,
                    "TARGET_INACTIVE",
                    "The target account is not active, so Admin access cannot be granted.",
                )
            if repo.user_has_role_code(self.db, target.id, ADMIN_CODE):
                raise AppError(
                    409, "TARGET_ALREADY_ADMIN", "That account already has Admin access."
                )

            # CLAR-002 E5: a second authorised approver is required. A request
            # cannot be approved while fewer than two active Admins exist.
            if repo.count_active_admins(self.db) < 2:
                raise AppError(
                    409,
                    "SECOND_ADMIN_REQUIRED",
                    "A second active Admin is required to approve Admin access.",
                )

            admin_role = repo.lock_role_by_code(self.db, ADMIN_CODE)
            if admin_role is None:
                raise AppError(
                    500,
                    "ADMIN_ROLE_MISSING",
                    "The built-in Admin role is missing. Run migrations and seed data first.",
                )
            if admin_role.status != "ACTIVE":
                raise AppError(409, "ROLE_INACTIVE", "The Admin role is not active.")

            version = repo.current_role_version(self.db, admin_role)
            if version is None:
                raise AppError(
                    409,
                    "ADMIN_ROLE_VERSION_MISSING",
                    "The current Admin role version is missing.",
                )

            request_role = repo.get_grant_request_role(
                self.db, request.id, for_update=True
            )
            if (
                request_role is None
                or request_role.role_id != admin_role.id
                or request_role.role_code != ADMIN_CODE
            ):
                raise AppError(
                    409,
                    "GRANT_REQUEST_ROLE_MISMATCH",
                    "The grant request does not match the built-in Admin role.",
                )
            request_role.applied_role_version_id = version.id

            RoleAssignmentService(self.db).add_single_admin(
                actor_user_id=actor.id,
                user=target,
                role=admin_role,
                reason=request.reason,
                grant_request_id=request.id,
            )
            # Flush the assignment and applied-version update before inserting
            # the permission snapshot, which references both.
            self.db.flush()
            for permission_id in repo.role_version_permission_ids(self.db, version.id):
                self.db.add(
                    SystemAdminGrantRequestPermission(
                        request_id=request.id,
                        role_version_id=version.id,
                        permission_id=permission_id,
                    )
                )

            request.status = "APPROVED"
            request.decided_by = actor.id
            request.decided_at = now
            request.decision_reason = (
                decision_reason.strip() if decision_reason and decision_reason.strip() else None
            )
            events = [
                (
                    "identity.system_admin_grant.approved",
                    {
                        "actor_user_id": str(actor.id),
                        "target_user_id": str(target.id),
                        "metadata": {
                            "request_id": str(request.id),
                            "request_type": request.request_type,
                            "role": ADMIN_CODE,
                            "role_version": version.version_number,
                            "decision_reason": request.decision_reason,
                            "reason": request.reason,
                        },
                    },
                ),
                (
                    "identity.user.roles_changed",
                    {
                        "actor_user_id": str(actor.id),
                        "target_user_id": str(target.id),
                        "metadata": {
                            "roles": [ADMIN_CODE],
                            "source": "system_admin_grant",
                            "request_id": str(request.id),
                        },
                    },
                ),
            ]
        else:
            request.status = "REJECTED"
            request.decided_by = actor.id
            request.decided_at = now
            request.decision_reason = (
                decision_reason.strip() if decision_reason and decision_reason.strip() else None
            )
            events = [
                (
                    "identity.system_admin_grant.rejected",
                    {
                        "actor_user_id": str(actor.id),
                        "target_user_id": str(request.target_user_id),
                        "metadata": {
                            "request_id": str(request.id),
                            "request_type": request.request_type,
                            "role": ADMIN_CODE,
                            "decision_reason": request.decision_reason,
                            "reason": request.reason,
                        },
                    },
                )
            ]

        self._commit(events)
        return request

    # ---------- public operations ----------

    def request_admin_grant(
        self,
        *,
        actor_user_id: uuid.UUID,
        target_user_id: uuid.UUID,
        reason: str,
    ) -> SystemAdminGrantRequest:
        clean_reason = reason.strip() if reason else ""
        if not clean_reason:
            raise AppError(
                422,
                "REASON_REQUIRED",
                "A reason is required for an Admin access request.",
                [{"field": "reason", "message": "Reason is required."}],
            )

        target = repo.get_user(self.db, target_user_id)
        if target is None:
            raise AppError(404, "USER_NOT_FOUND", "That user account does not exist.")
        if target.status != "ACTIVE":
            raise AppError(
                409,
                "TARGET_INACTIVE",
                "Admin access can only be requested for an active account.",
            )
        if repo.user_has_role_code(self.db, target.id, ADMIN_CODE):
            raise AppError(
                409, "TARGET_ALREADY_ADMIN", "That account already has Admin access."
            )
        if repo.pending_grant_for_target(self.db, target.id):
            raise AppError(
                409,
                "GRANT_REQUEST_PENDING",
                "There is already a pending Admin access request for that account.",
            )

        admin_role = repo.get_role_by_code(self.db, ADMIN_CODE)
        if admin_role is None:
            raise AppError(
                500,
                "ADMIN_ROLE_MISSING",
                "The built-in Admin role is missing. Run migrations and seed data first.",
            )
        if admin_role.status != "ACTIVE":
            raise AppError(409, "ROLE_INACTIVE", "The Admin role is not active.")

        request = SystemAdminGrantRequest(
            request_type="USER_ROLE",
            target_user_id=target.id,
            requested_by=actor_user_id,
            reason=clean_reason,
            status="PENDING",
            requested_at=utcnow(),
        )
        self.db.add(request)
        self.db.flush()
        self.db.add(
            SystemAdminGrantRequestRole(
                request_id=request.id,
                role_id=admin_role.id,
                role_code=admin_role.code,
            )
        )
        self._commit(
            [
                (
                    "identity.system_admin_grant.requested",
                    {
                        "actor_user_id": str(actor_user_id),
                        "target_user_id": str(target.id),
                        "metadata": {
                            "request_id": str(request.id),
                            "request_type": request.request_type,
                            "role": ADMIN_CODE,
                            "reason": clean_reason,
                        },
                    },
                )
            ]
        )
        return request

    def list_requests(
        self,
        *,
        status: str | None,
        target_user_id: uuid.UUID | None,
        page: int,
        page_size: int,
    ) -> tuple[list[SystemAdminGrantRequest], int]:
        return repo.list_grant_requests(
            self.db,
            status=status,
            target_user_id=target_user_id,
            page=page,
            page_size=page_size,
        )

    def get_request(self, request_id: uuid.UUID) -> SystemAdminGrantRequest:
        request = repo.get_grant_request(self.db, request_id)
        if request is None:
            raise AppError(
                404, "GRANT_REQUEST_NOT_FOUND", "That grant request does not exist."
            )
        return request

    def approve(
        self,
        *,
        actor_user_id: uuid.UUID,
        request_id: uuid.UUID,
        decision_reason: str | None,
    ) -> SystemAdminGrantRequest:
        return self._decide(
            actor_user_id=actor_user_id,
            request_id=request_id,
            decision_reason=decision_reason,
            approve=True,
        )

    def reject(
        self,
        *,
        actor_user_id: uuid.UUID,
        request_id: uuid.UUID,
        decision_reason: str | None,
    ) -> SystemAdminGrantRequest:
        return self._decide(
            actor_user_id=actor_user_id,
            request_id=request_id,
            decision_reason=decision_reason,
            approve=False,
        )
