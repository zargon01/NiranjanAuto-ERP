import uuid
from datetime import timedelta

from sqlalchemy.orm import Session

from app.core.clock import utcnow
from app.core.config import settings
from app.core.security import generate_token, hash_token
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import Session as SessionModel
from app.modules.identity.infrastructure.models import User


class SessionService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_session(
        self,
        user: User,
        *,
        ip_address: str | None,
        user_agent: str | None,
    ) -> tuple[SessionModel, str]:
        raw_token = generate_token()
        now = utcnow()
        session = SessionModel(
            user_id=user.id,
            token_hash=hash_token(raw_token),
            created_at=now,
            last_seen_at=now,
            expires_at=now + timedelta(hours=settings.session_absolute_hours),
            ip_address=ip_address,
            user_agent=(user_agent or "")[:512] or None,
        )
        self.db.add(session)
        self.db.flush()
        return session, raw_token

    def validate(self, raw_token: str) -> SessionModel | None:
        session = repo.get_session_by_token_hash(self.db, hash_token(raw_token))
        if session is None or session.revoked_at is not None:
            return None
        now = utcnow()
        idle_deadline = session.last_seen_at + timedelta(
            minutes=settings.session_idle_minutes
        )
        if session.expires_at <= now or idle_deadline <= now:
            session.revoked_at = now
            self.db.flush()
            return None
        session.last_seen_at = now
        self.db.flush()
        return session

    def revoke(self, session: SessionModel) -> None:
        if session.revoked_at is None:
            session.revoked_at = utcnow()
            self.db.flush()

    def revoke_all(
        self, user_id: uuid.UUID, *, except_session_id: uuid.UUID | None = None
    ) -> int:
        count = 0
        for session in repo.active_sessions(self.db, user_id):
            if except_session_id and session.id == except_session_id:
                continue
            session.revoked_at = utcnow()
            count += 1
        self.db.flush()
        return count

    def revoke_one(self, user_id: uuid.UUID, session_id: uuid.UUID) -> None:
        session = self.db.get(SessionModel, session_id)
        if session is None or session.user_id != user_id:
            return
        self.revoke(session)
