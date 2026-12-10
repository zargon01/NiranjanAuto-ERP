import { useState, type FormEvent } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { Link, useParams } from "react-router-dom";
import { api, ApiError } from "../lib/api";
import { useAuth } from "../contexts/AuthContext";
import type { Role, SessionInfo, UserDetail as UserDetailType } from "../lib/types";
import {
  Alert,
  Badge,
  Button,
  Card,
  CardHeader,
  Checkbox,
  EmptyState,
  Field,
  Input,
  LinkButton,
  Spinner,
  formatDate,
} from "../components/ui";

function errorMessage(error: unknown, fallback: string): string {
  return error instanceof ApiError ? error.message : fallback;
}

function ProfileForm({
  user,
  canEdit,
  onSaved,
}: {
  user: UserDetailType;
  canEdit: boolean;
  onSaved: () => void;
}) {
  const { me, refresh } = useAuth();
  const [displayName, setDisplayName] = useState(user.display_name);
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    setSaving(true);
    try {
      await api.updateUser(user.id, {
        display_name: displayName.trim(),
        expected_version: user.version,
      });
      if (me?.id === user.id) {
        await refresh();
      }
      onSaved();
    } catch (err) {
      setError(errorMessage(err, "Unable to update the profile."));
    } finally {
      setSaving(false);
    }
  }

  return (
    <form className="space-y-4 p-5" onSubmit={submit}>
      {error && <Alert tone="error">{error}</Alert>}
      <Field label="Display name" htmlFor="display_name">
        <Input
          id="display_name"
          value={displayName}
          onChange={(event) => setDisplayName(event.target.value)}
          disabled={!canEdit}
        />
      </Field>
      <Field label="Username" htmlFor="username" hint="Usernames cannot be changed.">
        <Input id="username" value={user.username} disabled />
      </Field>
      {canEdit && (
        <div className="flex justify-end">
          <Button type="submit" loading={saving}>
            Save changes
          </Button>
        </div>
      )}
    </form>
  );
}

function RolesForm({
  user,
  roles,
  canEdit,
  onSaved,
}: {
  user: UserDetailType;
  roles: Role[];
  canEdit: boolean;
  onSaved: () => void;
}) {
  const [selected, setSelected] = useState<string[]>(user.roles.map((role) => role.id));
  const [reason, setReason] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  function toggle(roleId: string) {
    setSelected((current) =>
      current.includes(roleId)
        ? current.filter((id) => id !== roleId)
        : [...current, roleId],
    );
  }

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    setSaving(true);
    try {
      await api.assignRoles(user.id, selected, reason);
      onSaved();
    } catch (err) {
      setError(errorMessage(err, "Unable to update roles."));
    } finally {
      setSaving(false);
    }
  }

  return (
    <form className="space-y-4 p-5" onSubmit={submit}>
      {error && <Alert tone="error">{error}</Alert>}
      <div className="grid gap-2 sm:grid-cols-2">
        {roles.map((role) => {
          const isAdminRole = role.code === "ADMIN";
          return (
            <label
              key={role.id}
              className="flex items-start gap-3 rounded-lg border border-slate-200 p-3 hover:bg-slate-50"
            >
              <Checkbox
                checked={selected.includes(role.id)}
                disabled={!canEdit || isAdminRole}
                onChange={() => toggle(role.id)}
              />
              <span>
                <span className="block text-sm font-medium text-slate-900">
                  {role.name}
                </span>
                <span className="block text-xs text-slate-500">
                  {isAdminRole
                    ? "Granted through the system-admin grant flow"
                    : role.code}
                </span>
              </span>
            </label>
          );
        })}
      </div>
      {canEdit && (
        <>
          <Field
            label="Reason (optional)"
            htmlFor="role-reason"
            hint="Recorded for roles that carry business-approval permissions."
          >
            <Input
              id="role-reason"
              value={reason}
              onChange={(event) => setReason(event.target.value)}
              placeholder="e.g. Covering the production supervisor"
            />
          </Field>
          <div className="flex justify-end">
            <Button type="submit" loading={saving}>
              Save roles
            </Button>
          </div>
        </>
      )}
    </form>
  );
}

function PasswordPanel({
  user,
  canReset,
  canReactivate,
  onChanged,
}: {
  user: UserDetailType;
  canReset: boolean;
  canReactivate: boolean;
  onChanged: () => void;
}) {
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const isDeactivated = user.status === "DEACTIVATED";
  const allowed = isDeactivated ? canReactivate : canReset;
  if (!allowed) {
    return null;
  }

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    setMessage(null);
    setBusy(true);
    try {
      if (isDeactivated) {
        await api.reactivateUser(user.id, password);
        setMessage("Account reactivated. The user must set a new password at sign-in.");
      } else {
        await api.resetPassword(user.id, password);
        setMessage("Password reset. All of the user's sessions were revoked.");
      }
      setPassword("");
      onChanged();
    } catch (err) {
      setError(errorMessage(err, "Unable to update the password."));
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="space-y-3 border-t border-slate-200 p-5" onSubmit={submit}>
      <h3 className="text-sm font-semibold text-slate-900">
        {isDeactivated ? "Reactivate account" : "Reset password"}
      </h3>
      {error && <Alert tone="error">{error}</Alert>}
      {message && <Alert tone="success">{message}</Alert>}
      <Field
        label="Temporary password"
        htmlFor="temporary_password"
        hint="At least 8 characters. All sessions will be revoked."
      >
        <Input
          id="temporary_password"
          type="password"
          autoComplete="new-password"
          value={password}
          onChange={(event) => setPassword(event.target.value)}
        />
      </Field>
      <div className="flex justify-end">
        <Button type="submit" loading={busy} disabled={password.length < 8}>
          {isDeactivated ? "Reactivate" : "Reset password"}
        </Button>
      </div>
    </form>
  );
}

function SessionsPanel({
  sessions,
  loading,
  canRevoke,
  onRevokeAll,
  onRevokeOne,
}: {
  sessions: SessionInfo[];
  loading: boolean;
  canRevoke: boolean;
  onRevokeAll: () => void;
  onRevokeOne: (sessionId: string) => void;
}) {
  return (
    <Card className="mt-6">
      <CardHeader
        title="Active sessions"
        description="Devices currently signed in to this account."
        actions={
          canRevoke && sessions.length > 0 ? (
            <Button variant="danger" onClick={onRevokeAll}>
              Revoke all
            </Button>
          ) : undefined
        }
      />
      {loading ? (
        <div className="grid place-items-center py-8">
          <Spinner className="h-6 w-6 text-brand-600" />
        </div>
      ) : sessions.length === 0 ? (
        <EmptyState title="No active sessions" />
      ) : (
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-slate-200 text-sm">
            <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-4 py-3">Signed in</th>
                <th className="px-4 py-3">Last seen</th>
                <th className="px-4 py-3">Expires</th>
                <th className="px-4 py-3">IP address</th>
                <th className="px-4 py-3 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {sessions.map((session) => (
                <tr key={session.id}>
                  <td className="px-4 py-3">{formatDate(session.created_at)}</td>
                  <td className="px-4 py-3">{formatDate(session.last_seen_at)}</td>
                  <td className="px-4 py-3">{formatDate(session.expires_at)}</td>
                  <td className="px-4 py-3">{session.ip_address ?? "—"}</td>
                  <td className="px-4 py-3 text-right">
                    {canRevoke && (
                      <button
                        type="button"
                        className="text-sm font-medium text-red-600 hover:underline"
                        onClick={() => onRevokeOne(session.id)}
                      >
                        Revoke
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Card>
  );
}

export default function UserDetail() {
  const { id = "" } = useParams();
  const queryClient = useQueryClient();
  const { hasPermission } = useAuth();
  const [actionError, setActionError] = useState<string | null>(null);

  const userQuery = useQuery({
    queryKey: ["user", id],
    queryFn: () => api.getUser(id),
  });
  const rolesQuery = useQuery({
    queryKey: ["roles"],
    queryFn: () => api.listRoles(),
    enabled: hasPermission("identity.role.view"),
  });
  const sessionsQuery = useQuery({
    queryKey: ["sessions", id],
    queryFn: () => api.listSessions(id),
    enabled: hasPermission("identity.session.view"),
  });

  function refreshUser() {
    queryClient.invalidateQueries({ queryKey: ["user", id] });
    queryClient.invalidateQueries({ queryKey: ["users"] });
    queryClient.invalidateQueries({ queryKey: ["sessions", id] });
  }

  async function handleDeactivate() {
    if (!window.confirm("Deactivate this account? All sessions will be revoked.")) {
      return;
    }
    setActionError(null);
    try {
      await api.deactivateUser(id);
      refreshUser();
    } catch (err) {
      setActionError(errorMessage(err, "Unable to deactivate the account."));
    }
  }

  async function handleUnlock() {
    setActionError(null);
    try {
      await api.unlockUser(id);
      refreshUser();
    } catch (err) {
      setActionError(errorMessage(err, "Unable to unlock the account."));
    }
  }

  async function handleRevokeAll() {
    if (!window.confirm("Revoke all active sessions for this user?")) {
      return;
    }
    setActionError(null);
    try {
      await api.revokeAllSessions(id);
      refreshUser();
    } catch (err) {
      setActionError(errorMessage(err, "Unable to revoke sessions."));
    }
  }

  async function handleRevokeOne(sessionId: string) {
    setActionError(null);
    try {
      await api.revokeSession(id, sessionId);
      refreshUser();
    } catch (err) {
      setActionError(errorMessage(err, "Unable to revoke the session."));
    }
  }

  if (userQuery.isLoading) {
    return (
      <div className="grid place-items-center py-20">
        <Spinner className="h-8 w-8 text-brand-600" />
      </div>
    );
  }

  if (userQuery.isError || !userQuery.data) {
    return (
      <Card>
        <EmptyState
          title="User not found"
          description="The account may have been removed or you may not have access."
          action={
            <Link
              to="/admin/users"
              className="text-sm font-medium text-brand-700 hover:underline"
            >
              Back to users
            </Link>
          }
        />
      </Card>
    );
  }

  const user = userQuery.data;
  const canEdit = hasPermission("identity.user.update");
  const canAssignRoles = hasPermission("identity.user.assign_roles");
  const canDeactivate = hasPermission("identity.user.deactivate");
  const canUnlock = hasPermission("identity.user.unlock");
  const canRequestAdminGrant =
    hasPermission("identity.system_admin_grant.request") &&
    user.status === "ACTIVE" &&
    !user.roles.some((role) => role.code === "ADMIN");

  return (
    <div>
      <div className="mb-4 text-sm">
        <Link to="/admin/users" className="text-brand-700 hover:underline">
          ← Back to users
        </Link>
      </div>

      <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-slate-900">{user.display_name}</h1>
          <p className="text-sm text-slate-500">@{user.username}</p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <Badge tone={user.status === "ACTIVE" ? "success" : "neutral"}>
            {user.status === "ACTIVE" ? "Active" : "Deactivated"}
          </Badge>
          {user.must_change_password && (
            <Badge tone="warning">Password change pending</Badge>
          )}
          {user.locked_until && <Badge tone="danger">Locked</Badge>}
        </div>
      </div>

      {actionError && (
        <div className="mb-4">
          <Alert tone="error">{actionError}</Alert>
        </div>
      )}

      <div className="grid gap-4 lg:grid-cols-3">
        <Card className="lg:col-span-2">
          <CardHeader title="Profile" />
          <ProfileForm user={user} canEdit={canEdit} onSaved={refreshUser} />
          {user.status === "ACTIVE" && (
            <PasswordPanel
              user={user}
              canReset={hasPermission("identity.user.reset_password")}
              canReactivate={hasPermission("identity.user.reactivate")}
              onChanged={refreshUser}
            />
          )}
          {user.status === "DEACTIVATED" && (
            <PasswordPanel
              user={user}
              canReset={false}
              canReactivate={hasPermission("identity.user.reactivate")}
              onChanged={refreshUser}
            />
          )}
          <div className="flex flex-wrap gap-2 border-t border-slate-200 p-5">
            {canUnlock && user.locked_until && (
              <Button variant="secondary" onClick={handleUnlock}>
                Unlock account
              </Button>
            )}
            {canDeactivate && user.status === "ACTIVE" && (
              <Button variant="danger" onClick={handleDeactivate}>
                Deactivate account
              </Button>
            )}
          </div>
        </Card>

        <Card>
          <CardHeader title="Account details" />
          <dl className="space-y-3 p-5 text-sm">
            <div>
              <dt className="text-slate-500">Created</dt>
              <dd className="font-medium text-slate-900">
                {formatDate(user.created_at)}
              </dd>
            </div>
            <div>
              <dt className="text-slate-500">Last sign-in</dt>
              <dd className="font-medium text-slate-900">
                {formatDate(user.last_login_at)}
              </dd>
            </div>
            <div>
              <dt className="text-slate-500">Failed sign-in attempts</dt>
              <dd className="font-medium text-slate-900">{user.failed_login_count}</dd>
            </div>
            {user.locked_until && (
              <div>
                <dt className="text-slate-500">Locked until</dt>
                <dd className="font-medium text-slate-900">
                  {formatDate(user.locked_until)}
                </dd>
              </div>
            )}
            {user.deactivated_at && (
              <div>
                <dt className="text-slate-500">Deactivated</dt>
                <dd className="font-medium text-slate-900">
                  {formatDate(user.deactivated_at)}
                </dd>
              </div>
            )}
          </dl>
        </Card>
      </div>

      <Card className="mt-6">
        <CardHeader title="Roles" description="Roles determine what this user can do." />
        {rolesQuery.isLoading ? (
          <div className="grid place-items-center py-8">
            <Spinner className="h-6 w-6 text-brand-600" />
          </div>
        ) : (
          <RolesForm
            key={`${user.id}-${user.version}`}
            user={user}
            roles={rolesQuery.data?.items ?? []}
            canEdit={canAssignRoles}
            onSaved={refreshUser}
          />
        )}
        {canRequestAdminGrant && (
          <div className="flex flex-wrap items-center justify-between gap-3 border-t border-slate-200 p-5">
            <p className="text-sm text-slate-600">
              Admin access requires a request that a different active Admin approves.
            </p>
            <LinkButton
              to={`/admin/system-admin-grants?target=${user.id}`}
              variant="secondary"
            >
              Request Admin access
            </LinkButton>
          </div>
        )}
      </Card>

      {hasPermission("identity.session.view") && (
        <SessionsPanel
          sessions={sessionsQuery.data ?? []}
          loading={sessionsQuery.isLoading}
          canRevoke={hasPermission("identity.session.revoke")}
          onRevokeAll={handleRevokeAll}
          onRevokeOne={handleRevokeOne}
        />
      )}
    </div>
  );
}
