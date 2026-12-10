import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ---------- Auth ----------


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=1, max_length=128)


class RoleSummary(ORMModel):
    id: uuid.UUID
    code: str
    name: str
    kind: str


class MeResponse(BaseModel):
    id: uuid.UUID
    username: str
    display_name: str
    status: str
    must_change_password: bool
    roles: list[RoleSummary]
    permissions: list[str]


# ---------- Users ----------


class UserCreateRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    display_name: str = Field(min_length=1, max_length=120)
    temporary_password: str = Field(min_length=1, max_length=128)
    role_ids: list[uuid.UUID] = Field(default_factory=list)


class UserUpdateRequest(BaseModel):
    display_name: str = Field(min_length=1, max_length=120)
    expected_version: int | None = None


class UserOut(BaseModel):
    id: uuid.UUID
    username: str
    display_name: str
    status: str
    must_change_password: bool
    roles: list[RoleSummary]
    created_at: datetime
    deactivated_at: datetime | None
    version: int


class UserListResponse(BaseModel):
    items: list[UserOut]
    total: int
    page: int
    page_size: int


class UserDetailResponse(UserOut):
    failed_login_count: int
    locked_until: datetime | None
    last_login_at: datetime | None


class PasswordResetRequest(BaseModel):
    temporary_password: str = Field(min_length=1, max_length=128)


class ReactivateRequest(BaseModel):
    temporary_password: str = Field(min_length=1, max_length=128)


class RoleAssignmentRequest(BaseModel):
    role_ids: list[uuid.UUID]
    reason: str | None = Field(default=None, max_length=500)


class SessionOut(BaseModel):
    id: uuid.UUID
    created_at: datetime
    last_seen_at: datetime
    expires_at: datetime
    ip_address: str | None
    user_agent: str | None


# ---------- System administrator grants ----------


class SystemAdminGrantCreateRequest(BaseModel):
    target_user_id: uuid.UUID
    reason: str = Field(min_length=1, max_length=2000)


class SystemAdminGrantDecisionRequest(BaseModel):
    decision_reason: str | None = Field(default=None, max_length=2000)


class GrantUserOut(BaseModel):
    id: uuid.UUID
    username: str
    display_name: str
    status: str


class GrantPermissionOut(BaseModel):
    permission_id: uuid.UUID
    key: str


class SystemAdminGrantOut(BaseModel):
    id: uuid.UUID
    request_type: str
    status: str
    target_user: GrantUserOut
    requested_by: GrantUserOut
    reason: str
    requested_at: datetime
    decided_by: GrantUserOut | None
    decided_at: datetime | None
    decision_reason: str | None
    requested_role: str
    applied_role_version: int | None
    applied_permissions: list[GrantPermissionOut]


class SystemAdminGrantListResponse(BaseModel):
    items: list[SystemAdminGrantOut]
    total: int
    page: int
    page_size: int


# ---------- Roles ----------


class PermissionOut(ORMModel):
    id: uuid.UUID
    key: str
    module: str
    action: str
    description: str
    kind: str
    reserved_to_admin: bool
    is_critical: bool


class RoleCreateRequest(BaseModel):
    code: str = Field(min_length=1, max_length=64)
    name: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    permission_ids: list[uuid.UUID] = Field(default_factory=list)


class RoleUpdateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    permission_ids: list[uuid.UUID] | None = None
    change_reason: str = Field(min_length=1, max_length=500)
    expected_version: int | None = None


class RoleOut(BaseModel):
    id: uuid.UUID
    code: str
    name: str
    description: str | None
    kind: str
    status: str
    current_version_number: int
    version: int
    permission_count: int


class RoleListResponse(BaseModel):
    items: list[RoleOut]


class RoleDetailResponse(RoleOut):
    permissions: list[PermissionOut]


class RoleDeactivateRequest(BaseModel):
    reason: str = Field(min_length=1, max_length=500)


class PermissionListResponse(BaseModel):
    items: list[PermissionOut]


class HealthResponse(BaseModel):
    status: Literal["ok"]
