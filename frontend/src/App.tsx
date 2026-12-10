import { Route, Routes } from "react-router-dom";
import Layout from "./components/Layout";
import {
  RequireAnyPermission,
  RequireAuth,
  RequirePermission,
} from "./components/guards";
import Login from "./pages/Login";
import ChangePassword from "./pages/ChangePassword";
import Dashboard from "./pages/Dashboard";
import Users from "./pages/Users";
import UserNew from "./pages/UserNew";
import UserDetail from "./pages/UserDetail";
import Roles from "./pages/Roles";
import RoleNew from "./pages/RoleNew";
import RoleDetail from "./pages/RoleDetail";
import Permissions from "./pages/Permissions";
import SystemAdminGrants from "./pages/SystemAdminGrants";
import Forbidden from "./pages/Forbidden";
import NotFound from "./pages/NotFound";

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route
        path="/change-password"
        element={
          <RequireAuth>
            <ChangePassword />
          </RequireAuth>
        }
      />

      <Route
        element={
          <RequireAuth>
            <Layout />
          </RequireAuth>
        }
      >
        <Route index element={<Dashboard />} />
        <Route
          path="admin/users"
          element={
            <RequirePermission permission="identity.user.view">
              <Users />
            </RequirePermission>
          }
        />
        <Route
          path="admin/users/new"
          element={
            <RequirePermission permission="identity.user.create">
              <UserNew />
            </RequirePermission>
          }
        />
        <Route
          path="admin/users/:id"
          element={
            <RequirePermission permission="identity.user.view">
              <UserDetail />
            </RequirePermission>
          }
        />
        <Route
          path="admin/roles"
          element={
            <RequirePermission permission="identity.role.view">
              <Roles />
            </RequirePermission>
          }
        />
        <Route
          path="admin/roles/new"
          element={
            <RequirePermission permission="identity.role.create">
              <RoleNew />
            </RequirePermission>
          }
        />
        <Route
          path="admin/roles/:id"
          element={
            <RequirePermission permission="identity.role.view">
              <RoleDetail />
            </RequirePermission>
          }
        />
        <Route
          path="admin/permissions"
          element={
            <RequirePermission permission="identity.permission.view">
              <Permissions />
            </RequirePermission>
          }
        />
        <Route
          path="admin/system-admin-grants"
          element={
            <RequireAnyPermission
              permissions={[
                "identity.system_admin_grant.request",
                "identity.system_admin_grant.approve",
              ]}
            >
              <SystemAdminGrants />
            </RequireAnyPermission>
          }
        />
        <Route path="forbidden" element={<Forbidden />} />
      </Route>

      <Route path="*" element={<NotFound />} />
    </Routes>
  );
}
