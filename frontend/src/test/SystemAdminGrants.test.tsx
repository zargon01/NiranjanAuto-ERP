import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import SystemAdminGrants from "../pages/SystemAdminGrants";
import type { Me, SystemAdminGrant } from "../lib/types";

const { api, auth } = vi.hoisted(() => ({
  api: {
    listSystemAdminGrants: vi.fn(),
    createSystemAdminGrant: vi.fn(),
    approveSystemAdminGrant: vi.fn(),
    rejectSystemAdminGrant: vi.fn(),
    listUsers: vi.fn(),
  },
  auth: {
    me: { current: null as Me | null },
    permissions: { current: [] as string[] },
  },
}));

vi.mock("../lib/api", () => ({
  api,
  ApiError: class ApiError extends Error {
    status: number;
    code: string;
    constructor(status: number, code: string, message: string) {
      super(message);
      this.status = status;
      this.code = code;
    }
  },
  ensureCsrf: vi.fn(),
}));

vi.mock("../contexts/AuthContext", () => ({
  useAuth: () => ({
    me: auth.me.current,
    loading: false,
    hasPermission: (key: string) => auth.permissions.current.includes(key),
    hasAnyPermission: (keys: string[]) =>
      keys.some((key) => auth.permissions.current.includes(key)),
  }),
}));

const REQUEST_PERMISSION = "identity.system_admin_grant.request";
const APPROVE_PERMISSION = "identity.system_admin_grant.approve";

function makeMe(id: string, username: string, permissions: string[]): Me {
  return {
    id,
    username,
    display_name: username,
    status: "ACTIVE",
    must_change_password: false,
    roles: [],
    permissions,
  };
}

function makeRequest(overrides: Partial<SystemAdminGrant> = {}): SystemAdminGrant {
  return {
    id: "req-1",
    request_type: "USER_ROLE",
    status: "PENDING",
    target_user: {
      id: "user-target",
      username: "manager1",
      display_name: "Manager One",
      status: "ACTIVE",
    },
    requested_by: {
      id: "user-requester",
      username: "admin",
      display_name: "Admin",
      status: "ACTIVE",
    },
    reason: "Covering the administrator while on leave",
    requested_at: "2026-12-05T09:00:00Z",
    decided_by: null,
    decided_at: null,
    decision_reason: null,
    requested_role: "ADMIN",
    applied_role_version: null,
    applied_permissions: [],
    ...overrides,
  };
}

function renderPage() {
  const client = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });
  return render(
    <QueryClientProvider client={client}>
      <MemoryRouter>
        <SystemAdminGrants />
      </MemoryRouter>
    </QueryClientProvider>,
  );
}

describe("SystemAdminGrants", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    auth.me.current = makeMe("user-approver", "admin2", [
      REQUEST_PERMISSION,
      APPROVE_PERMISSION,
    ]);
    auth.permissions.current = [REQUEST_PERMISSION, APPROVE_PERMISSION];
    api.listUsers.mockResolvedValue({ items: [], total: 0, page: 1, page_size: 100 });
    api.approveSystemAdminGrant.mockResolvedValue(makeRequest({ status: "APPROVED" }));
    api.rejectSystemAdminGrant.mockResolvedValue(makeRequest({ status: "REJECTED" }));
  });

  it("hides the request form when only approval permission is held", async () => {
    auth.me.current = makeMe("user-reviewer", "reviewer1", [APPROVE_PERMISSION]);
    auth.permissions.current = [APPROVE_PERMISSION];
    api.listSystemAdminGrants.mockResolvedValue({
      items: [makeRequest()],
      total: 1,
      page: 1,
      page_size: 100,
    });

    renderPage();

    expect(
      await screen.findByText("Covering the administrator while on leave"),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: "Request Admin access" }),
    ).not.toBeInTheDocument();
  });

  it("prevents the requester from deciding their own request", async () => {
    auth.me.current = makeMe("user-requester", "admin", [
      REQUEST_PERMISSION,
      APPROVE_PERMISSION,
    ]);
    auth.permissions.current = [REQUEST_PERMISSION, APPROVE_PERMISSION];
    api.listSystemAdminGrants.mockResolvedValue({
      items: [makeRequest()],
      total: 1,
      page: 1,
      page_size: 100,
    });

    renderPage();

    expect(
      await screen.findByText("You cannot decide a request you created."),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Approve Admin access" }),
    ).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "Reject" })).not.toBeInTheDocument();
  });

  it("prevents the beneficiary from deciding their own grant", async () => {
    auth.me.current = makeMe("user-target", "manager1", [
      REQUEST_PERMISSION,
      APPROVE_PERMISSION,
    ]);
    auth.permissions.current = [REQUEST_PERMISSION, APPROVE_PERMISSION];
    api.listSystemAdminGrants.mockResolvedValue({
      items: [makeRequest()],
      total: 1,
      page: 1,
      page_size: 100,
    });

    renderPage();

    expect(
      await screen.findByText("You cannot decide your own grant."),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Approve Admin access" }),
    ).not.toBeInTheDocument();
  });

  it("lets a different admin approve and shows the applied version", async () => {
    auth.me.current = makeMe("user-approver", "admin2", [
      REQUEST_PERMISSION,
      APPROVE_PERMISSION,
    ]);
    auth.permissions.current = [REQUEST_PERMISSION, APPROVE_PERMISSION];
    const approved = makeRequest({
      status: "APPROVED",
      decided_by: {
        id: "user-approver",
        username: "admin2",
        display_name: "Admin Two",
        status: "ACTIVE",
      },
      decided_at: "2026-12-05T10:00:00Z",
      applied_role_version: 1,
      applied_permissions: [
        { permission_id: "perm-1", key: "identity.system_admin_grant.request" },
      ],
    });
    // The first fetch is the pending list; refetches after the decision return
    // the approved request, matching what the real API would return.
    api.listSystemAdminGrants
      .mockResolvedValueOnce({
        items: [makeRequest()],
        total: 1,
        page: 1,
        page_size: 100,
      })
      .mockResolvedValue({
        items: [approved],
        total: 1,
        page: 1,
        page_size: 100,
      });
    api.approveSystemAdminGrant.mockResolvedValue(approved);

    renderPage();

    await userEvent.click(
      await screen.findByRole("button", { name: "Approve Admin access" }),
    );

    await waitFor(() => {
      expect(api.approveSystemAdminGrant).toHaveBeenCalledWith("req-1", "");
    });
    expect(await screen.findByText(/Admin role version 1/)).toBeInTheDocument();
    expect(screen.getByText(/1 permissions granted/)).toBeInTheDocument();
  });

  it("shows the read-only decision trace for a rejected request", async () => {
    auth.me.current = makeMe("user-reviewer", "reviewer1", [APPROVE_PERMISSION]);
    auth.permissions.current = [APPROVE_PERMISSION];
    api.listSystemAdminGrants.mockResolvedValue({
      items: [
        makeRequest({
          status: "REJECTED",
          decided_by: {
            id: "user-approver",
            username: "admin2",
            display_name: "Admin Two",
            status: "ACTIVE",
          },
          decided_at: "2026-12-05T10:00:00Z",
          decision_reason: "Not required",
        }),
      ],
      total: 1,
      page: 1,
      page_size: 100,
    });

    renderPage();

    expect(await screen.findByText("Not required")).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Approve Admin access" }),
    ).not.toBeInTheDocument();
  });
});
