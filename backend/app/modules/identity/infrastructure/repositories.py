import uuid
from datetime import datetime

from sqlalchemy import and_, exists, func, or_, select
from sqlalchemy.orm import Session, joinedload

from app.core.clock import utcnow
from app.modules.identity.infrastructure.models import (
    IdentityGuard,
    LoginRateLimit,
    Permission,
    Role,
    RoleVersion,
    RoleVersionPermission,
    User,
    UserCredential,
    UserRole,
)
from app.modules.identity.infrastructure.models import (
    Session as SessionModel,
)


def get_user(db: Session, user_id: uuid.UUID) -> User | None:
    return db.get(User, user_id)


def get_user_by_username(db: Session, normalized: str) -> User | None:
    return db.scalar(select(User).where(User.username_normalized == normalized))


def list_users(
    db: Session,
    search: str | None,
    status: str | None,
    page: int,
    page_size: int,
) -> tuple[list[User], int]:
    stmt = select(User)
    count_stmt = select(func.count(User.id))
    filters = []
    if search:
        pattern = f"%{search.strip()}%"
        filters.append(
            or_(
                User.username.ilike(pattern),
                User.display_name.ilike(pattern),
            )
        )
    if status:
        filters.append(User.status == status)
    if filters:
        stmt = stmt.where(*filters)
        count_stmt = count_stmt.where(*filters)
    total = db.scalar(count_stmt) or 0
    items = list(
        db.scalars(
            stmt.order_by(User.username_normalized).offset((page - 1) * page_size).limit(page_size)
        )
    )
    return items, total


def get_role(db: Session, role_id: uuid.UUID) -> Role | None:
    return db.get(Role, role_id)


def get_role_by_code(db: Session, code: str) -> Role | None:
    return db.scalar(select(Role).where(Role.code == code.upper()))


def list_roles(db: Session) -> list[Role]:
    return list(db.scalars(select(Role).order_by(Role.kind, Role.name)))


def get_permission(db: Session, permission_id: uuid.UUID) -> Permission | None:
    return db.get(Permission, permission_id)


def list_permissions(db: Session) -> list[Permission]:
    return list(db.scalars(select(Permission).order_by(Permission.module, Permission.action)))


def get_permissions_by_ids(
    db: Session, permission_ids: list[uuid.UUID]
) -> list[Permission]:
    if not permission_ids:
        return []
    return list(db.scalars(select(Permission).where(Permission.id.in_(permission_ids))))


def active_user_roles(db: Session, user_id: uuid.UUID) -> list[UserRole]:
    return list(
        db.scalars(
            select(UserRole)
            .options(joinedload(UserRole.role))
            .where(UserRole.user_id == user_id, UserRole.revoked_at.is_(None))
            .order_by(UserRole.assigned_at)
        )
    )


def user_has_role_code(db: Session, user_id: uuid.UUID, code: str) -> bool:
    count = db.scalar(
        select(func.count())
        .select_from(UserRole)
        .join(Role, Role.id == UserRole.role_id)
        .where(
            UserRole.user_id == user_id,
            UserRole.revoked_at.is_(None),
            Role.code == code.upper(),
        )
    )
    return bool(count)


def current_role_version(db: Session, role: Role) -> RoleVersion | None:
    return db.scalar(
        select(RoleVersion).where(
            RoleVersion.role_id == role.id,
            RoleVersion.version_number == role.current_version_number,
        )
    )


def role_permissions(db: Session, role: Role) -> list[Permission]:
    version = current_role_version(db, role)
    if not version:
        return []
    return list(
        db.scalars(
            select(Permission)
            .join(RoleVersionPermission)
            .where(RoleVersionPermission.role_version_id == version.id)
            .order_by(Permission.module, Permission.action)
        )
    )


def effective_permission_keys(db: Session, user_id: uuid.UUID) -> set[str]:
    stmt = (
        select(Permission.key)
        .join(RoleVersionPermission, RoleVersionPermission.permission_id == Permission.id)
        .join(RoleVersion, RoleVersion.id == RoleVersionPermission.role_version_id)
        .join(Role, Role.id == RoleVersion.role_id)
        .join(
            UserRole,
            and_(
                UserRole.role_id == Role.id,
                UserRole.user_id == user_id,
                UserRole.revoked_at.is_(None),
            ),
        )
        .where(
            RoleVersion.version_number == Role.current_version_number,
            Role.status == "ACTIVE",
        )
    )
    return set(db.scalars(stmt))


def count_active_admins(db: Session) -> int:
    stmt = (
        select(func.count(func.distinct(User.id)))
        .join(UserRole, UserRole.user_id == User.id)
        .join(Role, Role.id == UserRole.role_id)
        .where(
            User.status == "ACTIVE",
            UserRole.revoked_at.is_(None),
            Role.code == "ADMIN",
        )
    )
    return int(db.scalar(stmt) or 0)


def count_active_holders(db: Session, permission_id: uuid.UUID) -> int:
    stmt = (
        select(func.count(func.distinct(User.id)))
        .join(UserRole, UserRole.user_id == User.id)
        .join(Role, Role.id == UserRole.role_id)
        .join(RoleVersion, RoleVersion.role_id == Role.id)
        .join(
            RoleVersionPermission,
            RoleVersionPermission.role_version_id == RoleVersion.id,
        )
        .where(
            User.status == "ACTIVE",
            UserRole.revoked_at.is_(None),
            RoleVersion.version_number == Role.current_version_number,
            RoleVersionPermission.permission_id == permission_id,
        )
    )
    return int(db.scalar(stmt) or 0)


def any_user_role_exists(db: Session, role_id: uuid.UUID) -> bool:
    return bool(db.scalar(select(exists().where(UserRole.role_id == role_id))))


def lock_identity_guard(db: Session) -> IdentityGuard:
    guard = db.scalar(select(IdentityGuard).where(IdentityGuard.id == 1).with_for_update())
    if guard is None:
        guard = IdentityGuard(id=1, updated_at=utcnow())
        db.add(guard)
        db.flush()
    return guard


def get_session_by_token_hash(db: Session, token_hash: str) -> SessionModel | None:
    return db.scalar(select(SessionModel).where(SessionModel.token_hash == token_hash))


def active_sessions(db: Session, user_id: uuid.UUID) -> list[SessionModel]:
    return list(
        db.scalars(
            select(SessionModel)
            .where(
                SessionModel.user_id == user_id,
                SessionModel.revoked_at.is_(None),
                SessionModel.expires_at > utcnow(),
            )
            .order_by(SessionModel.created_at.desc())
        )
    )


def get_login_rate_limit(db: Session, source_key: str) -> LoginRateLimit | None:
    return db.scalar(
        select(LoginRateLimit).where(LoginRateLimit.source_key == source_key)
    )


def get_user_credential(db: Session, user_id: uuid.UUID) -> UserCredential | None:
    return db.get(UserCredential, user_id)


def count_users_with_role(db: Session, role_id: uuid.UUID) -> int:
    return int(
        db.scalar(
            select(func.count(func.distinct(UserRole.user_id))).where(
                UserRole.role_id == role_id, UserRole.revoked_at.is_(None)
            )
        )
        or 0
    )


def is_session_expired(session: SessionModel, now: datetime) -> bool:
    return session.expires_at <= now
