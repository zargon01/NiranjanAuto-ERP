import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { api } from "../lib/api";
import { Badge, Card, CardHeader, LinkButton, PageHeader } from "../components/ui";

function Stat({ label, value }: { label: string; value: number | string }) {
  return (
    <Card className="p-5">
      <p className="text-sm text-slate-500">{label}</p>
      <p className="mt-1 text-3xl font-semibold text-slate-900">{value}</p>
    </Card>
  );
}

export default function Dashboard() {
  const { me, hasPermission } = useAuth();
  const canViewUsers = hasPermission("identity.user.view");
  const canViewRoles = hasPermission("identity.role.view");

  const usersQuery = useQuery({
    queryKey: ["users", "summary"],
    queryFn: () => api.listUsers({ page: 1, page_size: 1 }),
    enabled: canViewUsers,
  });
  const rolesQuery = useQuery({
    queryKey: ["roles"],
    queryFn: () => api.listRoles(),
    enabled: canViewRoles,
  });

  const isAdministrator = canViewUsers || canViewRoles;

  return (
    <div>
      <PageHeader
        title={`Welcome, ${me?.display_name ?? ""}`}
        description="This is your starting point for the Niranjan Auto ERP."
      />

      <div className="mb-6 flex flex-wrap items-center gap-2">
        {me?.roles.map((role) => (
          <Badge key={role.id} tone="brand">
            {role.name}
          </Badge>
        ))}
      </div>

      {isAdministrator ? (
        <>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            <Stat label="User accounts" value={usersQuery.data?.total ?? "—"} />
            <Stat label="Roles" value={rolesQuery.data?.items.length ?? "—"} />
            <Stat label="Your permissions" value={me?.permissions.length ?? 0} />
          </div>

          <Card className="mt-6">
            <CardHeader
              title="Quick actions"
              description="Common administration tasks."
            />
            <div className="grid gap-3 p-5 sm:grid-cols-2 lg:grid-cols-3">
              {canViewUsers && (
                <LinkButton to="/admin/users" variant="secondary">
                  Manage users
                </LinkButton>
              )}
              {canViewRoles && (
                <LinkButton to="/admin/roles" variant="secondary">
                  Manage roles
                </LinkButton>
              )}
              {hasPermission("identity.permission.view") && (
                <LinkButton to="/admin/permissions" variant="secondary">
                  Permission catalogue
                </LinkButton>
              )}
            </div>
          </Card>
        </>
      ) : (
        <Card>
          <CardHeader title="Your workspace" />
          <div className="p-5 text-sm text-slate-600">
            <p>
              Your account is active. Business modules such as production, inventory and
              orders will appear here as they are enabled.
            </p>
            <p className="mt-3">
              Need access to more features? Ask an administrator to review your role.
            </p>
          </div>
        </Card>
      )}

      <Card className="mt-6">
        <CardHeader title="Account security" />
        <div className="space-y-2 p-5 text-sm text-slate-600">
          <p>
            Your session ends after 30 minutes of inactivity, or 8 hours after signing in.
          </p>
          <p>
            To change your password, use{" "}
            <Link
              className="font-medium text-brand-700 hover:underline"
              to="/change-password"
            >
              Change password
            </Link>
            .
          </p>
        </div>
      </Card>
    </div>
  );
}
