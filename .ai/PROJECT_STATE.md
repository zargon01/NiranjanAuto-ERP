# Niranjan Auto ERP — Project State

## Project Information

Project: Niranjan Auto Manufacturing Management & CRM System

Current PRD: Project_PRD.1.1.md
Historical PRD: Project_PRD.1.0.md

Current development stage: **Engineering — M1/FND-01 Slice 2A accepted and checkpointed**

Application implementation status: **Slice 1 accepted by the project owner on 2026-12-05 and
committed. Slice 2A (ordinary two-Admin system-administrator grant workflow) was accepted by
the project owner on 2026-12-10 and checkpointed to `feature/m1-fnd-01-identity`.**

## Requirement Status

PRD v1.1 is the current authoritative requirements document.

Requirement analysis remains paused under
`.ai/decisions/ADR-0002-ENGINEERING-PHASE-TRANSITION.md`.

Baseline carried into engineering:

| Status | Count |
|---|---|
| `APPROVED` — authoritative and binding | 15 |
| `ANSWERED` — resolved by reference, not formally approved | 1 |
| `OPEN` — frozen, raised only when blocking | 71 |
| Total records | 87 |

Approved records: CLAR-001, 002, 003, 004, 005, 006, 007, 008, 009, 012, 024, 025, 026,
027, 087.

Answered: CLAR-035.

CLAR-086 remains `OPEN` in the register. Its question is answered for engineering by the
owner-approved acceptance-criteria process in ADR-0005; the register status is unchanged
because the owner has not authorised a status change.

Requirement classification continues to apply:
- Confirmed
- Proposed
- Assumption
- Clarification Required
- Deferred

Do not assume every PRD statement is an approved implementation decision.
Do not treat an `OPEN` record's recommendation as a decision.
Do not promote a record's status because analysis has paused.

## Engineering Status

- [x] PRD analysis
- [x] Requirement register
- [x] Ambiguity register
- [x] Engineering Execution Specification — EES v0.2 — **APPROVED — ENGINEERING BASELINE (2026-12-03)** (v0.1 retained as historical draft)
- [x] Module catalogue (boundaries APPROVED via ADR-0003; implementation not started)
- [x] Technology stack selection — A1–A9 approved 2026-12-03; recorded in ADR-0004
- [x] Acceptance-criteria process — A12 approved 2026-12-03; recorded in ADR-0005
- [x] Master milestone roadmap — **APPROVED BASELINE — OWNER APPROVED (2026-12-03)** — implementation not yet authorised
- [ ] FND-01 design proposal — **REVISED PROPOSAL v0.3 — AWAITING OWNER APPROVAL**
- [x] Argon2id parameter record — development baseline measured and recorded in ADR-0006
- [ ] Architecture documentation
- [ ] Database design (Slice 1 schema implemented; broader design documentation pending)
- [ ] API contracts (Slice 1 OpenAPI generated; formal contract document pending)
- [ ] Security architecture
- [ ] Module designs and module acceptance criteria
- [ ] Milestone acceptance criteria
- [ ] Sprint planning
- [x] Slice 1 application implementation — **ACCEPTED BY OWNER (2026-12-05) — CHECKPOINT COMMITTED**
- [x] Slice 2A system-administrator grant workflow — **ACCEPTED BY OWNER (2026-12-10) — CHECKPOINT COMMITTED**

## AI Workspace Status

- [x] AGENTS.md
- [x] OpenCode configuration (`opencode.jsonc`)
- [x] Requirement Manager (`.opencode/agents/requirement-manager.md`)
- [x] Requirement management skill (`.opencode/skills/prd-management/`)
- [ ] Project Planner
- [ ] Engineering agents
- [ ] Security agents
- [ ] Master Orchestrator
- [ ] Development commands
- [ ] Session recovery system

## Current Git Information

Branch: `feature/m1-fnd-01-identity`
HEAD: `969983a825a429bfd910d9fff89f73242f7620d3` — Slice 1 checkpoint.

Slice 2A was accepted by the project owner on 2026-12-10 and is checkpointed on the
feature branch. The exact Slice 2A commit is recorded in `git log`.

Main branch: `fb453ef`, unchanged. The Slice 1 checkpoint was pushed only to the feature
branch. Main was not modified and no merge was performed.

Committed in the Slice 1 checkpoint: the accepted `backend/`, `frontend/` and `infra/`
implementation, the initial identity migration, tests, the Argon2id ADR, the Slice 1
implementation note, and this project-state/document-index update.

Deliberately left uncommitted: the unapproved FND-01 design proposal, the owner-review
pack, and the unrelated pre-existing EES v0.2 and master milestone plan edits.

## Active Milestone

**M1 — Platform Foundation and Secure Access.** FND-01 Slice 1 and Slice 2A are accepted
and checkpointed. Audited operations remain blocked by FND-02.

## Active Sprint

Slice 2A delivery — **complete and owner-accepted**. No later sprint has started.

## Active Task

None. G4, FND-02 persistence and other modules must not begin until separately authorised.

## Last Verified Session

2026-12-10 — M1/FND-01 Slice 2A (ordinary two-Admin system-administrator grant workflow)
was implemented, tested and made available in the live preview. Delivered: a dedicated
request/approve/reject workflow for granting the built-in Admin role to an existing user;
mandatory reason and optional decision note; separation of duties and the second-active-
Admin requirement; approval-time permission snapshot pinned to the Admin role version;
database constraints preventing an Admin grant outside an authorised request; a shared
role-assignment service preserving Slice 1 behaviour; a React admin screen, navigation,
route guard and a user-detail "Request Admin access" action; and an additive migration.

Verification executed on 2026-12-10:

- Backend: `pytest` — **77 passed** (25 new grant tests); Ruff — clean; mypy — clean
  across 41 source files.
- Frontend: `vitest` — **14 passed** (5 new grant UI tests); ESLint — clean; Prettier
  check — clean; production build — succeeded.
- Migration: fresh upgrade, idempotent repeat, double seed, downgrade and re-upgrade
  verified on a disposable database; the development database was upgraded to
  `5f1c2d3e4a6b`.
- Concurrency: genuine separate-session tests for concurrent approvals and concurrent
  approval/deactivation passed.
- Live end-to-end: request remained pending with no role change; self-decision and
  beneficiary-decision blocked; second Admin approval applied the role and snapshot;
  second decision conflicted; duplicate/already-Admin requests blocked; grant assignment
  later revoked through ordinary role administration while retaining the approved trace.
- Live preview: backend health/readiness 200; frontend 200; Vite `/api` proxy 200;
  OpenAPI exposes all four grant endpoints.

The project owner completed live-preview testing and formally accepted Slice 2A on
2026-12-10. Slice 2A was checkpointed and pushed to `feature/m1-fnd-01-identity` only.
G4, independent review, `.review`, FND-02 durable audit persistence and other modules were
not started. No PRD, accepted ADR, roadmap or clarification status was modified.

The checkpoint also tracks `frontend/src/lib/api.ts` and `frontend/src/lib/types.ts`,
which the previous `.gitignore` rule unintentionally excluded, and narrows that rule to
the repository root.

2026-12-05 — Slice 1 of M1/FND-01 was implemented, tested and made available in the live
preview. Delivered: FastAPI backend with PostgreSQL 17, SQLAlchemy 2.x and Alembic; database
sessions with CSRF and session-fixation protection; Argon2id password hashing; forced
first-login/reset password change; login rate limiting and temporary lockout; admin-driven
user lifecycle (create, edit, deactivate, reactivate, reset password, unlock, role
assignment, session listing and revocation); role and permission administration with
immutable built-in roles and versioned role changes; backend permission enforcement with
default deny; bootstrap/self-hosted recovery CLI guarded by a recovery secret; React +
TypeScript + Vite + Tailwind frontend with login, forced password change, dashboard, user
administration, role administration and permission catalogue screens; health and readiness
endpoints.

Verification executed on 2026-12-05:

- Backend: `pytest` — **52 passed**; Ruff — clean; mypy — clean across 38 source files.
- Frontend: `vitest` — **9 passed**; ESLint — clean; Prettier check — clean; production
  build — succeeded (348 kB JS / 17.6 kB CSS before gzip).
- Live preview: backend `http://127.0.0.1:8000` health/readiness 200; frontend
  `http://127.0.0.1:5173` 200; Vite `/api` proxy 200. End-to-end smoke checks covered
  login, forced password change, default-deny access, lockout/unlock, role create/delete,
  and logout.
- Shared form controls were corrected to forward refs so React Hook Form registers inputs
  correctly; login and all other forms were re-tested.
- Argon2id benchmark: hash mean 43.4 ms, verify mean 44.9 ms at
  `t=3, m=64 MiB, p=4`; recorded in ADR-0006.

The project owner completed live-preview testing and formally accepted M1/FND-01 Slice 1 on
2026-12-05. The accepted implementation was checkpointed and pushed to
`feature/m1-fnd-01-identity` only.

2026-12-03 — The project owner formally approved the Master Milestone Plan v1.2 as the
project planning baseline. The approval covers R1–R7, the independent FND-01/FND-02 gates,
the M9/M10 split, the optional RWK→SCH integration, M11's dependency on both, M12 CRM
deferral, the three readiness states, the fourteen-module FND-02 audit-event contract
dependency, AUD1–AUD6, the dual critical path and all documentation, testing, live-preview,
owner-acceptance and Git checkpoint rules. The plan is now
`APPROVED BASELINE — OWNER APPROVED — IMPLEMENTATION NOT YET AUTHORISED`.

The FND-01 design proposal was produced for owner review. It covers scope, traceability,
authentication and session lifecycle, account/profile association, RBAC, account
administration, the FND-02 event contract, database entities, APIs, screens, threats,
validation, testing, proposed acceptance criteria, milestone contribution, risks and an
implementation task breakdown. It remains a proposal: no module design is approved by the
roadmap, and no code, schema, migration or API exists.

The owner reviewed v0.1 and requested five targeted clarifications. v0.2 records: the
authentication-versus-audit implementation boundary for successful login, failed login,
lockout, logout and session revocation; the classification of the 128-character maximum,
the password-differ rule and reactivation password reset; FND-02 ownership of audit
permission definitions with FND-01 storage and evaluation; the ordinary-role versus
business-approval versus Admin-grant workflow and its transaction boundaries; and a
39-criterion acceptance table with traceability, status, pass conditions, dependencies and
owner approval status. No approved requirement, PRD, ADR, clarification record or module
boundary was changed.

The owner then requested a final narrowly scoped consistency review. v0.3 was corrected in
place and additionally records: Admin unlock as a PROPOSED audit event (CLAR-006 J6 requires
the behaviour but J8 names only "lockouts"), with the matrix, readiness conditions and AC-24
aligned; the G4 distinction between legitimate historical deactivation and deactivation used
to manufacture eligibility, including an explicit anti-manufacture prohibition that does not
permanently disqualify a remaining Admin; G4 review rules that bar the requester and
beneficiary from reviewing, require the review permission, and separate confirmation from
revocation under normal role-administration authority; and the PermissionCatalogueRegistrar's
migration-safety rules, including no runtime application code, idempotent registration,
conflict rejection, upgrade behaviour and rollback that cannot delete a referenced permission.
No approved source was modified and no implementation started.

The owner then requested one final correction pass before approval. v0.3 was updated in place
to make the G4 anti-manufacture test objective: relevant operations are Admin deactivation and
Admin-role removal; the recorded actor, target, before/after active-Admin count and request
ordering are used; a genuine historical operation before the request is distinguished from an
operation at or after request creation; the duration is a PROPOSED cooling-off period, not an
intent inference. Registrar downgrade protection now checks every `role_versions` and
`role_version_permissions` record, not only current assignments, relies on `ON DELETE RESTRICT`
as the final database safeguard, fails safely without modifying records, and documents
forward-migration recovery. AC-15's deletion-reason requirement is confirmed as FIXED under
CLAR-004 F4. AC-19 now separates approved G4 requirements from proposed anti-manufacture,
reviewer-eligibility and confirmation/revocation rules and remains BLOCKED. The
module-versus-M1 separation is recorded as an existing approved decision under ADR-0005 and
the approved roadmap, not as a new owner decision. No approved source was modified and no
implementation started.

The owner then requested a final technical verification before approval. The proposal was
checked against its own transaction boundaries and schema rather than against earlier
summaries. The G4 "same transaction" clause was removed because §9.4 makes request, decision
and review separate transactions, a deactivation is its own transaction, and a grant
approval only applies the grant; the actor, target, causation and ordering checks remain.
The permission-reference inventory was verified: `role_version_permissions`,
`system_admin_grant_request_permissions`, `role_template_permissions` and
`field_visibility_rules` all carry `permissions.id` foreign keys with `ON DELETE RESTRICT`,
and the registrar/downgrade rules now cover all four. The 39 criteria remain uniquely
identified and traceable. A concise owner-review pack was created at
`.ai/planning/FND-01-OWNER-REVIEW.md`. No PRD, accepted ADR, clarification record, module
boundary or roadmap content was modified, and no implementation started.

Earlier this session: the v1.2 FND-02 dependency clarification established that FND-02 is a
mandatory contract dependency for fourteen modules but gates audited operations, not design
or non-audited work. The accepted-milestone critical path still passes through FND-02; the
design/non-audited path does not. No ADR-0003 change is required.

Earlier this session: targeted consistency review of EES v0.2; EES approved as the
engineering baseline (A11); technology stack A1–A9 recorded in ADR-0004 (A10 deferred);
acceptance-criteria process A12 recorded in ADR-0005; skills corrected so PostgreSQL cites
ADR-0004. No PRD, accepted ADR or clarification register was modified. Application
implementation remains NOT STARTED.

Prior session (2026-12-01): CLAR-024, CLAR-025, CLAR-026, CLAR-027 and CLAR-087 recorded
as `APPROVED`; requirement analysis paused under ADR-0002. PRDs verified unmodified after
every change (`git diff --quiet -- Project_PRD.1.0.md Project_PRD.1.1.md`).

## Next Action

Slice 1 and Slice 2A are accepted, checkpointed and pushed to
`feature/m1-fnd-01-identity`.

Do not begin G4, independent review, FND-02 durable audit persistence or another module
without separate authorisation. Keep FND-02-dependent audited operations blocked until
their decisions are approved. Do not merge into main without explicit approval.

## Important Constraints

- Do not modify the PRD without approval.
- Do not implement unresolved business decisions as established facts.
- Do not treat the approved roadmap as approval of any module design, criteria or implementation.
- Do not start module implementation before the module design and acceptance criteria are approved.
- Do not start milestone implementation before the milestone acceptance criteria are approved.
- Do not let a blocked module block an independently executable module in the same milestone.
- Do not resolve open clarifications to satisfy acceptance criteria.
- Create and push a milestone checkpoint only after explicit owner milestone acceptance, and only to the designated implementation branch. Never push unaccepted work to main.
- Do not raise new clarification rounds while analysis is paused; apply ADR-0002 P6.
- Do not develop directly on main.
- Do not perform destructive operations without approval.
- Do not push to main or release without approval.
- Maintain persistent engineering records.

## Document Index

| Document | Purpose |
|---|---|
| `AGENTS.md` | AI engineering instructions and governance |
| `Project_PRD.1.1.md` | Authoritative product requirements |
| `Project_PRD.1.0.md` | Historical requirements |
| `.ai/decisions/ADR-0001-TECHNOLOGY-STACK.md` | Fixed core technologies (FastAPI, React, Tailwind) |
| `.ai/decisions/ADR-0002-ENGINEERING-PHASE-TRANSITION.md` | Analysis pause and engineering boundaries |
| `.ai/decisions/ADR-0003-MODULE-CATALOGUE-BASELINE.md` | Owner-approved module catalogue and dependency boundaries |
| `.ai/decisions/ADR-0004-ENGINEERING-STACK-SELECTION.md` | Approved database, data access, API, auth, frontend, testing and tooling stack |
| `.ai/decisions/ADR-0005-ACCEPTANCE-CRITERIA-PROCESS.md` | Owner-approved acceptance-criteria and live-preview process |
| `.ai/decisions/ADR-0006-ARGON2ID-PARAMETERS.md` | Argon2id development parameters, benchmark and production-tuning requirement |
| `.ai/engineering/EES_v0.2.md` | Engineering Execution Specification — APPROVED baseline |
| `.ai/engineering/EES_v0.1.md` | Historical EES draft, retained for reference |
| `.ai/planning/MASTER_MILESTONE_PLAN.md` | Master milestone roadmap — APPROVED BASELINE (owner approved 2026-12-03) |
| `.ai/engineering/FND-01-DESIGN-PROPOSAL.md` | FND-01 Identity, Roles and Permissions — revised design proposal v0.3, awaiting owner approval |
| `.ai/engineering/FND-01-SLICE1-IMPLEMENTATION-NOTE.md` | Slice 1 delivered scope, recovery safeguards, run commands and verification |
| `.ai/engineering/FND-01-SLICE2A-IMPLEMENTATION-NOTE.md` | Slice 2A system-administrator grant workflow scope, migration, APIs, concurrency and verification |
| `.ai/planning/FND-01-OWNER-REVIEW.md` | Concise FND-01 owner-review pack: status, decisions, criteria summary and readiness |
| `.ai/context/modules/MODULE_CATALOGUE.md` | Approved 18-module catalogue |
| `.ai/requirements/CLARIFICATION_REGISTER.md` | Single source of truth for clarification status |
| `.ai/requirements/REQUIREMENT_GAP_REPORT.md` | Requirement IDs, contradictions, dependency matrix |
| `.ai/requirements/CLAR-061-SECTION26-RECONSTRUCTION.md` | §26 evidence inventory |
