import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.config import settings
from app.core.errors import error_payload
from app.core.security import get_csrf_cookie, verify_csrf_token

UNSAFE_METHODS = {"POST", "PUT", "PATCH", "DELETE"}
CSRF_EXEMPT_PATHS = {"/api/v1/auth/csrf"}


class RequestIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        request.state.request_id = request_id
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response


class CsrfMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.method in UNSAFE_METHODS and request.url.path not in CSRF_EXEMPT_PATHS:
            cookie_token = get_csrf_cookie(request)
            header_token = request.headers.get("X-CSRF-Token")
            if (
                not cookie_token
                or not header_token
                or cookie_token != header_token
                or not verify_csrf_token(cookie_token)
            ):
                request_id = getattr(request.state, "request_id", None)
                return JSONResponse(
                    status_code=403,
                    content=error_payload(
                        "CSRF_FAILED",
                        "A valid CSRF token is required for this request.",
                        request_id,
                    ),
                )
        return await call_next(request)


def cors_headers() -> dict[str, str]:
    # Kept for documentation; FastAPI's CORSMiddleware handles the real response.
    return {"Access-Control-Allow-Credentials": "true", "Vary": "Origin"}


def allowed_origin(origin: str | None) -> bool:
    return bool(origin and origin in settings.cors_origins)
