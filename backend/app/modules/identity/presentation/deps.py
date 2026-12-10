import uuid
from collections.abc import Callable
from dataclasses import dataclass

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.errors import AppError
from app.core.security import get_csrf_cookie
from app.modules.identity.application.authorization import AuthorizationService
from app.modules.identity.application.sessions import SessionService
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import Session as SessionModel
from app.modules.identity.infrastructure.models import User
from app.modules.identity.presentation.schemas import (
    MeResponse,
    RoleSummary,
    UserDetailResponse,
    UserOut,
)


@dataclass
class AuthContext:
    user: User
    session: SessionModel
    db: Session


def get_auth_context(request: Request, db: Session = Depends(get_db)) -> AuthContext:
    raw_token = request.cookies.get("niranjan_session")
    if not raw_token:
        raise AppError(401, "NOT_AUTHENTICATED", "Please sign in to continue.")
    session = SessionService(db).validate(raw_token)
    if session is None:
        raise AppError(401, "NOT_AUTHENTICATED", "Your session has expired. Please sign in again.")
    user = repo.get_user(db, session.user_id)
    if user is None or user.status != "ACTIVE":
        raise AppError(401, "NOT_AUTHENTICATED", "Your session is no longer valid.")
    db.commit()
    return AuthContext(user=user, session=session, db=db)


def get_current_user(ctx: AuthContext = Depends(get_auth_context)) -> User:
    return ctx.user


def require_password_changed(ctx: AuthContext = Depends(get_auth_context)) -> AuthContext:
    credential = repo.get_user_credential(ctx.db, ctx.user.id)
    if credential and credential.must_change_password:
        raise AppError(
            403,
            "PASSWORD_CHANGE_REQUIRED",
            "You must change your password before continuing.",
        )
    return ctx


def require_permission(key: str) -> Callable[[AuthContext], AuthContext]:
    def dependency(ctx: AuthContext = Depends(get_auth_context)) -> AuthContext:
        credential = repo.get_user_credential(ctx.db, ctx.user.id)
        if credential and credential.must_change_password:
            raise AppError(
                403,
                "PASSWORD_CHANGE_REQUIRED",
                "You must change your password before continuing.",
            )
        service = AuthorizationService(ctx.db)
        if not service.has_permission(ctx.user.id, key):
            raise AppError(
                403,
                "PERMISSION_DENIED",
                "You do not have permission to perform this action.",
            )
        return ctx

    return dependency


def require_any_permission(*keys: str) -> Callable[[AuthContext], AuthContext]:
    """Allow access when the user holds any one of the given permissions."""

    def dependency(ctx: AuthContext = Depends(get_auth_context)) -> AuthContext:
        credential = repo.get_user_credential(ctx.db, ctx.user.id)
        if credential and credential.must_change_password:
            raise AppError(
                403,
                "PASSWORD_CHANGE_REQUIRED",
                "You must change your password before continuing.",
            )
        effective = AuthorizationService(ctx.db).effective_permissions(ctx.user.id)
        if not any(key in effective for key in keys):
            raise AppError(
                403,
                "PERMISSION_DENIED",
                "You do not have permission to perform this action.",
            )
        return ctx

    return dependency


def role_summaries(db: Session, user_id: uuid.UUID) -> list[RoleSummary]:
    return [
        RoleSummary(
            id=link.role.id,
            code=link.role.code,
            name=link.role.name,
            kind=link.role.kind,
        )
        for link in repo.active_user_roles(db, user_id)
    ]


def build_user_out(db: Session, user: User) -> UserOut:
    credential = repo.get_user_credential(db, user.id)
    return UserOut(
        id=user.id,
        username=user.username,
        display_name=user.display_name,
        status=user.status,
        must_change_password=bool(credential and credential.must_change_password),
        roles=role_summaries(db, user.id),
        created_at=user.created_at,
        deactivated_at=user.deactivated_at,
        version=user.version,
    )


def build_user_detail(db: Session, user: User) -> UserDetailResponse:
    base = build_user_out(db, user)
    credential = repo.get_user_credential(db, user.id)
    return UserDetailResponse(
        **base.model_dump(),
        failed_login_count=credential.failed_login_count if credential else 0,
        locked_until=credential.locked_until if credential else None,
        last_login_at=credential.last_login_at if credential else None,
    )


def build_me(db: Session, user: User) -> MeResponse:
    credential = repo.get_user_credential(db, user.id)
    permissions = sorted(AuthorizationService(db).effective_permissions(user.id))
    return MeResponse(
        id=user.id,
        username=user.username,
        display_name=user.display_name,
        status=user.status,
        must_change_password=bool(credential and credential.must_change_password),
        roles=role_summaries(db, user.id),
        permissions=permissions,
    )


def csrf_cookie(request: Request) -> str | None:
    return get_csrf_cookie(request)
