import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { ApiError } from "../lib/api";
import Login from "../pages/Login";

const { login } = vi.hoisted(() => ({ login: vi.fn() }));

vi.mock("../contexts/AuthContext", () => ({
  useAuth: () => ({ me: null, loading: false, login }),
}));

function renderLogin() {
  return render(
    <MemoryRouter initialEntries={["/login"]}>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="*" element={<div>Redirected</div>} />
      </Routes>
    </MemoryRouter>,
  );
}

describe("Login", () => {
  beforeEach(() => {
    login.mockReset();
  });

  it("submits the typed username and password", async () => {
    login.mockResolvedValue({ must_change_password: true });

    renderLogin();

    await userEvent.type(screen.getByLabelText("Username"), "test-user");
    await userEvent.type(screen.getByLabelText("Password"), "Test-Password-2026!");
    await userEvent.click(screen.getByRole("button", { name: "Sign in" }));

    await waitFor(() => {
      expect(login).toHaveBeenCalledWith("test-user", "Test-Password-2026!");
    });
    expect(await screen.findByText("Redirected")).toBeInTheDocument();
  });

  it("shows the API error for invalid credentials", async () => {
    login.mockRejectedValue(
      new ApiError(401, "AUTHENTICATION_FAILED", "Invalid username or password."),
    );

    renderLogin();

    await userEvent.type(screen.getByLabelText("Username"), "admin");
    await userEvent.type(screen.getByLabelText("Password"), "wrong-password");
    await userEvent.click(screen.getByRole("button", { name: "Sign in" }));

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Invalid username or password.",
    );
  });

  it("validates empty fields before calling the API", async () => {
    renderLogin();

    await userEvent.click(screen.getByRole("button", { name: "Sign in" }));

    expect(await screen.findByText("Enter your username.")).toBeInTheDocument();
    expect(screen.getByText("Enter your password.")).toBeInTheDocument();
    expect(login).not.toHaveBeenCalled();
  });
});
