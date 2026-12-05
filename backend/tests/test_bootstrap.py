import pytest

from app.core.config import settings
from app.core.errors import AppError
from app.modules.identity.application.bootstrap import bootstrap_admin, recover_admin
from app.modules.identity.infrastructure.models import UserCredential
from tests.helpers import ADMIN_PASSWORD, RECOVERY_SECRET, login


def test_bootstrap_creates_admin_and_forces_change(db_session):
    user = bootstrap_admin(
        db_session,
        username="admin",
        display_name="Administrator",
        password=ADMIN_PASSWORD,
        recovery_secret=RECOVERY_SECRET,
    )
    credential = db_session.get(UserCredential, user.id)
    assert user.status == "ACTIVE"
    assert credential.must_change_password is True
    assert credential.password_hash.startswith("$argon2id$")
    assert credential.password_hash != ADMIN_PASSWORD


def test_bootstrap_rejects_wrong_recovery_secret(db_session):
    with pytest.raises(AppError) as excinfo:
        bootstrap_admin(
            db_session,
            username="admin",
            display_name="Administrator",
            password=ADMIN_PASSWORD,
            recovery_secret="wrong",
        )
    assert excinfo.value.code == "RECOVERY_DENIED"


def test_bootstrap_rejects_second_admin(db_session):
    bootstrap_admin(
        db_session,
        username="admin",
        display_name="Administrator",
        password=ADMIN_PASSWORD,
        recovery_secret=RECOVERY_SECRET,
    )
    db_session.commit()

    with pytest.raises(AppError) as excinfo:
        bootstrap_admin(
            db_session,
            username="admin2",
            display_name="Second",
            password=ADMIN_PASSWORD,
            recovery_secret=RECOVERY_SECRET,
        )
    assert excinfo.value.code == "ADMIN_EXISTS"


def test_recovery_disabled_without_secret(db_session, monkeypatch):
    monkeypatch.setattr(settings, "recovery_secret", "")
    with pytest.raises(AppError) as excinfo:
        bootstrap_admin(
            db_session,
            username="admin",
            display_name="Administrator",
            password=ADMIN_PASSWORD,
            recovery_secret="anything",
        )
    assert excinfo.value.code == "RECOVERY_DISABLED"


def test_recover_admin_resets_password_and_revokes_sessions(client, db_session):
    bootstrap_admin(
        db_session,
        username="admin",
        display_name="Administrator",
        password=ADMIN_PASSWORD,
        recovery_secret=RECOVERY_SECRET,
    )
    db_session.commit()
    assert login(client, "admin", ADMIN_PASSWORD).status_code == 200
    assert client.get("/api/v1/auth/me").status_code == 200

    recover_admin(
        db_session,
        username="admin",
        new_password="Recovered-2026!",
        recovery_secret=RECOVERY_SECRET,
    )

    assert client.get("/api/v1/auth/me").status_code == 401
    assert login(client, "admin", "Recovered-2026!").status_code == 200
