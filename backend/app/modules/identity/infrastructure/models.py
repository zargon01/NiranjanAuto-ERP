import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.clock import utcnow
from app.core.database import Base


def new_uuid() -> uuid.UUID:
    return uuid.uuid4()


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    username: Mapped[str] = mapped_column(String(64), nullable=False)
    username_normalized: Mapped[str] = mapped_column(
        String(64), nullable=False, unique=True
    )
    display_name: Mapped[str] = mapped_column(String(120), nullable=False)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default="ACTIVE")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    created_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow
    )
    deactivated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    deactivated_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    credential: Mapped["UserCredential"] = relationship(
        back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    user_roles: Mapped[list["UserRole"]] = relationship(
        back_populates="user", foreign_keys="UserRole.user_id"
    )
    sessions: Mapped[list["Session"]] = relationship(back_populates="user")

    __table_args__ = (
        CheckConstraint("status in ('ACTIVE', 'DEACTIVATED')", name="ck_users_status"),
        Index("ix_users_status", "status"),
    )


class UserCredential(Base):
    __tablename__ = "user_credentials"

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("users.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    password_changed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    must_change_password: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True
    )
    failed_login_count: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=0
    )
    locked_until: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    last_failed_login_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    last_login_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow
    )

    user: Mapped[User] = relationship(back_populates="credential")

    __table_args__ = (
        CheckConstraint("failed_login_count >= 0", name="ck_credentials_failed_count"),
    )


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    code: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    kind: Mapped[str] = mapped_column(String(16), nullable=False)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default="ACTIVE")
    current_version_number: Mapped[int] = mapped_column(
        Integer, nullable=False, default=1
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    created_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow
    )
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    versions: Mapped[list["RoleVersion"]] = relationship(back_populates="role")
    user_roles: Mapped[list["UserRole"]] = relationship(back_populates="role")

    __table_args__ = (
        CheckConstraint("kind in ('BUILT_IN', 'CUSTOM')", name="ck_roles_kind"),
        CheckConstraint("status in ('ACTIVE', 'DEACTIVATED')", name="ck_roles_status"),
        CheckConstraint("current_version_number > 0", name="ck_roles_version_positive"),
        # Required as the target of the grant-request role composite foreign key.
        UniqueConstraint("id", "code", name="uq_roles_id_code"),
    )


class RoleVersion(Base):
    __tablename__ = "role_versions"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    role_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False
    )
    version_number: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(16), nullable=False)
    change_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    created_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )

    role: Mapped[Role] = relationship(back_populates="versions")
    permission_links: Mapped[list["RoleVersionPermission"]] = relationship(
        back_populates="role_version"
    )

    __table_args__ = (
        UniqueConstraint("role_id", "version_number", name="uq_role_versions_number"),
        # Required as the target of the grant-request applied-version composite FK.
        UniqueConstraint("role_id", "id", name="uq_role_versions_role_id_id"),
        CheckConstraint("version_number > 0", name="ck_role_versions_positive"),
    )


class Permission(Base):
    __tablename__ = "permissions"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    key: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    module: Mapped[str] = mapped_column(String(32), nullable=False)
    action: Mapped[str] = mapped_column(String(64), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    kind: Mapped[str] = mapped_column(String(24), nullable=False)
    reserved_to_admin: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False
    )
    is_critical: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    min_active_holders: Mapped[int] = mapped_column(
        Integer, nullable=False, default=0
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )

    __table_args__ = (
        UniqueConstraint("module", "action", name="uq_permissions_module_action"),
        CheckConstraint(
            "kind in ('STANDARD', 'SYSTEM_ADMIN', 'BUSINESS_APPROVAL', 'FIELD_VISIBILITY')",
            name="ck_permissions_kind",
        ),
        CheckConstraint("min_active_holders >= 0", name="ck_permissions_min_holders"),
    )


class RoleVersionPermission(Base):
    __tablename__ = "role_version_permissions"

    role_version_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("role_versions.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    permission_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("permissions.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    granted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    granted_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    grant_reason: Mapped[str | None] = mapped_column(Text, nullable=True)

    role_version: Mapped[RoleVersion] = relationship(back_populates="permission_links")
    permission: Mapped[Permission] = relationship()


class UserRole(Base):
    __tablename__ = "user_roles"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    role_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False
    )
    assigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    assigned_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    revoked_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    grant_request_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)

    user: Mapped[User] = relationship(
        back_populates="user_roles", foreign_keys=[user_id]
    )
    role: Mapped[Role] = relationship(back_populates="user_roles")

    __table_args__ = (
        ForeignKeyConstraint(
            ["grant_request_id", "user_id"],
            [
                "system_admin_grant_requests.id",
                "system_admin_grant_requests.target_user_id",
            ],
            name="fk_user_roles_grant_request_target",
            ondelete="RESTRICT",
        ),
        Index(
            "uq_user_roles_active",
            "user_id",
            "role_id",
            unique=True,
            postgresql_where=text("revoked_at IS NULL"),
        ),
        Index(
            "uq_user_roles_grant_role",
            "grant_request_id",
            "role_id",
            unique=True,
            postgresql_where=text("grant_request_id IS NOT NULL"),
        ),
        Index("ix_user_roles_user_id", "user_id"),
        Index("ix_user_roles_role_id", "role_id"),
    )


class SystemAdminGrantRequest(Base):
    """A request to grant the built-in Admin role to an existing user.

    Slice 2A implements only the ordinary two-Admin path. G4 statuses and
    independent-review columns are deliberately absent; they belong to a later
    slice.
    """

    __tablename__ = "system_admin_grant_requests"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    request_type: Mapped[str] = mapped_column(
        String(40), nullable=False, default="USER_ROLE"
    )
    target_user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    requested_by: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    reason: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="PENDING")
    requested_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    decided_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True
    )
    decided_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    decision_reason: Mapped[str | None] = mapped_column(Text, nullable=True)

    target_user: Mapped[User] = relationship(foreign_keys=[target_user_id])
    requester: Mapped[User] = relationship(foreign_keys=[requested_by])
    decider: Mapped[User | None] = relationship(foreign_keys=[decided_by])
    role_links: Mapped[list["SystemAdminGrantRequestRole"]] = relationship(
        back_populates="request"
    )

    __table_args__ = (
        UniqueConstraint(
            "id", "target_user_id", name="uq_grant_requests_id_target"
        ),
        CheckConstraint(
            "request_type = 'USER_ROLE'", name="ck_grant_requests_type"
        ),
        CheckConstraint(
            "status in ('PENDING', 'APPROVED', 'REJECTED')",
            name="ck_grant_requests_status",
        ),
        CheckConstraint(
            "length(btrim(reason)) > 0", name="ck_grant_requests_reason"
        ),
        CheckConstraint(
            "(status = 'PENDING' AND decided_by IS NULL AND decided_at IS NULL) "
            "OR (status IN ('APPROVED', 'REJECTED') "
            "AND decided_by IS NOT NULL AND decided_at IS NOT NULL)",
            name="ck_grant_requests_decision_state",
        ),
        CheckConstraint(
            "decided_by IS NULL OR decided_by <> requested_by",
            name="ck_grant_requests_decider_not_requester",
        ),
        CheckConstraint(
            "decided_by IS NULL OR decided_by <> target_user_id",
            name="ck_grant_requests_decider_not_target",
        ),
        Index(
            "uq_grant_requests_pending_target",
            "target_user_id",
            unique=True,
            postgresql_where=text("status = 'PENDING'"),
        ),
        Index("ix_grant_requests_status", "status"),
        Index("ix_grant_requests_target", "target_user_id"),
        Index("ix_grant_requests_requester", "requested_by"),
        Index("ix_grant_requests_requested_at", "requested_at"),
    )


class SystemAdminGrantRequestRole(Base):
    """The single role a Slice 2A grant request may apply.

    ``request_id`` is the primary key, so one request cannot reference more than
    one role. ``role_code`` is pinned to ADMIN and tied to ``roles.code`` through
    a composite foreign key, so direct database manipulation cannot substitute a
    different role. ``applied_role_version_id`` is recorded at approval and is
    tied to the same role through another composite foreign key.
    """

    __tablename__ = "system_admin_grant_request_roles"

    request_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("system_admin_grant_requests.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    role_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    role_code: Mapped[str] = mapped_column(String(64), nullable=False)
    applied_role_version_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, nullable=True
    )

    request: Mapped[SystemAdminGrantRequest] = relationship(back_populates="role_links")
    role: Mapped[Role] = relationship(foreign_keys=[role_id])

    __table_args__ = (
        ForeignKeyConstraint(
            ["role_id", "role_code"],
            ["roles.id", "roles.code"],
            name="fk_grant_request_roles_role_code",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["role_id", "applied_role_version_id"],
            ["role_versions.role_id", "role_versions.id"],
            name="fk_grant_request_roles_applied_version",
            ondelete="RESTRICT",
        ),
        UniqueConstraint(
            "request_id",
            "applied_role_version_id",
            name="uq_grant_request_roles_request_version",
        ),
        CheckConstraint(
            "role_code = 'ADMIN'", name="ck_grant_request_roles_admin_only"
        ),
    )


class SystemAdminGrantRequestPermission(Base):
    """Permissions actually conferred at approval, tied to the applied version.

    This is FND-01 workflow traceability, not the FND-02 audit store.
    """

    __tablename__ = "system_admin_grant_request_permissions"

    request_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("system_admin_grant_requests.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    role_version_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    permission_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("permissions.id", ondelete="RESTRICT"),
        primary_key=True,
    )

    permission: Mapped[Permission] = relationship(foreign_keys=[permission_id])

    __table_args__ = (
        ForeignKeyConstraint(
            ["role_version_id", "permission_id"],
            [
                "role_version_permissions.role_version_id",
                "role_version_permissions.permission_id",
            ],
            name="fk_grant_request_permissions_version_permission",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["request_id", "role_version_id"],
            [
                "system_admin_grant_request_roles.request_id",
                "system_admin_grant_request_roles.applied_role_version_id",
            ],
            name="fk_grant_request_permissions_request_version",
            ondelete="RESTRICT",
        ),
    )


class Session(Base):
    __tablename__ = "sessions"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    token_hash: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    last_seen_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    ip_address: Mapped[str | None] = mapped_column(String(64), nullable=True)
    user_agent: Mapped[str | None] = mapped_column(String(512), nullable=True)

    user: Mapped[User] = relationship(back_populates="sessions")

    __table_args__ = (
        Index("ix_sessions_user_id", "user_id"),
        Index("ix_sessions_expires_at", "expires_at"),
    )


class LoginRateLimit(Base):
    __tablename__ = "login_rate_limits"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_uuid)
    source_key: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)
    window_start: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    attempt_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    __table_args__ = (
        CheckConstraint("attempt_count >= 0", name="ck_rate_limit_count"),
    )


class IdentityGuard(Base):
    __tablename__ = "identity_guard"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow
    )
