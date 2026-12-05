import hmac
import uuid

from sqlalchemy.orm import Session

from app.core.clock import utcnow
from app.core.config import settings
from app.core.errors import AppError
from app.modules.identity.application.audit import AuditEventPort, audit_port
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

SYSTEM_ACTOR = None


def _require_recovery_secret(provided: str) -> None:
    """The CLI is the only caller. It must present the configured recovery secret.

    This keeps the command explicit and controlled: possession of shell access
    alone is not enough, and the secret is never exposed over HTTP.
    """
    expected = settings.recovery_secret or ""
    if not expected:
        raise AppError(
            403,
            "RECOVERY_DISABLED",
            "Admin recovery is disabled because no recovery secret is configured.",
        )
    if not provided or not hmac.compare_digest(provided, expected):
        raise AppError(403, "RECOVERY_DENIED", "The recovery secret is not valid.")


def _validate_password(password: str) -> None:
    errors = password_policy_errors(password)
    if errors:
        raise AppError(
            422,
            "PASSWORD_POLICY",
            "The password is not acceptable.",
            [{"field": "password", "message": error} for error in errors],
        )


def _admin_role(db: Session) -> Role:
    role = repo.get_role_by_code(db, "ADMIN")
    if role is None:
        raise AppError(
            500,
            "ADMIN_ROLE_MISSING",
            "The built-in Admin role is missing. Run migrations and seed data first.",
        )
    return role


def _grant_admin(db: Session, user: User, actor_user_id: uuid.UUID | None) -> None:
    role = _admin_role(db)
    existing = [
        link
        for link in repo.active_user_roles(db, user.id)
        if link.role_id == role.id
    ]
    if existing:
        return
    db.add(
        UserRole(
            user_id=user.id,
            role_id=role.id,
            assigned_by=actor_user_id,
            reason="Bootstrap/recovery",
        )
    )


def bootstrap_admin(
    db: Session,
    *,
    username: str,
    display_name: str,
    password: str,
    recovery_secret: str,
    audit: AuditEventPort | None = None,
) -> User:
    audit = audit or audit_port
    _require_recovery_secret(recovery_secret)

    if repo.count_active_admins(db) > 0:
        raise AppError(
            409,
            "ADMIN_EXISTS",
            "An active Admin already exists. Use recover-admin if access is lost.",
        )

    normalized = normalize_username(username)
    if not normalized or len(normalized) > 64:
        raise AppError(422, "USERNAME_INVALID", "Username must be 1 to 64 characters.")
    if not display_name.strip():
        raise AppError(422, "DISPLAY_NAME_REQUIRED", "Display name is required.")
    if repo.get_user_by_username(db, normalized):
        raise AppError(409, "USERNAME_TAKEN", "That username is already in use.")
    _validate_password(password)

    user = User(
        username=username.strip(),
        username_normalized=normalized,
        display_name=display_name.strip(),
        status="ACTIVE",
        created_by=SYSTEM_ACTOR,
    )
    db.add(user)
    db.flush()
    db.add(
        UserCredential(
            user_id=user.id,
            password_hash=hash_password(password),
            password_changed_at=utcnow(),
            must_change_password=True,
        )
    )
    _grant_admin(db, user, SYSTEM_ACTOR)
    audit.emit(
        "identity.user.created",
        actor_user_id=None,
        target_user_id=str(user.id),
        metadata={"username": normalized, "source": "bootstrap"},
    )
    db.commit()
    return user


def recover_admin(
    db: Session,
    *,
    username: str,
    new_password: str,
    recovery_secret: str,
    audit: AuditEventPort | None = None,
) -> User:
    audit = audit or audit_port
    _require_recovery_secret(recovery_secret)
    _validate_password(new_password)

    normalized = normalize_username(username)
    user = repo.get_user_by_username(db, normalized)
    if user is None:
        raise AppError(404, "USER_NOT_FOUND", "No account with that username exists.")
    if user.status != "ACTIVE":
        raise AppError(
            409,
            "ACCOUNT_INACTIVE",
            "The account is deactivated. Reactivate it before recovery.",
        )

    credential = repo.get_user_credential(db, user.id)
    if credential is None:
        raise AppError(409, "CREDENTIAL_MISSING", "This account has no credential record.")

    credential.password_hash = hash_password(new_password)
    credential.password_changed_at = utcnow()
    credential.must_change_password = True
    credential.failed_login_count = 0
    credential.locked_until = None
    _grant_admin(db, user, SYSTEM_ACTOR)
    SessionService(db).revoke_all(user.id)
    audit.emit(
        "identity.user.password_reset",
        actor_user_id=None,
        target_user_id=str(user.id),
        metadata={"source": "recovery", "recovery_used": True},
    )
    db.commit()
    return user
