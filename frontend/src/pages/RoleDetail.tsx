import { useState, type FormEvent } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api, ApiError } from "../lib/api";
import { useAuth } from "../contexts/AuthContext";
import { PermissionMatrix } from "../components/PermissionMatrix";
import type { Permission, RoleDetail as RoleDetailType } from "../lib/types";
import {
  Alert,
  Badge,
  Button,
  Card,
  CardHeader,
  EmptyState,
  Field,
  Input,
  Spinner,
  Textarea,
} from "../components/ui";

function errorMessage(error: unknown, fallback: string): string {
  return error instanceof ApiError ? error.message : fallback;
}

function RoleEditor({
  role,
  permissions,
  canEdit,
  onSaved,
}: {
  role: RoleDetailType;
  permissions: Permission[];
  canEdit: boolean;
  onSaved: () => void;
}) {
  const [name, setName] = useState(role.name);
  const [description, setDescription] = useState(role.description ?? "");
  const [selected, setSelected] = useState<string[]>(
    role.permissions.map((permission) => permission.id),
  );
  const [changeReason, setChangeReason] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  function toggle(permissionId: string) {
    setSelected((current) =>
      current.includes(permissionId)
        ? current.filter((id) => id !== permissionId)
        : [...current, permissionId],
    );
  }

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    setSaving(true);
    try {
      await api.updateRole(role.id, {
        name,
        description: description.trim() || null,
        permission_ids: selected,
        change_reason: changeReason,
        expected_version: role.version,
      });
      setChangeReason("");
      onSaved();
    } catch (err) {
      setError(errorMessage(err, "Unable to save the role."));
    } finally {
      setSaving(false);
    }
  }

  if (!canEdit) {
    return (
      <div className="space-y-4 p-5">
        <dl className="grid gap-3 text-sm sm:grid-cols-2">
          <div>
            <dt className="text-slate-500">Name</dt>
            <dd className="font-medium text-slate-900">{role.name}</dd>
          </div>
          <div>
            <dt className="text-slate-500">Description</dt>
            <dd className="text-slate-900">{role.description || "—"}</dd>
          </div>
        </dl>
        <div>
          <h3 className="mb-2 text-sm font-semibold text-slate-900">Permissions</h3>
          <PermissionMatrix
            permissions={permissions}
            selected={role.permissions.map((permission) => permission.id)}
            onToggle={() => undefined}
            disabled
          />
        </div>
      </div>
    );
  }

  return (
    <form className="space-y-5 p-5" onSubmit={submit}>
      {error && <Alert tone="error">{error}</Alert>}
      <div className="grid gap-4 sm:grid-cols-2">
        <Field label="Role name" htmlFor="name">
          <Input
            id="name"
            value={name}
            onChange={(event) => setName(event.target.value)}
          />
        </Field>
        <Field label="Description" htmlFor="description">
          <Textarea
            id="description"
            rows={2}
            value={description}
            onChange={(event) => setDescription(event.target.value)}
          />
        </Field>
      </div>

      <div>
        <h3 className="mb-3 text-sm font-semibold text-slate-900">Permissions</h3>
        <PermissionMatrix
          permissions={permissions}
          selected={selected}
          onToggle={toggle}
        />
      </div>

      <Field
        label="Reason for change"
        htmlFor="change_reason"
        hint="Required. Each save creates a new immutable role version."
      >
        <Input
          id="change_reason"
          value={changeReason}
          onChange={(event) => setChangeReason(event.target.value)}
          placeholder="e.g. Add store approval permission"
        />
      </Field>

      <div className="flex justify-end">
        <Button type="submit" loading={saving} disabled={!changeReason.trim()}>
          Save as new version
        </Button>
      </div>
    </form>
  );
}

export default function RoleDetail() {
  const { id = "" } = useParams();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const { hasPermission } = useAuth();
  const [actionError, setActionError] = useState<string | null>(null);

  const roleQuery = useQuery({
    queryKey: ["role", id],
    queryFn: () => api.getRole(id),
  });
  const permissionsQuery = useQuery({
    queryKey: ["permissions"],
    queryFn: () => api.listPermissions(),
  });

  function refresh() {
    queryClient.invalidateQueries({ queryKey: ["role", id] });
    queryClient.invalidateQueries({ queryKey: ["roles"] });
  }

  async function handleDeactivate() {
    const reason = window.prompt("Reason for deactivating this role:");
    if (!reason) return;
    setActionError(null);
    try {
      await api.deactivateRole(id, reason);
      refresh();
    } catch (err) {
      setActionError(errorMessage(err, "Unable to deactivate the role."));
    }
  }

  async function handleDelete() {
    if (!window.confirm("Delete this role permanently? This cannot be undone.")) {
      return;
    }
    setActionError(null);
    try {
      await api.deleteRole(id);
      await queryClient.invalidateQueries({ queryKey: ["roles"] });
      navigate("/admin/roles");
    } catch (err) {
      setActionError(errorMessage(err, "Unable to delete the role."));
    }
  }

  if (roleQuery.isLoading || permissionsQuery.isLoading) {
    return (
      <div className="grid place-items-center py-20">
        <Spinner className="h-8 w-8 text-brand-600" />
      </div>
    );
  }

  if (roleQuery.isError || !roleQuery.data) {
    return (
      <Card>
        <EmptyState
          title="Role not found"
          description="The role may have been removed or you may not have access."
          action={
            <Link
              to="/admin/roles"
              className="text-sm font-medium text-brand-700 hover:underline"
            >
              Back to roles
            </Link>
          }
        />
      </Card>
    );
  }

  const role = roleQuery.data;
  const canManage = hasPermission("identity.role.manage_permissions");
  const isAdminRole = role.code === "ADMIN";
  const canEdit = canManage && !isAdminRole && role.status === "ACTIVE";

  return (
    <div>
      <div className="mb-4 text-sm">
        <Link to="/admin/roles" className="text-brand-700 hover:underline">
          ← Back to roles
        </Link>
      </div>

      <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-slate-900">{role.name}</h1>
          <p className="font-mono text-sm text-slate-500">{role.code}</p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <Badge tone={role.kind === "BUILT_IN" ? "neutral" : "brand"}>
            {role.kind === "BUILT_IN" ? "Built-in" : "Custom"}
          </Badge>
          <Badge tone={role.status === "ACTIVE" ? "success" : "neutral"}>
            {role.status === "ACTIVE" ? "Active" : "Deactivated"}
          </Badge>
          <Badge tone="neutral">Version {role.current_version_number}</Badge>
        </div>
      </div>

      {actionError && (
        <div className="mb-4">
          <Alert tone="error">{actionError}</Alert>
        </div>
      )}

      {isAdminRole && (
        <div className="mb-4">
          <Alert tone="info">
            The built-in Admin role is protected. Its permissions are managed by the
            system and cannot be edited here.
          </Alert>
        </div>
      )}

      <Card>
        <CardHeader
          title="Role definition"
          description="Permission changes create a new immutable version."
        />
        <RoleEditor
          key={`${role.id}-${role.version}`}
          role={role}
          permissions={permissionsQuery.data?.items ?? []}
          canEdit={canEdit}
          onSaved={refresh}
        />
        {role.kind === "CUSTOM" && (
          <div className="flex flex-wrap gap-2 border-t border-slate-200 p-5">
            {role.status === "ACTIVE" && hasPermission("identity.role.deactivate") && (
              <Button variant="secondary" onClick={handleDeactivate}>
                Deactivate role
              </Button>
            )}
            {hasPermission("identity.role.delete") && (
              <Button variant="danger" onClick={handleDelete}>
                Delete role
              </Button>
            )}
          </div>
        )}
      </Card>
    </div>
  );
}
