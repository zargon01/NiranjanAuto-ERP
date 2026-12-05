import uuid

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.modules.identity.application.users import UserService
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.presentation.deps import (
    AuthContext,
    build_user_detail,
    build_user_out,
    require_permission,
)
from app.modules.identity.presentation.schemas import (
    PasswordResetRequest,
    ReactivateRequest,
    RoleAssignmentRequest,
    SessionOut,
    UserCreateRequest,
    UserDetailResponse,
    UserListResponse,
    UserOut,
    UserUpdateRequest,
)

router = APIRouter(prefix="/users", tags=["users"])


def _get_user(db: Session, user_id: uuid.UUID):
    user = repo.get_user(db, user_id)
    if user is None:
        raise AppError(404, "USER_NOT_FOUND", "That user account does not exist.")
    return user


@router.get("", response_model=UserListResponse)
def list_users(
    search: str | None = Query(default=None, max_length=120),
    user_status: str | None = Query(default=None, alias="status"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
    ctx: AuthContext = Depends(require_permission("identity.user.view")),
) -> UserListResponse:
    if user_status is not None and user_status not in {"ACTIVE", "DEACTIVATED"}:
        raise AppError(422, "INVALID_STATUS", "Status must be ACTIVE or DEACTIVATED.")
    items, total = repo.list_users(ctx.db, search, user_status, page, page_size)
    return UserListResponse(
        items=[build_user_out(ctx.db, user) for user in items],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserCreateRequest,
    ctx: AuthContext = Depends(require_permission("identity.user.create")),
) -> UserOut:
    user = UserService(ctx.db).create_user(
        actor_user_id=ctx.user.id,
        username=payload.username,
        display_name=payload.display_name,
        temporary_password=payload.temporary_password,
        role_ids=payload.role_ids,
    )
    return build_user_out(ctx.db, user)


@router.get("/{user_id}", response_model=UserDetailResponse)
def get_user(
    user_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.user.view")),
) -> UserDetailResponse:
    return build_user_detail(ctx.db, _get_user(ctx.db, user_id))


@router.patch("/{user_id}", response_model=UserOut)
def update_user(
    user_id: uuid.UUID,
    payload: UserUpdateRequest,
    ctx: AuthContext = Depends(require_permission("identity.user.update")),
) -> UserOut:
    user = UserService(ctx.db).update_user(
        actor_user_id=ctx.user.id,
        user=_get_user(ctx.db, user_id),
        display_name=payload.display_name,
        expected_version=payload.expected_version,
    )
    return build_user_out(ctx.db, user)


@router.post("/{user_id}/deactivate", response_model=UserOut)
def deactivate_user(
    user_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.user.deactivate")),
) -> UserOut:
    user = UserService(ctx.db).deactivate_user(
        actor_user_id=ctx.user.id, user=_get_user(ctx.db, user_id)
    )
    return build_user_out(ctx.db, user)


@router.post("/{user_id}/reactivate", response_model=UserOut)
def reactivate_user(
    user_id: uuid.UUID,
    payload: ReactivateRequest,
    ctx: AuthContext = Depends(require_permission("identity.user.reactivate")),
) -> UserOut:
    user = UserService(ctx.db).reactivate_user(
        actor_user_id=ctx.user.id,
        user=_get_user(ctx.db, user_id),
        temporary_password=payload.temporary_password,
    )
    return build_user_out(ctx.db, user)


@router.post("/{user_id}/reset-password", status_code=status.HTTP_204_NO_CONTENT)
def reset_password(
    user_id: uuid.UUID,
    payload: PasswordResetRequest,
    ctx: AuthContext = Depends(require_permission("identity.user.reset_password")),
) -> Response:
    UserService(ctx.db).reset_password(
        actor_user_id=ctx.user.id,
        user=_get_user(ctx.db, user_id),
        temporary_password=payload.temporary_password,
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{user_id}/unlock", response_model=UserOut)
def unlock_user(
    user_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.user.unlock")),
) -> UserOut:
    user = UserService(ctx.db).unlock_user(
        actor_user_id=ctx.user.id, user=_get_user(ctx.db, user_id)
    )
    return build_user_out(ctx.db, user)


@router.put("/{user_id}/roles", response_model=UserOut)
def assign_roles(
    user_id: uuid.UUID,
    payload: RoleAssignmentRequest,
    ctx: AuthContext = Depends(require_permission("identity.user.assign_roles")),
) -> UserOut:
    user = UserService(ctx.db).assign_roles(
        actor_user_id=ctx.user.id,
        user=_get_user(ctx.db, user_id),
        role_ids=payload.role_ids,
        reason=payload.reason,
    )
    return build_user_out(ctx.db, user)


@router.get("/{user_id}/sessions", response_model=list[SessionOut])
def list_sessions(
    user_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.session.view")),
) -> list[SessionOut]:
    user = _get_user(ctx.db, user_id)
    sessions = repo.active_sessions(ctx.db, user.id)
    return [
        SessionOut(
            id=session.id,
            created_at=session.created_at,
            last_seen_at=session.last_seen_at,
            expires_at=session.expires_at,
            ip_address=session.ip_address,
            user_agent=session.user_agent,
        )
        for session in sessions
    ]


@router.delete("/{user_id}/sessions", status_code=status.HTTP_204_NO_CONTENT)
def revoke_all_sessions(
    user_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.session.revoke")),
) -> Response:
    UserService(ctx.db).revoke_sessions(
        actor_user_id=ctx.user.id, user=_get_user(ctx.db, user_id)
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.delete("/{user_id}/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def revoke_session(
    user_id: uuid.UUID,
    session_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.session.revoke")),
) -> Response:
    UserService(ctx.db).revoke_session(
        actor_user_id=ctx.user.id,
        user=_get_user(ctx.db, user_id),
        session_id=session_id,
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
