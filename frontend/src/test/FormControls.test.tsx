import { createRef } from "react";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useForm } from "react-hook-form";
import { describe, expect, it, vi } from "vitest";
import { Checkbox, Input, Select, Textarea } from "../components/ui";

describe("shared form controls", () => {
  it("forwards refs to the underlying input", () => {
    const ref = createRef<HTMLInputElement>();
    render(<Input ref={ref} aria-label="Username" />);

    expect(ref.current).toBeInstanceOf(HTMLInputElement);
    expect(ref.current).toBe(screen.getByLabelText("Username"));
  });

  it("forwards refs for textarea, select and checkbox", () => {
    const textareaRef = createRef<HTMLTextAreaElement>();
    const selectRef = createRef<HTMLSelectElement>();
    const checkboxRef = createRef<HTMLInputElement>();

    render(
      <>
        <Textarea ref={textareaRef} aria-label="Notes" />
        <Select ref={selectRef} aria-label="Status">
          <option value="ACTIVE">Active</option>
        </Select>
        <Checkbox ref={checkboxRef} aria-label="Enabled" />
      </>,
    );

    expect(textareaRef.current).toBeInstanceOf(HTMLTextAreaElement);
    expect(selectRef.current).toBeInstanceOf(HTMLSelectElement);
    expect(checkboxRef.current).toBeInstanceOf(HTMLInputElement);
  });

  it("collects values registered with react-hook-form", async () => {
    const onSubmit = vi.fn();

    function TestForm() {
      const { register, handleSubmit } = useForm<{
        username: string;
        password: string;
      }>();

      return (
        <form onSubmit={handleSubmit(onSubmit)}>
          <Input aria-label="Username" {...register("username")} />
          <Input aria-label="Password" type="password" {...register("password")} />
          <button type="submit">Sign in</button>
        </form>
      );
    }

    render(<TestForm />);

    await userEvent.type(screen.getByLabelText("Username"), "test-user");
    await userEvent.type(screen.getByLabelText("Password"), "Test-Password-2026!");
    await userEvent.click(screen.getByRole("button", { name: "Sign in" }));

    await waitFor(() => {
      expect(onSubmit).toHaveBeenCalledWith(
        { username: "test-user", password: "Test-Password-2026!" },
        expect.anything(),
      );
    });
  });
});
