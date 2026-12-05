import uuid

from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.modules.identity.infrastructure import repositories as repo


class AuthorizationService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def effective_permissions(self, user_id: uuid.UUID) -> set[str]:
        return repo.effective_permission_keys(self.db, user_id)

    def has_permission(self, user_id: uuid.UUID, key: str) -> bool:
        return key in self.effective_permissions(user_id)

    def require_permission(self, user_id: uuid.UUID, key: str) -> None:
        if not self.has_permission(user_id, key):
            raise AppError(
                403,
                "PERMISSION_DENIED",
                "You do not have permission to perform this action.",
            )
