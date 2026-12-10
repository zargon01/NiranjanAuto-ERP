# MOD-FND-01 — Identity, Roles and Permissions

| Field | Value |
|---|---|
| Module ID | `MOD-FND-01` |
| Layer | Foundation |
| Status | **IMPLEMENTED (Slice 1 and Slice 2A accepted)** |
| Classification | Module boundaries owner-approved (ADR-0003); Slice 1 and Slice 2A accepted and checkpointed |
| Basis | PRD §2, §24.9; ADR-0001; CLAR-001, CLAR-002, CLAR-006 |

## 1. Purpose and business responsibility

Provide authentication, user accounts, the role model and permission enforcement for
every other module. It is the single authority for *who* may perform *what*. Role and
permission behaviour follows the approved records; this module does not extend them.

## 2. Functional scope

- User account lifecycle: create, activate, deactivate, reset (per CLAR-006/CLAR-005).
- Username/password authentication with the approved hashing and session rules.
- Built-in roles (Admin, Manager, Operator) plus custom roles from one permission set.
- Backend permission checks for every protected operation.
- Audit-event emission for security-sensitive actions (consumed by `MOD-FND-02`).

## 3. Out-of-scope responsibilities

- Business approval authority (never inherited from system administration).
- Operator workforce data (`MOD-OPR-01`).
- Session/UI presentation logic beyond authentication state.
- SSO, MFA, external identity providers (explicitly out of the approved v1 scope).

## 4. Data ownership

Owns: users, credentials, roles, permissions, role-permission mappings, session/security
metadata. Does **not** own employee profiles, wages or production assignments.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| — | Foundation module; no module dependency |

**Optional integrations:** none.

**Data references:** none.

**Command/event interface:** emits identity/security events to `MOD-FND-02` for audit.
This is an outbound event subscription, not a dependency on the Audit module.

## 6. Interfaces and interactions

- Authorisation contract consumed by every module and API endpoint.
- Actor identity supplied to `MOD-FND-02` for audit records.
- Role/permission queries used by frontend for presentation only (never as the security boundary).

## 7. Relevant PRD sections

§2 (roles and permissions), §24.9, §25 decisions 18–20.

## 8. Relevant approved clarification IDs

CLAR-001, CLAR-002, CLAR-005, CLAR-006 (J1–J9, P1–P5), CLAR-004 (archive vs delete).

## 9. Known unresolved requirement dependencies

None that block the foundation slice. Future permission-granularity refinements remain
`OPEN` elsewhere and are not required for the approved baseline.

## 10. Proposed implementation sequence

Phase 1 (foundation). Prerequisite for all other modules.

## 11. Current status

`IMPLEMENTED — Slice 1 and Slice 2A accepted`.

Slice 1 (non-audited identity core and administration) was accepted by the project owner
on 2026-12-05 and committed to `feature/m1-fnd-01-identity`.

Slice 2A (ordinary two-Admin system-administrator grant workflow) was accepted by the
project owner on 2026-12-10 and checkpointed to `feature/m1-fnd-01-identity`. It adds the
request/approve/reject workflow for granting the built-in Admin role, separation of
duties, the second-active-Admin rule, approval-time permission snapshot and database
integrity constraints.

Not implemented: G4 single-Admin exception, independent review, `.review` permission
usage, field-visibility UI, full role-version history UI and FND-02 durable audit
persistence.
