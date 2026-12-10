import { useEffect, useMemo, useState, type FormEvent } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useSearchParams } from "react-router-dom";
import { api, ApiError } from "../lib/api";
import { useAuth } from "../contexts/AuthContext";
import type { SystemAdminGrant } from "../lib/types";
import {
  Alert,
  Badge,
  Button,
  Card,
  CardHeader,
  EmptyState,
  Field,
  PageHeader,
  Select,
  Spinner,
  Textarea,
  cn,
  formatDate,
} from "../components/ui";

type StatusFilter = "PENDING" | "APPROVED" | "REJECTED" | "ALL";

const TABS: Array<{ value: StatusFilter; label: string }> = [
  { value: "PENDING", label: "Pending" },
  { value: "APPROVED", label: "Approved" },
  { value: "REJECTED", label: "Rejected" },
  { value: "ALL", label: "All" },
];

const STATUS_TONES: Record<string, "warning" | "success" | "danger" | "neutral"> = {
  PENDING: "warning",
  APPROVED: "success",
  REJECTED: "danger",
};

function statusLabel(status: string): string {
  return status.charAt(0) + status.slice(1).toLowerCase();
}

function errorMessage(error: unknown, fallback: string): string {
  if (error instanceof ApiError) {
    switch (error.code) {
      case "SECOND_ADMIN_REQUIRED":
        return "A second active Admin is required. Another active Admin must exist before this grant can be approved.";
      case "SELF_DECISION_FORBIDDEN":
        return "You cannot decide a grant request you created.";
      case "BENEFICIARY_DECISION_FORBIDDEN":
        return "You cannot decide your own Admin grant.";
      case "GRANT_REQUEST_NOT_PENDING":
        return "That request has already been decided. Refresh to see the current state.";
      case "TARGET_INACTIVE":
        return "The target account is no longer active, so Admin access cannot be granted.";
      case "TARGET_ALREADY_ADMIN":
        return "That account already has Admin access.";
      case "GRANT_REQUEST_PENDING":
        return "There is already a pending Admin access request for that account.";
      default:
        return error.message;
    }
  }
  return fallback;
}

function NewRequestPanel({
  canRequest,
  preselectedId,
  onCreated,
}: {
  canRequest: boolean;
  preselectedId: string | null;
  onCreated: (request: SystemAdminGrant) => void;
}) {
  const queryClient = useQueryClient();
  const [targetId, setTargetId] = useState(preselectedId ?? "");
  const [reason, setReason] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const usersQuery = useQuery({
    queryKey: ["users", "grant-targets"],
    queryFn: () => api.listUsers({ status: "ACTIVE", page_size: 100 }),
    enabled: canRequest,
  });

  useEffect(() => {
    if (preselectedId) setTargetId(preselectedId);
  }, [preselectedId]);

  if (!canRequest) return null;

  const candidates = (usersQuery.data?.items ?? []).filter(
    (user) => !user.roles.some((role) => role.code === "ADMIN"),
  );
  const selected = usersQuery.data?.items.find((user) => user.id === targetId);
  const selectedIsAdmin = selected?.roles.some((role) => role.code === "ADMIN");

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    if (!targetId) {
      setError("Choose an active account.");
      return;
    }
    if (!reason.trim()) {
      setError("A reason is required.");
      return;
    }
    setBusy(true);
    try {
      const created = await api.createSystemAdminGrant({
        target_user_id: targetId,
        reason: reason.trim(),
      });
      setReason("");
      await queryClient.invalidateQueries({ queryKey: ["system-admin-grants"] });
      onCreated(created);
    } catch (err) {
      setError(errorMessage(err, "Unable to create the request."));
    } finally {
      setBusy(false);
    }
  }

  return (
    <Card className="mb-6">
      <CardHeader
        title="Request Admin access"
        description="A different active Admin must approve the request before the role is applied."
      />
      <form className="space-y-4 p-5" onSubmit={submit}>
        {error && <Alert tone="error">{error}</Alert>}
        <div className="grid gap-4 md:grid-cols-2">
          <Field
            label="Account"
            htmlFor="grant-target"
            hint="Only active accounts without Admin access can be selected."
          >
            <Select
              id="grant-target"
              value={targetId}
              onChange={(event) => setTargetId(event.target.value)}
              disabled={usersQuery.isLoading}
            >
              <option value="">Select an active account…</option>
              {candidates.map((user) => (
                <option key={user.id} value={user.id}>
                  {user.display_name} (@{user.username})
                </option>
              ))}
            </Select>
          </Field>
          <Field
            label="Reason"
            htmlFor="grant-reason"
            hint="Recorded with the request and the decision trace."
          >
            <Textarea
              id="grant-reason"
              rows={2}
              value={reason}
              onChange={(event) => setReason(event.target.value)}
              placeholder="e.g. Covering the system administrator while they are on leave"
            />
          </Field>
        </div>
        {selected && (
          <p className="text-xs text-slate-500">
            {selectedIsAdmin
              ? "This account already has Admin access."
              : `Current roles: ${
                  selected.roles.map((role) => role.name).join(", ") || "None"
                }`}
          </p>
        )}
        <div className="flex justify-end">
          <Button type="submit" loading={busy} disabled={!targetId || !reason.trim()}>
            Submit request
          </Button>
        </div>
      </form>
    </Card>
  );
}

function RequestDetail({
  request,
  canApprove,
  currentUserId,
  onDecided,
}: {
  request: SystemAdminGrant;
  canApprove: boolean;
  currentUserId: string | undefined;
  onDecided: (request: SystemAdminGrant) => void;
}) {
  const queryClient = useQueryClient();
  const [decisionReason, setDecisionReason] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);
  const [busy, setBusy] = useState<"approve" | "reject" | null>(null);

  useEffect(() => {
    setDecisionReason("");
    setError(null);
    setSuccess(null);
  }, [request.id]);

  const isRequester = currentUserId === request.requested_by.id;
  const isBeneficiary = currentUserId === request.target_user.id;
  const blockedReason = isRequester
    ? "You cannot decide a request you created."
    : isBeneficiary
      ? "You cannot decide your own grant."
      : null;

  async function decide(decision: "approve" | "reject") {
    setError(null);
    setSuccess(null);
    setBusy(decision);
    try {
      const updated =
        decision === "approve"
          ? await api.approveSystemAdminGrant(request.id, decisionReason)
          : await api.rejectSystemAdminGrant(request.id, decisionReason);
      await queryClient.invalidateQueries({ queryKey: ["system-admin-grants"] });
      await queryClient.invalidateQueries({ queryKey: ["user", request.target_user.id] });
      await queryClient.invalidateQueries({ queryKey: ["users"] });
      setSuccess(
        decision === "approve"
          ? "Approved. The account gains Admin access on its next request."
          : "Rejected. The account's permissions are unchanged.",
      );
      onDecided(updated);
    } catch (err) {
      setError(errorMessage(err, "Unable to record the decision."));
    } finally {
      setBusy(null);
    }
  }

  return (
    <Card>
      <CardHeader
        title={`Request for @${request.target_user.username}`}
        description={`${request.requested_role} role · ${statusLabel(request.status.toLowerCase())}`}
        actions={
          <Badge tone={STATUS_TONES[request.status] ?? "neutral"}>
            {statusLabel(request.status)}
          </Badge>
        }
      />
      <div className="space-y-5 p-5">
        {error && <Alert tone="error">{error}</Alert>}
        {success && <Alert tone="success">{success}</Alert>}

        <dl className="grid gap-4 text-sm sm:grid-cols-2">
          <div>
            <dt className="text-slate-500">Account</dt>
            <dd className="font-medium text-slate-900">
              {request.target_user.display_name}{" "}
              <span className="font-normal text-slate-500">
                (@{request.target_user.username})
              </span>
            </dd>
          </div>
          <div>
            <dt className="text-slate-500">Requested role</dt>
            <dd className="font-medium text-slate-900">{request.requested_role}</dd>
          </div>
          <div>
            <dt className="text-slate-500">Requested by</dt>
            <dd className="font-medium text-slate-900">
              {request.requested_by.display_name} (@{request.requested_by.username})
            </dd>
          </div>
          <div>
            <dt className="text-slate-500">Requested at</dt>
            <dd className="font-medium text-slate-900">
              {formatDate(request.requested_at)}
            </dd>
          </div>
        </dl>

        <div>
          <h3 className="text-sm font-semibold text-slate-900">Reason</h3>
          <p className="mt-1 whitespace-pre-wrap text-sm text-slate-600">
            {request.reason}
          </p>
        </div>

        {request.status !== "PENDING" && (
          <div className="rounded-lg border border-slate-200 bg-slate-50 p-4">
            <h3 className="text-sm font-semibold text-slate-900">Decision</h3>
            <dl className="mt-2 grid gap-3 text-sm sm:grid-cols-2">
              <div>
                <dt className="text-slate-500">Decided by</dt>
                <dd className="font-medium text-slate-900">
                  {request.decided_by
                    ? `${request.decided_by.display_name} (@${request.decided_by.username})`
                    : "—"}
                </dd>
              </div>
              <div>
                <dt className="text-slate-500">Decided at</dt>
                <dd className="font-medium text-slate-900">
                  {formatDate(request.decided_at)}
                </dd>
              </div>
              {request.decision_reason && (
                <div className="sm:col-span-2">
                  <dt className="text-slate-500">Decision note</dt>
                  <dd className="whitespace-pre-wrap font-medium text-slate-900">
                    {request.decision_reason}
                  </dd>
                </div>
              )}
            </dl>
          </div>
        )}

        {request.status === "APPROVED" && (
          <div className="rounded-lg border border-emerald-200 bg-emerald-50 p-4">
            <h3 className="text-sm font-semibold text-emerald-900">
              Applied role version
            </h3>
            <p className="mt-1 text-sm text-emerald-800">
              Admin role version {request.applied_role_version ?? "—"} ·{" "}
              {request.applied_permissions.length} permissions granted
            </p>
            {request.applied_permissions.length > 0 && (
              <details className="mt-2">
                <summary className="cursor-pointer text-sm font-medium text-emerald-900">
                  View granted permission keys
                </summary>
                <ul className="mt-2 grid gap-1 font-mono text-xs text-emerald-900 sm:grid-cols-2">
                  {request.applied_permissions.map((permission) => (
                    <li key={permission.permission_id}>{permission.key}</li>
                  ))}
                </ul>
              </details>
            )}
          </div>
        )}

        {request.status === "PENDING" && canApprove && (
          <div className="border-t border-slate-200 pt-5">
            <h3 className="text-sm font-semibold text-slate-900">Decision</h3>
            {blockedReason ? (
              <p className="mt-2 text-sm text-slate-600">{blockedReason}</p>
            ) : (
              <div className="mt-3 space-y-3">
                <Field
                  label="Decision note (optional)"
                  htmlFor="decision-reason"
                  hint="Recorded on the request for traceability."
                >
                  <Textarea
                    id="decision-reason"
                    rows={2}
                    value={decisionReason}
                    onChange={(event) => setDecisionReason(event.target.value)}
                    placeholder="e.g. Confirmed with the operations manager"
                  />
                </Field>
                <div className="flex flex-wrap justify-end gap-2">
                  <Button
                    variant="danger"
                    type="button"
                    loading={busy === "reject"}
                    onClick={() => decide("reject")}
                  >
                    Reject
                  </Button>
                  <Button
                    type="button"
                    loading={busy === "approve"}
                    onClick={() => decide("approve")}
                  >
                    Approve Admin access
                  </Button>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </Card>
  );
}

export default function SystemAdminGrants() {
  const { me, hasPermission, hasAnyPermission } = useAuth();
  const [searchParams] = useSearchParams();
  const preselectedTarget = searchParams.get("target");
  const [statusFilter, setStatusFilter] = useState<StatusFilter>("PENDING");
  const [selectedId, setSelectedId] = useState<string | null>(null);

  const canRequest = hasPermission("identity.system_admin_grant.request");
  const canApprove = hasPermission("identity.system_admin_grant.approve");
  const canRead = hasAnyPermission([
    "identity.system_admin_grant.request",
    "identity.system_admin_grant.approve",
  ]);

  const listQuery = useQuery({
    queryKey: ["system-admin-grants", statusFilter],
    queryFn: () =>
      api.listSystemAdminGrants({
        status: statusFilter === "ALL" ? undefined : statusFilter,
        page_size: 100,
      }),
    enabled: canRead,
  });

  const items = useMemo(() => listQuery.data?.items ?? [], [listQuery.data]);

  useEffect(() => {
    if (items.length === 0) {
      setSelectedId(null);
      return;
    }
    setSelectedId((current) =>
      current && items.some((item) => item.id === current) ? current : items[0].id,
    );
  }, [items]);

  const selected = items.find((item) => item.id === selectedId) ?? null;

  function handleCreated(request: SystemAdminGrant) {
    setStatusFilter("PENDING");
    setSelectedId(request.id);
  }

  function handleDecided(request: SystemAdminGrant) {
    setStatusFilter(request.status);
    setSelectedId(request.id);
  }

  return (
    <div>
      <PageHeader
        title="Admin grants"
        description="Admin access requires a request, a mandatory reason and approval by a different active Admin."
      />

      <NewRequestPanel
        canRequest={canRequest}
        preselectedId={preselectedTarget}
        onCreated={handleCreated}
      />

      <div className="mb-4 flex flex-wrap gap-2">
        {TABS.map((tab) => (
          <button
            key={tab.value}
            type="button"
            aria-pressed={statusFilter === tab.value}
            onClick={() => setStatusFilter(tab.value)}
            className={cn(
              "rounded-full px-4 py-1.5 text-sm font-medium transition",
              statusFilter === tab.value
                ? "bg-brand-600 text-white"
                : "bg-white text-slate-600 ring-1 ring-slate-200 hover:bg-slate-50",
            )}
          >
            {tab.label}
          </button>
        ))}
      </div>

      <div className="grid gap-6 xl:grid-cols-2">
        <Card className="self-start">
          <CardHeader
            title="Requests"
            description={
              listQuery.data
                ? `${listQuery.data.total} ${
                    statusFilter === "ALL" ? "total" : statusFilter.toLowerCase()
                  } request${listQuery.data.total === 1 ? "" : "s"}`
                : "Loading requests"
            }
          />
          {listQuery.isLoading ? (
            <div className="grid place-items-center py-16">
              <Spinner className="h-7 w-7 text-brand-600" />
            </div>
          ) : listQuery.isError ? (
            <EmptyState
              title="Could not load requests"
              description="Please refresh and try again."
            />
          ) : items.length === 0 ? (
            <EmptyState
              title="No requests"
              description={
                canRequest
                  ? "Submit a request above to get started."
                  : "There are no requests in this view."
              }
            />
          ) : (
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-slate-200 text-sm">
                <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">
                  <tr>
                    <th className="px-4 py-3">Account</th>
                    <th className="px-4 py-3">Requested by</th>
                    <th className="px-4 py-3">Requested</th>
                    <th className="px-4 py-3">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {items.map((item) => (
                    <tr
                      key={item.id}
                      onClick={() => setSelectedId(item.id)}
                      className={cn(
                        "cursor-pointer hover:bg-slate-50",
                        selectedId === item.id && "bg-brand-50/60",
                      )}
                    >
                      <td className="px-4 py-3">
                        <span className="block font-medium text-slate-900">
                          {item.target_user.display_name}
                        </span>
                        <span className="block text-xs text-slate-500">
                          @{item.target_user.username}
                        </span>
                      </td>
                      <td className="px-4 py-3 text-slate-600">
                        @{item.requested_by.username}
                      </td>
                      <td className="px-4 py-3 text-slate-600">
                        {formatDate(item.requested_at)}
                      </td>
                      <td className="px-4 py-3">
                        <Badge tone={STATUS_TONES[item.status] ?? "neutral"}>
                          {statusLabel(item.status)}
                        </Badge>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </Card>

        <div className="xl:sticky xl:top-24 xl:self-start">
          {selected ? (
            <RequestDetail
              request={selected}
              canApprove={canApprove}
              currentUserId={me?.id}
              onDecided={handleDecided}
            />
          ) : (
            <Card>
              <EmptyState
                title="Select a request"
                description="Choose a request from the list to review its reason and decision trace."
              />
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
