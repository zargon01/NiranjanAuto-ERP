import type {
  ApiErrorDetail,
  Me,
  Permission,
  Role,
  RoleDetail,
  SessionInfo,
  SystemAdminGrant,
  SystemAdminGrantList,
  User,
  UserDetail,
  UserList,
} from "./types";

const BASE = "/api/v1";

export class ApiError extends Error {
  status: number;
  code: string;
  details: ApiErrorDetail[];

  constructor(
    status: number,
    code: string,
    message: string,
    details: ApiErrorDetail[] = [],
  ) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.code = code;
    this.details = details;
  }
}

function readCookie(name: string): string | null {
  const match = document.cookie.match(
    new RegExp("(?:^|; )" + name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "=([^;]*)"),
  );
  return match ? decodeURIComponent(match[1]) : null;
}

export async function ensureCsrf(): Promise<void> {
  await fetch(`${BASE}/auth/csrf`, { credentials: "same-origin" });
}

const MUTATING = new Set(["POST", "PUT", "PATCH", "DELETE"]);

async function request<T>(
  path: string,
  options: RequestInit = {},
  retry = true,
): Promise<T> {
  const method = (options.method ?? "GET").toUpperCase();
  const headers = new Headers(options.headers);
  if (options.body && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (MUTATING.has(method)) {
    let csrf = readCookie("niranjan_csrf");
    if (!csrf) {
      await ensureCsrf();
      csrf = readCookie("niranjan_csrf");
    }
    if (csrf) {
      headers.set("X-CSRF-Token", csrf);
    }
  }

  const response = await fetch(`${BASE}${path}`, {
    ...options,
    method,
    headers,
    credentials: "same-origin",
  });

  if (response.status === 204) {
    return undefined as T;
  }

  const data = await response.json().catch(() => null);

  if (!response.ok) {
    const error = data?.error;
    if (response.status === 403 && retry && error?.code === "CSRF_FAILED") {
      await ensureCsrf();
      return request<T>(path, options, false);
    }
    throw new ApiError(
      response.status,
      error?.code ?? "REQUEST_FAILED",
      error?.message ?? "The request could not be completed.",
      error?.details ?? [],
    );
  }

  return data as T;
}

function json(body: unknown): RequestInit {
  return { method: "POST", body: JSON.stringify(body) };
}

export const api = {
  ensureCsrf,
  login: (username: string, password: string) =>
    request<Me>("/auth/login", json({ username, password })),
  logout: () => request<void>("/auth/logout", { method: "POST" }),
  me: () => request<Me>("/auth/me"),
  changePassword: (current_password: string, new_password: string) =>
    request<void>("/auth/change-password", json({ current_password, new_password })),

  listUsers: (params: {
    search?: string;
    status?: string;
    page?: number;
    page_size?: number;
  }) => {
    const query = new URLSearchParams();
    if (params.search) query.set("search", params.search);
    if (params.status) query.set("status", params.status);
    if (params.page) query.set("page", String(params.page));
    if (params.page_size) query.set("page_size", String(params.page_size));
    const suffix = query.toString();
    return request<UserList>(`/users${suffix ? `?${suffix}` : ""}`);
  },
  createUser: (body: {
    username: string;
    display_name: string;
    temporary_password: string;
    role_ids: string[];
  }) => request<User>("/users", json(body)),
  getUser: (id: string) => request<UserDetail>(`/users/${id}`),
  updateUser: (id: string, body: { display_name: string; expected_version: number }) =>
    request<User>(`/users/${id}`, {
      method: "PATCH",
      body: JSON.stringify(body),
    }),
  deactivateUser: (id: string) =>
    request<User>(`/users/${id}/deactivate`, { method: "POST" }),
  reactivateUser: (id: string, temporary_password: string) =>
    request<User>(`/users/${id}/reactivate`, json({ temporary_password })),
  resetPassword: (id: string, temporary_password: string) =>
    request<void>(`/users/${id}/reset-password`, json({ temporary_password })),
  unlockUser: (id: string) => request<User>(`/users/${id}/unlock`, { method: "POST" }),
  assignRoles: (id: string, role_ids: string[], reason?: string) =>
    request<User>(`/users/${id}/roles`, {
      method: "PUT",
      body: JSON.stringify({ role_ids, reason: reason || null }),
    }),
  listSessions: (id: string) => request<SessionInfo[]>(`/users/${id}/sessions`),
  revokeAllSessions: (id: string) =>
    request<void>(`/users/${id}/sessions`, { method: "DELETE" }),
  revokeSession: (id: string, sessionId: string) =>
    request<void>(`/users/${id}/sessions/${sessionId}`, { method: "DELETE" }),

  listSystemAdminGrants: (params: {
    status?: string;
    target_user_id?: string;
    page?: number;
    page_size?: number;
  }) => {
    const query = new URLSearchParams();
    if (params.status) query.set("status", params.status);
    if (params.target_user_id) query.set("target_user_id", params.target_user_id);
    if (params.page) query.set("page", String(params.page));
    if (params.page_size) query.set("page_size", String(params.page_size));
    const suffix = query.toString();
    return request<SystemAdminGrantList>(
      `/system-admin-grants${suffix ? `?${suffix}` : ""}`,
    );
  },
  createSystemAdminGrant: (body: { target_user_id: string; reason: string }) =>
    request<SystemAdminGrant>("/system-admin-grants", json(body)),
  getSystemAdminGrant: (id: string) =>
    request<SystemAdminGrant>(`/system-admin-grants/${id}`),
  approveSystemAdminGrant: (id: string, decision_reason?: string) =>
    request<SystemAdminGrant>(`/system-admin-grants/${id}/approve`, {
      method: "POST",
      body: JSON.stringify({ decision_reason: decision_reason || null }),
    }),
  rejectSystemAdminGrant: (id: string, decision_reason?: string) =>
    request<SystemAdminGrant>(`/system-admin-grants/${id}/reject`, {
      method: "POST",
      body: JSON.stringify({ decision_reason: decision_reason || null }),
    }),

  listRoles: () => request<{ items: Role[] }>("/roles"),
  createRole: (body: {
    code: string;
    name: string;
    description: string | null;
    permission_ids: string[];
  }) => request<RoleDetail>("/roles", json(body)),
  getRole: (id: string) => request<RoleDetail>(`/roles/${id}`),
  updateRole: (
    id: string,
    body: {
      name: string;
      description: string | null;
      permission_ids: string[];
      change_reason: string;
      expected_version: number;
    },
  ) =>
    request<RoleDetail>(`/roles/${id}`, {
      method: "PATCH",
      body: JSON.stringify(body),
    }),
  deactivateRole: (id: string, reason: string) =>
    request<RoleDetail>(`/roles/${id}/deactivate`, json({ reason })),
  deleteRole: (id: string) => request<void>(`/roles/${id}`, { method: "DELETE" }),

  listPermissions: () => request<{ items: Permission[] }>("/permissions"),
};
