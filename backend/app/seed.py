"""Idempotent seed data for the identity foundation.

Seeds the built-in roles, the FND-01 permission catalogue and the Admin
role's version-1 permission set. Business modules register their own
permissions later; FND-01 does not invent them.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.modules.identity.infrastructure.models import (
    IdentityGuard,
    Permission,
    Role,
    RoleVersion,
    RoleVersionPermission,
)

PERMISSIONS: list[tuple[str, str, str, str]] = [
    ("identity.user.view", "user", "view", "View user accounts"),
    ("identity.user.create", "user", "create", "Create accounts"),
    ("identity.user.update", "user", "update", "Update account display data"),
    ("identity.user.deactivate", "user", "deactivate", "Deactivate accounts"),
    ("identity.user.reactivate", "user", "reactivate", "Reactivate accounts"),
    ("identity.user.reset_password", "user", "reset_password", "Reset passwords"),
    ("identity.user.unlock", "user", "unlock", "Clear a temporary lockout"),
    (
        "identity.user.assign_roles",
        "user",
        "assign_roles",
        "Change user role assignments",
    ),
    ("identity.session.view", "session", "view", "View active sessions"),
    ("identity.session.revoke", "session", "revoke", "Revoke sessions"),
    ("identity.role.view", "role", "view", "View roles"),
    ("identity.role.create", "role", "create", "Create custom roles"),
    ("identity.role.update", "role", "update", "Change role definition"),
    ("identity.role.deactivate", "role", "deactivate", "Deactivate a role"),
    ("identity.role.delete", "role", "delete", "Delete a never-assigned custom role"),
    (
        "identity.role.manage_permissions",
        "role",
        "manage_permissions",
        "Change role permissions",
    ),
    (
        "identity.permission.view",
        "permission",
        "view",
        "View the permission catalogue",
    ),
    (
        "identity.system_admin_grant.request",
        "system_admin_grant",
        "request",
        "Request a system-admin grant",
    ),
    (
        "identity.system_admin_grant.approve",
        "system_admin_grant",
        "approve",
        "Approve a system-admin grant",
    ),
    (
        "identity.system_admin_grant.review",
        "system_admin_grant",
        "review",
        "Review a single-Admin exception",
    ),
]

BUILT_IN_ROLES = [
    ("ADMIN", "Administrator", "Full system administration."),
    ("MANAGER", "Manager", "Business management role."),
    ("OPERATOR", "Operator", "Factory operations role."),
]


def seed(db: Session) -> None:
    existing_permissions = {
        permission.key: permission for permission in db.scalars(select(Permission))
    }
    for key, module, action, description in PERMISSIONS:
        if key in existing_permissions:
            continue
        permission = Permission(
            key=key,
            module=module,
            action=action,
            description=description,
            kind="SYSTEM_ADMIN",
            reserved_to_admin=True,
            is_critical=False,
            min_active_holders=0,
        )
        db.add(permission)
    db.flush()

    all_permissions = list(db.scalars(select(Permission)))

    for code, name, description in BUILT_IN_ROLES:
        role = db.scalar(select(Role).where(Role.code == code))
        if role is not None:
            continue
        role = Role(
            code=code,
            name=name,
            description=description,
            kind="BUILT_IN",
            status="ACTIVE",
            current_version_number=1,
        )
        db.add(role)
        db.flush()
        version = RoleVersion(
            role_id=role.id,
            version_number=1,
            name=name,
            description=description,
            status="ACTIVE",
            change_reason="Initial built-in version",
        )
        db.add(version)
        db.flush()
        if code == "ADMIN":
            for permission in all_permissions:
                db.add(
                    RoleVersionPermission(
                        role_version_id=version.id,
                        permission_id=permission.id,
                        grant_reason="Built-in Admin role",
                    )
                )

    if db.get(IdentityGuard, 1) is None:
        db.add(IdentityGuard(id=1))

    db.commit()


def main() -> None:
    with SessionLocal() as db:
        seed(db)
    print("Identity seed data applied.")


if __name__ == "__main__":
    main()
