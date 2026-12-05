import uuid

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.modules.identity.application.roles import RoleService
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import Role
from app.modules.identity.presentation.deps import AuthContext, require_permission
from app.modules.identity.presentation.schemas import (
    PermissionOut,
    RoleCreateRequest,
    RoleDeactivateRequest,
    RoleDetailResponse,
    RoleListResponse,
    RoleOut,
    RoleUpdateRequest,
)

router = APIRouter(prefix="/roles", tags=["roles"])


def _get_role(db: Session, role_id: uuid.UUID) -> Role:
    role = repo.get_role(db, role_id)
    if role is None:
        raise AppError(404, "ROLE_NOT_FOUND", "That role does not exist.")
    return role


def _role_out(db: Session, role: Role) -> RoleOut:
    return RoleOut(
        id=role.id,
        code=role.code,
        name=role.name,
        description=role.description,
        kind=role.kind,
        status=role.status,
        current_version_number=role.current_version_number,
        version=role.version,
        permission_count=len(repo.role_permissions(db, role)),
    )


def _role_detail(db: Session, role: Role) -> RoleDetailResponse:
    base = _role_out(db, role)
    permissions = [
        PermissionOut.model_validate(permission)
        for permission in repo.role_permissions(db, role)
    ]
    return RoleDetailResponse(**base.model_dump(), permissions=permissions)


@router.get("", response_model=RoleListResponse)
def list_roles(
    ctx: AuthContext = Depends(require_permission("identity.role.view")),
) -> RoleListResponse:
    return RoleListResponse(
        items=[_role_out(ctx.db, role) for role in repo.list_roles(ctx.db)]
    )


@router.post("", response_model=RoleDetailResponse, status_code=status.HTTP_201_CREATED)
def create_role(
    payload: RoleCreateRequest,
    ctx: AuthContext = Depends(require_permission("identity.role.create")),
) -> RoleDetailResponse:
    role = RoleService(ctx.db).create_custom_role(
        actor_user_id=ctx.user.id,
        code=payload.code,
        name=payload.name,
        description=payload.description,
        permission_ids=payload.permission_ids,
    )
    return _role_detail(ctx.db, role)


@router.get("/{role_id}", response_model=RoleDetailResponse)
def get_role(
    role_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.role.view")),
) -> RoleDetailResponse:
    return _role_detail(ctx.db, _get_role(ctx.db, role_id))


@router.patch("/{role_id}", response_model=RoleDetailResponse)
def update_role(
    role_id: uuid.UUID,
    payload: RoleUpdateRequest,
    ctx: AuthContext = Depends(require_permission("identity.role.manage_permissions")),
) -> RoleDetailResponse:
    role = RoleService(ctx.db).update_role(
        actor_user_id=ctx.user.id,
        role=_get_role(ctx.db, role_id),
        name=payload.name,
        description=payload.description,
        permission_ids=payload.permission_ids,
        change_reason=payload.change_reason,
        expected_version=payload.expected_version,
    )
    return _role_detail(ctx.db, role)


@router.post("/{role_id}/deactivate", response_model=RoleDetailResponse)
def deactivate_role(
    role_id: uuid.UUID,
    payload: RoleDeactivateRequest,
    ctx: AuthContext = Depends(require_permission("identity.role.deactivate")),
) -> RoleDetailResponse:
    role = RoleService(ctx.db).deactivate_role(
        actor_user_id=ctx.user.id,
        role=_get_role(ctx.db, role_id),
        reason=payload.reason,
    )
    return _role_detail(ctx.db, role)


@router.delete("/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(
    role_id: uuid.UUID,
    ctx: AuthContext = Depends(require_permission("identity.role.delete")),
) -> Response:
    RoleService(ctx.db).delete_role(
        actor_user_id=ctx.user.id, role=_get_role(ctx.db, role_id)
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
