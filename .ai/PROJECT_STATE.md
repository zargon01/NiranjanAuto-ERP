# Niranjan Auto ERP — Project State

## Project Information

Project: Niranjan Auto Manufacturing Management & CRM System

Current PRD: Project_PRD.1.1.md
Historical PRD: Project_PRD.1.0.md

Current development stage: **Engineering — baseline approved; milestone roadmap awaiting approval**

Application implementation status: **Not started.**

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
- [ ] Master milestone roadmap — DRAFT — AWAITING OWNER APPROVAL
- [ ] Architecture documentation
- [ ] Database design
- [ ] API contracts
- [ ] Security architecture
- [ ] Module designs and module acceptance criteria
- [ ] Milestone acceptance criteria
- [ ] Sprint planning
- [ ] Application implementation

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

Branch: `docs/engineering-baseline`
Parent HEAD: `fb453ef docs: add project gitignore, AI context and engineering skills`

Main branch: `fb453ef`, matching `origin/main`.

Working tree before the documentation checkpoint: `.ai/PROJECT_STATE.md` modified;
module documents, ADR-0003/0004/0005, EES v0.1/v0.2 and the master milestone plan
untracked. A documentation-only checkpoint is committed on this branch. Nothing is
pushed to `main` or to the remote.

The feature branch `docs/engineering-baseline` is based on the latest `origin/main`.
No application code is committed.

## Active Milestone

None. The master milestone roadmap is awaiting owner approval; no milestone is authorised.

## Active Sprint

Not yet defined.

## Active Task

Owner review of `.ai/planning/MASTER_MILESTONE_PLAN.md`. On approval, proceed to the M1
module design for FND-01 and FND-02, including the owner decision on D-036–D-038.

## Last Verified Session

2026-12-03 — Targeted consistency review of EES v0.2 completed against the PRD,
ADR-0001/0002/0003 and the clarification register. EES v0.2 approved as the engineering
baseline (A11), with all unresolved decisions preserved. Technology stack A1–A9 approved
and recorded in ADR-0004; A10 deferred. Acceptance-criteria process A12 approved and
recorded in ADR-0005. Affected skills corrected so PostgreSQL cites ADR-0004, not
ADR-0001. Master milestone roadmap drafted and awaiting approval. No PRD, accepted ADR or
clarification register was modified. Application implementation remains NOT STARTED.

Prior session (2026-12-01): CLAR-024, CLAR-025, CLAR-026, CLAR-027 and CLAR-087 recorded
as `APPROVED`; requirement analysis paused under ADR-0002. PRDs verified unmodified after
every change (`git diff --quiet -- Project_PRD.1.0.md Project_PRD.1.1.md`).

## Next Action

Owner review and approval of the master milestone roadmap. Do not begin M1 module design
until the roadmap is approved. When M1 design begins, raise D-036, D-037 and D-038 as
targeted decisions under ADR-0002 P6; FND-02 cannot be implemented while they remain
unresolved.

## Important Constraints

- Do not modify the PRD without approval.
- Do not implement unresolved business decisions as established facts.
- Do not start module implementation before the module design and acceptance criteria are approved.
- Do not start milestone implementation before the milestone acceptance criteria are approved.
- Do not resolve open clarifications to satisfy acceptance criteria.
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
| `.ai/engineering/EES_v0.2.md` | Engineering Execution Specification — APPROVED baseline |
| `.ai/engineering/EES_v0.1.md` | Historical EES draft, retained for reference |
| `.ai/planning/MASTER_MILESTONE_PLAN.md` | Master milestone roadmap — DRAFT, awaiting approval |
| `.ai/context/modules/MODULE_CATALOGUE.md` | Approved 18-module catalogue |
| `.ai/requirements/CLARIFICATION_REGISTER.md` | Single source of truth for clarification status |
| `.ai/requirements/REQUIREMENT_GAP_REPORT.md` | Requirement IDs, contradictions, dependency matrix |
| `.ai/requirements/CLAR-061-SECTION26-RECONSTRUCTION.md` | §26 evidence inventory |
