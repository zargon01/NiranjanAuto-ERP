from sqlalchemy import select

from app.modules.identity.application.audit import redact
from app.modules.identity.infrastructure.models import Session as SessionModel
from tests.helpers import ADMIN_PASSWORD, create_user, csrf_token, login


def test_session_token_is_stored_hashed(client, admin_user, db_session):
    assert login(client, "admin", ADMIN_PASSWORD).status_code == 200
    raw_token = client.cookies.get("niranjan_session")
    assert raw_token

    tokens = list(db_session.scalars(select(SessionModel.token_hash)))
    assert raw_token not in tokens
    assert any(len(token) == 64 for token in tokens)


def test_session_cookie_flags(client, admin_user):
    response = login(client, "admin", ADMIN_PASSWORD)
    cookies = "; ".join(response.headers.get_list("set-cookie"))
    assert "HttpOnly" in cookies
    assert "SameSite=lax" in cookies.lower() or "samesite=lax" in cookies.lower()


def test_csrf_mismatch_is_rejected(client, admin_user):
    login(client, "admin", ADMIN_PASSWORD)
    response = client.post(
        "/api/v1/users",
        json={"username": "x", "display_name": "X", "temporary_password": "Password-2026!"},
        headers={"X-CSRF-Token": "not-the-cookie-token"},
    )
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "CSRF_FAILED"


def test_error_envelope_shape(client):
    response = client.get("/api/v1/users")
    assert response.status_code == 401
    error = response.json()["error"]
    assert set(error) == {"code", "message", "details", "request_id"}
    assert error["request_id"]


def test_responses_do_not_leak_password_hashes(admin_client, role_ids):
    create_user(admin_client, "operator1", role_ids=[role_ids["OPERATOR"]])
    response = admin_client.get("/api/v1/users")
    assert response.status_code == 200
    assert "password_hash" not in response.text
    assert "$argon2" not in response.text


def test_audit_redaction():
    payload = {
        "password": "secret",
        "nested": {"session_token": "abc", "safe": "value"},
        "list": [{"csrf_token": "xyz"}],
    }
    redacted = redact(payload)
    assert redacted["password"] == "[REDACTED]"
    assert redacted["nested"]["session_token"] == "[REDACTED]"
    assert redacted["nested"]["safe"] == "value"
    assert redacted["list"][0]["csrf_token"] == "[REDACTED]"


def test_csrf_endpoint_returns_signed_token(client):
    token = csrf_token(client)
    assert "." in token
    nonce, signature = token.rsplit(".", 1)
    assert nonce and len(signature) == 64
