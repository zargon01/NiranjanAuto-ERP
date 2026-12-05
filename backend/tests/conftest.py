import os

os.environ.setdefault(
    "NIRANJAN_DATABASE_URL",
    "postgresql+psycopg://niranjan:niranjan@localhost:5432/niranjan_test",
)
os.environ.setdefault("NIRANJAN_SECRET_KEY", "test-secret-key")
os.environ.setdefault("NIRANJAN_RECOVERY_SECRET", "test-recovery-secret")
os.environ.setdefault("NIRANJAN_COOKIE_SECURE", "false")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.core.database import Base, SessionLocal, engine, get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.modules.identity.application.bootstrap import bootstrap_admin  # noqa: E402
from app.modules.identity.infrastructure import models  # noqa: E402,F401
from app.modules.identity.infrastructure.models import UserCredential  # noqa: E402
from app.seed import seed  # noqa: E402
from tests.helpers import ADMIN_PASSWORD, RECOVERY_SECRET, login  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def prepare_database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        seed(db)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def db_session():
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection, join_transaction_mode="create_savepoint")
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def admin_user(db_session):
    user = bootstrap_admin(
        db_session,
        username="admin",
        display_name="Administrator",
        password=ADMIN_PASSWORD,
        recovery_secret=RECOVERY_SECRET,
    )
    credential = db_session.get(UserCredential, user.id)
    credential.must_change_password = False
    db_session.commit()
    return user


@pytest.fixture
def admin_client(client, admin_user):
    response = login(client, "admin", ADMIN_PASSWORD)
    assert response.status_code == 200
    return client


@pytest.fixture
def role_ids(admin_client):
    response = admin_client.get("/api/v1/roles")
    assert response.status_code == 200
    return {role["code"]: role["id"] for role in response.json()["items"]}


@pytest.fixture
def permission_ids(admin_client):
    response = admin_client.get("/api/v1/permissions")
    assert response.status_code == 200
    return {item["key"]: item["id"] for item in response.json()["items"]}
