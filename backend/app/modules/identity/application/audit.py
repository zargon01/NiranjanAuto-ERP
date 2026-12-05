import logging
from typing import Any, Protocol

logger = logging.getLogger("niranjan.audit")

REDACTED_KEYS = {
    "password",
    "password_hash",
    "temporary_password",
    "new_password",
    "current_password",
    "token",
    "session_token",
    "csrf_token",
    "secret",
}


def redact(value: Any) -> Any:
    if isinstance(value, dict):
        return {
            key: ("[REDACTED]" if key.lower() in REDACTED_KEYS else redact(val))
            for key, val in value.items()
        }
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value


class AuditEventPort(Protocol):
    def emit(
        self,
        event_type: str,
        *,
        actor_user_id: str | None,
        target_user_id: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None: ...


class LoggingAuditAdapter:
    """Development-only adapter. It never persists an audit record.

    FND-02 remains the owner of audit storage. This adapter preserves the
    integration boundary so a production adapter can replace it without
    changing the identity services.
    """

    def emit(
        self,
        event_type: str,
        *,
        actor_user_id: str | None,
        target_user_id: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        logger.info(
            "audit_event",
            extra={
                "event_type": event_type,
                "actor_user_id": actor_user_id,
                "target_user_id": target_user_id,
                "metadata": redact(metadata or {}),
            },
        )


audit_port: AuditEventPort = LoggingAuditAdapter()
