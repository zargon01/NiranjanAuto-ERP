from fastapi.testclient import TestClient

from app.main import app
from app.modules.identity.application.bootstrap import bootstrap_admin
from app.modules.identity.infrastructure.models import UserCredential
from tests.helpers import (
    ADMIN_PASSWORD,
    RECOVERY_SECRET,
    USER_PASSWORD,
    create_user,
    login,
    post,
)


def _clear_forced_change(db_session, user_id: str) -> None:
    credential = db_session.get(UserCredential, user_id)
    credential.must_change_password = False
    db_session.commit()


def test_unauthenticated_request_is_rejected(client):
    response = client.get("/api/v1/users")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "NOT_AUTHENTICATED"


def test_user_without_permission_is_denied(admin_client, role_ids, db_session):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    user_id = created.json()["id"]
    _clear_forced_change(db_session, user_id)

    manager_client = TestClient(app)
    assert login(manager_client, "manager1", USER_PASSWORD).status_code == 200

    response = manager_client.get("/api/v1/users")
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "PERMISSION_DENIED"


def test_direct_object_access_is_denied_without_permission(
    admin_client, role_ids, db_session
):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    user_id = created.json()["id"]
    _clear_forced_change(db_session, user_id)

    manager_client = TestClient(app)
    login(manager_client, "manager1", USER_PASSWORD)

    response = manager_client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 403


def test_forced_password_change_blocks_protected_endpoints(client, db_session):
    bootstrap_admin(
        db_session,
        username="admin",
        display_name="Administrator",
        password=ADMIN_PASSWORD,
        recovery_secret=RECOVERY_SECRET,
    )
    db_session.commit()
    assert login(client, "admin", ADMIN_PASSWORD).status_code == 200
    response = client.get("/api/v1/users")
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "PASSWORD_CHANGE_REQUIRED"


def test_permission_union_across_roles(admin_client, permission_ids, db_session):
    first = post(
        admin_client,
        "/api/v1/roles",
        {
            "code": "USER_VIEWER",
            "name": "User Viewer",
            "permission_ids": [permission_ids["identity.user.view"]],
        },
    )
    second = post(
        admin_client,
        "/api/v1/roles",
        {
            "code": "ROLE_VIEWER",
            "name": "Role Viewer",
            "permission_ids": [permission_ids["identity.role.view"]],
        },
    )
    created = create_user(
        admin_client,
        "combined",
        role_ids=[first.json()["id"], second.json()["id"]],
    )
    _clear_forced_change(db_session, created.json()["id"])

    combined_client = TestClient(app)
    assert login(combined_client, "combined", USER_PASSWORD).status_code == 200
    assert combined_client.get("/api/v1/users").status_code == 200
    assert combined_client.get("/api/v1/roles").status_code == 200
    assert combined_client.get("/api/v1/permissions").status_code == 403
