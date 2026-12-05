from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Niranjan Auto ERP"
    environment: str = "development"

    database_url: str = (
        "postgresql+psycopg://niranjan:niranjan@localhost:5432/niranjan"
    )
    test_database_url: str = (
        "postgresql+psycopg://niranjan:niranjan@localhost:5432/niranjan_test"
    )

    secret_key: str = "dev-only-insecure-secret-change-in-production"
    recovery_secret: str = ""

    session_cookie_name: str = "niranjan_session"
    csrf_cookie_name: str = "niranjan_csrf"
    cookie_secure: bool = False

    session_idle_minutes: int = 30
    session_absolute_hours: int = 8

    lockout_threshold: int = 5
    lockout_minutes: int = 15
    login_rate_limit_per_minute: int = 10

    password_min_length: int = 8
    password_max_length: int = 128

    argon2_time_cost: int = 3
    argon2_memory_cost: int = 65536
    argon2_parallelism: int = 4
    argon2_hash_len: int = 32
    argon2_salt_len: int = 16

    cors_origins: list[str] = ["http://localhost:5173"]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="NIRANJAN_",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
