import { Card, LinkButton } from "../components/ui";

export default function NotFound() {
  return (
    <div className="grid min-h-screen place-items-center bg-slate-50 px-4">
      <Card className="w-full max-w-lg p-8 text-center">
        <p className="text-sm font-semibold uppercase tracking-wide text-brand-600">
          404 — Not found
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-slate-900">
          This page does not exist
        </h1>
        <p className="mt-2 text-sm text-slate-500">
          The address may be incorrect, or the page may have moved.
        </p>
        <div className="mt-6 flex justify-center">
          <LinkButton to="/">Back to dashboard</LinkButton>
        </div>
      </Card>
    </div>
  );
}
