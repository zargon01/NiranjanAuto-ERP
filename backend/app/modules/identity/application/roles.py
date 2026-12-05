import uuid

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.modules.identity.application.audit import AuditEventPort, audit_port
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import (
    Permission,
    Role,
    RoleVersion,
    RoleVersionPermission,
)


class RoleService:
    def __init__(self, db: Session, audit: AuditEventPort | None = None) -> None:
        self.db = db
        self.audit = audit or audit_port

    def _resolve_permissions(self, permission_ids: list[uuid.UUID]) -> list[Permission]:
        unique_ids = list(dict.fromkeys(permission_ids))
        if not unique_ids:
            return []
        permissions = list(
            self.db.scalars(select(Permission).where(Permission.id.in_(unique_ids)))
        )
        if len(permissions) != len(unique_ids):
            raise AppError(
                422, "PERMISSION_NOT_FOUND", "One or more permissions do not exist."
            )
        return permissions

    def _write_version(
        self,
        *,
        role: Role,
        name: str,
        description: str | None,
        status: str,
        permissions: list[Permission],
        actor_user_id: uuid.UUID,
        change_reason: str | None,
    ) -> RoleVersion:
        version = RoleVersion(
            role_id=role.id,
            version_number=role.current_version_number,
            name=name,
            description=description,
            status=status,
            change_reason=change_reason,
            created_by=actor_user_id,
        )
        self.db.add(version)
        self.db.flush()
        for permission in permissions:
            self.db.add(
                RoleVersionPermission(
                    role_version_id=version.id,
                    permission_id=permission.id,
                    granted_by=actor_user_id,
                    grant_reason=change_reason,
                )
            )
        return version

    def create_custom_role(
        self,
        *,
        actor_user_id: uuid.UUID,
        code: str,
        name: str,
        description: str | None,
        permission_ids: list[uuid.UUID],
    ) -> Role:
        normalized_code = code.strip().upper()
        if not normalized_code:
            raise AppError(422, "ROLE_CODE_REQUIRED", "Role code is required.")
        if normalized_code in {"ADMIN", "MANAGER", "OPERATOR"}:
            raise AppError(
                409,
                "ROLE_CODE_RESERVED",
                "That role code is reserved for a built-in role.",
            )
        if repo.get_role_by_code(self.db, normalized_code):
            raise AppError(409, "ROLE_CODE_TAKEN", "That role code is already in use.")
        if not name.strip():
            raise AppError(422, "ROLE_NAME_REQUIRED", "Role name is required.")
        permissions = self._resolve_permissions(permission_ids)

        role = Role(
            code=normalized_code,
            name=name.strip(),
            description=description.strip() if description else None,
            kind="CUSTOM",
            status="ACTIVE",
            current_version_number=1,
            created_by=actor_user_id,
        )
        self.db.add(role)
        self.db.flush()
        self._write_version(
            role=role,
            name=role.name,
            description=role.description,
            status="ACTIVE",
            permissions=permissions,
            actor_user_id=actor_user_id,
            change_reason="Initial version",
        )
        self.audit.emit(
            "identity.role.created",
            actor_user_id=str(actor_user_id),
            metadata={"role_code": role.code},
        )
        self.db.commit()
        return role

    def update_role(
        self,
        *,
        actor_user_id: uuid.UUID,
        role: Role,
        name: str,
        description: str | None,
        permission_ids: list[uuid.UUID] | None,
        change_reason: str,
        expected_version: int | None,
    ) -> Role:
        if role.kind == "BUILT_IN" and role.code == "ADMIN":
            raise AppError(
                409,
                "ADMIN_ROLE_IMMUTABLE",
                "The built-in Admin role permissions cannot be changed.",
            )
        if expected_version is not None and role.version != expected_version:
            raise AppError(409, "VERSION_CONFLICT", "This role was changed by someone else.")
        if not name.strip():
            raise AppError(422, "ROLE_NAME_REQUIRED", "Role name is required.")
        if not change_reason.strip():
            raise AppError(422, "REASON_REQUIRED", "A change reason is required.")

        current = repo.current_role_version(self.db, role)
        if current is None:
            raise AppError(409, "ROLE_VERSION_MISSING", "The current role version is missing.")

        if permission_ids is None:
            permissions = repo.role_permissions(self.db, role)
        else:
            permissions = self._resolve_permissions(permission_ids)

        role.name = name.strip()
        role.description = description.strip() if description else None
        role.current_version_number += 1
        role.version += 1
        self._write_version(
            role=role,
            name=role.name,
            description=role.description,
            status=role.status,
            permissions=permissions,
            actor_user_id=actor_user_id,
            change_reason=change_reason.strip(),
        )
        self.audit.emit(
            "identity.role.updated",
            actor_user_id=str(actor_user_id),
            metadata={"role_code": role.code, "version": role.current_version_number},
        )
        self.db.commit()
        return role

    def deactivate_role(self, *, actor_user_id: uuid.UUID, role: Role, reason: str) -> Role:
        if role.kind == "BUILT_IN":
            raise AppError(409, "BUILT_IN_ROLE", "Built-in roles cannot be deactivated.")
        if role.status == "DEACTIVATED":
            raise AppError(409, "ALREADY_DEACTIVATED", "This role is already deactivated.")
        if not reason.strip():
            raise AppError(422, "REASON_REQUIRED", "A reason is required.")
        role.status = "DEACTIVATED"
        role.version += 1
        self.audit.emit(
            "identity.role.deactivated",
            actor_user_id=str(actor_user_id),
            metadata={"role_code": role.code},
        )
        self.db.commit()
        return role

    def delete_role(self, *, actor_user_id: uuid.UUID, role: Role) -> None:
        if role.kind == "BUILT_IN":
            raise AppError(409, "BUILT_IN_ROLE", "Built-in roles cannot be deleted.")
        if repo.any_user_role_exists(self.db, role.id):
            raise AppError(
                409,
                "ROLE_IN_USE",
                "This role has been assigned and cannot be deleted. Deactivate it instead.",
            )
        version_ids = list(
            self.db.scalars(
                select(RoleVersion.id).where(RoleVersion.role_id == role.id)
            )
        )
        role_code = role.code
        if version_ids:
            self.db.execute(
                delete(RoleVersionPermission).where(
                    RoleVersionPermission.role_version_id.in_(version_ids)
                )
            )
            self.db.execute(delete(RoleVersion).where(RoleVersion.id.in_(version_ids)))
        self.db.execute(delete(Role).where(Role.id == role.id))
        self.db.flush()
        self.audit.emit(
            "identity.role.deleted",
            actor_user_id=str(actor_user_id),
            metadata={"role_code": role_code},
        )
        self.db.commit()
