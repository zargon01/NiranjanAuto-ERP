import { Link } from "react-router-dom";
import { Card, LinkButton } from "../components/ui";

export default function Forbidden() {
  return (
    <Card className="mx-auto max-w-lg p-8 text-center">
      <p className="text-sm font-semibold uppercase tracking-wide text-amber-600">
        403 — Access denied
      </p>
      <h1 className="mt-2 text-2xl font-semibold text-slate-900">
        You do not have access to this page
      </h1>
      <p className="mt-2 text-sm text-slate-500">
        Your role does not include the permission required for this area. Ask an
        administrator if you believe you need access.
      </p>
      <div className="mt-6 flex justify-center gap-2">
        <LinkButton to="/">Back to dashboard</LinkButton>
        <Link
          to="/change-password"
          className="inline-flex items-center rounded-lg px-4 py-2 text-sm font-medium text-slate-600 hover:bg-slate-100"
        >
          Change password
        </Link>
      </div>
    </Card>
  );
}
