import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import { useAuth } from "../contexts/AuthContext";
import {
  Badge,
  Card,
  EmptyState,
  LinkButton,
  PageHeader,
  Spinner,
} from "../components/ui";

export default function Roles() {
  const { hasPermission } = useAuth();
  const query = useQuery({ queryKey: ["roles"], queryFn: () => api.listRoles() });

  return (
    <div>
      <PageHeader
        title="Roles"
        description="Built-in and custom roles, with versioned permission sets."
        actions={
          hasPermission("identity.role.create") ? (
            <LinkButton to="/admin/roles/new">Create role</LinkButton>
          ) : undefined
        }
      />

      <Card>
        {query.isLoading ? (
          <div className="grid place-items-center py-16">
            <Spinner className="h-7 w-7 text-brand-600" />
          </div>
        ) : query.isError ? (
          <EmptyState
            title="Could not load roles"
            description="Please refresh and try again."
          />
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-slate-200 text-sm">
              <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">
                <tr>
                  <th className="px-4 py-3">Role</th>
                  <th className="px-4 py-3">Code</th>
                  <th className="px-4 py-3">Type</th>
                  <th className="px-4 py-3">Permissions</th>
                  <th className="px-4 py-3">Version</th>
                  <th className="px-4 py-3">Status</th>
                  <th className="px-4 py-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {query.data?.items.map((role) => (
                  <tr key={role.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3 font-medium text-slate-900">
                      <Link
                        to={`/admin/roles/${role.id}`}
                        className="hover:text-brand-700 hover:underline"
                      >
                        {role.name}
                      </Link>
                    </td>
                    <td className="px-4 py-3 font-mono text-xs text-slate-600">
                      {role.code}
                    </td>
                    <td className="px-4 py-3">
                      <Badge tone={role.kind === "BUILT_IN" ? "neutral" : "brand"}>
                        {role.kind === "BUILT_IN" ? "Built-in" : "Custom"}
                      </Badge>
                    </td>
                    <td className="px-4 py-3 text-slate-600">{role.permission_count}</td>
                    <td className="px-4 py-3 text-slate-600">
                      v{role.current_version_number}
                    </td>
                    <td className="px-4 py-3">
                      <Badge tone={role.status === "ACTIVE" ? "success" : "neutral"}>
                        {role.status === "ACTIVE" ? "Active" : "Deactivated"}
                      </Badge>
                    </td>
                    <td className="px-4 py-3 text-right">
                      <Link
                        to={`/admin/roles/${role.id}`}
                        className="text-sm font-medium text-brand-700 hover:underline"
                      >
                        View
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </Card>
    </div>
  );
}
