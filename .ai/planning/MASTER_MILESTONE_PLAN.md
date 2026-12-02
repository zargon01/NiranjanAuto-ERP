# Master Milestone Plan — Niranjan Auto ERP

| Field | Value |
|---|---|
| Document | Master milestone roadmap |
| Status | **DRAFT — AWAITING OWNER APPROVAL — NOT AUTHORISED FOR IMPLEMENTATION** |
| Version | v1.0 (first roadmap) |
| Date | 2026-12-03 |
| Branch | `docs/engineering-baseline` |
| Basis | `Project_PRD.1.1.md`; ADR-0001–0005; `MODULE_CATALOGUE.md`; 18 module documents; `CLARIFICATION_REGISTER.md`; EES v0.2 |
| Approval | **None. Pending project owner review.** |
| Implementation | **NOT STARTED** |

## 1. Purpose and authority

This document proposes the delivery sequence for the 18 approved modules. It is a
planning artifact only.

- Approval of this roadmap does **not** approve any module design, schema, API contract,
  acceptance criterion or implementation slice.
- Each milestone passes the gates in EES v0.2 §11.2 and the acceptance-criteria process in
  ADR-0005 before implementation begins.
- Each milestone ends with the owner live-preview acceptance gate (EES §11.5).
- No milestone is pushed to `main`. Checkpoints follow the approved Git workflow.
- No business rule is invented here. Where a milestone depends on an `OPEN` record, the
  record is named and must be resolved or isolated before that milestone's implementation.

## 2. Planning constraints

| Constraint | Effect on the roadmap |
|---|---|
| Approved layering (ADR-0003) | Build order follows L0–L10; no milestone may consume a module that is not already delivered. |
| Modular monolith | One deployable backend and one frontend; modules are code boundaries, not services. |
| Approved stack (ADR-0004) | PostgreSQL, SQLAlchemy/Alembic/psycopg 3, REST/OpenAPI, React/Vite/TanStack Query, pytest/Playwright, GitHub Actions. |
| Decimal and unit rules (CLAR-012, CLAR-024–027, CLAR-087) | Material, UoM and calculation milestones must implement the approved precision and formula rules exactly. |
| Immutable history (CLAR-003/004/009) | Ledger, batch and audit milestones must use insert-only records and compensating corrections. |
| Open clarifications (71) | Milestones list their specific blockers. Apply ADR-0002 P6 to one record at a time. |
| Acceptance criteria (ADR-0005) | Criteria are drafted per module and per milestone, traced to sources, and approved by the owner before implementation. |
| Live preview (AGENTS.md §15) | Every milestone has a demonstrable UI scenario and a verified local URL. |
| No production hosting (A10 deferred) | All milestones are developed and previewed locally; deployment is out of scope. |

## 3. Roadmap overview

| # | Milestone | Modules | Layer | Primary business outcome | Status |
|---|---|---|---|---|---|
| M1 | Platform Foundation and Secure Access | FND-01, FND-02 | L0–L1 | Secure login, roles, permissions and an auditable system of record | **BLOCKED** on D-036–D-038 for FND-02 |
| M2 | Master Data and Manufacturing Resources | MDM-01, MCH-01, PRD-01, OPR-01 | L2–L3 | Products, materials, machines and operators can be defined and maintained | Conditional on CLAR-010/011/013/039–041 |
| M3 | Manufacturing Workflow Configuration | WF-01 | L4 | Versioned, resource-assigned workflows per product | Conditional on CLAR-014–018 |
| M4 | Inventory and Stock Ledger | INV-01 | L3 | Traceable stock, reservations and an immutable movement ledger | **BLOCKED** on CLAR-029–037 |
| M5 | Material Calculation | CALC-01 | L5 | Reproducible material requirements from approved formulas | Conditional on CLAR-028 |
| M6 | Production Orders | ORD-01 | L6 | Planned, approved and scheduled production orders with reserved material | Conditional on CLAR-019–023/028 |
| M7 | Production Execution | EXE-01 | L7 | Operators execute operations and record consumption, output and time | Conditional on CLAR-039/041/045–048 |
| M8 | Quality and Batch Traceability | QC-01, BAT-01 | L8 | Inspections, deviations and full batch genealogy | **BLOCKED** on CLAR-049–056 |
| M9 | Scheduling and Rework | SCH-01, RWK-01 | L9 | Resource-aware schedule and controlled rework cycles | Conditional on CLAR-057–060/064–066 |
| M10 | Monitoring, Gantt, ETA and Analytics | MON-01 | L10 | Read-only operational visibility and decision support | Conditional on CLAR-067–069 |
| M11 | Customer and Order Management (CRM) | CRM-01 | L7 | Customer master and customer-order intake | **DEFERRED** pending CLAR-072–075 |

**FND-03** (Platform Configuration, Files and Attachments) is an optional capability. It is
not a mandatory dependency for any milestone and is scheduled only when the first
file-consuming feature is approved. Its module ownership question (D-041) remains open.

## 4. Cross-milestone governance

### 4.1 Gate sequence for every milestone

| Step | Gate | Output |
|---|---|---|
| 1 | Module design proposal | Responsibilities, interfaces, data ownership, schema outline, API outline, threat notes |
| 2 | Module acceptance criteria | Drafted under ADR-0005, traced to PRD/ADR/clarification IDs, owner-approved |
| 3 | Readiness review | EES G1–G8 assessed; blockers isolated or resolved |
| 4 | Implementation | Only the approved slice; no scope expansion |
| 5 | Verification | Unit, integration, API, UI, security, permission, data-integrity and regression tests |
| 6 | Documentation | Module doc, API contract, schema notes, traceability and session log updated |
| 7 | Live preview | Owner inspects the running application and exercises the demonstration script |
| 8 | Milestone acceptance | Owner explicitly accepts; checkpoint committed; next milestone unblocked |

### 4.2 Testing baseline

Every milestone runs, as applicable:

- **Unit** — domain rules, decimal precision, permissions, validators.
- **Integration** — repositories, transactions, constraints, ledger and genealogy integrity.
- **API** — authentication, authorisation, validation, error envelopes, idempotency.
- **Frontend** — components, hooks, forms, permission-aware visibility, loading/error states.
- **E2E** — the milestone's critical workflow in a real browser.
- **Security** — RBAC bypass, injection, session lifecycle, self-approval, upload handling.
- **Migration** — upgrade from the previous schema on a real PostgreSQL instance.
- **Regression** — every defect fixed during the milestone.

Tests reference the requirement IDs they verify. Results are never fabricated.

### 4.3 Documentation baseline

Every milestone updates:

- the affected `.ai/context/modules/MOD-*.md` documents;
- `.ai/engineering/api-contracts/` and `.ai/engineering/database/` as applicable;
- `.ai/engineering/EES_v0.2.md` only if an approved decision changes it;
- `.ai/PROJECT_STATE.md` and the session log;
- `.ai/planning/MASTER_MILESTONE_PLAN.md` status for the milestone.

### 4.4 Live-preview baseline

- PostgreSQL via Docker Compose on `localhost:5432`.
- Backend on `http://localhost:8000`; API docs at `http://localhost:8000/docs`.
- Frontend on `http://localhost:5173`.
- Local-only binding (`127.0.0.1`); no public exposure.
- Test accounts are created by the development seed and never committed.
- Readiness is verified by process, port and HTTP checks before the owner is invited.

### 4.5 Cross-cutting decisions to settle before M1 UI work

| Decision | Why it blocks M1 |
|---|---|
| CLAR-076 browser, device and accessibility targets | Determines layout, component and test scope for every screen |
| CLAR-077 currency, language, timezone and formats | Determines date, number and money rendering across the UI |
| CLAR-078 hosting, backup and recovery | Not needed for local development; needed before any deployment |
| Argon2id parameters | The approved session policy requires parameters tuned to hardware and recorded |

---

## 5. Milestone details

### M1 — Platform Foundation and Secure Access

**Objective and business outcome.** Deliver the engineering skeleton and the identity
foundation: a running application where an Admin can create users, assign roles and
permissions, and users can log in securely. Every subsequent module depends on this.

**Included modules.** FND-01 (Identity, Roles and Permissions); FND-02 (Audit and Activity
History).

**Scope.**

- Repository scaffold: `backend/`, `frontend/`, `infra/`, Docker Compose for PostgreSQL.
- CI: lint, type check, unit/integration tests, migration check, frontend tests.
- Authentication: username/password, Argon2id, forced first-login change, lockout, rate
  limiting, 30-minute idle / 8-hour absolute sessions, immediate revocation.
- Authorisation: three built-in roles, custom roles, module + action permissions,
  multiple-role union, backend enforcement, default deny, separation of duties.
- Audit: append-only event trail, Admin view, Manager own-order view, audited exports.
- Admin shell UI: login, user list, role and permission management.
- `/health` and readiness endpoints; structured logs with request IDs.

**Exclusions.** Operator screens, business master data, file uploads, production data,
email/SMS, MFA/SSO, customer accounts, production hosting.

**Dependencies and sequence.** None business-wise. **FND-02 is blocked by D-036–D-038**
(audit consistency, failure handling, idempotency) and CLAR-071 (immutability mechanism).
FND-01 security-event auditing cannot be completed without an approved audit write
semantics. The owner must decide D-036–D-038 at the M1 design gate.

**Module-level design and approval gates.** Separate design proposals for FND-01 and
FND-02; threat model for authentication and session handling; permission matrix reviewed
against CLAR-001/002; audit event contract reviewed against PRD §19.3.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. An Admin can create an account, assign a role and force a password change; the action is
   audited (CLAR-006 J2, J8; CLAR-007).
2. A user with no permission is denied at the API even when the UI is bypassed
   (CLAR-001; AGENTS.md §5).
3. Five failed logins trigger a 15-minute lockout; the event is audited (CLAR-006).
4. Deactivating a user immediately invalidates active sessions (CLAR-006 J4).
5. Sessions expire after 30 minutes idle and 8 hours absolute (CLAR-006; CLAR-064 pending).
6. An authorised audit reader sees only the entries their role permits; export is
   Admin-only and audited (CLAR-009).
7. Audit rows cannot be updated or deleted through the application (CLAR-003; mechanism
   pending CLAR-071).

**Testing requirements.** Unit tests for permission evaluation and password policy;
integration tests for session revocation and audit writes; API tests for every
authentication and authorisation path; security tests for RBAC bypass and CSRF; migration
test for the initial schema; E2E login and account-administration workflow.

**Documentation deliverables.** FND-01/FND-02 module documents updated; authentication
and permission matrix; audit event catalogue; initial schema notes; API contract for
identity endpoints; ADR for Argon2id parameters if not already recorded.

**Live-preview demonstration.** Owner logs in as Admin, creates a Manager and an Operator,
assigns permissions, triggers a failed-login lockout, resets a password, deactivates a
user and inspects the audit trail.

**Risks and unresolved decisions.** D-036–D-038 (hard blocker for FND-02); CLAR-071;
CLAR-070; F-R1 statutory retention; CLAR-064 (session lifetime placeholder); CLAR-076/077
(UI baseline).

**Exit criteria.** Design and criteria approved; D-036–D-038 decided; all M1 tests pass;
documentation updated; owner accepts the live preview; checkpoint committed.

---

### M2 — Master Data and Manufacturing Resources

**Objective and business outcome.** Enable the business to define what it makes and with
what: materials and units, products and drawings, machines and capacities, operators and
wage visibility.

**Included modules.** MDM-01 (Material and Unit-of-Measure Master); MCH-01 (Machine
Management); PRD-01 (Product Management); OPR-01 (Operator and Workforce Management).

**Scope.**

- Material master with base UoM and material-specific conversions (CLAR-012 T1–T11).
- Decimal scales per UoM and money precision (CLAR-026 Z1–Z10).
- Product master, statuses, code uniqueness, specifications and workflow linkage points.
- Machine master, statuses, capacity basis and maintenance records.
- Operator master, profiles, skills, shift linkage and wage fields with visibility control
  (CLAR-005).
- Master-data CRUD UI with validation, search, archive and permission-aware actions.
- Optional: product drawings via FND-03 when the file capability is approved.

**Exclusions.** Workflow design, inventory transactions, calculation, orders, scheduling,
payroll computation, attendance/clock-in, custom-field platform, customer data.

**Dependencies and sequence.** Requires M1. MDM-01 and MCH-01 can proceed in parallel;
PRD-01 follows MDM-01; OPR-01 follows MCH-01. FND-03 remains optional and does not gate
the milestone.

**Module-level design and approval gates.** Four module design proposals; data ownership
review (who owns material, product, machine and operator records); UoM conversion review;
wage-field visibility threat review; product status and drawing behaviour reviewed against
CLAR-010/011/013.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. A material can be created with a base UoM and conversions; invalid conversions are
   rejected (CLAR-012).
2. Stored decimal scales and rounding follow the approved per-UoM rules (CLAR-026).
3. Product codes are unique and product status follows the approved values (CLAR-010).
4. A product references a material and records its specifications (PRD §3).
5. Machine status transitions and capacity values follow the approved definitions
   (CLAR-039/040).
6. An operator profile can be created and linked to a user account (CLAR-007).
7. Wage and home-address fields are hidden from Manager roles and visible only to Admin;
   every wage view is audited (CLAR-005).
8. Archived records remain referenced by history and are not hard-deleted when referenced
   (CLAR-004).

**Testing requirements.** Unit tests for UoM conversion and decimal rounding; integration
tests for uniqueness, referential integrity and archive behaviour; API authorisation tests
for wage fields; frontend tests for permission-aware forms; E2E master-data creation and
edit workflow; migration tests.

**Documentation deliverables.** Four module documents updated; master-data schema and API
contracts; UoM conversion rules; machine status model; operator field-visibility matrix.

**Live-preview demonstration.** Owner creates a material with conversions, a product with
specifications, a machine with capacity, and an operator linked to a user; verifies that a
Manager cannot see wage fields while Admin can, and that the view is audited.

**Risks and unresolved decisions.** CLAR-010 product status/code; CLAR-011 extended
fields; CLAR-013 drawings; CLAR-039 machine statuses; CLAR-040 capacity basis; CLAR-041
maintenance; CLAR-042 wage scope; CLAR-043 shifts; CLAR-044 productivity; CLAR-045 crew
model. Each must be resolved or isolated before the affected module slice.

**Exit criteria.** Design and criteria approved; all M2 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M3 — Manufacturing Workflow Configuration

**Objective and business outcome.** Let the Admin define versioned, sequential and parallel
manufacturing workflows with operations, resources and configurable fields, so production
can be planned reproducibly.

**Included modules.** WF-01 (Manufacturing Workflow and Versioning).

**Scope.**

- Workflow creation per product; multiple workflows per product.
- Immutable versions once used; activation and retirement rules.
- Sequential and parallel operation structure, join semantics and operation configuration.
- Resource assignment at operation level (machine, operator skill, duration).
- Configurable operation fields and validation/visibility rules within approved limits.
- Workflow designer UI with draft, review and activate states.

**Exclusions.** Workflow execution, order-specific overrides, quality decisions, material
calculation, scheduling.

**Dependencies and sequence.** Requires M2 (product, material, machine, operator). M4
(inventory) and M5 (calculation) depend on WF-01, so this milestone is on the critical path.

**Module-level design and approval gates.** Workflow version state machine reviewed against
CLAR-015; parallel join semantics reviewed against CLAR-017; operation ownership reviewed
against CLAR-014/016; designer field model reviewed against CLAR-011/063.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. An Admin can create a workflow for a product with sequential and parallel operations
   (PRD §4).
2. A workflow can have multiple versions; a used version cannot be edited silently
   (CLAR-015).
3. An in-flight order keeps its pinned version; switching follows the approved rule
   (CLAR-015).
4. Parallel branches join according to the approved quantity rule (CLAR-017).
5. Operations reference approved machines and operator requirements (PRD §4.9).
6. Only authorised roles create, edit, activate or retire workflows (CLAR-014).
7. Invalid workflow structures are rejected with actionable errors.

**Testing requirements.** Unit tests for version immutability and join rules; integration
tests for workflow-resource references; API tests for state transitions and permissions;
frontend tests for the designer; E2E create → version → activate workflow; migration tests.

**Documentation deliverables.** WF-01 module document updated; workflow state machine;
operation and join semantics; designer field catalogue; API contract.

**Live-preview demonstration.** Owner builds a two-operation workflow with a parallel
branch for a product, creates a second version, activates it, and shows that the first
version remains unchanged.

**Risks and unresolved decisions.** CLAR-014 workflow ownership; CLAR-015 version
lifecycle; CLAR-016 field ownership; CLAR-017 parallel joins; CLAR-018 machine
concurrency; CLAR-063 validation rules.

**Exit criteria.** Design and criteria approved; all M3 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M4 — Inventory and Stock Ledger

**Objective and business outcome.** Provide an auditable, traceable inventory of raw
material, work in progress, finished goods, scrap and byproducts, with reservations that
prevent double allocation.

**Included modules.** INV-01 (Inventory and Ledger).

**Scope.**

- Stock records by material, location and state; derived balances from an immutable ledger.
- Receipts, issues, returns, adjustments, reservations and releases.
- Reservation concurrency control and availability queries.
- WIP and finished-goods states; scrap and byproduct categories.
- Stock-adjustment approval and reason capture.
- Inventory UI: stock list, movements, reservations, adjustment requests.

**Exclusions.** Material calculation, production orders, scheduling, costing, warehouse
transfers, dispatch, lot genealogy (BAT-01).

**Dependencies and sequence.** Requires M2 (material/UoM). Independent of WF-01 for the
core ledger; M5 (CALC-01) depends on INV-01. **This milestone is blocked** by unresolved
inventory model decisions.

**Module-level design and approval gates.** Inventory model review (warehouse/location,
states, lots); reservation and locking design; ledger immutability and correction design;
adjustment approval matrix reviewed against CLAR-033.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. Every stock change creates an immutable ledger transaction; balances are derived, not
   edited directly (CLAR-003).
2. Receipts, issues, returns and adjustments update the correct stock state (PRD §7).
3. A reservation prevents the same quantity being allocated twice under concurrent
   requests (PRD §7.4).
4. Stock adjustments require the approved role and a mandatory reason; the action is
   audited (CLAR-033; CLAR-070 pending).
5. Quarantine, rejected and damaged material occupy distinct states if approved
   (CLAR-031).
6. A material lot can be recorded on receipt and consumption if approved (CLAR-030).
7. Historical transactions remain readable after a compensating correction (CLAR-004).

**Testing requirements.** Unit tests for balance derivation and reservation rules;
integration tests with real PostgreSQL row locking and concurrent reservation attempts;
API tests for adjustment permissions; data-integrity tests for ledger immutability; E2E
receive → reserve → issue → correct; migration tests.

**Documentation deliverables.** INV-01 module document updated; inventory state model;
ledger transaction catalogue; reservation algorithm; schema and API contracts.

**Live-preview demonstration.** Owner receives material, reserves it for a planned order,
attempts a conflicting reservation, issues material, records scrap and performs an audited
adjustment, then shows the derived balance and full movement history.

**Risks and unresolved decisions.** **CLAR-029** locations; **CLAR-030** lots; **CLAR-031**
states; **CLAR-032** returns; **CLAR-033** adjustments; **CLAR-034** WIP/FG; **CLAR-036**
scrap categories; **CLAR-037** reclassification; **CLAR-038** valuation; CLAR-058
quarantine. The inventory model cannot be finalised until the owner decides the applicable
records.

**Exit criteria.** Blocking clarifications resolved or isolated behind approved seams;
design and criteria approved; all M4 tests pass; documentation updated; owner accepts the
live preview; checkpoint committed.

---

### M5 — Material Calculation

**Objective and business outcome.** Produce reproducible, versioned material requirements
from approved formulas, with manual overrides controlled by reason and approval.

**Included modules.** CALC-01 (Material Calculation Engine).

**Scope.**

- Two approved calculation types and the C1–C23 decisions (CLAR-024).
- Required input validation and explicit blocking when inputs are missing (CLAR-025).
- Per-UoM precision, rounding at commitment boundaries, money at two decimals (CLAR-026).
- Configurable formula parameters; no expression language or scripting.
- Candidate-stock estimation and final calculation stages; inventory-driven estimation.
- Override workflow with mandatory reason and consequence-based approval (CLAR-027).
- Calculation record with pinned inputs, workflow version and formula version.
- Calculation UI: inputs, preview, warnings, override and approval.

**Exclusions.** Nesting optimisation (CLAR-087 out of scope), automatic formula authoring,
production-order lifecycle, reservation changes on recalculation.

**Dependencies and sequence.** Requires M2, M3 and M4. M6 (ORD-01) depends on CALC-01.

**Module-level design and approval gates.** Calculation method catalogue; precision and
rounding review; override threshold and approval design; version pinning and reproducibility
review; inventory estimation contract with INV-01.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. Each approved calculation type produces the documented result for the PRD §6.2 example.
2. Missing mandatory inputs block calculation with an explicit error (CLAR-025).
3. Stored and rounded values follow the approved per-UoM scale (CLAR-026).
4. Overrides require a reason; significant overrides require the approved second approval
   (CLAR-027).
5. A calculation record reproduces the same result from its pinned inputs and versions.
6. Recalculation creates a new revision and does not silently change reservations
   (CLAR-028 pending).
7. The engine uses inventory availability only through the approved INV-01 interface.

**Testing requirements.** Unit tests for every formula and rounding boundary; integration
tests for inventory estimation and version pinning; API tests for override approval; data
tests for reproducibility; E2E calculate → override → approve → recalculate; migration
tests.

**Documentation deliverables.** CALC-01 module document updated; formula catalogue;
precision rules; override policy; calculation record schema; API contract.

**Live-preview demonstration.** Owner calculates material for a product from stock, sees
candidate stock and the final requirement, applies an override with a reason, requests the
required approval, and recalculates to show a new revision without changing reservations.

**Risks and unresolved decisions.** CLAR-028 recalculation and reservations; CLAR-038
valuation if costing enters scope; CLAR-087 boundaries (approved; nesting excluded);
interaction with CLAR-019 order lifecycle.

**Exit criteria.** Design and criteria approved; all M5 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M6 — Production Orders

**Objective and business outcome.** Let Managers create, approve, schedule and track
production orders with pinned workflows, calculated material and reserved inventory.

**Included modules.** ORD-01 (Production Order Management).

**Scope.**

- Order creation, numbering, priority, deadline, quantity and product selection.
- Lifecycle states and approval steps as approved.
- Workflow-version pinning and order-level configuration within approved limits.
- Material requirement attachment from CALC-01 and reservation through INV-01.
- Order editing, cancellation and closure rules.
- Order UI: list, detail, timeline, material panel and approval actions.

**Exclusions.** Execution recording, quality, scheduling algorithm, customer orders,
invoicing, costing.

**Dependencies and sequence.** Requires M2, M3, M4, M5. M7 (EXE-01) and M8 (BAT-01)
depend on ORD-01.

**Module-level design and approval gates.** Order lifecycle state machine reviewed against
CLAR-019; numbering reviewed against CLAR-020; priority and deadline reviewed against
CLAR-021/022; cancellation semantics reviewed against CLAR-023; recalculation interaction
reviewed against CLAR-028.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. An authorised user creates an order with a unique system-generated number (CLAR-020).
2. The order follows the approved lifecycle and only permitted transitions are accepted
   (CLAR-019).
3. Priority and required completion date behave as approved (CLAR-021/022).
4. The order pins a workflow version and cannot silently switch after production starts
   (CLAR-015).
5. Material requirements come from an approved calculation and reservations are created
   through INV-01 (PRD §5.3).
6. Cancellation releases reservations and handles WIP and scrap as approved (CLAR-023).
7. Unauthorised roles cannot create, approve or cancel orders (CLAR-001/002).

**Testing requirements.** Unit tests for lifecycle transitions and validation; integration
tests for reservations and workflow pinning; API tests for permissions and errors;
concurrency tests for duplicate numbers; E2E create → approve → reserve → cancel; migration
tests.

**Documentation deliverables.** ORD-01 module document updated; lifecycle state machine;
numbering rules; order schema; API contract.

**Live-preview demonstration.** Owner creates an order, approves it, attaches the
calculated material, shows reserved stock, changes priority, and cancels a second order to
show reservation release and audit entries.

**Risks and unresolved decisions.** CLAR-019 lifecycle; CLAR-020 numbering; CLAR-021
priority; CLAR-022 deadline; CLAR-023 cancellation; CLAR-028 recalculation; CLAR-064
calendar for ETA.

**Exit criteria.** Design and criteria approved; all M6 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M7 — Production Execution

**Objective and business outcome.** Enable operators to execute assigned operations and
record start, pause, completion, consumption, output and time, giving Managers real
production status.

**Included modules.** EXE-01 (Production Execution).

**Scope.**

- Operator task list and operation detail.
- Start, pause, resume, complete and fail transitions as approved.
- Material issue and consumption recording through INV-01.
- Good quantity, rejected quantity and scrap recording.
- Time capture from events, with manager correction and audit.
- Operation instructions and optional attachments through FND-03.
- Execution UI optimised for shop-floor tablets.

**Exclusions.** Quality decisions, batch genealogy, rework, scheduling, analytics.

**Dependencies and sequence.** Requires M2, M3, M4, M6. M8 (QC-01, BAT-01) depends on
EXE-01.

**Module-level design and approval gates.** Operation state machine reviewed against
CLAR-046/047; time capture reviewed against CLAR-048; operator assignment reviewed against
CLAR-045; consumption and output integration reviewed with INV-01; tablet UX reviewed
against CLAR-076.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. An operator sees only assigned operations and permitted actions (CLAR-001/002).
2. Operation transitions follow the approved state machine (CLAR-046).
3. Pause, hold and cancel behave as approved, including downstream effects (CLAR-047).
4. Durations are captured from events and can be corrected only by an authorised role,
   with audit (CLAR-048).
5. Consumption and good/rejected output update inventory through INV-01 (PRD §12).
6. The operator cannot record output beyond permitted limits without the approved
   deviation path.
7. The interface is usable on the approved tablet size and accessible per CLAR-076.

**Testing requirements.** Unit tests for state transitions and quantity rules; integration
tests for consumption and output postings; API tests for operator permissions; security
tests for cross-operator access; frontend tests for tablet layouts; E2E start → pause →
complete with consumption; migration tests.

**Documentation deliverables.** EXE-01 module document updated; operation state machine;
time-capture rules; operator UI guide; API contract.

**Live-preview demonstration.** Owner logs in as an operator on a tablet-sized viewport,
starts an operation, records consumption and partial output, pauses, resumes, completes,
and then shows the Manager view of the updated order.

**Risks and unresolved decisions.** CLAR-039 machine status; CLAR-041 maintenance;
CLAR-045 crew model; CLAR-046 transitions; CLAR-047 pause/cancel; CLAR-048 time capture;
CLAR-056 output shortfall into the next operation.

**Exit criteria.** Design and criteria approved; all M7 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M8 — Quality and Batch Traceability

**Objective and business outcome.** Record inspections, deviations and quality decisions,
and provide end-to-end batch genealogy for recall and customer complaint analysis.

**Included modules.** QC-01 (Quality and Defect Management); BAT-01 (Batch and
Traceability).

**Scope.**

- Inspection definitions per operation and product; boolean, numeric and selectable checks.
- Inspection recording, approval and rejection with reasons.
- Deviations, defect categories and disposition (hold, rework, scrap) as approved.
- Batch creation, statuses, numbering and parent-child genealogy.
- Material lot and operator linkage in the genealogy.
- Batch merge and split rules as approved.
- Quality and batch UI: inspection queue, batch detail, genealogy view.

**Exclusions.** Automatic rework creation, supplier quality, customer complaints, costing,
recall workflow automation.

**Dependencies and sequence.** Requires M7 (EXE-01), M4 (INV-01) and M3 (WF-01). QC-01 and
BAT-01 can proceed in parallel; BAT-01 consumes QC events without owning quality decisions.
M9 (RWK-01) depends on both.

**Module-level design and approval gates.** Inspection result model reviewed against
CLAR-049; mandatory-inspection rule against CLAR-050; rejection disposition against
CLAR-051; deviation rejection against CLAR-052; batch status and numbering against
CLAR-053; batch size and rounding against CLAR-054; merge genealogy against CLAR-055;
downstream shortfall against CLAR-056.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. An inspection can record boolean, numeric-with-tolerance and selectable results
   (CLAR-049).
2. Inspection requirements follow the approved per-operation configuration (CLAR-050).
3. Rejected units move to the approved holding state and cannot enter finished goods
   (CLAR-051).
4. A rejected deviation returns to the operator with a reason and makes no inventory
   change (CLAR-052).
5. A batch has a unique number and follows the approved status set (CLAR-053).
6. Batch genealogy links every consumed lot and produced batch; a merged batch retains all
   parents (CLAR-055).
7. Quality decisions remain owned by QC-01; BAT-01 never mutates them (ADR-0003).
8. A recall query can trace from a finished batch back to source lots and forward to
   affected batches.

**Testing requirements.** Unit tests for inspection evaluation and genealogy traversal;
integration tests for quality-event consumption and batch linkage; API tests for quality
permissions; data-integrity tests for genealogy immutability; E2E inspect → reject → hold →
rework decision; migration tests.

**Documentation deliverables.** QC-01 and BAT-01 module documents updated; inspection
model; batch state machine; genealogy schema; recall query contract; API contracts.

**Live-preview demonstration.** Owner records an inspection with a failed numeric check,
holds the units, views the batch genealogy back to material lots, and runs a forward trace
to the affected finished batch.

**Risks and unresolved decisions.** **CLAR-049–052** quality semantics; **CLAR-053–056**
batch semantics; CLAR-030 lots; CLAR-058 quarantine; CLAR-062 measurement fields; CLAR-063
validation rules.

**Exit criteria.** Blocking clarifications resolved or isolated; design and criteria
approved; all M8 tests pass; documentation updated; owner accepts the live preview;
checkpoint committed.

---

### M9 — Scheduling and Rework

**Objective and business outcome.** Produce a resource-aware schedule with ETA inputs and
manage rework cycles without corrupting inventory or genealogy.

**Included modules.** SCH-01 (Scheduling and Resource Recommendation); RWK-01 (Rework
Management).

**Scope.**

- Working calendar: shifts, working days, holidays and closures.
- Scheduling horizon and granularity; reschedule triggers.
- Machine and operator availability; conflict detection and override policy.
- Schedule UI: timeline, resource view and manual adjustment.
- Rework initiation, approval, material requirements and attempt limits.
- Rework linkage to the original batch and operation.
- Optional rework scheduling through SCH-01.

**Exclusions.** Optimisation engine, automatic nesting, dispatch, costing, customer
delivery scheduling.

**Dependencies and sequence.** Requires M6, M7, M8. SCH-01 and RWK-01 may proceed in
parallel; RWK-01 → SCH-01 integration is optional and must not become a mandatory
dependency.

**Module-level design and approval gates.** Calendar model reviewed against CLAR-064;
horizon and reschedule policy against CLAR-065; conflict policy against CLAR-066; rework
initiation and approval against CLAR-057; rework material against CLAR-059; rework limits
against CLAR-060.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. The working calendar reflects the approved shifts, holidays and closures (CLAR-064).
2. Scheduling uses the approved horizon and granularity (CLAR-065).
3. Hard conflicts are handled according to the approved block/warn policy (CLAR-066).
4. ETA inputs are produced from the approved calendar and operation durations.
5. A rework cycle can be initiated only by the approved role and follows the approval
   threshold (CLAR-057).
6. Rework material requirements default to zero and can be added per the approved rule
   (CLAR-059).
7. Rework attempt limits are enforced (CLAR-060).
8. Rework does not bypass quality disposition or batch genealogy.

**Testing requirements.** Unit tests for calendar arithmetic and conflict detection;
integration tests for schedule generation and rework linkage; API tests for scheduling
permissions; data tests for rework inventory effects; E2E schedule an order, override a
conflict, create a rework cycle; migration tests.

**Documentation deliverables.** SCH-01 and RWK-01 module documents updated; calendar model;
scheduling policy; rework state machine; API contracts.

**Live-preview demonstration.** Owner configures shifts and a holiday, schedules two orders
onto one machine to show a conflict, applies the approved resolution, then creates a rework
cycle and shows its batch linkage.

**Risks and unresolved decisions.** CLAR-064 calendar; CLAR-065 horizon; CLAR-066
conflicts; CLAR-057 rework approval; CLAR-058 quarantine; CLAR-059 rework material;
CLAR-060 attempt limit; CLAR-039/041 machine availability.

**Exit criteria.** Design and criteria approved; all M9 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M10 — Monitoring, Gantt, ETA and Analytics

**Objective and business outcome.** Give Managers and Admin read-only operational
visibility: production status, Gantt timeline, ETA, at-risk orders, efficiency and
utilisation.

**Included modules.** MON-01 (Monitoring, Gantt, ETA and Analytics).

**Scope.**

- Read-only aggregation over orders, execution, batches, machines, operators, schedule,
  rework and quality.
- Production dashboard with status counts and at-risk orders.
- Read-only SVG/CSS Gantt timeline (A6).
- ETA calculations from the approved calendar and progress.
- Efficiency, productivity and utilisation metrics per approved formulas.
- Analytics filters and exports as approved (CLAR-069).

**Exclusions.** Write operations, interactive drag-and-drop scheduling, live streaming,
forecasting, financial analytics, customer portal.

**Dependencies and sequence.** Requires M6–M9. MON-01 is read-side only and owns no
operational data.

**Module-level design and approval gates.** Metric definitions reviewed against CLAR-067;
refresh policy against CLAR-068; export formats against CLAR-069; Gantt scope against A6
and CLAR-065/066; read-model and query performance review.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).**

1. The dashboard reflects current orders, operations and batches within the approved
   refresh interval (CLAR-068).
2. The Gantt is read-only, renders the approved horizon, and shows resource assignments
   and conflicts (A6).
3. ETA and at-risk indicators use the approved definitions (CLAR-067).
4. Efficiency, productivity and utilisation match the approved formulas on seeded data.
5. Monitoring cannot mutate operational data.
6. Exports produce the approved formats and are permission-controlled (CLAR-069).
7. Dashboard queries meet the agreed response target on the seeded dataset.

**Testing requirements.** Unit tests for metric formulas and ETA; integration tests for
read-model queries; API tests for read-only permissions; frontend tests for chart and Gantt
rendering; performance test on seeded data; E2E dashboard and Gantt review; migration tests
if materialised views are introduced.

**Documentation deliverables.** MON-01 module document updated; metric definitions; Gantt
scope; refresh policy; query and index notes; API contract.

**Live-preview demonstration.** Owner opens the dashboard, reviews at-risk orders, inspects
the Gantt for a scheduled week, opens an order's ETA breakdown, and exports a report.

**Risks and unresolved decisions.** CLAR-067 metric formulas; CLAR-068 refresh; CLAR-069
exports; CLAR-064/065 calendar and horizon; performance on realistic data volumes.

**Exit criteria.** Design and criteria approved; all M10 tests pass; documentation updated;
owner accepts the live preview; checkpoint committed.

---

### M11 — Customer and Order Management (CRM) — DEFERRED

**Objective and business outcome.** Add customer master data and customer-order intake that
feeds production orders, only if the owner confirms CRM scope for the first release.

**Included modules.** CRM-01 (Customer and Order Management).

**Status.** **DEFERRED.** Not scheduled. CRM-01 depends on ORD-01 and PRD-01, both of which
are delivered earlier, but no CRM implementation may begin until CLAR-072–075 are decided.

**Scope if approved.** Customer master; customer reference on orders; manual customer-order
entry; one customer order to many production orders; delivery date and status without a
dispatch module; no customer logins in v1.

**Exclusions.** Customer portal, communication history, dispatch and goods-out, invoicing,
multi-currency.

**Dependencies and sequence.** Requires M6 and the approved CRM scope. Scheduled only after
M10 or in parallel with late milestones if the owner prioritises it.

**Module-level design and approval gates.** Scope review against CLAR-072; intake flow
against CLAR-073; authentication impact against CLAR-074; delivery tracking against
CLAR-075.

**Proposed milestone acceptance criteria (subject to ADR-0005 approval).** To be drafted
only after CRM scope is approved; no criteria are proposed while the scope is undecided.

**Testing requirements.** To be defined with the approved scope.

**Documentation deliverables.** CRM-01 module document updated after scope approval.

**Live-preview demonstration.** Not planned while deferred.

**Risks and unresolved decisions.** CLAR-072 CRM scope; CLAR-073 intake; CLAR-074 customer
logins; CLAR-075 delivery tracking; CLAR-077 locale/currency if customers require it.

**Exit criteria.** Scope approved; design and criteria approved; tests pass; documentation
updated; owner accepts the live preview; checkpoint committed.

---

## 6. Critical path and parallelisation

```
M1 (FND-01/02)
 └─► M2 (MDM/MCH/PRD/OPR)
      ├─► M3 (WF-01) ─┐
      └─► M4 (INV-01) ─┴─► M5 (CALC-01) ─► M6 (ORD-01) ─► M7 (EXE-01)
                                                   │              ├─► M8 (QC/BAT)
                                                   │              │        ├─► M9 (SCH/RWK)
                                                   │              │        │        └─► M10 (MON)
                                                   └──────────────┴────────┘
CRM-01: deferred, depends on ORD-01
```

- **Critical path:** M1 → M2 → M3 → M4 → M5 → M6 → M7 → M8 → M9 → M10.
- **Parallel opportunities:** MDM/MCH within M2; PRD and OPR once their inputs exist; QC
  and BAT within M8; SCH and RWK within M9; FND-02 can run alongside FND-01 once
  D-036–D-038 are decided.
- **Do not parallelise:** CALC before INV; ORD before CALC; EXE before ORD; QC/BAT before
  EXE; MON before its read sources exist.

## 7. Decision points requiring the owner before implementation

| # | Decision | Milestone | Effect if unresolved |
|---|---|---|---|
| 1 | D-036 audit consistency model | M1 | FND-02 cannot be implemented |
| 2 | D-037 audit failure behaviour | M1 | Audited actions have undefined failure semantics |
| 3 | D-038 event idempotency | M1 | Duplicate or out-of-order audit events |
| 4 | CLAR-071 audit immutability mechanism | M1 | Immutability cannot be enforced |
| 5 | CLAR-076/077 UI baseline | M1 | Screens and formats may need rework |
| 6 | CLAR-010/011/013 product model | M2 | Product master may change shape |
| 7 | CLAR-039/040/041 machine model | M2 | Machine status and capacity undefined |
| 8 | CLAR-042–045 operator model | M2 | Wage, shift, productivity and crew undefined |
| 9 | CLAR-014–018 workflow model | M3 | Workflow lifecycle and parallel rules undefined |
| 10 | CLAR-029–038 inventory model | M4 | Inventory cannot be modelled safely |
| 11 | CLAR-028 recalculation | M5/M6 | Reservation behaviour on recalculation undefined |
| 12 | CLAR-019–023 order lifecycle | M6 | Order states and cancellation undefined |
| 13 | CLAR-046–048 execution transitions | M7 | Operation state machine undefined |
| 14 | CLAR-049–056 quality and batch | M8 | Inspection and genealogy rules undefined |
| 15 | CLAR-057–060 rework | M9 | Rework approval, material and limits undefined |
| 16 | CLAR-064–066 scheduling | M9 | Calendar, horizon and conflicts undefined |
| 17 | CLAR-067–069 analytics | M10 | Metrics, refresh and exports undefined |
| 18 | CLAR-072–075 CRM | M11 | CRM scope undefined |
| 19 | CLAR-078 hosting | Deployment | No production target |
| 20 | Argon2id parameters | M1 | Session policy cannot be finalised |

## 8. Approval items

| ID | Item | Recommendation |
|---|---|---|
| R1 | Roadmap sequence M1–M10, with M11 deferred | Approve |
| R2 | M1 includes FND-01 and FND-02, with FND-02 blocked until D-036–D-038 are decided | Approve |
| R3 | M4 (inventory) and M8 (quality/batch) are explicitly blocked on their clarifications | Approve |
| R4 | FND-03 is optional and not a mandatory dependency | Approve |
| R5 | CRM-01 remains deferred until CLAR-072–075 are decided | Approve |
| R6 | Per-milestone design and acceptance criteria are drafted and approved before implementation (ADR-0005) | Approve |
| R7 | Each milestone ends with owner live-preview acceptance, tests, documentation and a checkpoint | Approve |

## 9. Status statement

This roadmap is a proposal. No module design has been produced, no acceptance criteria have
been approved, no schema or API has been created, and no application code exists.

*End of Master Milestone Plan. DRAFT — AWAITING OWNER APPROVAL.*
