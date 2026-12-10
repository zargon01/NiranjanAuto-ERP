# Task Record — FND-01 Slice 2A

**Task:** System administrator grant workflow (ordinary two-Admin path)
**Module:** MOD-FND-01 Identity, Roles and Permissions
**Milestone:** M1 Platform Foundation and Secure Access
**Branch:** `feature/m1-fnd-01-identity`
**Status:** Accepted by the project owner and checkpointed
**Date:** 2026-12-10

## Objective

Provide the authorised path for granting the built-in Admin role to an existing user,
without allowing ordinary role assignment to bypass it, and without implementing G4,
independent review or FND-02 durable audit persistence.

## Scope Checklist

- [x] Database models and additive migration
- [x] Repository locking and grant queries
- [x] Shared `RoleAssignmentService` (`REPLACE_SET` / `ADD_SINGLE`)
- [x] `UserService.assign_roles` refactor with preserved behaviour
- [x] `SystemAdminGrantService` request/approve/reject workflow
- [x] `require_any_permission` dependency
- [x] Grant schemas, router and `main.py` registration
- [x] Backend tests: SoD, duplicate prevention, snapshot, audit ordering, database
      integrity, concurrency
- [x] Frontend types and API client
- [x] `hasAnyPermission` and `RequireAnyPermission`
- [x] SystemAdminGrants screen, route, navigation
- [x] User detail "Request Admin access" action
- [x] Frontend tests
- [x] Full backend and frontend verification
- [x] Dev database migration and live preview
- [x] Owner acceptance
- [x] Commit and push after acceptance

## Out of Scope

- G4 single-Admin exception and independent review
- `.review` permission usage
- FND-02 durable audit persistence
- Field-visibility UI and full role-version history UI

## Verification

| Check | Result |
|---|---|
| Backend pytest | 77 passed |
| Ruff | clean |
| mypy | clean (41 files) |
| Frontend vitest | 14 passed |
| ESLint / Prettier | clean |
| Production build | succeeded |
| Migration upgrade/downgrade | verified |
| Live preview | backend and frontend 200 |

Details: `.ai/engineering/FND-01-SLICE2A-IMPLEMENTATION-NOTE.md`.
