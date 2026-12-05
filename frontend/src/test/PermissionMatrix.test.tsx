import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { PermissionMatrix } from "../components/PermissionMatrix";
import type { Permission } from "../lib/types";

const permissions: Permission[] = [
  {
    id: "p1",
    key: "identity.user.view",
    module: "user",
    action: "view",
    description: "View user accounts",
    kind: "SYSTEM_ADMIN",
    reserved_to_admin: true,
    is_critical: false,
  },
  {
    id: "p2",
    key: "identity.role.view",
    module: "role",
    action: "view",
    description: "View roles",
    kind: "SYSTEM_ADMIN",
    reserved_to_admin: true,
    is_critical: false,
  },
];

describe("PermissionMatrix", () => {
  it("renders permissions grouped by module", () => {
    render(
      <PermissionMatrix
        permissions={permissions}
        selected={[]}
        onToggle={() => undefined}
      />,
    );

    expect(screen.getByText("Users")).toBeInTheDocument();
    expect(screen.getByText("Roles")).toBeInTheDocument();
    expect(screen.getByText("View user accounts")).toBeInTheDocument();
    expect(screen.getByText("identity.role.view")).toBeInTheDocument();
  });

  it("calls onToggle with the permission id", async () => {
    const onToggle = vi.fn();
    render(
      <PermissionMatrix
        permissions={permissions}
        selected={["p1"]}
        onToggle={onToggle}
      />,
    );

    const checkbox = screen.getByRole("checkbox", {
      name: /identity\.role\.view/,
    });
    await userEvent.click(checkbox);
    expect(onToggle).toHaveBeenCalledWith("p2");
  });

  it("disables checkboxes when read-only", () => {
    render(
      <PermissionMatrix
        permissions={permissions}
        selected={["p1"]}
        onToggle={() => undefined}
        disabled
      />,
    );

    for (const checkbox of screen.getAllByRole("checkbox")) {
      expect(checkbox).toBeDisabled();
    }
  });
});
