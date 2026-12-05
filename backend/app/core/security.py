import hashlib
import hmac
import secrets

from fastapi import Request, Response

from app.core.config import settings


def generate_token(nbytes: int = 32) -> str:
    return secrets.token_urlsafe(nbytes)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def _csrf_signature(nonce: str) -> str:
    return hmac.new(
        settings.secret_key.encode("utf-8"),
        nonce.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def create_csrf_token() -> str:
    nonce = secrets.token_urlsafe(24)
    return f"{nonce}.{_csrf_signature(nonce)}"


def verify_csrf_token(token: str | None) -> bool:
    if not token or "." not in token:
        return False
    nonce, signature = token.rsplit(".", 1)
    expected = _csrf_signature(nonce)
    return hmac.compare_digest(signature, expected)


def set_session_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=settings.session_cookie_name,
        value=token,
        max_age=settings.session_absolute_hours * 3600,
        httponly=True,
        samesite="lax",
        secure=settings.cookie_secure,
        path="/",
    )


def clear_session_cookie(response: Response) -> None:
    response.delete_cookie(
        key=settings.session_cookie_name,
        path="/",
        httponly=True,
        samesite="lax",
        secure=settings.cookie_secure,
    )


def set_csrf_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=settings.csrf_cookie_name,
        value=token,
        max_age=settings.session_absolute_hours * 3600,
        httponly=False,
        samesite="lax",
        secure=settings.cookie_secure,
        path="/",
    )


def get_csrf_cookie(request: Request) -> str | None:
    return request.cookies.get(settings.csrf_cookie_name)
