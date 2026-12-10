# FND-01 Slice 2A — System Administrator Grant Workflow (Ordinary Two-Admin Path)

**Status:** Accepted by the project owner and checkpointed
**Date:** 2026-12-10
**Branch:** `feature/m1-fnd-01-identity`
**Scope:** M1/FND-01 Identity and Access Management, Slice 2A only
**Baseline:** Slice 1 checkpoint `969983a825a429bfd910d9fff89f73242f7620d3`

## 1. Delivered Scope

- A dedicated workflow for granting the built-in **Admin** role to an existing user:
  request, list, view, approve and reject.
- Mandatory request reason and optional decision note.
- Separation of duties: the requester cannot decide the request, and the beneficiary
  cannot decide their own grant. A second active Admin must exist before approval
  (CLAR-002 E5).
- Approval-time permission snapshot pinned to the Admin role version applied. The
  snapshot is recorded in `system_admin_grant_request_permissions` as FND-01 workflow
  traceability, not as durable audit storage.
- Database-level integrity preventing an Admin grant outside an authorised request.
- Shared role-assignment extraction that preserves the existing ordinary role-set
  behaviour, including session revocation.
- React admin screen, navigation, route guard and a "Request Admin access" action on
  the user detail screen.
- Additive Alembic migration. No existing column or row is rewritten.

Deliberately **not** implemented in this slice:

- G4 single-Admin exception and independent-review workflow.
- FND-02 durable audit persistence.
- `.review` permission usage.
- Field-visibility UI, role-version history UI and final accessibility/locale polish.

## 2. Files Changed

Backend:

| Path | Change |
|---|---|
| `backend/app/modules/identity/infrastructure/models.py` | Grant-request tables, composite FKs, partial unique indexes, `user_roles.grant_request_id` constraint |
| `backend/app/modules/identity/infrastructure/repositories.py` | Row locks, grant listing/detail, role-version and permission helpers |
| `backend/app/modules/identity/application/role_assignment.py` | New shared `REPLACE_SET` / `ADD_SINGLE` role-assignment service |
| `backend/app/modules/identity/application/users.py` | Delegates role assignment to the shared service; deactivation lock order |
| `backend/app/modules/identity/application/system_admin_grants.py` | New grant workflow service |
| `backend/app/modules/identity/presentation/deps.py` | `require_any_permission` dependency |
| `backend/app/modules/identity/presentation/schemas.py` | Grant request/response schemas |
| `backend/app/modules/identity/presentation/routers/system_admin_grants.py` | New router |
| `backend/app/main.py` | Router registration |
| `backend/alembic/versions/5f1c2d3e4a6b_system_admin_grants.py` | Additive migration |
| `backend/tests/test_system_admin_grants.py` | New test suite |

Frontend:

| Path | Change |
|---|---|
| `frontend/src/lib/types.ts` | Grant types |
| `frontend/src/lib/api.ts` | Grant API calls |
| `frontend/src/contexts/AuthContext.tsx` | `hasAnyPermission` |
| `frontend/src/components/guards.tsx` | `RequireAnyPermission` |
| `frontend/src/components/Layout.tsx` | "Admin grants" navigation entry |
| `frontend/src/App.tsx` | `/admin/system-admin-grants` route |
| `frontend/src/pages/SystemAdminGrants.tsx` | New workflow screen |
| `frontend/src/pages/UserDetail.tsx` | "Request Admin access" action |
| `frontend/src/test/SystemAdminGrants.test.tsx` | New UI tests |

## 3. Database Migration

- Revision: `5f1c2d3e4a6b`
- Down revision: `09b8a0c1b6f8`
- Tables added: `system_admin_grant_requests`, `system_admin_grant_request_roles`,
  `system_admin_grant_request_permissions`.
- `user_roles` gains `grant_request_id` plus composite FK
  `(grant_request_id, user_id) → system_admin_grant_requests(id, target_user_id)` and a
  partial unique index on `(grant_request_id, role_id)`.
- Supporting unique constraints `roles(id, code)` and `role_versions(role_id, id)` are
  added because the grant tables reference those composite keys.
- Single-role integrity: `system_admin_grant_request_roles.request_id` is the primary
  key; `role_code = 'ADMIN'` is enforced by a check; composite FKs bind the role and the
  applied version to the same role.
- Snapshot integrity: composite FK from `(request_id, role_version_id)` to the applied
  version and composite FK from `(role_version_id, permission_id)` to
  `role_version_permissions`.
- Decision integrity: check constraints require a decider and decision timestamp for
  `APPROVED`/`REJECTED`, and forbid the requester or beneficiary as decider. A partial
  unique index forbids two pending requests for the same target.

Disposable-database verification: fresh `upgrade head`, repeat `upgrade head` (no-op),
seed applied twice (idempotent), `downgrade -1`, `upgrade head`. Constraint and index
names were inspected directly. The disposable database was dropped afterwards.

## 4. API

Base path: `/api/v1/system-admin-grants`

| Method | Path | Permission | Behaviour |
|---|---|---|---|
| `GET` | `/system-admin-grants` | `.request` **or** `.approve` | List with `status`, `target_user_id`, pagination |
| `POST` | `/system-admin-grants` | `.request` | Create a pending request for the built-in Admin role |
| `GET` | `/system-admin-grants/{id}` | `.request` **or** `.approve` | Request detail and decision trace |
| `POST` | `/system-admin-grants/{id}/approve` | `.approve` | Apply Admin at approval |
| `POST` | `/system-admin-grants/{id}/reject` | `.approve` | Reject with optional note |

Error codes include `TARGET_INACTIVE`, `TARGET_ALREADY_ADMIN`,
`GRANT_REQUEST_PENDING`, `GRANT_REQUEST_NOT_PENDING`, `SELF_DECISION_FORBIDDEN`,
`BENEFICIARY_DECISION_FORBIDDEN` and `SECOND_ADMIN_REQUIRED`. All mutating requests
require CSRF.

## 5. Authorization and Business Rules

- Read requires either grant permission; create requires `.request`; approve/reject
  require `.approve`. Default deny and forced-password-change blocking still apply.
- The decider must be an active user who currently holds the built-in Admin role.
- A request may target only an active user who does not already hold Admin.
- Only one pending request per target is allowed.
- Approval requires at least two active Admins to exist at decision time.
- `PUT /users/{id}/roles` continues to reject adding Admin to a non-Admin holder with
  `ADMIN_GRANT_REQUIRED`. Existing Admin holders may retain Admin during ordinary
  role-set maintenance.
- The grant workflow uses `ADD_SINGLE`; it re-verifies the locked request, target and
  role, and cannot be reached without an approved pending request. This closes the
  bypass path from ordinary role assignment.
- Approval preserves the beneficiary's existing sessions (design §4.5). Ordinary
  `assign_roles` keeps the Slice 1 session-revocation behaviour.

## 6. Concurrency and Consistency

Lock order is `identity_guard → grant request row → target user row`. Deactivation uses
`identity_guard → user row`. Approval locks the Admin role row before reading the
current version, and the Admin role is API-immutable, so the applied version and the
permission snapshot cannot diverge under a concurrent role update.

Regression tests exercise genuine concurrency with separate database sessions and a
thread barrier:

- Two concurrent approvals yield exactly one success and one conflict, and exactly one
  active grant assignment.
- Concurrent approval and deactivation remain consistent: either approval succeeds and
  deactivation still wins later, or approval fails with `TARGET_INACTIVE` and the
  request stays pending. In both cases the user ends deactivated and no orphan grant is
  created.

## 7. Audit Behaviour

Audit events are emitted only after the database transaction commits:

- `identity.system_admin_grant.requested`
- `identity.system_admin_grant.approved`
- `identity.system_admin_grant.rejected`
- `identity.user.roles_changed` (on approval, marked with the grant request id)

The current `AuditEventPort` is synchronous and logging-only. Durable audit
persistence, transactional audit participation and FND-02 ownership remain a separate
acceptance gate; this slice makes no durable-audit claim.

## 8. Tests and Verification

| Check | Result |
|---|---|
| Backend `pytest` | **77 passed** (25 new grant tests) |
| Ruff | clean |
| mypy | clean (41 source files) |
| Frontend `vitest` | **14 passed** (5 new grant UI tests) |
| ESLint | clean |
| Prettier check | clean |
| Frontend production build | succeeded |
| Migration fresh/upgrade/downgrade | verified on disposable database |
| Dev database migration | upgraded to `5f1c2d3e4a6b` |
| Health / readiness | 200 |
| Vite `/api` proxy | 200 |

Live end-to-end checks (development data only):

- Admin created a request for `manager1`; it stayed `PENDING` with no role change.
- The requester's own approval attempt returned `SELF_DECISION_FORBIDDEN`.
- A second active Admin (`admin2`) approved; the request became `APPROVED`, the applied
  version was recorded and the 20-permission snapshot matched the Admin version.
- A second decision returned `GRANT_REQUEST_NOT_PENDING`.
- A new request for the now-Admin account returned `TARGET_ALREADY_ADMIN`.
- The applied assignment was later revoked through ordinary role administration, and
  the request retained its `APPROVED` trace.

## 9. Live Preview

- Frontend: `http://127.0.0.1:5173`
- Backend: `http://127.0.0.1:8000`
- OpenAPI docs: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`
- Readiness: `http://127.0.0.1:8000/ready`

Development accounts prepared for review (development data only). Credentials were
provided to the project owner in the session report and are intentionally not recorded in
the repository.

| Account | Role | Notes |
|---|---|---|
| `admin` | Admin | Requester / ordinary administrator |
| `admin2` | Admin | Second active Admin for approval |
| `manager1` | Manager | Target of a prepared pending request |

`admin2` was created through the normal user API and promoted with the documented
`recover-admin` path using the development recovery secret; the temporary password was
then replaced through the normal change-password endpoint.

A pending request for `manager1` was prepared so that the Pending tab could be reviewed
immediately. Approve or reject it as `admin2`.

## 10. Known Limitations

- G4 single-Admin exception, independent review and `.review` permission are not
  implemented.
- Durable audit persistence is not implemented (FND-02 gate).
- Approval is not idempotent: a repeated decision returns `409`. The UI refreshes to
  show the current state.
- Existing Slice 1 services emit audit events before commit; changing that is a
  separate follow-up.
- Session-policy inconsistency remains: design §4.5 says role changes do not revoke
  sessions, while ordinary `assign_roles` still revokes them. Slice 2A follows §4.5 for
  grants only.

## 11. Git State

The project owner accepted Slice 2A on 2026-12-10. This note is part of the accepted
checkpoint committed and pushed to `feature/m1-fnd-01-identity` only. The exact commit
hash and remote verification are recorded in the session report and `git log`.

The checkpoint also tracks `frontend/src/lib/api.ts` and `frontend/src/lib/types.ts`,
which the previous `.gitignore` rule unintentionally excluded, and narrows that rule to
the repository root. Pre-existing uncommitted documentation changes were not included.
No PRD, accepted ADR, roadmap or clarification status was modified, and main was not
modified.
