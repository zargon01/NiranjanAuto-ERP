from fastapi.testclient import TestClient

from app.main import app
from tests.helpers import (
    USER_PASSWORD,
    create_user,
    delete,
    login,
    patch,
    post,
    put,
)


def test_create_user_with_role(admin_client, role_ids):
    response = create_user(
        admin_client,
        "manager1",
        role_ids=[role_ids["MANAGER"]],
        display_name="Factory Manager",
    )
    assert response.status_code == 201
    body = response.json()
    assert body["username"] == "manager1"
    assert body["must_change_password"] is True
    assert [role["code"] for role in body["roles"]] == ["MANAGER"]


def test_duplicate_username_is_case_insensitive(admin_client, role_ids):
    assert create_user(admin_client, "Manager1", role_ids=[role_ids["MANAGER"]]).status_code == 201
    duplicate = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    assert duplicate.status_code == 409
    assert duplicate.json()["error"]["code"] == "USERNAME_TAKEN"


def test_admin_role_cannot_be_assigned(admin_client, role_ids):
    response = create_user(admin_client, "sneaky", role_ids=[role_ids["ADMIN"]])
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "ADMIN_GRANT_REQUIRED"


def test_list_and_search_users(admin_client, role_ids):
    create_user(admin_client, "operator1", role_ids=[role_ids["OPERATOR"]])
    create_user(admin_client, "operator2", role_ids=[role_ids["OPERATOR"]])

    response = admin_client.get("/api/v1/users", params={"search": "operator1"})
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["username"] == "operator1"

    filtered = admin_client.get("/api/v1/users", params={"status": "ACTIVE"})
    assert filtered.status_code == 200
    assert filtered.json()["total"] == 3


def test_update_display_name_and_version_conflict(admin_client, role_ids):
    created = create_user(admin_client, "operator1", role_ids=[role_ids["OPERATOR"]])
    user = created.json()

    updated = patch(
        admin_client,
        f"/api/v1/users/{user['id']}",
        {"display_name": "Updated Name", "expected_version": user["version"]},
    )
    assert updated.status_code == 200
    assert updated.json()["display_name"] == "Updated Name"

    conflict = patch(
        admin_client,
        f"/api/v1/users/{user['id']}",
        {"display_name": "Stale", "expected_version": user["version"]},
    )
    assert conflict.status_code == 409
    assert conflict.json()["error"]["code"] == "VERSION_CONFLICT"


def test_deactivation_revokes_session_and_blocks_login(admin_client, role_ids):
    created = create_user(admin_client, "deact", role_ids=[role_ids["OPERATOR"]])
    user_id = created.json()["id"]

    user_client = TestClient(app)
    assert login(user_client, "deact", USER_PASSWORD).status_code == 200
    assert user_client.get("/api/v1/auth/me").status_code == 200

    response = post(admin_client, f"/api/v1/users/{user_id}/deactivate")
    assert response.status_code == 200
    assert response.json()["status"] == "DEACTIVATED"

    assert user_client.get("/api/v1/auth/me").status_code == 401
    assert login(user_client, "deact", USER_PASSWORD).status_code == 401


def test_reactivation_sets_temporary_password(admin_client, role_ids):
    created = create_user(admin_client, "returning", role_ids=[role_ids["OPERATOR"]])
    user_id = created.json()["id"]
    assert post(admin_client, f"/api/v1/users/{user_id}/deactivate").status_code == 200

    response = post(
        admin_client,
        f"/api/v1/users/{user_id}/reactivate",
        {"temporary_password": "Returning-2026!"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "ACTIVE"

    user_client = TestClient(app)
    login_response = login(user_client, "returning", "Returning-2026!")
    assert login_response.status_code == 200
    assert login_response.json()["must_change_password"] is True


def test_reset_password_revokes_sessions(admin_client, role_ids):
    created = create_user(admin_client, "forgetful", role_ids=[role_ids["OPERATOR"]])
    user_id = created.json()["id"]

    user_client = TestClient(app)
    assert login(user_client, "forgetful", USER_PASSWORD).status_code == 200

    response = post(
        admin_client,
        f"/api/v1/users/{user_id}/reset-password",
        {"temporary_password": "Reset-2026!"},
    )
    assert response.status_code == 204

    assert user_client.get("/api/v1/auth/me").status_code == 401
    assert login(user_client, "forgetful", USER_PASSWORD).status_code == 401
    assert login(user_client, "forgetful", "Reset-2026!").status_code == 200


def test_admin_unlock(admin_client, role_ids):
    created = create_user(admin_client, "locked", role_ids=[role_ids["OPERATOR"]])
    user_id = created.json()["id"]

    user_client = TestClient(app)
    for _ in range(5):
        login(user_client, "locked", "wrong")
    assert login(user_client, "locked", USER_PASSWORD).status_code == 423

    response = post(admin_client, f"/api/v1/users/{user_id}/unlock")
    assert response.status_code == 200
    assert response.json()["username"] == "locked"

    assert login(user_client, "locked", USER_PASSWORD).status_code == 200


def test_last_admin_cannot_be_deactivated(admin_client):
    me = admin_client.get("/api/v1/auth/me").json()
    response = post(admin_client, f"/api/v1/users/{me['id']}/deactivate")
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "LAST_ADMIN"


def test_last_admin_cannot_lose_admin_role(admin_client, role_ids):
    me = admin_client.get("/api/v1/auth/me").json()
    response = put(
        admin_client,
        f"/api/v1/users/{me['id']}/roles",
        {"role_ids": [role_ids["MANAGER"]]},
    )
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "LAST_ADMIN"


def test_assign_roles(admin_client, role_ids):
    created = create_user(admin_client, "promoted", role_ids=[role_ids["OPERATOR"]])
    user_id = created.json()["id"]

    response = put(
        admin_client,
        f"/api/v1/users/{user_id}/roles",
        {"role_ids": [role_ids["MANAGER"]], "reason": "Promotion"},
    )
    assert response.status_code == 200
    assert [role["code"] for role in response.json()["roles"]] == ["MANAGER"]


def test_list_and_revoke_sessions(admin_client):
    me = admin_client.get("/api/v1/auth/me").json()
    sessions = admin_client.get(f"/api/v1/users/{me['id']}/sessions")
    assert sessions.status_code == 200
    assert len(sessions.json()) >= 1

    response = delete(admin_client, f"/api/v1/users/{me['id']}/sessions")
    assert response.status_code == 204
    assert admin_client.get("/api/v1/auth/me").status_code == 401
