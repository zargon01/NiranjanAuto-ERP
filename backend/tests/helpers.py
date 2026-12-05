from fastapi.testclient import TestClient

ADMIN_PASSWORD = "TestAdmin-2026!"
RECOVERY_SECRET = "test-recovery-secret"
USER_PASSWORD = "TempUser-2026!"


def csrf_token(client: TestClient) -> str:
    response = client.get("/api/v1/auth/csrf")
    assert response.status_code == 200
    return response.json()["csrf_token"]


def login(client: TestClient, username: str, password: str):
    token = csrf_token(client)
    return client.post(
        "/api/v1/auth/login",
        json={"username": username, "password": password},
        headers={"X-CSRF-Token": token},
    )


def post(client: TestClient, path: str, json: dict | None = None):
    token = csrf_token(client)
    return client.post(path, json=json, headers={"X-CSRF-Token": token})


def put(client: TestClient, path: str, json: dict | None = None):
    token = csrf_token(client)
    return client.put(path, json=json, headers={"X-CSRF-Token": token})


def patch(client: TestClient, path: str, json: dict | None = None):
    token = csrf_token(client)
    return client.patch(path, json=json, headers={"X-CSRF-Token": token})


def delete(client: TestClient, path: str):
    token = csrf_token(client)
    return client.delete(path, headers={"X-CSRF-Token": token})


def create_user(
    client: TestClient,
    username: str,
    password: str = USER_PASSWORD,
    role_ids: list[str] | None = None,
    display_name: str | None = None,
):
    return post(
        client,
        "/api/v1/users",
        {
            "username": username,
            "display_name": display_name or username.title(),
            "temporary_password": password,
            "role_ids": role_ids or [],
        },
    )
