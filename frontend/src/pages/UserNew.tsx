import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useNavigate, Link } from "react-router-dom";
import { api, ApiError } from "../lib/api";
import {
  Alert,
  Button,
  Card,
  CardHeader,
  Checkbox,
  Field,
  Input,
  Spinner,
} from "../components/ui";

const schema = z.object({
  username: z
    .string()
    .trim()
    .min(1, "Enter a username.")
    .max(64, "Use at most 64 characters."),
  display_name: z
    .string()
    .trim()
    .min(1, "Enter a display name.")
    .max(120, "Use at most 120 characters."),
  temporary_password: z
    .string()
    .min(8, "Use at least 8 characters.")
    .max(128, "Use at most 128 characters."),
  role_ids: z.array(z.string()).default([]),
});

type FormValues = z.infer<typeof schema>;

export default function UserNew() {
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [error, setError] = useState<string | null>(null);
  const [details, setDetails] = useState<string[]>([]);
  const rolesQuery = useQuery({
    queryKey: ["roles"],
    queryFn: () => api.listRoles(),
  });

  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<FormValues>({
    resolver: zodResolver(schema),
    defaultValues: { role_ids: [] },
  });

  const assignableRoles = (rolesQuery.data?.items ?? []).filter(
    (role) => role.code !== "ADMIN" && role.status === "ACTIVE",
  );

  async function onSubmit(values: FormValues) {
    setError(null);
    setDetails([]);
    try {
      const user = await api.createUser({
        username: values.username,
        display_name: values.display_name,
        temporary_password: values.temporary_password,
        role_ids: values.role_ids,
      });
      await queryClient.invalidateQueries({ queryKey: ["users"] });
      navigate(`/admin/users/${user.id}`);
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
        setDetails(err.details.map((detail) => detail.message));
      } else {
        setError("Unable to create the user.");
      }
    }
  }

  return (
    <div className="mx-auto max-w-2xl">
      <div className="mb-4 text-sm">
        <Link to="/admin/users" className="text-brand-700 hover:underline">
          ← Back to users
        </Link>
      </div>
      <Card>
        <CardHeader
          title="Create user"
          description="The user must change the temporary password at first sign-in."
        />
        <form className="space-y-5 p-5" onSubmit={handleSubmit(onSubmit)} noValidate>
          {error && (
            <Alert tone="error">
              <p>{error}</p>
              {details.length > 0 && (
                <ul className="mt-2 list-disc pl-5">
                  {details.map((detail) => (
                    <li key={detail}>{detail}</li>
                  ))}
                </ul>
              )}
            </Alert>
          )}

          <Field label="Username" htmlFor="username" error={errors.username?.message}>
            <Input id="username" autoComplete="off" {...register("username")} />
          </Field>
          <Field
            label="Display name"
            htmlFor="display_name"
            error={errors.display_name?.message}
          >
            <Input id="display_name" autoComplete="off" {...register("display_name")} />
          </Field>
          <Field
            label="Temporary password"
            htmlFor="temporary_password"
            hint="At least 8 characters. Share it securely with the user."
            error={errors.temporary_password?.message}
          >
            <Input
              id="temporary_password"
              type="password"
              autoComplete="new-password"
              {...register("temporary_password")}
            />
          </Field>

          <fieldset className="space-y-2">
            <legend className="text-sm font-medium text-slate-700">Roles</legend>
            {rolesQuery.isLoading ? (
              <Spinner className="h-5 w-5 text-brand-600" />
            ) : assignableRoles.length === 0 ? (
              <p className="text-sm text-slate-500">No assignable roles are available.</p>
            ) : (
              <div className="grid gap-2 sm:grid-cols-2">
                {assignableRoles.map((role) => (
                  <label
                    key={role.id}
                    className="flex items-start gap-3 rounded-lg border border-slate-200 p-3 hover:bg-slate-50"
                  >
                    <Checkbox value={role.id} {...register("role_ids")} />
                    <span>
                      <span className="block text-sm font-medium text-slate-900">
                        {role.name}
                      </span>
                      <span className="block text-xs text-slate-500">
                        {role.description || role.code}
                      </span>
                    </span>
                  </label>
                ))}
              </div>
            )}
            <p className="text-xs text-slate-500">
              The built-in Admin role is granted only through the system-admin grant flow
              and is not assignable here.
            </p>
          </fieldset>

          <div className="flex justify-end gap-2">
            <Button
              type="button"
              variant="secondary"
              onClick={() => navigate("/admin/users")}
            >
              Cancel
            </Button>
            <Button type="submit" loading={isSubmitting}>
              Create user
            </Button>
          </div>
        </form>
      </Card>
    </div>
  );
}
