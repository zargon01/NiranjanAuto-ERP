import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { api, ApiError } from "../lib/api";
import { Alert, Button, Card, Field, Input } from "../components/ui";

const schema = z
  .object({
    current_password: z.string().min(1, "Enter your current password."),
    new_password: z
      .string()
      .min(8, "Use at least 8 characters.")
      .max(128, "Use at most 128 characters."),
    confirm_password: z.string().min(1, "Confirm your new password."),
  })
  .refine((values) => values.new_password === values.confirm_password, {
    path: ["confirm_password"],
    message: "The passwords do not match.",
  })
  .refine((values) => values.new_password !== values.current_password, {
    path: ["new_password"],
    message: "Choose a password different from your current one.",
  });

type FormValues = z.infer<typeof schema>;

export default function ChangePassword() {
  const { refresh, me } = useAuth();
  const navigate = useNavigate();
  const [error, setError] = useState<string | null>(null);
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<FormValues>({ resolver: zodResolver(schema) });

  async function onSubmit(values: FormValues) {
    setError(null);
    try {
      await api.changePassword(values.current_password, values.new_password);
      await refresh();
      navigate("/", { replace: true });
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Unable to change the password.");
    }
  }

  return (
    <div className="grid min-h-screen place-items-center bg-slate-100 px-4 py-10">
      <div className="w-full max-w-md">
        <div className="mb-6 text-center">
          <h1 className="text-2xl font-semibold text-slate-900">Change password</h1>
          <p className="mt-1 text-sm text-slate-500">
            {me?.must_change_password
              ? "You must set a new password before using the system."
              : "Update the password for your account."}
          </p>
        </div>

        <Card className="p-6">
          <form className="space-y-4" onSubmit={handleSubmit(onSubmit)} noValidate>
            {error && <Alert tone="error">{error}</Alert>}
            <Field
              label="Current password"
              htmlFor="current_password"
              error={errors.current_password?.message}
            >
              <Input
                id="current_password"
                type="password"
                autoComplete="current-password"
                {...register("current_password")}
              />
            </Field>
            <Field
              label="New password"
              htmlFor="new_password"
              hint="At least 8 characters. Must differ from your current password."
              error={errors.new_password?.message}
            >
              <Input
                id="new_password"
                type="password"
                autoComplete="new-password"
                {...register("new_password")}
              />
            </Field>
            <Field
              label="Confirm new password"
              htmlFor="confirm_password"
              error={errors.confirm_password?.message}
            >
              <Input
                id="confirm_password"
                type="password"
                autoComplete="new-password"
                {...register("confirm_password")}
              />
            </Field>
            <Button type="submit" className="w-full" loading={isSubmitting}>
              Save new password
            </Button>
          </form>
        </Card>
      </div>
    </div>
  );
}
