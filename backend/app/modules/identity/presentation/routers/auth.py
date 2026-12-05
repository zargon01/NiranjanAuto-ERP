from fastapi import APIRouter, Depends, Request, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import (
    clear_session_cookie,
    create_csrf_token,
    set_csrf_cookie,
    set_session_cookie,
)
from app.modules.identity.application.auth import AuthService
from app.modules.identity.presentation.deps import AuthContext, build_me, get_auth_context
from app.modules.identity.presentation.schemas import (
    ChangePasswordRequest,
    LoginRequest,
    MeResponse,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _client_ip(request: Request) -> str:
    if request.client and request.client.host:
        return request.client.host
    return "unknown"


@router.get("/csrf")
def issue_csrf(response: Response) -> dict[str, str]:
    token = create_csrf_token()
    set_csrf_cookie(response, token)
    return {"csrf_token": token}


@router.post("/login", response_model=MeResponse)
def login(
    payload: LoginRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
) -> MeResponse:
    user, raw_token = AuthService(db).login(
        username=payload.username,
        password=payload.password,
        source_key=f"ip:{_client_ip(request)}",
        ip_address=_client_ip(request),
        user_agent=request.headers.get("user-agent"),
    )
    set_session_cookie(response, raw_token)
    set_csrf_cookie(response, create_csrf_token())
    return build_me(db, user)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(ctx: AuthContext = Depends(get_auth_context)) -> Response:
    AuthService(ctx.db).logout(ctx.session)
    response = Response(status_code=status.HTTP_204_NO_CONTENT)
    clear_session_cookie(response)
    return response


@router.get("/me", response_model=MeResponse)
def me(ctx: AuthContext = Depends(get_auth_context)) -> MeResponse:
    return build_me(ctx.db, ctx.user)


@router.post("/change-password", status_code=status.HTTP_204_NO_CONTENT)
def change_password(
    payload: ChangePasswordRequest,
    ctx: AuthContext = Depends(get_auth_context),
) -> Response:
    AuthService(ctx.db).change_password(
        user=ctx.user,
        current_session=ctx.session,
        current_password=payload.current_password,
        new_password=payload.new_password,
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
