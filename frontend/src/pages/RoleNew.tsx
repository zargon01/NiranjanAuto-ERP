import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { Link, useNavigate } from "react-router-dom";
import { api, ApiError } from "../lib/api";
import { PermissionMatrix } from "../components/PermissionMatrix";
import {
  Alert,
  Button,
  Card,
  CardHeader,
  Field,
  Input,
  Spinner,
  Textarea,
} from "../components/ui";

const schema = z.object({
  code: z
    .string()
    .trim()
    .min(1, "Enter a role code.")
    .max(64, "Use at most 64 characters.")
    .regex(/^[A-Za-z0-9_]+$/, "Use letters, numbers and underscores only."),
  name: z
    .string()
    .trim()
    .min(1, "Enter a role name.")
    .max(120, "Use at most 120 characters."),
  description: z.string().max(500, "Use at most 500 characters.").optional(),
  permission_ids: z.array(z.string()).default([]),
});

type FormValues = z.infer<typeof schema>;

export default function RoleNew() {
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [error, setError] = useState<string | null>(null);
  const permissionsQuery = useQuery({
    queryKey: ["permissions"],
    queryFn: () => api.listPermissions(),
  });

  const {
    register,
    handleSubmit,
    watch,
    setValue,
    formState: { errors, isSubmitting },
  } = useForm<FormValues>({
    resolver: zodResolver(schema),
    defaultValues: { permission_ids: [] },
  });

  const selected = watch("permission_ids");

  function toggle(permissionId: string) {
    const next = selected.includes(permissionId)
      ? selected.filter((id) => id !== permissionId)
      : [...selected, permissionId];
    setValue("permission_ids", next, { shouldDirty: true });
  }

  async function onSubmit(values: FormValues) {
    setError(null);
    try {
      const role = await api.createRole({
        code: values.code,
        name: values.name,
        description: values.description?.trim() || null,
        permission_ids: values.permission_ids,
      });
      await queryClient.invalidateQueries({ queryKey: ["roles"] });
      navigate(`/admin/roles/${role.id}`);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Unable to create the role.");
    }
  }

  return (
    <div className="mx-auto max-w-4xl">
      <div className="mb-4 text-sm">
        <Link to="/admin/roles" className="text-brand-700 hover:underline">
          ← Back to roles
        </Link>
      </div>
      <Card>
        <CardHeader
          title="Create custom role"
          description="Choose the permissions this role grants. Role changes are versioned."
        />
        <form className="space-y-5 p-5" onSubmit={handleSubmit(onSubmit)} noValidate>
          {error && <Alert tone="error">{error}</Alert>}
          <div className="grid gap-4 sm:grid-cols-2">
            <Field
              label="Role code"
              htmlFor="code"
              hint="A stable identifier, e.g. STORE_MANAGER."
              error={errors.code?.message}
            >
              <Input id="code" autoComplete="off" {...register("code")} />
            </Field>
            <Field label="Role name" htmlFor="name" error={errors.name?.message}>
              <Input id="name" autoComplete="off" {...register("name")} />
            </Field>
          </div>
          <Field
            label="Description"
            htmlFor="description"
            error={errors.description?.message}
          >
            <Textarea id="description" rows={2} {...register("description")} />
          </Field>

          <div>
            <h3 className="mb-3 text-sm font-semibold text-slate-900">Permissions</h3>
            {permissionsQuery.isLoading ? (
              <Spinner className="h-5 w-5 text-brand-600" />
            ) : permissionsQuery.isError ? (
              <Alert tone="error">Could not load the permission catalogue.</Alert>
            ) : (
              <PermissionMatrix
                permissions={permissionsQuery.data?.items ?? []}
                selected={selected}
                onToggle={toggle}
              />
            )}
          </div>

          <div className="flex justify-end gap-2">
            <Button
              type="button"
              variant="secondary"
              onClick={() => navigate("/admin/roles")}
            >
              Cancel
            </Button>
            <Button type="submit" loading={isSubmitting}>
              Create role
            </Button>
          </div>
        </form>
      </Card>
    </div>
  );
}
