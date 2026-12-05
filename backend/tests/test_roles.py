from sqlalchemy import func, select

from app.modules.identity.infrastructure.models import RoleVersion
from tests.helpers import create_user, delete, patch, post


def test_list_built_in_roles(admin_client):
    response = admin_client.get("/api/v1/roles")
    assert response.status_code == 200
    roles = {role["code"]: role for role in response.json()["items"]}
    assert set(roles) == {"ADMIN", "MANAGER", "OPERATOR"}
    assert roles["ADMIN"]["permission_count"] == 20
    assert roles["MANAGER"]["permission_count"] == 0


def test_create_custom_role(admin_client, permission_ids):
    response = post(
        admin_client,
        "/api/v1/roles",
        {
            "code": "STORE_MANAGER",
            "name": "Store Manager",
            "description": "Manages stores",
            "permission_ids": [permission_ids["identity.user.view"]],
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["kind"] == "CUSTOM"
    assert body["current_version_number"] == 1
    assert body["permission_count"] == 1


def test_reserved_and_duplicate_role_codes(admin_client, permission_ids):
    reserved = post(
        admin_client,
        "/api/v1/roles",
        {"code": "ADMIN", "name": "Copy", "permission_ids": []},
    )
    assert reserved.status_code == 409

    created = post(
        admin_client,
        "/api/v1/roles",
        {"code": "CUSTOM_ONE", "name": "Custom", "permission_ids": []},
    )
    assert created.status_code == 201

    duplicate = post(
        admin_client,
        "/api/v1/roles",
        {"code": "CUSTOM_ONE", "name": "Duplicate", "permission_ids": []},
    )
    assert duplicate.status_code == 409


def test_update_role_creates_new_version(admin_client, permission_ids, db_session):
    created = post(
        admin_client,
        "/api/v1/roles",
        {
            "code": "REVIEWER",
            "name": "Reviewer",
            "permission_ids": [permission_ids["identity.user.view"]],
        },
    )
    role = created.json()

    updated = patch(
        admin_client,
        f"/api/v1/roles/{role['id']}",
        {
            "name": "Senior Reviewer",
            "description": "Reviews records",
            "permission_ids": [permission_ids["identity.role.view"]],
            "change_reason": "Narrowed scope",
            "expected_version": role["version"],
        },
    )
    assert updated.status_code == 200
    body = updated.json()
    assert body["current_version_number"] == 2
    assert body["version"] == 2
    assert [permission["key"] for permission in body["permissions"]] == [
        "identity.role.view"
    ]

    version_count = db_session.scalar(
        select(func.count(RoleVersion.id)).where(RoleVersion.role_id == role["id"])
    )
    assert version_count == 2


def test_admin_role_is_immutable(admin_client, role_ids, permission_ids):
    response = patch(
        admin_client,
        f"/api/v1/roles/{role_ids['ADMIN']}",
        {
            "name": "Administrator",
            "description": "Changed",
            "permission_ids": [permission_ids["identity.user.view"]],
            "change_reason": "Attempt",
            "expected_version": 1,
        },
    )
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "ADMIN_ROLE_IMMUTABLE"


def test_deactivate_custom_role(admin_client):
    created = post(
        admin_client,
        "/api/v1/roles",
        {"code": "TEMP_ROLE", "name": "Temporary", "permission_ids": []},
    )
    role_id = created.json()["id"]

    response = post(
        admin_client,
        f"/api/v1/roles/{role_id}/deactivate",
        {"reason": "No longer needed"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "DEACTIVATED"


def test_delete_never_assigned_role(admin_client):
    created = post(
        admin_client,
        "/api/v1/roles",
        {"code": "DELETE_ME", "name": "Delete Me", "permission_ids": []},
    )
    response = delete(admin_client, f"/api/v1/roles/{created.json()['id']}")
    assert response.status_code == 204


def test_delete_assigned_role_is_blocked(admin_client):
    created = post(
        admin_client,
        "/api/v1/roles",
        {"code": "IN_USE", "name": "In Use", "permission_ids": []},
    )
    role_id = created.json()["id"]
    assert create_user(admin_client, "assigned_user", role_ids=[role_id]).status_code == 201

    response = delete(admin_client, f"/api/v1/roles/{role_id}")
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "ROLE_IN_USE"


def test_permission_catalogue(admin_client):
    response = admin_client.get("/api/v1/permissions")
    assert response.status_code == 200
    keys = {item["key"] for item in response.json()["items"]}
    assert len(keys) == 20
    assert "identity.user.view" in keys
    assert "identity.system_admin_grant.approve" in keys
