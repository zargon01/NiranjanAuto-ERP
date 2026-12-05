import type { Permission } from "../lib/types";
import { Badge, Checkbox } from "./ui";

const MODULE_LABELS: Record<string, string> = {
  user: "Users",
  session: "Sessions",
  role: "Roles",
  permission: "Permissions",
  system_admin_grant: "System admin grants",
};

export function moduleLabel(module: string): string {
  return MODULE_LABELS[module] ?? module;
}

export function groupPermissions(
  permissions: Permission[],
): Array<[string, Permission[]]> {
  const groups = new Map<string, Permission[]>();
  for (const permission of permissions) {
    const list = groups.get(permission.module) ?? [];
    list.push(permission);
    groups.set(permission.module, list);
  }
  return Array.from(groups.entries()).sort(([a], [b]) =>
    moduleLabel(a).localeCompare(moduleLabel(b)),
  );
}

export function PermissionMatrix({
  permissions,
  selected,
  onToggle,
  disabled = false,
}: {
  permissions: Permission[];
  selected: string[];
  onToggle: (permissionId: string) => void;
  disabled?: boolean;
}) {
  const groups = groupPermissions(permissions);
  return (
    <div className="space-y-5">
      {groups.map(([module, items]) => (
        <fieldset key={module}>
          <legend className="mb-2 text-sm font-semibold text-slate-900">
            {moduleLabel(module)}
          </legend>
          <div className="grid gap-2 sm:grid-cols-2">
            {items.map((permission) => (
              <label
                key={permission.id}
                className="flex items-start gap-3 rounded-lg border border-slate-200 p-3 hover:bg-slate-50"
              >
                <Checkbox
                  checked={selected.includes(permission.id)}
                  disabled={disabled}
                  onChange={() => onToggle(permission.id)}
                />
                <span className="min-w-0">
                  <span className="flex flex-wrap items-center gap-2">
                    <span className="text-sm font-medium text-slate-900">
                      {permission.description}
                    </span>
                    {permission.kind === "SYSTEM_ADMIN" && (
                      <Badge tone="warning">System admin</Badge>
                    )}
                  </span>
                  <span className="mt-0.5 block break-all font-mono text-xs text-slate-500">
                    {permission.key}
                  </span>
                </span>
              </label>
            ))}
          </div>
        </fieldset>
      ))}
    </div>
  );
}
