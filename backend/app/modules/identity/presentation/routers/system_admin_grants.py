import uuid

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.modules.identity.application.system_admin_grants import (
    SystemAdminGrantService,
)
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import (
    SystemAdminGrantRequest,
    User,
)
from app.modules.identity.presentation.deps import (
    AuthContext,
    require_any_permission,
    require_permission,
)
from app.modules.identity.presentation.schemas import (
    GrantPermissionOut,
    GrantUserOut,
    SystemAdminGrantCreateRequest,
    SystemAdminGrantDecisionRequest,
    SystemAdminGrantListResponse,
    SystemAdminGrantOut,
)

router = APIRouter(prefix="/system-admin-grants", tags=["system-admin-grants"])

VALID_STATUSES = {"PENDING", "APPROVED", "REJECTED"}


def _grant_user(user: User) -> GrantUserOut:
    return GrantUserOut(
        id=user.id,
        username=user.username,
        display_name=user.display_name,
        status=user.status,
    )


def _grant_out(
    db: Session, request: SystemAdminGrantRequest
) -> SystemAdminGrantOut:
    role_link = request.role_links[0] if request.role_links else None
    applied_version = (
        repo.get_role_version(db, role_link.applied_role_version_id)
        if role_link and role_link.applied_role_version_id
        else None
    )
    permissions = [
        GrantPermissionOut(permission_id=permission_id, key=key)
        for permission_id, key in repo.grant_request_permission_keys(db, request.id)
    ]
    return SystemAdminGrantOut(
        id=request.id,
        request_type=request.request_type,
        status=request.status,
        target_user=_grant_user(request.target_user),
        requested_by=_grant_user(request.requester),
        reason=request.reason,
        requested_at=request.requested_at,
        decided_by=_grant_user(request.decider) if request.decider else None,
        decided_at=request.decided_at,
        decision_reason=request.decision_reason,
        requested_role=role_link.role_code if role_link else "ADMIN",
        applied_role_version=applied_version.version_number if applied_version else None,
        applied_permissions=permissions,
    )


@router.get("", response_model=SystemAdminGrantListResponse)
def list_grants(
    grant_status: str | None = Query(default=None, alias="status"),
    target_user_id: uuid.UUID | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
    ctx: AuthContext = Depends(
        require_any_permission(
            "identity.system_admin_grant.request",
            "identity.system_admin_grant.approve",
        )
    ),
) -> SystemAdminGrantListResponse:
    if grant_status is not None and grant_status not in VALID_STATUSES:
        raise AppError(
            422,
            "INVALID_STATUS",
            "Status must be PENDING, APPROVED or REJECTED.",
        )
    items, total = SystemAdminGrantService(ctx.db).list_requests(
        status=grant_status,
        target_user_id=target_user_id,
        page=page,
        page_size=page_size,
    )
    return SystemAdminGrantListResponse(
        items=[_grant_out(ctx.db, request) for request in items],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.post(
    "", response_model=SystemAdminGrantOut, status_code=status.HTTP_201_CREATED
)
def create_grant(
    payload: SystemAdminGrantCreateRequest,
    ctx: AuthContext = Depends(
        require_permission("identity.system_admin_grant.request")
    ),
) -> SystemAdminGrantOut:
    service = SystemAdminGrantService(ctx.db)
    request = service.request_admin_grant(
        actor_user_id=ctx.user.id,
        target_user_id=payload.target_user_id,
        reason=payload.reason,
    )
    return _grant_out(ctx.db, service.get_request(request.id))


@router.get("/{request_id}", response_model=SystemAdminGrantOut)
def get_grant(
    request_id: uuid.UUID,
    ctx: AuthContext = Depends(
        require_any_permission(
            "identity.system_admin_grant.request",
            "identity.system_admin_grant.approve",
        )
    ),
) -> SystemAdminGrantOut:
    service = SystemAdminGrantService(ctx.db)
    return _grant_out(ctx.db, service.get_request(request_id))


@router.post("/{request_id}/approve", response_model=SystemAdminGrantOut)
def approve_grant(
    request_id: uuid.UUID,
    payload: SystemAdminGrantDecisionRequest | None = None,
    ctx: AuthContext = Depends(
        require_permission("identity.system_admin_grant.approve")
    ),
) -> SystemAdminGrantOut:
    service = SystemAdminGrantService(ctx.db)
    request = service.approve(
        actor_user_id=ctx.user.id,
        request_id=request_id,
        decision_reason=payload.decision_reason if payload else None,
    )
    return _grant_out(ctx.db, service.get_request(request.id))


@router.post("/{request_id}/reject", response_model=SystemAdminGrantOut)
def reject_grant(
    request_id: uuid.UUID,
    payload: SystemAdminGrantDecisionRequest | None = None,
    ctx: AuthContext = Depends(
        require_permission("identity.system_admin_grant.approve")
    ),
) -> SystemAdminGrantOut:
    service = SystemAdminGrantService(ctx.db)
    request = service.reject(
        actor_user_id=ctx.user.id,
        request_id=request_id,
        decision_reason=payload.decision_reason if payload else None,
    )
    return _grant_out(ctx.db, service.get_request(request.id))
