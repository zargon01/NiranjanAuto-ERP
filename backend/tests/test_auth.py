from fastapi.testclient import TestClient

from app.main import app
from tests.helpers import (
    ADMIN_PASSWORD,
    create_user,
    csrf_token,
    login,
    post,
)


def test_login_success_returns_permissions(client, admin_user):
    response = login(client, "admin", ADMIN_PASSWORD)
    assert response.status_code == 200
    body = response.json()
    assert body["username"] == "admin"
    assert body["must_change_password"] is False
    assert "identity.user.view" in body["permissions"]
    assert len(body["permissions"]) == 20


def test_login_wrong_password(client, admin_user):
    response = login(client, "admin", "wrong-password")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTHENTICATION_FAILED"


def test_login_unknown_user(client):
    response = login(client, "nobody", "whatever")
    assert response.status_code == 401


def test_csrf_required_for_login(client, admin_user):
    response = client.post(
        "/api/v1/auth/login",
        json={"username": "admin", "password": ADMIN_PASSWORD},
    )
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "CSRF_FAILED"


def test_login_lockout_after_five_failures(admin_client, role_ids):
    created = create_user(admin_client, "lockme", role_ids=[role_ids["OPERATOR"]])
    assert created.status_code == 201

    statuses = []
    for _ in range(5):
        statuses.append(login(admin_client, "lockme", "wrong-password").status_code)

    assert statuses[:4] == [401, 401, 401, 401]
    assert statuses[4] == 423


def test_login_rate_limit(client):
    statuses = []
    for _ in range(11):
        statuses.append(login(client, "ghost", "whatever").status_code)

    assert statuses[:10] == [401] * 10
    assert statuses[10] == 429


def test_forced_password_change_and_session_revocation(db_session):
    from app.core.database import get_db
    from app.modules.identity.application.bootstrap import bootstrap_admin

    bootstrap_admin(
        db_session,
        username="admin",
        display_name="Administrator",
        password=ADMIN_PASSWORD,
        recovery_secret="test-recovery-secret",
    )
    db_session.commit()

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    try:
        first = TestClient(app)
        second = TestClient(app)
        assert login(first, "admin", ADMIN_PASSWORD).status_code == 200
        assert login(second, "admin", ADMIN_PASSWORD).status_code == 200

        token = csrf_token(first)
        response = first.post(
            "/api/v1/auth/change-password",
            json={
                "current_password": ADMIN_PASSWORD,
                "new_password": "Brand-New-2026!",
            },
            headers={"X-CSRF-Token": token},
        )
        assert response.status_code == 204

        assert first.get("/api/v1/auth/me").json()["must_change_password"] is False
        assert second.get("/api/v1/auth/me").status_code == 401
    finally:
        app.dependency_overrides.clear()


def test_change_password_rejects_current_password(client, admin_user):
    login(client, "admin", ADMIN_PASSWORD)
    token = csrf_token(client)
    response = client.post(
        "/api/v1/auth/change-password",
        json={"current_password": ADMIN_PASSWORD, "new_password": ADMIN_PASSWORD},
        headers={"X-CSRF-Token": token},
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "PASSWORD_REUSE"


def test_change_password_rejects_wrong_current(client, admin_user):
    login(client, "admin", ADMIN_PASSWORD)
    token = csrf_token(client)
    response = client.post(
        "/api/v1/auth/change-password",
        json={"current_password": "not-it", "new_password": "Another-2026!"},
        headers={"X-CSRF-Token": token},
    )
    assert response.status_code == 400


def test_logout_invalidates_session(client, admin_user):
    login(client, "admin", ADMIN_PASSWORD)
    response = post(client, "/api/v1/auth/logout")
    assert response.status_code == 204
    assert client.get("/api/v1/auth/me").status_code == 401
