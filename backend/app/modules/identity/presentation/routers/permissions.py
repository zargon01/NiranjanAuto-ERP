from fastapi import APIRouter, Depends

from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.presentation.deps import AuthContext, require_permission
from app.modules.identity.presentation.schemas import (
    PermissionListResponse,
    PermissionOut,
)

router = APIRouter(prefix="/permissions", tags=["permissions"])


@router.get("", response_model=PermissionListResponse)
def list_permissions(
    ctx: AuthContext = Depends(require_permission("identity.permission.view")),
) -> PermissionListResponse:
    return PermissionListResponse(
        items=[
            PermissionOut.model_validate(permission)
            for permission in repo.list_permissions(ctx.db)
        ]
    )
