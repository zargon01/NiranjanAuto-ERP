import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import { useAuth } from "../contexts/AuthContext";
import {
  Badge,
  Button,
  Card,
  EmptyState,
  Input,
  LinkButton,
  PageHeader,
  Select,
  Spinner,
  formatDate,
} from "../components/ui";

const PAGE_SIZE = 20;

export default function Users() {
  const { hasPermission } = useAuth();
  const [searchInput, setSearchInput] = useState("");
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState("");
  const [page, setPage] = useState(1);

  const query = useQuery({
    queryKey: ["users", search, status, page],
    queryFn: () => api.listUsers({ search, status, page, page_size: PAGE_SIZE }),
  });

  const totalPages = query.data
    ? Math.max(1, Math.ceil(query.data.total / PAGE_SIZE))
    : 1;

  return (
    <div>
      <PageHeader
        title="Users"
        description="Create accounts, assign roles and manage access."
        actions={
          hasPermission("identity.user.create") ? (
            <LinkButton to="/admin/users/new">Create user</LinkButton>
          ) : undefined
        }
      />

      <Card className="mb-4 p-4">
        <form
          className="flex flex-col gap-3 sm:flex-row sm:items-end"
          onSubmit={(event) => {
            event.preventDefault();
            setPage(1);
            setSearch(searchInput.trim());
          }}
        >
          <div className="flex-1">
            <label
              htmlFor="user-search"
              className="mb-1 block text-sm font-medium text-slate-700"
            >
              Search
            </label>
            <Input
              id="user-search"
              placeholder="Search by name or username"
              value={searchInput}
              onChange={(event) => setSearchInput(event.target.value)}
            />
          </div>
          <div className="sm:w-44">
            <label
              htmlFor="user-status"
              className="mb-1 block text-sm font-medium text-slate-700"
            >
              Status
            </label>
            <Select
              id="user-status"
              value={status}
              onChange={(event) => {
                setStatus(event.target.value);
                setPage(1);
              }}
            >
              <option value="">All statuses</option>
              <option value="ACTIVE">Active</option>
              <option value="DEACTIVATED">Deactivated</option>
            </Select>
          </div>
          <Button type="submit" variant="secondary">
            Search
          </Button>
        </form>
      </Card>

      <Card>
        {query.isLoading ? (
          <div className="grid place-items-center py-16">
            <Spinner className="h-7 w-7 text-brand-600" />
          </div>
        ) : query.isError ? (
          <EmptyState
            title="Could not load users"
            description="Please refresh the page and try again."
          />
        ) : query.data && query.data.items.length === 0 ? (
          <EmptyState
            title="No users found"
            description={
              search || status
                ? "Try a different search or status filter."
                : "Create the first user account to get started."
            }
          />
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-slate-200 text-sm">
              <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">
                <tr>
                  <th className="px-4 py-3">Name</th>
                  <th className="px-4 py-3">Username</th>
                  <th className="px-4 py-3">Roles</th>
                  <th className="px-4 py-3">Status</th>
                  <th className="px-4 py-3">Created</th>
                  <th className="px-4 py-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {query.data?.items.map((user) => (
                  <tr key={user.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3 font-medium text-slate-900">
                      <Link
                        to={`/admin/users/${user.id}`}
                        className="hover:text-brand-700 hover:underline"
                      >
                        {user.display_name}
                      </Link>
                    </td>
                    <td className="px-4 py-3 text-slate-600">{user.username}</td>
                    <td className="px-4 py-3">
                      <div className="flex flex-wrap gap-1">
                        {user.roles.length === 0 ? (
                          <span className="text-slate-400">None</span>
                        ) : (
                          user.roles.map((role) => (
                            <Badge key={role.id} tone="brand">
                              {role.name}
                            </Badge>
                          ))
                        )}
                      </div>
                    </td>
                    <td className="px-4 py-3">
                      <Badge tone={user.status === "ACTIVE" ? "success" : "neutral"}>
                        {user.status === "ACTIVE" ? "Active" : "Deactivated"}
                      </Badge>
                      {user.must_change_password && (
                        <span className="ml-1 text-xs text-amber-700">
                          Password change pending
                        </span>
                      )}
                    </td>
                    <td className="px-4 py-3 text-slate-500">
                      {formatDate(user.created_at)}
                    </td>
                    <td className="px-4 py-3 text-right">
                      <Link
                        to={`/admin/users/${user.id}`}
                        className="text-sm font-medium text-brand-700 hover:underline"
                      >
                        View
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {query.data && query.data.total > 0 && (
          <div className="flex items-center justify-between border-t border-slate-200 px-4 py-3 text-sm text-slate-600">
            <span>
              Showing {(page - 1) * PAGE_SIZE + 1}–
              {Math.min(page * PAGE_SIZE, query.data.total)} of {query.data.total}
            </span>
            <div className="flex gap-2">
              <Button
                variant="secondary"
                disabled={page <= 1}
                onClick={() => setPage((current) => Math.max(1, current - 1))}
              >
                Previous
              </Button>
              <Button
                variant="secondary"
                disabled={page >= totalPages}
                onClick={() => setPage((current) => current + 1)}
              >
                Next
              </Button>
            </div>
          </div>
        )}
      </Card>
    </div>
  );
}
