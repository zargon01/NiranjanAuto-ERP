from datetime import timedelta

from sqlalchemy.orm import Session

from app.core.clock import utcnow
from app.core.config import settings
from app.core.errors import AppError
from app.modules.identity.application.audit import AuditEventPort, audit_port
from app.modules.identity.application.sessions import SessionService
from app.modules.identity.domain.password import (
    dummy_verify,
    hash_password,
    password_policy_errors,
    verify_password,
)
from app.modules.identity.domain.rules import normalize_username
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import LoginRateLimit, User
from app.modules.identity.infrastructure.models import Session as SessionModel


class AuthService:
    def __init__(self, db: Session, audit: AuditEventPort | None = None) -> None:
        self.db = db
        self.audit = audit or audit_port

    def _register_attempt(self, source_key: str) -> None:
        now = utcnow()
        row = repo.get_login_rate_limit(self.db, source_key)
        if row is None:
            row = LoginRateLimit(source_key=source_key, window_start=now, attempt_count=1)
            self.db.add(row)
        elif now - row.window_start >= timedelta(minutes=1):
            row.window_start = now
            row.attempt_count = 1
        else:
            row.attempt_count += 1
        self.db.flush()
        if row.attempt_count > settings.login_rate_limit_per_minute:
            raise AppError(
                429,
                "RATE_LIMITED",
                "Too many login attempts. Please try again shortly.",
            )

    def login(
        self,
        *,
        username: str,
        password: str,
        source_key: str,
        ip_address: str | None,
        user_agent: str | None,
    ) -> tuple[User, str]:
        try:
            self._register_attempt(source_key)
        except AppError:
            self.db.commit()
            raise

        normalized = normalize_username(username)
        user = repo.get_user_by_username(self.db, normalized)
        now = utcnow()

        if user is None:
            dummy_verify()
            self.audit.emit(
                "identity.login.failed",
                actor_user_id=None,
                metadata={"username": normalized, "reason": "unknown_user"},
            )
            self.db.commit()
            raise AppError(401, "AUTHENTICATION_FAILED", "Invalid username or password.")

        credential = user.credential
        if user.status != "ACTIVE":
            dummy_verify()
            self.audit.emit(
                "identity.login.failed",
                actor_user_id=str(user.id),
                metadata={"username": normalized, "reason": "inactive"},
            )
            self.db.commit()
            raise AppError(401, "AUTHENTICATION_FAILED", "Invalid username or password.")

        if credential.locked_until and credential.locked_until > now:
            self.db.commit()
            raise AppError(
                423,
                "ACCOUNT_LOCKED",
                "This account is temporarily locked. Try again later or ask an Admin to unlock it.",
            )

        if not verify_password(credential.password_hash, password):
            credential.failed_login_count += 1
            credential.last_failed_login_at = now
            locked = credential.failed_login_count >= settings.lockout_threshold
            if locked:
                credential.locked_until = now + timedelta(minutes=settings.lockout_minutes)
            self.audit.emit(
                "identity.login.locked" if locked else "identity.login.failed",
                actor_user_id=str(user.id),
                metadata={
                    "username": normalized,
                    "failed_count": credential.failed_login_count,
                },
            )
            self.db.commit()
            if locked:
                raise AppError(
                    423,
                    "ACCOUNT_LOCKED",
                    "Too many failed attempts. This account is locked temporarily.",
                )
            raise AppError(401, "AUTHENTICATION_FAILED", "Invalid username or password.")

        credential.failed_login_count = 0
        credential.locked_until = None
        credential.last_login_at = now
        session, raw_token = SessionService(self.db).create_session(
            user, ip_address=ip_address, user_agent=user_agent
        )
        self.db.commit()
        return user, raw_token

    def change_password(
        self,
        *,
        user: User,
        current_session: SessionModel,
        current_password: str,
        new_password: str,
    ) -> None:
        credential = repo.get_user_credential(self.db, user.id)
        if credential is None or not verify_password(
            credential.password_hash, current_password
        ):
            raise AppError(400, "CURRENT_PASSWORD_INVALID", "Current password is incorrect.")

        errors = password_policy_errors(new_password)
        if errors:
            raise AppError(422, "PASSWORD_POLICY", "The new password is not acceptable.", [
                {"field": "new_password", "message": error} for error in errors
            ])
        if verify_password(credential.password_hash, new_password):
            raise AppError(
                422,
                "PASSWORD_REUSE",
                "The new password must differ from the current password.",
            )

        credential.password_hash = hash_password(new_password)
        credential.password_changed_at = utcnow()
        credential.must_change_password = False
        credential.failed_login_count = 0
        credential.locked_until = None
        SessionService(self.db).revoke_all(
            user.id, except_session_id=current_session.id
        )
        self.db.commit()

    def logout(self, session: SessionModel) -> None:
        SessionService(self.db).revoke(session)
        self.db.commit()
