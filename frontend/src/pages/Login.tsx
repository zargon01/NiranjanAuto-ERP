import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useLocation, useNavigate, Navigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { ApiError } from "../lib/api";
import { Alert, Button, Card, Field, Input } from "../components/ui";

const schema = z.object({
  username: z.string().trim().min(1, "Enter your username."),
  password: z.string().min(1, "Enter your password."),
});

type FormValues = z.infer<typeof schema>;

export default function Login() {
  const { me, loading, login } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [error, setError] = useState<string | null>(null);
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<FormValues>({ resolver: zodResolver(schema) });

  if (!loading && me) {
    return <Navigate to={me.must_change_password ? "/change-password" : "/"} replace />;
  }

  async function onSubmit(values: FormValues) {
    setError(null);
    try {
      const current = await login(values.username, values.password);
      const from = (location.state as { from?: string } | null)?.from;
      navigate(current.must_change_password ? "/change-password" : from || "/", {
        replace: true,
      });
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
      } else {
        setError("Unable to sign in. Please try again.");
      }
    }
  }

  return (
    <div className="grid min-h-screen place-items-center bg-slate-100 px-4 py-10">
      <div className="w-full max-w-md">
        <div className="mb-6 flex flex-col items-center text-center">
          <span className="grid h-12 w-12 place-items-center rounded-xl bg-brand-600 text-xl font-bold text-white">
            N
          </span>
          <h1 className="mt-3 text-2xl font-semibold text-slate-900">
            Niranjan Auto ERP
          </h1>
          <p className="mt-1 text-sm text-slate-500">
            Sign in to manage users, roles and factory operations.
          </p>
        </div>

        <Card className="p-6">
          <form className="space-y-4" onSubmit={handleSubmit(onSubmit)} noValidate>
            {error && <Alert tone="error">{error}</Alert>}
            <Field label="Username" htmlFor="username" error={errors.username?.message}>
              <Input
                id="username"
                autoComplete="username"
                autoFocus
                placeholder="e.g. admin"
                {...register("username")}
              />
            </Field>
            <Field label="Password" htmlFor="password" error={errors.password?.message}>
              <Input
                id="password"
                type="password"
                autoComplete="current-password"
                placeholder="Enter your password"
                {...register("password")}
              />
            </Field>
            <Button type="submit" className="w-full" loading={isSubmitting}>
              Sign in
            </Button>
          </form>
        </Card>

        <p className="mt-4 text-center text-xs text-slate-500">
          Accounts are created by an administrator. The first Admin is created with the
          server-side bootstrap command — no default credentials exist.
        </p>
      </div>
    </div>
  );
}
