import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { cn } from "./ui";

interface NavItem {
  to: string;
  label: string;
  permission?: string;
  permissions?: string[];
  end?: boolean;
}

const NAV_ITEMS: NavItem[] = [
  { to: "/", label: "Dashboard", end: true },
  { to: "/admin/users", label: "Users", permission: "identity.user.view" },
  { to: "/admin/roles", label: "Roles", permission: "identity.role.view" },
  {
    to: "/admin/permissions",
    label: "Permissions",
    permission: "identity.permission.view",
  },
  {
    to: "/admin/system-admin-grants",
    label: "Admin grants",
    permissions: [
      "identity.system_admin_grant.request",
      "identity.system_admin_grant.approve",
    ],
  },
];

function linkClasses(isActive: boolean): string {
  return cn(
    "flex items-center gap-2 rounded-lg px-3 py-2 text-sm font-medium transition",
    isActive
      ? "bg-brand-50 text-brand-700"
      : "text-slate-600 hover:bg-slate-100 hover:text-slate-900",
  );
}

export default function Layout() {
  const { me, logout, hasPermission, hasAnyPermission } = useAuth();
  const navigate = useNavigate();
  const items = NAV_ITEMS.filter((item) => {
    if (item.permissions) return hasAnyPermission(item.permissions);
    return !item.permission || hasPermission(item.permission);
  });

  async function handleLogout() {
    await logout();
    navigate("/login", { replace: true });
  }

  const roleLabel = me?.roles.map((role) => role.name).join(", ") || "No role";

  return (
    <div className="min-h-screen bg-slate-50">
      <header className="sticky top-0 z-30 border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-4 py-3">
          <NavLink to="/" className="flex items-center gap-2">
            <span className="grid h-9 w-9 place-items-center rounded-lg bg-brand-600 text-base font-bold text-white">
              N
            </span>
            <span className="hidden sm:block">
              <span className="block text-sm font-semibold text-slate-900">
                Niranjan Auto ERP
              </span>
              <span className="block text-xs text-slate-500">
                Manufacturing &amp; CRM
              </span>
            </span>
          </NavLink>
          <div className="flex items-center gap-3">
            <div className="hidden text-right sm:block">
              <div className="text-sm font-medium text-slate-900">{me?.display_name}</div>
              <div className="text-xs text-slate-500">{roleLabel}</div>
            </div>
            <button
              type="button"
              onClick={handleLogout}
              className="rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-sm font-medium text-slate-700 hover:bg-slate-50"
            >
              Sign out
            </button>
          </div>
        </div>
        <nav className="flex gap-1 overflow-x-auto border-t border-slate-100 px-3 py-2 md:hidden">
          {items.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.end}
              className={({ isActive }) => cn(linkClasses(isActive), "whitespace-nowrap")}
            >
              {item.label}
            </NavLink>
          ))}
        </nav>
      </header>

      <div className="mx-auto flex max-w-7xl gap-6 px-4 py-6">
        <aside className="hidden w-56 shrink-0 md:block">
          <nav className="space-y-1">
            {items.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                className={({ isActive }) => linkClasses(isActive)}
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
          <div className="mt-6 rounded-lg border border-slate-200 bg-white p-3">
            <p className="text-xs font-medium uppercase tracking-wide text-slate-400">
              Signed in as
            </p>
            <p className="mt-1 text-sm font-medium text-slate-900">{me?.username}</p>
            <p className="text-xs text-slate-500">{roleLabel}</p>
          </div>
        </aside>

        <main className="min-w-0 flex-1">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
