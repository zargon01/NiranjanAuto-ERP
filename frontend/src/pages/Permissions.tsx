import { useQuery } from "@tanstack/react-query";
import { api } from "../lib/api";
import { groupPermissions, moduleLabel } from "../components/PermissionMatrix";
import { Badge, Card, EmptyState, PageHeader, Spinner } from "../components/ui";

export default function Permissions() {
  const query = useQuery({
    queryKey: ["permissions"],
    queryFn: () => api.listPermissions(),
  });

  const groups = groupPermissions(query.data?.items ?? []);

  return (
    <div>
      <PageHeader
        title="Permission catalogue"
        description="Every permission the system understands. This list is read-only."
      />

      {query.isLoading ? (
        <div className="grid place-items-center py-16">
          <Spinner className="h-7 w-7 text-brand-600" />
        </div>
      ) : query.isError ? (
        <Card>
          <EmptyState
            title="Could not load permissions"
            description="Please refresh the page and try again."
          />
        </Card>
      ) : (
        <div className="space-y-4">
          {groups.map(([module, items]) => (
            <Card key={module}>
              <div className="border-b border-slate-200 px-5 py-3">
                <h2 className="text-sm font-semibold text-slate-900">
                  {moduleLabel(module)}
                </h2>
              </div>
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-slate-200 text-sm">
                  <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">
                    <tr>
                      <th className="px-4 py-3">Permission</th>
                      <th className="px-4 py-3">Key</th>
                      <th className="px-4 py-3">Type</th>
                      <th className="px-4 py-3">Reserved</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {items.map((permission) => (
                      <tr key={permission.id}>
                        <td className="px-4 py-3 text-slate-900">
                          {permission.description}
                        </td>
                        <td className="px-4 py-3 font-mono text-xs text-slate-600">
                          {permission.key}
                        </td>
                        <td className="px-4 py-3">
                          <Badge tone="neutral">
                            {permission.kind === "SYSTEM_ADMIN"
                              ? "System admin"
                              : permission.kind}
                          </Badge>
                        </td>
                        <td className="px-4 py-3">
                          {permission.reserved_to_admin ? (
                            <Badge tone="warning">Admin only</Badge>
                          ) : (
                            <span className="text-slate-400">No</span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
