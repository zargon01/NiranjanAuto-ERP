export interface RoleSummary {
  id: string;
  code: string;
  name: string;
  kind: string;
}

export interface Me {
  id: string;
  username: string;
  display_name: string;
  status: string;
  must_change_password: boolean;
  roles: RoleSummary[];
  permissions: string[];
}

export interface Permission {
  id: string;
  key: string;
  module: string;
  action: string;
  description: string;
  kind: string;
  reserved_to_admin: boolean;
  is_critical: boolean;
}

export interface Role {
  id: string;
  code: string;
  name: string;
  description: string | null;
  kind: string;
  status: string;
  current_version_number: number;
  version: number;
  permission_count: number;
}

export interface RoleDetail extends Role {
  permissions: Permission[];
}

export interface User {
  id: string;
  username: string;
  display_name: string;
  status: string;
  must_change_password: boolean;
  roles: RoleSummary[];
  created_at: string;
  deactivated_at: string | null;
  version: number;
}

export interface UserDetail extends User {
  failed_login_count: number;
  locked_until: string | null;
  last_login_at: string | null;
}

export interface UserList {
  items: User[];
  total: number;
  page: number;
  page_size: number;
}

export interface SessionInfo {
  id: string;
  created_at: string;
  last_seen_at: string;
  expires_at: string;
  ip_address: string | null;
  user_agent: string | null;
}

export interface GrantUserSummary {
  id: string;
  username: string;
  display_name: string;
  status: string;
}

export interface GrantPermissionInfo {
  permission_id: string;
  key: string;
}

export interface SystemAdminGrant {
  id: string;
  request_type: string;
  status: "PENDING" | "APPROVED" | "REJECTED";
  target_user: GrantUserSummary;
  requested_by: GrantUserSummary;
  reason: string;
  requested_at: string;
  decided_by: GrantUserSummary | null;
  decided_at: string | null;
  decision_reason: string | null;
  requested_role: string;
  applied_role_version: number | null;
  applied_permissions: GrantPermissionInfo[];
}

export interface SystemAdminGrantList {
  items: SystemAdminGrant[];
  total: number;
  page: number;
  page_size: number;
}

export interface ApiErrorDetail {
  field?: string;
  message: string;
}
