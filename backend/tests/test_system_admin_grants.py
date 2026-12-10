import threading
import uuid
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError

from app.core.clock import utcnow
from app.core.database import SessionLocal
from app.main import app
from app.modules.identity.application.bootstrap import recover_admin
from app.modules.identity.application.system_admin_grants import (
    SystemAdminGrantService,
)
from app.modules.identity.application.users import UserService
from app.modules.identity.domain.password import hash_password
from app.modules.identity.domain.rules import normalize_username
from app.modules.identity.infrastructure import repositories as repo
from app.modules.identity.infrastructure.models import (
    Permission,
    Role,
    RoleVersion,
    RoleVersionPermission,
    SystemAdminGrantRequest,
    SystemAdminGrantRequestPermission,
    SystemAdminGrantRequestRole,
    User,
    UserCredential,
    UserRole,
)
from app.modules.identity.infrastructure.models import (
    Session as SessionModel,
)
from tests.helpers import (
    RECOVERY_SECRET,
    create_user,
    login,
    post,
    put,
)

SECOND_ADMIN_PASSWORD = "SecondAdmin-2026!"
CONCURRENCY_PASSWORD = "Concurrent-2026!"


class RecordingAudit:
    def __init__(self) -> None:
        self.events: list[tuple[str, dict[str, Any]]] = []

    def emit(
        self,
        event_type: str,
        *,
        actor_user_id: str | None,
        target_user_id: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self.events.append(
            (
                event_type,
                {
                    "actor_user_id": actor_user_id,
                    "target_user_id": target_user_id,
                    "metadata": metadata or {},
                },
            )
        )


def allow_login(db, user_id: uuid.UUID) -> None:
    credential = db.get(UserCredential, user_id)
    credential.must_change_password = False
    db.commit()


def make_second_admin(db, admin_client, role_ids, username: str = "admin2"):
    created = create_user(admin_client, username, role_ids=[role_ids["MANAGER"]])
    assert created.status_code == 201
    user = recover_admin(
        db,
        username=username,
        new_password=SECOND_ADMIN_PASSWORD,
        recovery_secret=RECOVERY_SECRET,
    )
    allow_login(db, user.id)
    return user


def login_client(username: str, password: str) -> TestClient:
    test_client = TestClient(app)
    response = login(test_client, username, password)
    assert response.status_code == 200, response.text
    return test_client


def create_grant_request(client: TestClient, target_user_id: str, reason: str = "Need admin cover"):
    return post(
        client,
        "/api/v1/system-admin-grants",
        {"target_user_id": target_user_id, "reason": reason},
    )


def approve(client: TestClient, request_id: str, decision_reason: str | None = None):
    return post(
        client,
        f"/api/v1/system-admin-grants/{request_id}/approve",
        {"decision_reason": decision_reason},
    )


def reject(client: TestClient, request_id: str, decision_reason: str | None = None):
    return post(
        client,
        f"/api/v1/system-admin-grants/{request_id}/reject",
        {"decision_reason": decision_reason},
    )


def target_permissions(client: TestClient) -> set[str]:
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 200
    return set(response.json()["permissions"])


# ---------- Request creation ----------


def test_request_creates_pending_without_granting_admin(admin_client, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]

    response = create_grant_request(admin_client, target_id, "Covering absence")
    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "PENDING"
    assert body["requested_role"] == "ADMIN"
    assert body["reason"] == "Covering absence"
    assert body["target_user"]["id"] == target_id
    assert body["requested_by"]["username"] == "admin"
    assert body["decided_by"] is None
    assert body["applied_permissions"] == []

    detail = admin_client.get(f"/api/v1/system-admin-grants/{body['id']}")
    assert detail.status_code == 200
    assert detail.json()["status"] == "PENDING"

    target = admin_client.get(f"/api/v1/users/{target_id}").json()
    assert [role["code"] for role in target["roles"]] == ["MANAGER"]


def test_reason_is_mandatory(admin_client, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]

    blank = create_grant_request(admin_client, target_id, "   ")
    assert blank.status_code == 422
    assert blank.json()["error"]["code"] == "REASON_REQUIRED"

    missing = post(
        admin_client,
        "/api/v1/system-admin-grants",
        {"target_user_id": target_id},
    )
    assert missing.status_code == 422


def test_request_target_rules(admin_client, role_ids):
    missing = create_grant_request(admin_client, str(uuid.uuid4()))
    assert missing.status_code == 404

    create_user(admin_client, "operator1", role_ids=[role_ids["OPERATOR"]])
    target_id = admin_client.get(
        "/api/v1/users", params={"search": "operator1"}
    ).json()["items"][0]["id"]
    assert post(admin_client, f"/api/v1/users/{target_id}/deactivate").status_code == 200
    inactive = create_grant_request(admin_client, target_id)
    assert inactive.status_code == 409
    assert inactive.json()["error"]["code"] == "TARGET_INACTIVE"

    admin_id = admin_client.get("/api/v1/auth/me").json()["id"]
    already = create_grant_request(admin_client, admin_id)
    assert already.status_code == 409
    assert already.json()["error"]["code"] == "TARGET_ALREADY_ADMIN"


def test_duplicate_pending_request_is_blocked(admin_client, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]

    assert create_grant_request(admin_client, target_id).status_code == 201
    duplicate = create_grant_request(admin_client, target_id)
    assert duplicate.status_code == 409
    assert duplicate.json()["error"]["code"] == "GRANT_REQUEST_PENDING"


# ---------- Decision rules ----------


def test_requester_cannot_decide(admin_client, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    request = create_grant_request(admin_client, created.json()["id"]).json()

    for action in (approve, reject):
        response = action(admin_client, request["id"])
        assert response.status_code == 409
        assert response.json()["error"]["code"] == "SELF_DECISION_FORBIDDEN"


def test_beneficiary_cannot_decide(admin_client, db_session, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]
    request = create_grant_request(admin_client, target_id).json()

    admin_role = repo.get_role_by_code(db_session, "ADMIN")
    db_session.add(UserRole(user_id=uuid.UUID(target_id), role_id=admin_role.id))
    allow_login(db_session, uuid.UUID(target_id))

    beneficiary = login_client("manager1", "TempUser-2026!")
    response = reject(beneficiary, request["id"])
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "BENEFICIARY_DECISION_FORBIDDEN"

    approve_response = approve(beneficiary, request["id"])
    assert approve_response.status_code == 409
    assert (
        approve_response.json()["error"]["code"]
        == "BENEFICIARY_DECISION_FORBIDDEN"
    )


def test_second_admin_approves_and_preserves_sessions(
    admin_client, db_session, role_ids
):
    make_second_admin(db_session, admin_client, role_ids)

    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]
    allow_login(db_session, uuid.UUID(target_id))
    target_client = login_client("manager1", "TempUser-2026!")
    assert "identity.system_admin_grant.request" not in target_permissions(target_client)

    request = create_grant_request(admin_client, target_id).json()

    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    response = approve(approver, request["id"], "Approved for cover")
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["status"] == "APPROVED"
    assert body["decided_by"]["username"] == "admin2"
    assert body["decision_reason"] == "Approved for cover"
    assert body["applied_role_version"] == 1
    assert len(body["applied_permissions"]) == 20

    # Design §4.5: approval does not revoke the beneficiary's sessions.
    permissions = target_permissions(target_client)
    assert "identity.system_admin_grant.request" in permissions
    roles = target_client.get("/api/v1/auth/me").json()["roles"]
    assert [role["code"] for role in roles] == ["MANAGER", "ADMIN"] or {
        role["code"] for role in roles
    } == {"MANAGER", "ADMIN"}

    assignment = db_session.scalar(
        select(UserRole).where(
            UserRole.user_id == uuid.UUID(target_id),
            UserRole.role_id == repo.get_role_by_code(db_session, "ADMIN").id,
            UserRole.revoked_at.is_(None),
        )
    )
    assert assignment is not None
    assert str(assignment.grant_request_id) == request["id"]


def test_rejection_leaves_permissions_unchanged(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]
    request = create_grant_request(admin_client, target_id).json()

    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    response = reject(approver, request["id"], "Not needed")
    assert response.status_code == 200
    assert response.json()["status"] == "REJECTED"

    refreshed = admin_client.get(f"/api/v1/users/{target_id}").json()
    assert [role["code"] for role in refreshed["roles"]] == ["MANAGER"]
    assert (
        db_session.scalar(
            select(UserRole).where(
                UserRole.user_id == uuid.UUID(target_id),
                UserRole.revoked_at.is_(None),
            )
        )
        is not None
    )


def test_second_decision_returns_conflict(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    request = create_grant_request(admin_client, created.json()["id"]).json()
    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)

    assert approve(approver, request["id"]).status_code == 200
    again = reject(approver, request["id"])
    assert again.status_code == 409
    assert again.json()["error"]["code"] == "GRANT_REQUEST_NOT_PENDING"


def test_second_active_admin_required(admin_client, db_session, role_ids):
    second = make_second_admin(db_session, admin_client, role_ids)
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]

    second_client = login_client("admin2", SECOND_ADMIN_PASSWORD)
    request = create_grant_request(second_client, target_id).json()

    # The requester is deactivated, leaving a single active Admin. The remaining
    # Admin is a different person, so only the two-Admin rule blocks approval.
    deactivate = post(admin_client, f"/api/v1/users/{second.id}/deactivate")
    assert deactivate.status_code == 200

    response = approve(admin_client, request["id"])
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "SECOND_ADMIN_REQUIRED"


def test_inactive_target_cannot_be_approved(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]
    request = create_grant_request(admin_client, target_id).json()

    assert post(admin_client, f"/api/v1/users/{target_id}/deactivate").status_code == 200
    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    response = approve(approver, request["id"])
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "TARGET_INACTIVE"


def test_already_admin_target_cannot_be_approved(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    target_id = created.json()["id"]
    request = create_grant_request(admin_client, target_id).json()

    admin_role = repo.get_role_by_code(db_session, "ADMIN")
    db_session.add(UserRole(user_id=uuid.UUID(target_id), role_id=admin_role.id))
    db_session.commit()

    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    response = approve(approver, request["id"])
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "TARGET_ALREADY_ADMIN"


# ---------- Authorization ----------


def test_read_requires_either_permission(admin_client, db_session, role_ids, permission_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    request = create_grant_request(admin_client, created.json()["id"]).json()

    role = post(
        admin_client,
        "/api/v1/roles",
        {
            "code": "GRANT_REVIEWER",
            "name": "Grant Reviewer",
            "permission_ids": [permission_ids["identity.system_admin_grant.approve"]],
        },
    )
    assert role.status_code == 201
    reviewer = create_user(
        admin_client, "reviewer1", role_ids=[role.json()["id"]]
    )
    allow_login(db_session, uuid.UUID(reviewer.json()["id"]))
    reviewer_client = login_client("reviewer1", "TempUser-2026!")

    listing = reviewer_client.get("/api/v1/system-admin-grants")
    assert listing.status_code == 200
    assert listing.json()["total"] == 1
    assert reviewer_client.get(f"/api/v1/system-admin-grants/{request['id']}").status_code == 200

    cannot_create = create_grant_request(reviewer_client, created.json()["id"])
    assert cannot_create.status_code == 403
    assert cannot_create.json()["error"]["code"] == "PERMISSION_DENIED"


def test_non_admin_cannot_read_grants(admin_client, db_session, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    allow_login(db_session, uuid.UUID(created.json()["id"]))
    manager = login_client("manager1", "TempUser-2026!")
    response = manager.get("/api/v1/system-admin-grants")
    assert response.status_code == 403


def test_csrf_is_required(admin_client, role_ids):
    created = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]])
    response = admin_client.post(
        "/api/v1/system-admin-grants",
        json={"target_user_id": created.json()["id"], "reason": "No CSRF"},
    )
    assert response.status_code == 403


# ---------- Traceability, snapshot and audit ----------


def test_list_filters_and_decision_trace(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    approve_target = create_user(
        admin_client, "manager1", role_ids=[role_ids["MANAGER"]]
    ).json()
    reject_target = create_user(
        admin_client, "manager2", role_ids=[role_ids["MANAGER"]]
    ).json()

    approved = create_grant_request(admin_client, approve_target["id"]).json()
    rejected = create_grant_request(admin_client, reject_target["id"]).json()
    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    assert approve(approver, approved["id"]).status_code == 200
    assert reject(approver, rejected["id"], "Not required").status_code == 200

    pending = admin_client.get(
        "/api/v1/system-admin-grants", params={"status": "PENDING"}
    )
    assert pending.status_code == 200
    assert pending.json()["total"] == 0

    approved_list = admin_client.get(
        "/api/v1/system-admin-grants", params={"status": "APPROVED"}
    ).json()
    assert approved_list["total"] == 1
    item = approved_list["items"][0]
    assert item["requested_by"]["username"] == "admin"
    assert item["decided_by"]["username"] == "admin2"
    assert item["decided_at"] is not None
    assert item["applied_permissions"]

    rejected_list = admin_client.get(
        "/api/v1/system-admin-grants", params={"status": "REJECTED"}
    ).json()
    assert rejected_list["total"] == 1
    assert rejected_list["items"][0]["decision_reason"] == "Not required"

    by_target = admin_client.get(
        "/api/v1/system-admin-grants",
        params={"target_user_id": approve_target["id"]},
    ).json()
    assert by_target["total"] == 1


def test_snapshot_matches_applied_admin_version(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    target = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]]).json()
    request = create_grant_request(admin_client, target["id"]).json()
    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    assert approve(approver, request["id"]).status_code == 200

    admin_role = repo.get_role_by_code(db_session, "ADMIN")
    version = repo.current_role_version(db_session, admin_role)
    expected = set(repo.role_version_permission_ids(db_session, version.id))
    snapshot = set(
        db_session.scalars(
            select(SystemAdminGrantRequestPermission.permission_id).where(
                SystemAdminGrantRequestPermission.request_id
                == uuid.UUID(request["id"])
            )
        )
    )
    assert snapshot == expected
    assert len(snapshot) == 20

    role_link = db_session.get(SystemAdminGrantRequestRole, uuid.UUID(request["id"]))
    assert role_link.applied_role_version_id == version.id


def test_snapshot_uses_current_version_at_approval(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    target = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]]).json()
    request = create_grant_request(admin_client, target["id"]).json()

    admin_role = repo.get_role_by_code(db_session, "ADMIN")
    new_version = RoleVersion(
        role_id=admin_role.id,
        version_number=admin_role.current_version_number + 1,
        name=admin_role.name,
        description=admin_role.description,
        status="ACTIVE",
        change_reason="Test catalogue change",
    )
    db_session.add(new_version)
    db_session.flush()
    selected_keys = {
        "identity.system_admin_grant.approve",
        "identity.system_admin_grant.request",
        "identity.user.view",
    }
    selected = list(
        db_session.scalars(
            select(Permission.id).where(Permission.key.in_(selected_keys))
        )
    )
    assert len(selected) == 3
    for permission_id in selected:
        db_session.add(
            RoleVersionPermission(
                role_version_id=new_version.id,
                permission_id=permission_id,
                grant_reason="Test catalogue change",
            )
        )
    admin_role.current_version_number += 1
    admin_role.version += 1
    db_session.commit()

    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    response = approve(approver, request["id"])
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["applied_role_version"] == 2
    assert {permission["permission_id"] for permission in body["applied_permissions"]} == {
        str(permission_id) for permission_id in selected
    }


def test_audit_events_are_emitted_after_commit(admin_client, db_session, role_ids):
    make_second_admin(db_session, admin_client, role_ids)
    target = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]]).json()
    audit = RecordingAudit()
    service = SystemAdminGrantService(db_session, audit=audit)

    request = service.request_admin_grant(
        actor_user_id=uuid.UUID(admin_client.get("/api/v1/auth/me").json()["id"]),
        target_user_id=uuid.UUID(target["id"]),
        reason="Audit ordering",
    )
    assert [event[0] for event in audit.events] == [
        "identity.system_admin_grant.requested"
    ]

    approver_user = repo.get_user_by_username(db_session, "admin2")
    audit.events.clear()
    service.approve(
        actor_user_id=approver_user.id,
        request_id=request.id,
        decision_reason="Approved",
    )
    event_types = [event[0] for event in audit.events]
    assert event_types == [
        "identity.system_admin_grant.approved",
        "identity.user.roles_changed",
    ]
    for _, payload in audit.events:
        assert "password" not in str(payload).lower()
        assert "token" not in str(payload).lower()
        assert payload["metadata"]["request_id"] == str(request.id)


def test_failed_commit_emits_no_success_event(
    admin_client, db_session, role_ids, monkeypatch
):
    target = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]]).json()
    audit = RecordingAudit()
    service = SystemAdminGrantService(db_session, audit=audit)

    def boom():
        raise RuntimeError("simulated commit failure")

    monkeypatch.setattr(db_session, "commit", boom)
    with pytest.raises(RuntimeError):
        service.request_admin_grant(
            actor_user_id=uuid.UUID(admin_client.get("/api/v1/auth/me").json()["id"]),
            target_user_id=uuid.UUID(target["id"]),
            reason="Should not emit",
        )
    assert audit.events == []


# ---------- Database integrity ----------


def test_database_constraints_prevent_duplicate_grants(admin_client, db_session, role_ids):
    target = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]]).json()
    request = create_grant_request(admin_client, target["id"]).json()
    admin_role = repo.get_role_by_code(db_session, "ADMIN")

    with db_session.begin_nested():
        db_session.add(
            UserRole(
                user_id=uuid.UUID(target["id"]),
                role_id=admin_role.id,
                grant_request_id=uuid.UUID(request["id"]),
            )
        )
        db_session.flush()

    with pytest.raises(IntegrityError):
        with db_session.begin_nested():
            db_session.add(
                UserRole(
                    user_id=uuid.UUID(target["id"]),
                    role_id=admin_role.id,
                    grant_request_id=uuid.UUID(request["id"]),
                )
            )
            db_session.flush()

    with pytest.raises(IntegrityError):
        with db_session.begin_nested():
            db_session.add(
                SystemAdminGrantRequestRole(
                    request_id=uuid.UUID(request["id"]),
                    role_id=admin_role.id,
                    role_code="ADMIN",
                )
            )
            db_session.flush()

    manager_role = repo.get_role_by_code(db_session, "MANAGER")
    with pytest.raises(IntegrityError):
        with db_session.begin_nested():
            db_session.execute(
                update(SystemAdminGrantRequestRole)
                .where(SystemAdminGrantRequestRole.request_id == uuid.UUID(request["id"]))
                .values(role_id=manager_role.id)
            )
            db_session.flush()

    other = create_user(admin_client, "operator1", role_ids=[role_ids["OPERATOR"]]).json()
    with pytest.raises(IntegrityError):
        with db_session.begin_nested():
            db_session.add(
                UserRole(
                    user_id=uuid.UUID(other["id"]),
                    role_id=admin_role.id,
                    grant_request_id=uuid.UUID(request["id"]),
                )
            )
            db_session.flush()


# ---------- Regression ----------


def test_ordinary_role_assignment_still_revokes_sessions(
    admin_client, db_session, role_ids
):
    created = create_user(admin_client, "operator1", role_ids=[role_ids["OPERATOR"]])
    target_id = created.json()["id"]
    allow_login(db_session, uuid.UUID(target_id))
    target = login_client("operator1", "TempUser-2026!")
    assert target.get("/api/v1/auth/me").status_code == 200

    response = put(
        admin_client,
        f"/api/v1/users/{target_id}/roles",
        {"role_ids": [role_ids["MANAGER"]], "reason": "Promotion"},
    )
    assert response.status_code == 200
    assert target.get("/api/v1/auth/me").status_code == 401

    # Ordinary role administration still cannot grant Admin.
    denied = put(
        admin_client,
        f"/api/v1/users/{target_id}/roles",
        {"role_ids": [role_ids["ADMIN"]]},
    )
    assert denied.status_code == 400
    assert denied.json()["error"]["code"] == "ADMIN_GRANT_REQUIRED"


def test_grant_assignment_can_be_revoked_ordinarily(
    admin_client, db_session, role_ids
):
    make_second_admin(db_session, admin_client, role_ids)
    target = create_user(admin_client, "manager1", role_ids=[role_ids["MANAGER"]]).json()
    request = create_grant_request(admin_client, target["id"]).json()
    approver = login_client("admin2", SECOND_ADMIN_PASSWORD)
    assert approve(approver, request["id"]).status_code == 200

    response = put(
        approver,
        f"/api/v1/users/{target['id']}/roles",
        {"role_ids": [role_ids["MANAGER"]], "reason": "No longer needed"},
    )
    assert response.status_code == 200
    assert [role["code"] for role in response.json()["roles"]] == ["MANAGER"]

    grant_assignment = db_session.scalar(
        select(UserRole).where(
            UserRole.user_id == uuid.UUID(target["id"]),
            UserRole.grant_request_id == uuid.UUID(request["id"]),
        )
    )
    assert grant_assignment is not None
    assert grant_assignment.revoked_at is not None

    trace = admin_client.get(f"/api/v1/system-admin-grants/{request['id']}").json()
    assert trace["status"] == "APPROVED"


# ---------- Concurrency ----------


def _create_user_direct(db, username: str, role_codes: list[str]) -> uuid.UUID:
    user = User(
        username=username,
        username_normalized=normalize_username(username),
        display_name=username.title(),
        status="ACTIVE",
    )
    db.add(user)
    db.flush()
    db.add(
        UserCredential(
            user_id=user.id,
            password_hash=hash_password(CONCURRENCY_PASSWORD),
            password_changed_at=utcnow(),
            must_change_password=False,
        )
    )
    for code in role_codes:
        role = db.scalar(select(Role).where(Role.code == code))
        db.add(UserRole(user_id=user.id, role_id=role.id))
    db.commit()
    return user.id


def _cleanup_direct(user_ids: list[uuid.UUID]) -> None:
    with SessionLocal() as db:
        request_ids = list(
            db.scalars(
                select(SystemAdminGrantRequest.id).where(
                    (SystemAdminGrantRequest.target_user_id.in_(user_ids))
                    | (SystemAdminGrantRequest.requested_by.in_(user_ids))
                    | (SystemAdminGrantRequest.decided_by.in_(user_ids))
                )
            )
        )
        if request_ids:
            db.execute(
                delete(SystemAdminGrantRequestPermission).where(
                    SystemAdminGrantRequestPermission.request_id.in_(request_ids)
                )
            )
            db.execute(
                delete(SystemAdminGrantRequestRole).where(
                    SystemAdminGrantRequestRole.request_id.in_(request_ids)
                )
            )
        db.execute(delete(UserRole).where(UserRole.user_id.in_(user_ids)))
        if request_ids:
            db.execute(
                delete(SystemAdminGrantRequest).where(
                    SystemAdminGrantRequest.id.in_(request_ids)
                )
            )
        db.execute(delete(SessionModel).where(SessionModel.user_id.in_(user_ids)))
        db.execute(
            delete(UserCredential).where(UserCredential.user_id.in_(user_ids))
        )
        db.execute(delete(User).where(User.id.in_(user_ids)))
        db.commit()


def _run_concurrently(*operations):
    barrier = threading.Barrier(len(operations))
    results: dict[int, tuple[str, str]] = {}

    def run(index, operation):
        with SessionLocal() as db:
            try:
                barrier.wait(timeout=10)
                operation(db)
                results[index] = ("ok", "")
            except Exception as exc:  # AppError or unexpected
                results[index] = (type(exc).__name__, getattr(exc, "code", str(exc)))

    threads = [
        threading.Thread(target=run, args=(index, operation))
        for index, operation in enumerate(operations)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=20)
    assert len(results) == len(operations)
    return results


def test_concurrent_approvals_create_one_assignment():
    suffix = uuid.uuid4().hex[:8]
    user_ids: list[uuid.UUID] = []
    try:
        with SessionLocal() as db:
            requester = _create_user_direct(db, f"conc_req_{suffix}", ["ADMIN"])
            decider_one = _create_user_direct(db, f"conc_a_{suffix}", ["ADMIN"])
            decider_two = _create_user_direct(db, f"conc_b_{suffix}", ["ADMIN"])
            target = _create_user_direct(db, f"conc_t_{suffix}", ["MANAGER"])
            user_ids = [requester, decider_one, decider_two, target]
            request = SystemAdminGrantService(db).request_admin_grant(
                actor_user_id=requester,
                target_user_id=target,
                reason="Concurrent approval test",
            )
            request_id = request.id

        results = _run_concurrently(
            lambda db: SystemAdminGrantService(db).approve(
                actor_user_id=decider_one,
                request_id=request_id,
                decision_reason=None,
            ),
            lambda db: SystemAdminGrantService(db).approve(
                actor_user_id=decider_two,
                request_id=request_id,
                decision_reason=None,
            ),
        )
        outcomes = sorted(result[0] for result in results.values())
        assert outcomes == ["AppError", "ok"], results

        with SessionLocal() as db:
            request = db.get(SystemAdminGrantRequest, request_id)
            assert request.status == "APPROVED"
            assignments = list(
                db.scalars(
                    select(UserRole).where(
                        UserRole.grant_request_id == request_id,
                        UserRole.revoked_at.is_(None),
                    )
                )
            )
            assert len(assignments) == 1
            assert assignments[0].user_id == target
    finally:
        _cleanup_direct(user_ids)


def test_concurrent_approval_and_deactivation_are_consistent():
    suffix = uuid.uuid4().hex[:8]
    user_ids: list[uuid.UUID] = []
    try:
        with SessionLocal() as db:
            requester = _create_user_direct(db, f"race_req_{suffix}", ["ADMIN"])
            approver = _create_user_direct(db, f"race_app_{suffix}", ["ADMIN"])
            target = _create_user_direct(db, f"race_t_{suffix}", ["MANAGER"])
            user_ids = [requester, approver, target]
            request = SystemAdminGrantService(db).request_admin_grant(
                actor_user_id=requester,
                target_user_id=target,
                reason="Concurrent deactivation test",
            )
            request_id = request.id

        def do_approval(db):
            SystemAdminGrantService(db).approve(
                actor_user_id=approver,
                request_id=request_id,
                decision_reason=None,
            )

        def do_deactivation(db):
            user = repo.get_user(db, target)
            UserService(db).deactivate_user(actor_user_id=requester, user=user)

        results = _run_concurrently(do_approval, do_deactivation)
        approval_result = results[0][0]

        with SessionLocal() as db:
            request = db.get(SystemAdminGrantRequest, request_id)
            target_user = db.get(User, target)
            assignment = db.scalar(
                select(UserRole).where(
                    UserRole.user_id == target,
                    UserRole.grant_request_id == request_id,
                )
            )
            assert target_user.status == "DEACTIVATED"
            if approval_result == "ok":
                assert request.status == "APPROVED"
                assert assignment is not None
            else:
                assert results[0][1] == "TARGET_INACTIVE"
                assert request.status == "PENDING"
                assert assignment is None
    finally:
        _cleanup_direct(user_ids)
