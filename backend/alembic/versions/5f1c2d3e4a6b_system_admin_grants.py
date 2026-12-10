"""system administrator grant workflow (slice 2a)

Revision ID: 5f1c2d3e4a6b
Revises: 09b8a0c1b6f8
Create Date: 2026-12-05

Additive migration for the ordinary two-Admin system-administrator grant
workflow. No existing column or row is rewritten.
"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = "5f1c2d3e4a6b"
down_revision: str | None = "09b8a0c1b6f8"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Composite foreign-key targets. Both column sets are already unique in
    # practice; PostgreSQL requires an explicit unique constraint for the
    # composite references below.
    op.create_unique_constraint("uq_roles_id_code", "roles", ["id", "code"])
    op.create_unique_constraint(
        "uq_role_versions_role_id_id", "role_versions", ["role_id", "id"]
    )

    op.create_table(
        "system_admin_grant_requests",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("request_type", sa.String(length=40), nullable=False),
        sa.Column("target_user_id", sa.Uuid(), nullable=False),
        sa.Column("requested_by", sa.Uuid(), nullable=False),
        sa.Column("reason", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("requested_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("decided_by", sa.Uuid(), nullable=True),
        sa.Column("decided_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("decision_reason", sa.Text(), nullable=True),
        sa.CheckConstraint(
            "request_type = 'USER_ROLE'", name="ck_grant_requests_type"
        ),
        sa.CheckConstraint(
            "status in ('PENDING', 'APPROVED', 'REJECTED')",
            name="ck_grant_requests_status",
        ),
        sa.CheckConstraint(
            "length(btrim(reason)) > 0", name="ck_grant_requests_reason"
        ),
        sa.CheckConstraint(
            "(status = 'PENDING' AND decided_by IS NULL AND decided_at IS NULL) "
            "OR (status IN ('APPROVED', 'REJECTED') "
            "AND decided_by IS NOT NULL AND decided_at IS NOT NULL)",
            name="ck_grant_requests_decision_state",
        ),
        sa.CheckConstraint(
            "decided_by IS NULL OR decided_by <> requested_by",
            name="ck_grant_requests_decider_not_requester",
        ),
        sa.CheckConstraint(
            "decided_by IS NULL OR decided_by <> target_user_id",
            name="ck_grant_requests_decider_not_target",
        ),
        sa.ForeignKeyConstraint(
            ["target_user_id"], ["users.id"], ondelete="RESTRICT"
        ),
        sa.ForeignKeyConstraint(
            ["requested_by"], ["users.id"], ondelete="RESTRICT"
        ),
        sa.ForeignKeyConstraint(["decided_by"], ["users.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "id", "target_user_id", name="uq_grant_requests_id_target"
        ),
    )
    op.create_index(
        "uq_grant_requests_pending_target",
        "system_admin_grant_requests",
        ["target_user_id"],
        unique=True,
        postgresql_where=sa.text("status = 'PENDING'"),
    )
    op.create_index(
        "ix_grant_requests_status",
        "system_admin_grant_requests",
        ["status"],
        unique=False,
    )
    op.create_index(
        "ix_grant_requests_target",
        "system_admin_grant_requests",
        ["target_user_id"],
        unique=False,
    )
    op.create_index(
        "ix_grant_requests_requester",
        "system_admin_grant_requests",
        ["requested_by"],
        unique=False,
    )
    op.create_index(
        "ix_grant_requests_requested_at",
        "system_admin_grant_requests",
        ["requested_at"],
        unique=False,
    )

    op.create_table(
        "system_admin_grant_request_roles",
        sa.Column("request_id", sa.Uuid(), nullable=False),
        sa.Column("role_id", sa.Uuid(), nullable=False),
        sa.Column("role_code", sa.String(length=64), nullable=False),
        sa.Column("applied_role_version_id", sa.Uuid(), nullable=True),
        sa.CheckConstraint(
            "role_code = 'ADMIN'", name="ck_grant_request_roles_admin_only"
        ),
        sa.ForeignKeyConstraint(
            ["request_id"],
            ["system_admin_grant_requests.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["role_id", "role_code"],
            ["roles.id", "roles.code"],
            name="fk_grant_request_roles_role_code",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["role_id", "applied_role_version_id"],
            ["role_versions.role_id", "role_versions.id"],
            name="fk_grant_request_roles_applied_version",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("request_id"),
        sa.UniqueConstraint(
            "request_id",
            "applied_role_version_id",
            name="uq_grant_request_roles_request_version",
        ),
    )

    op.create_table(
        "system_admin_grant_request_permissions",
        sa.Column("request_id", sa.Uuid(), nullable=False),
        sa.Column("role_version_id", sa.Uuid(), nullable=False),
        sa.Column("permission_id", sa.Uuid(), nullable=False),
        sa.ForeignKeyConstraint(
            ["request_id"],
            ["system_admin_grant_requests.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["permission_id"], ["permissions.id"], ondelete="RESTRICT"
        ),
        sa.ForeignKeyConstraint(
            ["role_version_id", "permission_id"],
            [
                "role_version_permissions.role_version_id",
                "role_version_permissions.permission_id",
            ],
            name="fk_grant_request_permissions_version_permission",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["request_id", "role_version_id"],
            [
                "system_admin_grant_request_roles.request_id",
                "system_admin_grant_request_roles.applied_role_version_id",
            ],
            name="fk_grant_request_permissions_request_version",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("request_id", "permission_id"),
    )

    op.create_foreign_key(
        "fk_user_roles_grant_request_target",
        "user_roles",
        "system_admin_grant_requests",
        ["grant_request_id", "user_id"],
        ["id", "target_user_id"],
        ondelete="RESTRICT",
    )
    op.create_index(
        "uq_user_roles_grant_role",
        "user_roles",
        ["grant_request_id", "role_id"],
        unique=True,
        postgresql_where=sa.text("grant_request_id IS NOT NULL"),
    )


def downgrade() -> None:
    op.drop_index(
        "uq_user_roles_grant_role",
        table_name="user_roles",
        postgresql_where=sa.text("grant_request_id IS NOT NULL"),
    )
    op.drop_constraint(
        "fk_user_roles_grant_request_target", "user_roles", type_="foreignkey"
    )
    op.drop_table("system_admin_grant_request_permissions")
    op.drop_table("system_admin_grant_request_roles")
    op.drop_index(
        "ix_grant_requests_requested_at",
        table_name="system_admin_grant_requests",
    )
    op.drop_index(
        "ix_grant_requests_requester", table_name="system_admin_grant_requests"
    )
    op.drop_index(
        "ix_grant_requests_target", table_name="system_admin_grant_requests"
    )
    op.drop_index(
        "ix_grant_requests_status", table_name="system_admin_grant_requests"
    )
    op.drop_index(
        "uq_grant_requests_pending_target",
        table_name="system_admin_grant_requests",
        postgresql_where=sa.text("status = 'PENDING'"),
    )
    op.drop_table("system_admin_grant_requests")
    op.drop_constraint(
        "uq_role_versions_role_id_id", "role_versions", type_="unique"
    )
    op.drop_constraint("uq_roles_id_code", "roles", type_="unique")
