import uuid

from sqlalchemy.orm import Session

from app.core.clock import utcnow
from app.core.errors import AppError
from app.modules.identity.application.audit import AuditEventPort, audit_port
from app.modules.identity.application.role_assignment import RoleAssignmentService
from app.modules.identity.application.sessions import SessionService
from app.modules.identity.domain.password import hash_password, password_policy_errors
from app.modules.identity.domain.rules import normalize_username
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import (
    Role,
    User,
    UserCredential,
    UserRole,
)


class UserService:
    def __init__(self, db: Session, audit: AuditEventPort | None = None) -> None:
        self.db = db
        self.audit = audit or audit_port

    def _resolve_roles(
        self,
        role_ids: list[uuid.UUID],
        *,
        allow_admin: bool = False,
        current_admin_role_ids: set[uuid.UUID] | None = None,
    ) -> list[Role]:
        return RoleAssignmentService(self.db).resolve_roles(
            role_ids,
            allow_admin=allow_admin,
            current_admin_role_ids=current_admin_role_ids,
        )

    def _validate_temporary_password(self, password: str) -> None:
        errors = password_policy_errors(password)
        if errors:
            raise AppError(
                422,
                "PASSWORD_POLICY",
                "The temporary password is not acceptable.",
                [{"field": "temporary_password", "message": error} for error in errors],
            )

    def create_user(
        self,
        *,
        actor_user_id: uuid.UUID,
        username: str,
        display_name: str,
        temporary_password: str,
        role_ids: list[uuid.UUID],
    ) -> User:
        normalized = normalize_username(username)
        if not normalized or len(normalized) > 64:
            raise AppError(422, "USERNAME_INVALID", "Username must be 1 to 64 characters.")
        if not display_name.strip():
            raise AppError(422, "DISPLAY_NAME_REQUIRED", "Display name is required.")
        if repo.get_user_by_username(self.db, normalized):
            raise AppError(409, "USERNAME_TAKEN", "That username is already in use.")
        self._validate_temporary_password(temporary_password)
        roles = self._resolve_roles(role_ids)

        user = User(
            username=username.strip(),
            username_normalized=normalized,
            display_name=display_name.strip(),
            status="ACTIVE",
            created_by=actor_user_id,
        )
        self.db.add(user)
        self.db.flush()
        self.db.add(
            UserCredential(
                user_id=user.id,
                password_hash=hash_password(temporary_password),
                password_changed_at=utcnow(),
                must_change_password=True,
            )
        )
        for role in roles:
            self.db.add(
                UserRole(
                    user_id=user.id,
                    role_id=role.id,
                    assigned_by=actor_user_id,
                )
            )
        self.audit.emit(
            "identity.user.created",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
            metadata={"username": normalized, "roles": [role.code for role in roles]},
        )
        self.db.commit()
        return user

    def update_user(
        self,
        *,
        actor_user_id: uuid.UUID,
        user: User,
        display_name: str,
        expected_version: int | None,
    ) -> User:
        if not display_name.strip():
            raise AppError(422, "DISPLAY_NAME_REQUIRED", "Display name is required.")
        if expected_version is not None and user.version != expected_version:
            raise AppError(409, "VERSION_CONFLICT", "This user was changed by someone else.")
        user.display_name = display_name.strip()
        user.version += 1
        self.audit.emit(
            "identity.user.updated",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
        )
        self.db.commit()
        return user

    def deactivate_user(self, *, actor_user_id: uuid.UUID, user: User) -> User:
        repo.lock_identity_guard(self.db)
        # Re-read under the guard lock so an approval that committed while this
        # transaction waited is visible, and so both paths share the lock order
        # identity_guard -> user row.
        locked = repo.lock_user(self.db, user.id)
        if locked is None:
            raise AppError(404, "USER_NOT_FOUND", "That user account does not exist.")
        user = locked
        if user.status == "DEACTIVATED":
            raise AppError(409, "ALREADY_DEACTIVATED", "This account is already deactivated.")
        if repo.user_has_role_code(self.db, user.id, "ADMIN"):
            if repo.count_active_admins(self.db) <= 1:
                raise AppError(
                    409,
                    "LAST_ADMIN",
                    "The last active Admin cannot be deactivated.",
                )
        user.status = "DEACTIVATED"
        user.deactivated_at = utcnow()
        user.deactivated_by = actor_user_id
        user.version += 1
        SessionService(self.db).revoke_all(user.id)
        self.audit.emit(
            "identity.user.deactivated",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
        )
        self.db.commit()
        return user

    def reactivate_user(
        self,
        *,
        actor_user_id: uuid.UUID,
        user: User,
        temporary_password: str,
    ) -> User:
        if user.status == "ACTIVE":
            raise AppError(409, "ALREADY_ACTIVE", "This account is already active.")
        self._validate_temporary_password(temporary_password)
        credential = repo.get_user_credential(self.db, user.id)
        if credential is None:
            raise AppError(409, "CREDENTIAL_MISSING", "This account has no credential record.")
        user.status = "ACTIVE"
        user.deactivated_at = None
        user.deactivated_by = None
        user.version += 1
        credential.password_hash = hash_password(temporary_password)
        credential.password_changed_at = utcnow()
        credential.must_change_password = True
        credential.failed_login_count = 0
        credential.locked_until = None
        SessionService(self.db).revoke_all(user.id)
        self.audit.emit(
            "identity.user.password_reset",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
            metadata={"source": "reactivation"},
        )
        self.audit.emit(
            "identity.user.reactivated",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
        )
        self.db.commit()
        return user

    def reset_password(
        self, *, actor_user_id: uuid.UUID, user: User, temporary_password: str
    ) -> None:
        self._validate_temporary_password(temporary_password)
        credential = repo.get_user_credential(self.db, user.id)
        if credential is None:
            raise AppError(409, "CREDENTIAL_MISSING", "This account has no credential record.")
        credential.password_hash = hash_password(temporary_password)
        credential.password_changed_at = utcnow()
        credential.must_change_password = True
        credential.failed_login_count = 0
        credential.locked_until = None
        SessionService(self.db).revoke_all(user.id)
        self.audit.emit(
            "identity.user.password_reset",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
        )
        self.db.commit()

    def unlock_user(self, *, actor_user_id: uuid.UUID, user: User) -> User:
        credential = repo.get_user_credential(self.db, user.id)
        if credential is None:
            raise AppError(409, "CREDENTIAL_MISSING", "This account has no credential record.")
        credential.locked_until = None
        credential.failed_login_count = 0
        self.audit.emit(
            "identity.user.unlocked",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
        )
        self.db.commit()
        return user

    def assign_roles(
        self,
        *,
        actor_user_id: uuid.UUID,
        user: User,
        role_ids: list[uuid.UUID],
        reason: str | None,
    ) -> User:
        roles, changed = RoleAssignmentService(self.db).replace_set(
            actor_user_id=actor_user_id,
            user=user,
            role_ids=role_ids,
            reason=reason,
        )
        if changed:
            SessionService(self.db).revoke_all(user.id)
        self.audit.emit(
            "identity.user.roles_changed",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
            metadata={"roles": [role.code for role in roles]},
        )
        self.db.commit()
        return user

    def revoke_sessions(self, *, actor_user_id: uuid.UUID, user: User) -> int:
        count = SessionService(self.db).revoke_all(user.id)
        self.audit.emit(
            "identity.session.revoked",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
            metadata={"revoked_count": count},
        )
        self.db.commit()
        return count

    def revoke_session(
        self, *, actor_user_id: uuid.UUID, user: User, session_id: uuid.UUID
    ) -> None:
        SessionService(self.db).revoke_one(user.id, session_id)
        self.audit.emit(
            "identity.session.revoked",
            actor_user_id=str(actor_user_id),
            target_user_id=str(user.id),
            metadata={"session_id": str(session_id)},
        )
        self.db.commit()
