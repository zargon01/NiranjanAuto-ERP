# Engineering Execution Specification (EES) — Niranjan Auto ERP

> **STATUS: PROPOSED DRAFT — AWAITING OWNER REVIEW — NOT APPROVED.**
> This document is a technical blueprint derived from approved requirements and accepted
> architecture decisions. It does **not** approve implementation, a database schema, an API
> contract, a milestone, or the resolution of any open clarification. Nothing in this
> document may be treated as approved business behaviour until the project owner approves it.

| Field | Value |
|---|---|
| Document | Engineering Execution Specification |
| Version | v0.1 (draft) |
| Status | **PROPOSED DRAFT — AWAITING OWNER REVIEW** |
| Classification | Engineering specification; business rules unchanged |
| Date | 2026-12-01 |
| Branch | `docs/engineering-baseline` |
| Basis | `Project_PRD.1.1.md`; ADR-0001, ADR-0002, ADR-0003; `CLARIFICATION_REGISTER.md`; `REQUIREMENT_GAP_REPORT.md`; `.ai/context/modules/` (18 modules) |
| Author | Engineering agent |
| Approval | **None. Pending project owner review.** |
| Supersedes | None |

---

## Reading This Document

Every significant statement in this EES carries one of three decision classes:

| Class | Meaning | May it be implemented as-is? |
|---|---|---|
| **FIXED** | Established by the PRD, an `APPROVED` clarification, or an `ACCEPTED` ADR. The source is cited. | Yes, within its cited scope. |
| **PROPOSED** | An engineering recommendation made by this draft. Awaiting owner review. | **No** — until approved or recorded in an ADR. |
| **UNRESOLVED** | Deliberately left open because the business rule or design decision is not yet decided. | **No** — implementation of dependent behaviour must wait or be scoped conservatively. |

Rule: a `PROPOSED` item is **never** promoted to `FIXED` by this document, by code, or by
repetition. Promotion requires explicit owner approval and, for significant engineering
choices, an ADR under `.ai/decisions/`.

---

## 1. Document Control

| Item | Detail |
|---|---|
| Purpose | Translate the approved requirement and architecture baseline into an actionable, testable engineering specification. |
| Audience | Project owner, engineering agents, reviewers, future maintainers. |
| Authoritative inputs | `Project_PRD.1.1.md` (business requirements); ADR-0001 (stack); ADR-0002 (phase governance); ADR-0003 (module baseline); `CLARIFICATION_REGISTER.md` (status source of truth). |
| Non-authoritative inputs | `REQUIREMENT_GAP_REPORT.md` (analysis aid), module documents (engineering context). |
| Change control | Any change to a `FIXED` statement requires the underlying source to change first. Any change to a `PROPOSED` statement requires owner approval. |
| Related registers | `.ai/requirements/CLARIFICATION_REGISTER.md`, `.ai/requirements/REQUIREMENT_GAP_REPORT.md`, `.ai/PROJECT_STATE.md`. |
| Versioning | Drafts are versioned `v0.x`; approved specifications use whole versions and are recorded in `PROJECT_STATE.md`. |

### 1.1 Document lineage

```mermaid
flowchart LR
  PRD["Project_PRD.1.1.md<br/>(authoritative)"] --> EES["EES v0.1<br/>(this draft)"]
  ADR1["ADR-0001<br/>Technology stack"] --> EES
  ADR2["ADR-0002<br/>Phase transition"] --> EES
  ADR3["ADR-0003<br/>Module baseline"] --> EES
  CLAR["CLARIFICATION_REGISTER<br/>(status source of truth)"] --> EES
  MODS[".ai/context/modules<br/>(18 module contracts)"] --> EES
  EES -.proposed.-> REVIEW{"Owner review"}
  REVIEW -->|approve| IMPL["Implementation planning"]
  REVIEW -->|revise| EES
```

---

## 2. Purpose and Scope

### 2.1 Purpose

The EES is the bridge between **what the business decided** and **how the system will be
engineered**. It defines module contracts, cross-cutting conventions, and verification
expectations so that implementation can begin on a stable foundation without inventing
business rules.

### 2.2 In scope

- Engineering architecture of the approved 18-module modular monolith.
- Cross-cutting conventions: persistence, APIs, events, security, precision, UI/UX, testing.
- Module-level contracts: ownership, interfaces, dependencies, blockers, phasing.
- Traceability from engineering sections to requirement IDs and approved clarifications.
- A register of decisions that remain unresolved and must not be implemented prematurely.

### 2.3 Out of scope

- Changing, reinterpreting or completing any business requirement.
- Resolving any `OPEN` clarification or promoting any record's status.
- Production deployment, infrastructure procurement, or release commitments.
- Writing application code, database migrations, or API schemas.
- Approving any milestone or sprint.

### 2.4 What this document is not

It is **not** an approved design. It is a **proposal for review**. Where the approved
baseline is silent, the EES marks the item `UNRESOLVED` rather than guessing.

---

## 3. Governance and Decision Classification

### 3.1 Authority order

This document follows the priority order in `AGENTS.md` §13:

1. Explicit user-approved business requirements.
2. Security and data integrity.
3. Approved architecture decisions (ADRs).
4. Engineering Execution Specification.
5. Development plans.
6. Agent recommendations.

Where this EES conflicts with a higher source, the higher source wins and the conflict is
reported rather than silently reconciled.

### 3.2 Decision register summary

| ID | Decision | Class | Source |
|---|---|---|---|
| D-001 | Backend is Python + FastAPI | FIXED | ADR-0001 §2 |
| D-002 | Frontend is React | FIXED | ADR-0001 §2 |
| D-003 | Styling is Tailwind CSS | FIXED | ADR-0001 §2 |
| D-004 | 18-module catalogue and dependency boundaries | FIXED | ADR-0003 §2 |
| D-005 | `FND-03` and `RWK-01 → SCH-01` are optional integrations | FIXED | ADR-0003 §2 |
| D-006 | Authentication: username/password only, Argon2id, lockout, 30-min idle / 8-h absolute session, no MFA/SSO/OTP | FIXED | CLAR-006 J1–J9, P1–P5 |
| D-007 | Uploads: JPEG/PNG/WebP/PDF, 10 MB images / 25 MB PDF, signature-checked, private app-served | FIXED | CLAR-008 L1–L9 |
| D-008 | Audit: central append-only trail, 12 mandatory categories, configurable retention | FIXED | CLAR-009 M1–M9, N1–N7 |
| D-009 | Immutable ledger with compensating corrections; configuration versioned | FIXED | CLAR-003 |
| D-010 | Role model: 3 built-in roles + custom roles from one permission set | FIXED | CLAR-001 D1–D8 |
| D-011 | Permission granularity: module + action, union of roles | FIXED | CLAR-002 E1–E7 |
| D-012 | Archive vs delete: hard delete only when unreferenced, reason + audit | FIXED | CLAR-004 F1–F8 |
| D-013 | Operator PII and wage visibility rules | FIXED | CLAR-005 H1–H8 |
| D-014 | Precision and rounding rules | FIXED | CLAR-026 Z1–Z10 |
| D-015 | Single shared material/UoM master with per-material conversions | FIXED | CLAR-012 T1–T11 |
| D-016 | Calculation: two typed methods in workflow operation, no shared library | FIXED | CLAR-024 C1–C23 |
| D-017 | Calculation inputs: per-method minimum set, explicit block, candidate vs final | FIXED | CLAR-025 I1–I11 |
| D-018 | Override significance and approval rules | FIXED | CLAR-027 AA1–AA13 |
| D-019 | Geometry/utilisation/scrap/byproduct calculation rules | FIXED | CLAR-087 V1–V37, X1–X10 |
| D-020 | Product-first, versioned workflows, DAG, pinned order snapshots | FIXED | CLAR-061.1–.6 |
| D-021 | Calculation automatic; overrides preserved; advisory recommendations | FIXED | CLAR-061.7–.10 |
| D-022 | Reservation on plan approval; permanent inventory transaction history | FIXED | CLAR-061.11–.12 |
| D-023 | Byproduct/scrap separation and manual byproduct reuse | FIXED | CLAR-061.13–.14 |
| D-024 | Planned/actual separation; deviation managed not auto-blocking | FIXED | CLAR-061.18–.19 |
| D-025 | Supplementary batches; partial production with recorded Manager decision | FIXED | CLAR-061.20–.22 |
| D-026 | Quality gate before finished-goods receipt; checks per operation | FIXED | CLAR-061.24–.25 |
| D-027 | PostgreSQL as primary datastore | PROPOSED | §8 |
| D-028 | SQLAlchemy 2.x + Alembic | PROPOSED | §8 |
| D-029 | REST/JSON `/api/v1` with OpenAPI | PROPOSED | §9 |
| D-030 | Modular-monolith layering (domain/application/infrastructure/presentation) | PROPOSED | §5 |
| D-031 | Server-side DB-backed sessions, no Redis for v1 | PROPOSED | §11 |
| D-032 | In-process scheduler/worker for background jobs, no Celery/Redis for v1 | PROPOSED | §23 |
| D-033 | Local private filesystem behind a storage adapter | PROPOSED | §12 |
| D-034 | Frontend: React + TypeScript + Vite + TanStack Query + React Router | PROPOSED | §20 |
| D-035 | Testing: pytest/httpx/Vitest/RTL/Playwright | PROPOSED | §22 |
| D-036 | Audit same-transaction vs outbox | UNRESOLVED | ADR-0003 §4; §10 |
| D-037 | Audit failure behaviour | UNRESOLVED | ADR-0003 §4; §10 |
| D-038 | Audit event idempotency and ordering | UNRESOLVED | ADR-0003 §4; §10 |
| D-039 | Rework scheduling mandatoriness | UNRESOLVED | ADR-0003 §4; §18 |
| D-040 | QC→BAT batch lookup mechanism | UNRESOLVED | ADR-0003 §4; §17 |
| D-041 | FND-03 config vs file split | UNRESOLVED | ADR-0003 §4; §12 |

> `D-027`–`D-035` are engineering recommendations only. They require owner approval and,
> where significant, an ADR before implementation.

---

## 4. Engineering Baseline and Constraints

### 4.1 Requirement baseline (carried unchanged)

| Status | Count |
|---|---|
| `APPROVED` | 15 |
| `ANSWERED` | 1 |
| `OPEN` | 71 |
| **Total records** | **87** |

Approved records: CLAR-001, 002, 003, 004, 005, 006, 007, 008, 009, 012, 024, 025, 026,
027, 087. Answered: CLAR-035. No record's status is changed by this EES.

### 4.2 Architectural principles (FIXED, PRD §24)

| Principle | Engineering consequence |
|---|---|
| Product/workflow separation | Products reference workflows; workflows never embed product data. |
| Workflow versioning | Orders pin an immutable workflow version. |
| Planned/actual separation | Distinct storage and no overwrite of planned values. |
| Inventory transaction history | Every movement is a permanent transaction. |
| Resource allocation per operation | Assignments attach to operations, not orders only. |
| Batch traceability | Batch → order genealogy is mandatory. |
| Rework separation | Rework is a separate cycle; never reopens original history. |
| Configurable business rules | Formulas, fields, preferences are configuration, not code. |
| Central RBAC | Permissions enforced centrally and backend-side. |
| Auditability | Sensitive actions emit audit records. |
| Scalability | New processes need no structural rewrite. |
| Resource availability | Scheduling respects real availability. |
| Administrative control | Admin may change configuration; history stays auditable. |

### 4.3 Hard constraints

- Do not modify `Project_PRD.1.0.md` or `Project_PRD.1.1.md`.
- Do not modify ADR-0001/0002/0003.
- Do not implement any `OPEN` requirement as settled fact.
- Do not treat frontend permission checks as a security boundary.
- Do not introduce infrastructure without documenting rationale and trade-offs.

---

## 5. Architecture Overview

### 5.1 Style (PROPOSED)

A **modular monolith** with four internal layers per module:

```mermaid
flowchart TB
  subgraph Presentation["Presentation layer"]
    API["FastAPI routers / REST"]
    UI["React SPA"]
  end
  subgraph Application["Application layer"]
    SVC["Use-case services / orchestration"]
  end
  subgraph Domain["Domain layer"]
    ENT["Entities, value objects, rules"]
    PORT["Repository & gateway ports"]
  end
  subgraph Infrastructure["Infrastructure layer"]
    REPO["SQLAlchemy repositories"]
    BUS["Event dispatcher"]
    FILES["Storage adapter"]
    CFG["Configuration adapter"]
  end
  UI --> API --> SVC --> ENT
  SVC --> PORT
  PORT -.implemented by.-> REPO
  PORT -.implemented by.-> FILES
  SVC --> BUS
  BUS --> REPO
```

Domain logic stays independent of FastAPI, React and the database. Application services own
transaction boundaries. Modules communicate through explicit contracts (commands, queries,
events), never by importing another module's internals.

### 5.2 Module dependency graph (FIXED, ADR-0003)

```mermaid
flowchart LR
  FND01["FND-01"] --> FND02["FND-02"]
  FND01 --> FND03["FND-03 (optional)"]
  FND01 --> MDM01["MDM-01"]
  FND01 --> MCH01["MCH-01"]
  FND02 --> MDM01
  FND02 --> MCH01
  MDM01 --> PRD01["PRD-01"]
  MCH01 --> OPR01["OPR-01"]
  PRD01 --> WF01["WF-01"]
  MDM01 --> WF01
  MCH01 --> WF01
  OPR01 --> WF01
  MDM01 --> INV01["INV-01"]
  WF01 --> CALC01["CALC-01"]
  INV01 --> CALC01
  CALC01 --> ORD01["ORD-01"]
  WF01 --> ORD01
  PRD01 --> ORD01
  ORD01 --> CRM01["CRM-01"]
  ORD01 --> EXE01["EXE-01"]
  WF01 --> EXE01
  INV01 --> EXE01
  EXE01 --> QC01["QC-01"]
  EXE01 --> BAT01["BAT-01"]
  ORD01 --> BAT01
  BAT01 --> SCH01["SCH-01"]
  QC01 --> RWK01["RWK-01"]
  BAT01 --> RWK01
  SCH01 -. optional .-> RWK01
  SCH01 --> MON01["MON-01"]
  RWK01 --> MON01
  QC01 --> MON01
```

The graph is acyclic and matches the layer order in `MODULE_CATALOGUE.md` §2. Optional
edges (`FND-03`, `RWK-01 → SCH-01`) are excluded from mandatory build ordering.

### 5.3 Runtime topology (PROPOSED)

```mermaid
flowchart TB
  Browser["Browser<br/>React SPA (Tailwind)"] -->|HTTPS / JSON| API["FastAPI application<br/>/api/v1"]
  API --> DB[("PostgreSQL")]
  API --> FS[("Private file storage")]
  API --> WORKER["In-process scheduler /<br/>background worker"]
  WORKER --> DB
  WORKER --> FS
```

- Single deployable backend unit (modular monolith).
- One relational database.
- Private file store behind an adapter.
- No message broker, cache, or external queue in v1 unless an ADR approves one.

---

## 6. Module Contracts

This section defines the engineering contract for each of the 18 approved modules. Each
contract states purpose, owned data, mandatory dependencies, optional/data/event
relationships, proposed interfaces, proposed key entities, blocking open records, and
implementation phase.

Entity and interface names are **PROPOSED** engineering vocabulary. They do not add
business rules and must not be read as schema or API approval.

### 6.1 MOD-FND-01 — Identity, Roles and Permissions

| Field | Value |
|---|---|
| Layer | Foundation (L0) |
| Mandatory deps | none |
| Optional / data / events | Emits identity/security events to FND-02 |
| Phase | 1 |

**Purpose (FIXED boundary).** Single authority for authentication, accounts, roles,
permissions and enforcement.

**Owns (PROPOSED entities):** `User`, `Credential`, `Role`, `Permission`,
`RolePermission`, `UserRole`, `Session`, `SecurityEvent`.

**Interfaces (PROPOSED).**
- Queries: `get_actor(user_id)`, `has_permission(user_id, permission)`, `list_roles()`.
- Commands: `create_user`, `deactivate_user`, `reset_password`, `assign_roles`.
- Events: `UserDeactivated`, `PasswordReset`, `LoginFailed`, `AccountLocked`.

**Fixed rules to honour.**
- Username/password only; Argon2id; login rate limiting + temporary lockout (CLAR-006).
- Forced password change on first login and after every Admin reset (CLAR-006 P1–P5).
- Deactivation revokes active sessions immediately (CLAR-006 J4).
- Built-in roles non-deletable; custom roles from shared permission set; union of roles
  (CLAR-001 D1–D8).
- Module + action permission granularity; system-admin grants need second approver,
  reason and audit (CLAR-002 E1–E7).
- Wage visibility reserved to built-in Admin; custom roles cannot receive it (CLAR-005).

**Open blockers:** none blocking the foundation slice.

---

### 6.2 MOD-FND-02 — Audit and Activity History

| Field | Value |
|---|---|
| Layer | Foundation (L1) |
| Mandatory deps | FND-01 |
| Optional / data / events | Consumes audit events from all modules |
| Phase | 1 |

**Purpose (FIXED boundary).** Append-only central record of significant actions, covering
the twelve categories in PRD §19.3.

**Owns (PROPOSED entities):** `AuditEntry`, `AuditExport`, `RetentionPolicy`.

**Interfaces (PROPOSED).**
- Command/gateway: `record(event)` (audit-event contract).
- Queries: `query_audit(filter, actor)`, `export_audit(filter, actor)`.
- Events consumed: all module audit events.

**Fixed rules to honour.**
- Admin views all; Manager views operational entries for own orders only; operators none
  (CLAR-009 N1–N7).
- Export is Admin-only and audited; routine viewing is not (CLAR-009 N4, N7).
- Default retention indefinite; configurable by Admin with mandatory reason and immutable
  audit entry; automatic purge; no per-record manual deletion (CLAR-009 M1–M9).
- Corrections are compensating records, never in-place edits (CLAR-003).

**Open blockers / UNRESOLVED:** D-036 transaction consistency, D-037 failure handling,
D-038 idempotency/ordering; F-R1 retention legal confirmation; CLAR-070 reason coverage.

---

### 6.3 MOD-FND-03 — Platform Configuration, Files and Attachments

| Field | Value |
|---|---|
| Layer | Foundation (L1, optional capability) |
| Mandatory deps | FND-01 |
| Optional / data / events | Provides optional file/config capability to PRD-01, EXE-01, QC-01 |
| Phase | 1 (parallel; optional) |

**Purpose (FIXED boundary).** Organisation/system configuration and secure, private file
storage. Never a mandatory prerequisite for unrelated core operations.

**Owns (PROPOSED entities):** `FileObject`, `Attachment`, `AttachmentLink`,
`ConfigEntry`.

**Interfaces (PROPOSED).**
- `store(file, actor)`, `retrieve(file_id, actor)`, `delete_with_policy(file_id)`.
- `get_config(key)`, `set_config(key, value, actor, reason)`.

**Fixed rules to honour.**
- Allowed: JPEG/PNG/WebP/PDF; images ≤10 MB; PDFs ≤25 MB; signature-based type check.
- Private storage served only through the authenticated app; no signed URLs.
- No virus scanning / EXIF stripping in v1 (accepted risk).
- Unattached uploads purged after 24 hours; drawing uploads/downloads audited (CLAR-008).
- Retention/erasure follow CLAR-003 B8 and CLAR-004.

**Open blockers / UNRESOLVED:** D-041 config vs file split; F-R1 retention.

---

### 6.4 MOD-MDM-01 — Material and Unit-of-Measure Master

| Field | Value |
|---|---|
| Layer | Master Data (L2) |
| Mandatory deps | FND-01, FND-02 |
| Optional / data / events | none |
| Phase | 2 |

**Purpose (FIXED boundary).** Single shared material master and UoM definitions used by
calculation, inventory, workflow and production.

**Owns (PROPOSED entities):** `Material`, `MaterialProperty`, `UnitOfMeasure`,
`UomConversion`.

**Interfaces (PROPOSED).** Read contract `get_material(id)`, `convert(qty, from, to)`,
`material_snapshot(version)`. No other module writes material master data.

**Fixed rules to honour.**
- One shared material master; one base UoM per material; material-specific conversions.
- Base UoM immutable after first business use; Admin alone maintains properties and
  conversions (CLAR-012 T1–T11).
- Weight derived from density/dimensions/thickness where possible, with Admin review.
- No global UoM module; versioning per CLAR-003.

**Open blockers:** material-property/conversion details beyond baseline remain `OPEN`;
missing physical properties must never be assumed.

---

### 6.5 MOD-PRD-01 — Product Management

| Field | Value |
|---|---|
| Layer | Master Data (L3) |
| Mandatory deps | FND-01, FND-02, MDM-01 |
| Optional / data / events | Optional integration FND-03 (drawings/images) |
| Phase | 2 |

**Purpose (FIXED boundary).** Product master; product-first creation before workflows.

**Owns (PROPOSED entities):** `Product`, `ProductSpecification`, `ProductWorkflowLink`.

**Interfaces (PROPOSED).** Read contract `get_product(id)`, `get_product_snapshot(id)`.
Status/archival changes must not rewrite historical orders.

**Fixed rules to honour.** Product-first (CLAR-061.1); multiple workflows per product
(CLAR-061.2); archive not delete (CLAR-004).

**Open blockers:** CLAR-010/011/013 (field details, uniqueness, custom fields) remain
`OPEN`; may affect field-level scope later.

---

### 6.6 MOD-MCH-01 — Machine Management

| Field | Value |
|---|---|
| Layer | Master Data (L2) |
| Mandatory deps | FND-01, FND-02 |
| Optional / data / events | Emits machine-status events for MON-01 |
| Phase | 2 |

**Purpose (FIXED boundary).** Machine master, capabilities, status, availability,
maintenance and utilisation facts.

**Owns (PROPOSED entities):** `Machine`, `MachineCapability`, `MachineStatus`,
`MaintenanceRecord`, `DowntimeRecord`.

**Interfaces (PROPOSED).** `get_machine(id)`, `get_availability(machine_id, window)`,
`record_downtime(...)`.

**Fixed rules to honour.** Full machine master required (CLAR-061.15). Workflow references
machine *types*, not instances.

**Open blockers:** CLAR-039/040/041/064 (statuses, capacity units, maintenance semantics)
remain `OPEN`; block detailed state machines, not the master/reference contract.

---

### 6.7 MOD-OPR-01 — Operator and Workforce Management

| Field | Value |
|---|---|
| Layer | Master Data (L3) |
| Mandatory deps | FND-01, FND-02, MCH-01 |
| Optional / data / events | none |
| Phase | 2 |

**Purpose (FIXED boundary).** Operator profiles, skills, availability and assignment facts
with PII protection.

**Owns (PROPOSED entities):** `OperatorProfile`, `Skill`, `OperatorSkill`,
`Availability`, `WageStructure`.

**Interfaces (PROPOSED).** `get_operator(id)`, `get_skills(operator_id)`,
`get_availability(window)`. Sensitive fields never exposed through the operator task view.

**Fixed rules to honour.** Manager sees all except wage and home address; wage Admin-only
and audited on view/export (CLAR-005 H1–H8). Account links to profile 1:1 (CLAR-007).
Wage *computation* and payroll are out of scope.

**Open blockers:** CLAR-039/040/041/064 (shift/capacity/availability) remain `OPEN`.

---

### 6.8 MOD-WF-01 — Manufacturing Workflow and Versioning

| Field | Value |
|---|---|
| Layer | Manufacturing Config (L4) |
| Mandatory deps | FND-01, FND-02, PRD-01, MDM-01, MCH-01, OPR-01 |
| Optional / data / events | none |
| Phase | 3 |

**Purpose (FIXED boundary).** Configurable, product-scoped, versioned workflows with DAG
operations, requirements, quality checks and reporting fields.

**Owns (PROPOSED entities):** `Workflow`, `WorkflowVersion`, `Operation`,
`OperationDependency`, `OperationRequirement`, `QualityCheckDefinition`,
`ReportingFieldDefinition`.

**Interfaces (PROPOSED).** `get_workflow_version(id)`, `validate_dag(version)`,
`publish_version(...)` (policy UNRESOLVED). Versioned read contract consumed by CALC-01,
ORD-01, EXE-01, QC-01, RWK-01, SCH-01.

**Fixed rules to honour.** DAG with parallel branches and join synchronisation
(CLAR-061.4–.6); immutable versions once used; quality checks and reporting fields are
per-operation configuration (CLAR-061.24, PRD §16).

**Open blockers:** **CLAR-015** (version lifecycle/publishing/in-flight switching) remains
`OPEN` — do not encode a lifecycle policy.

---

### 6.9 MOD-INV-01 — Inventory and Ledger

| Field | Value |
|---|---|
| Layer | Inventory (L3) |
| Mandatory deps | FND-01, FND-02, MDM-01 |
| Optional / data / events | Data reference `order_id` → ORD-01 (opaque) |
| Phase | 3 |

**Purpose (FIXED boundary).** Authoritative stock states and transaction ledger. Balances
derive from transactions; no manual balance edit.

**Owns (PROPOSED entities):** `InventoryItem`, `InventoryTransaction`, `Reservation`,
`StockLocation`, `Lot`, `ScrapRecord`, `ByproductRecord`, `AdjustmentApproval`.

**Interfaces (PROPOSED).** `get_availability(material, location)`, `reserve(...)`,
`issue(...)`, `consume(...)`, `return_material(...)`, `post_adjustment(...)`,
`post_byproduct(...)`, `post_scrap(...)`.

**Fixed rules to honour.**
- Permanent transaction history for every movement; all ten types (CLAR-061.12).
- Reservation on plan approval, reducing available stock (CLAR-061.11).
- Byproduct and scrap are separate categories with distinct inventory effects
  (CLAR-061.13–.14).
- Immutable ledger with compensating corrections (CLAR-003).
- `INV-01` must **not** depend on `ORD-01`; `order_id` is an opaque data reference.

**Open blockers:** CLAR-029/030/031/032/033 (balance/lot/location/adjustment/returns),
CLAR-036/037 (scrap taxonomy), CLAR-058/059 (reclassification) remain `OPEN`.

---

### 6.10 MOD-CALC-01 — Material Calculation Engine

| Field | Value |
|---|---|
| Layer | Manufacturing Config (L5) |
| Mandatory deps | FND-01, FND-02, MDM-01, WF-01, INV-01 |
| Optional / data / events | none |
| Phase | 4 |

**Purpose (FIXED boundary).** Compute required raw material from product/workflow/quantity
via approved configurable methods; preserve versioned, explainable snapshots.

**Owns (PROPOSED entities):** `CalculationMethod`, `CalculationRun`, `CalculationSnapshot`,
`OverrideRecord`, `LeftoverResult`.

**Interfaces (PROPOSED).** `calculate(order_context) -> snapshot`,
`recalculate(...)` (policy UNRESOLVED), `apply_override(...)`, `get_snapshot(id)`.

**Fixed rules to honour.**
- Two typed methods (sheet material with geometric/declared mode; quantity-per-unit);
  configured inside the workflow operation; no shared formula library (CLAR-024).
- Minimum input set per method; explicit block naming the missing input; candidate vs
  final stages (CLAR-025).
- Automatic calculation; overrides preserve original calculations (CLAR-061.7–.8).
- Override significance by consequence; Admin may perform but never approve; authors never
  self-approve (CLAR-027).
- Rectangular geometry, 90° rotation, no optimiser; no automatic surplus; overproduction is
  a deviation; consumption = issued − returned; proxy shapes conservative and never
  overestimate (CLAR-087 V1–V37, X1–X10).
- Precision per CLAR-026 (Decimal; integer pieces/sheets by derivation; single rounding at
  commitment).

**Open blockers:** **CLAR-028** (recalculation triggers; override survival) remains `OPEN`.

---

### 6.11 MOD-ORD-01 — Production Order Management

| Field | Value |
|---|---|
| Layer | Operations (L6) |
| Mandatory deps | FND-01, FND-02, PRD-01, WF-01, MDM-01, CALC-01, MCH-01, OPR-01, INV-01 |
| Optional / data / events | Emits order events; attaches schedule refs via contract |
| Phase | 5 |

**Purpose (FIXED boundary).** Order lifecycle up to plan approval, with pinned workflow
version and calculation snapshot; planning hand-off.

**Owns (PROPOSED entities):** `ProductionOrder`, `OrderRevision`, `PlanApproval`,
`OrderSnapshot`, `OrderStatusHistory`.

**Interfaces (PROPOSED).** `create_order(...)`, `request_plan(...)`, `approve_plan(...)`,
`revise_order(...)`, `cancel_order(...)`; emits `OrderCreated`, `PlanApproved`,
`OrderRevised`, `OrderCancelled`.

**Fixed rules to honour.**
- Pinned workflow version and approval snapshot (CLAR-061.3, CLAR-003).
- Manager approves the resource plan as a gate (CLAR-061.10).
- Reserve raw materials on plan approval (CLAR-061.11).
- Reserved only through INV-01 interfaces; never writes inventory directly.
- Does **not** import scheduling internals.

**Open blockers:** **CLAR-019** (order lifecycle/approval transition) and **CLAR-028**
(recalculation) remain `OPEN`; creation/snapshotting may be scoped conservatively.

---

### 6.12 MOD-EXE-01 — Production Execution

| Field | Value |
|---|---|
| Layer | Operations (L7) |
| Mandatory deps | FND-01, FND-02, WF-01, ORD-01, INV-01, MCH-01, OPR-01 |
| Optional / data / events | Optional integration FND-03 (attachments); emits execution events |
| Phase | 6 |

**Purpose (FIXED boundary).** Operation-level execution records; planned vs actual never
overwritten; operator task surface.

**Owns (PROPOSED entities):** `OperationExecution`, `ExecutionStatusHistory`,
`ActualQuantity`, `OperatorSubmission`, `Deviation`.

**Interfaces (PROPOSED).** `start_operation(...)`, `pause/resume/complete(...)`,
`record_actuals(...)`, `request_consumption(...)`; emits `OperationStarted`,
`OperationCompleted`, `OutputRecorded`, `DeviationRaised`.

**Fixed rules to honour.**
- Planned/actual stored separately; original plan immutable (CLAR-061.18).
- Deviations managed without auto-blocking production (CLAR-061.19).
- Consumption posted through INV-01 ledger.
- Quality gating uses WF-01 configuration, not QC internals.

**Open blockers:** execution deviation details and partial production depend on CLAR-019;
CLAR-070 reason coverage remains `OPEN`.

---

### 6.13 MOD-QC-01 — Quality and Defect Management

| Field | Value |
|---|---|
| Layer | Operations / Quality (L8) |
| Mandatory deps | FND-01, FND-02, EXE-01, WF-01, MCH-01, OPR-01 |
| Optional / data / events | Optional FND-03 photos; data reference `batch_id` → BAT-01; emits quality events |
| Phase | 7 |

**Purpose (FIXED boundary).** Inspection and defect records and quality decisions; records
outcomes of WF-01-configured checks without altering production results.

**Owns (PROPOSED entities):** `InspectionRecord`, `InspectionResult`, `DefectRecord`,
`QualityDecision`, `DeviationReview`.

**Interfaces (PROPOSED).** `record_inspection(...)`, `record_defect(...)`,
`decide_disposition(...)`; emits `InspectionRecorded`, `DefectRecorded`,
`QualityDecisionMade`.

**Fixed rules to honour.**
- Quality checks configured per operation by WF-01; integrated into every operation
  (CLAR-061.24).
- Quality gate before finished-goods receipt (CLAR-061.25).
- Quality decisions owned here; batch never owns or rewrites them.
- `batch_id` is an opaque data reference; no reverse dependency on QC.

**Open blockers:** CLAR-049/050/051/052 (result values, gate config, rejected-unit routing)
remain `OPEN`.

---

### 6.14 MOD-BAT-01 — Batch and Traceability

| Field | Value |
|---|---|
| Layer | Inventory / Traceability (L8) |
| Mandatory deps | FND-01, FND-02, ORD-01, EXE-01, INV-01 |
| Optional / data / events | Consumes QC events; provides read-only batch lookup |
| Phase | 7 |

**Purpose (FIXED boundary).** Production/supplementary batches and traceability links;
genealogy authoritative here.

**Owns (PROPOSED entities):** `Batch`, `SupplementaryBatchLink`, `BatchGenealogy`,
`TraceabilityEdge`.

**Interfaces (PROPOSED).** `create_batch(...)`, `link_batch(...)`, `get_batch(id)`
(read-only lookup). Never owns quality decisions; never calls QC for a decision.

**Fixed rules to honour.**
- Supplementary batches linked to original order (CLAR-061.20).
- Partial production with recorded Manager decision (CLAR-061.21–.22).
- Batch traceable to original order (PRD §24.6).
- `BAT-01` must **not** depend on `QC-01`; quality arrives via events/data references.

**Open blockers:** CLAR-053–056 (statuses, merge genealogy, yield propagation), CLAR-030
(lot linkage); D-040 QC→BAT lookup mechanism remains `UNRESOLVED`.

---

### 6.15 MOD-SCH-01 — Scheduling and Resource Recommendation

| Field | Value |
|---|---|
| Layer | Operations / Planning (L9) |
| Mandatory deps | FND-01, FND-02, WF-01, ORD-01, MCH-01, OPR-01, INV-01, BAT-01 |
| Optional / data / events | Serves RWK-01 optional scheduling; feeds MON-01 and EXE-01 |
| Phase | 8 |

**Purpose (FIXED boundary).** Explainable resource recommendations and proposed schedules;
conflict detection.

**Owns (PROPOSED entities):** `RecommendationRule`, `ScheduleProposal`, `ScheduleSlot`,
`Assignment`, `ConflictRecord`.

**Interfaces (PROPOSED).** `recommend(order_id)`, `propose_schedule(...)`,
`detect_conflicts(...)`, `commit_assignment(...)` (authority UNRESOLVED).

**Fixed rules to honour.**
- Recommendations are advisory; Manager makes final assignments (CLAR-061.9).
- Reads orders; writes schedule references back through the order contract (no cycle).
- Respects real resource availability (PRD §24.12).

**Open blockers:** CLAR-065/066 (advisory vs automatic, assignment authority, calendar/
conflict rules) remain `OPEN`; D-039 rework scheduling mandatoriness `UNRESOLVED`.

---

### 6.16 MOD-RWK-01 — Rework Management

| Field | Value |
|---|---|
| Layer | Operations (L9) |
| Mandatory deps | FND-01, FND-02, WF-01, MDM-01, CALC-01, INV-01, MCH-01, OPR-01, ORD-01, EXE-01, QC-01, BAT-01 |
| Optional / data / events | Optional integration SCH-01 (rework scheduling) |
| Phase | 9 |

**Purpose (FIXED boundary).** Rework as a separate manufacturing cycle linked to original
order, batch and defect; never reopens or overwrites original operation.

**Owns (PROPOSED entities):** `ReworkCycle`, `ReworkLink`, `ReworkInspectionResult`.

**Interfaces (PROPOSED).** `create_rework_cycle(...)`, `get_rework(id)`,
`complete_rework(...)`; emits `ReworkCreated`, `ReworkCompleted`.

**Fixed rules to honour.**
- Separate cycle with own workflow, schedule, execution and final inspection
  (PRD §24.7, CLAR-061.7 rework separate cycle).
- Rework scheduling is optional, never a prerequisite.
- All mandatory deps point inward to original records; no reverse dependency.

**Open blockers:** CLAR-053–056 (batch linkage/status), CLAR-058/059 (reclassification),
CLAR-065/066 (rework scheduling automation) remain `OPEN`.

---

### 6.17 MOD-MON-01 — Monitoring, Gantt, ETA and Analytics

| Field | Value |
|---|---|
| Layer | Monitoring read-side (L10) |
| Mandatory deps | FND-01, ORD-01, EXE-01, BAT-01, MCH-01, OPR-01, SCH-01, RWK-01, QC-01 |
| Optional / data / events | none (pure downstream consumer) |
| Phase | 10 |

**Purpose (FIXED boundary).** Gantt, dashboard, ETA and analytics read models; owns no
operational source of truth.

**Owns (PROPOSED entities):** `GanttProjection`, `EtaProjection`, `DashboardMetric`.

**Interfaces (PROPOSED).** `get_gantt(filter)`, `get_eta(order_id)`,
`get_dashboard(filter)`, `get_health_indicators()`. No write operations.

**Fixed rules to honour.** Read-only; no module depends on MON-01; ETA respects remaining
durations, availability, delays, shortages, rework and batches (PRD §18.3).

**Open blockers:** analytics detail; ETA rules depend on CLAR-065/066.

---

### 6.18 MOD-CRM-01 — Customer and Order Management (CRM)

| Field | Value |
|---|---|
| Layer | CRM (L7) |
| Mandatory deps | FND-01, FND-02, PRD-01, ORD-01 |
| Optional / data / events | none |
| Phase | Deferred (after core; scope CLARIFICATION_REQUIRED) |

**Purpose (FIXED boundary).** Customer records, customer orders and association with
production orders. Detailed scope not finalised.

**Owns (PROPOSED entities):** `Customer`, `CustomerOrder`, `CustomerOrderLine`,
`DeliveryRecord`.

**Interfaces (PROPOSED).** `get_customer(id)`, `create_customer_order(...)`,
`link_to_production_order(...)`.

**Fixed rules to honour.** No production module depends on CRM; one-way dependency.

**Open blockers:** CRM customer-scope records remain `OPEN`; module cannot be fully
specified until the customer scope is decided.

### 6.19 Module contract summary

| Module | L | Phase | Owns source of truth | Blocking OPEN records |
|---|---|---|---|---|
| FND-01 | 0 | 1 | Identity/roles/permissions | — |
| FND-02 | 1 | 1 | Audit trail | D-036/037/038, F-R1, CLAR-070 |
| FND-03 | 1 | 1 | Config/files (optional) | D-041, F-R1 |
| MDM-01 | 2 | 2 | Material/UoM | material detail |
| MCH-01 | 2 | 2 | Machines | CLAR-039/040/041/064 |
| PRD-01 | 3 | 2 | Products | CLAR-010/011/013 |
| OPR-01 | 3 | 2 | Operators | CLAR-039/040/041/064 |
| WF-01 | 4 | 3 | Workflows/versions | CLAR-015 |
| INV-01 | 3 | 3 | Inventory ledger | CLAR-029–033, 036/037, 058/059 |
| CALC-01 | 5 | 4 | Calculations | CLAR-028 |
| ORD-01 | 6 | 5 | Production orders | CLAR-019, CLAR-028 |
| EXE-01 | 7 | 6 | Execution records | CLAR-019, CLAR-070 |
| QC-01 | 8 | 7 | Quality decisions | CLAR-049–052 |
| BAT-01 | 8 | 7 | Batches/genealogy | CLAR-053–056, 030, D-040 |
| SCH-01 | 9 | 8 | Scheduling | CLAR-065/066, D-039 |
| RWK-01 | 9 | 9 | Rework cycles | CLAR-053–056, 058/059, 065/066 |
| MON-01 | 10 | 10 | Read models only | CLAR-065/066 |
| CRM-01 | 7 | deferred | Customers/CRM orders | CRM scope |

---

## 7. Domain Model and Data Ownership

### 7.1 Ownership matrix (PROPOSED vocabulary)

| Concept | Owner | Others hold |
|---|---|---|
| User, role, permission | FND-01 | Identifiers only |
| Audit entry | FND-02 | Emitted events |
| File/attachment metadata | FND-03 | References |
| Material, UoM | MDM-01 | Identifiers + snapshots |
| Product | PRD-01 | Identifiers + snapshots |
| Machine | MCH-01 | Identifiers |
| Operator profile | OPR-01 | Identifiers; no PII copies |
| Workflow definition/version | WF-01 | Pinned version id |
| Inventory transaction/balance | INV-01 | Opaque `order_id` |
| Calculation snapshot | CALC-01 | Snapshot id |
| Production order | ORD-01 | Identifiers |
| Execution record | EXE-01 | Identifiers |
| Inspection/defect/quality decision | QC-01 | `batch_id` reference |
| Batch/genealogy | BAT-01 | Identifiers |
| Schedule/assignment | SCH-01 | Schedule reference |
| Rework cycle | RWK-01 | Identifiers |
| Read projections/metrics | MON-01 | none |
| Customer/customer order | CRM-01 | Identifiers |

### 7.2 Data-flow principles (FIXED + PROPOSED)

- **FIXED:** no module writes another module's owned data.
- **FIXED:** planned and actual values are stored separately and never merged.
- **FIXED:** historical/transactional records are immutable; corrections are compensating
  entries with reason, initiator, approver, timestamp and original reference (CLAR-003).
- **PROPOSED:** cross-module reads use snapshot copies pinned at commit time (order plan,
  calculation, workflow version), not live joins against mutable master data.
- **PROPOSED:** identifiers are opaque UUIDs internally; human-readable document numbers
  (order number, batch number) are separate, immutable and never reused.

```mermaid
flowchart LR
  subgraph Config["Configuration (versioned, editable)"]
    WF["Workflow version"]
    MAT["Material/UoM"]
    PRD["Product"]
  end
  subgraph Snapshot["Committed snapshot (immutable)"]
    PLAN["Approved plan + calc snapshot"]
    PINS["Pinned workflow version"]
  end
  subgraph Actual["Actuals (append-only)"]
    EXEC["Execution actuals"]
    TXN["Inventory transactions"]
    QCR["Quality records"]
  end
  WF -->|selected| PLAN
  MAT -->|read| PLAN
  PRD -->|read| PLAN
  PLAN -->|pins| PINS
  EXEC -->|posts| TXN
  EXEC -->|produces| QCR
```

---

## 8. Persistence and Data Architecture

> **PROPOSED.** Database technology is delegated to engineering under ADR-0001 §3. This
> section records a recommendation, not an approved decision. Significant selections require
> an ADR before implementation.

### 8.1 Database (PROPOSED)

| Concern | Proposal | Rationale |
|---|---|---|
| Primary datastore | PostgreSQL 16+ | Relational integrity, transactional ledger, JSONB for configurable fields, mature tooling, open source. |
| Access layer | SQLAlchemy 2.x (typed) | Explicit transactions, repository pattern, strong typing. |
| Migrations | Alembic | Version-controlled, reviewable migrations. |
| Schema strategy | One schema, module-prefixed tables | Modular monolith; module boundaries enforced by code review and import rules, not separate databases. |

**Alternatives considered.** SQLite (insufficient concurrency for multi-user shop floor);
MySQL (viable, but weaker JSONB and window-function ergonomics for analytics); document
store (rejected: ledger and genealogy need relational integrity).

### 8.2 Conventions (PROPOSED)

- Primary keys: UUID v4 (or v7) unless a table is a pure join table.
- Concurrency: optimistic `version` column on mutable aggregates; `SELECT … FOR UPDATE`
  on reservation/consumption paths to protect stock integrity.
- Timestamps: `timestamptz`, UTC storage, local rendering.
- Money: `NUMERIC(18,2)`; quantities per UoM scale (CLAR-026); never floating point.
- Soft state: explicit `status` + `archived_at`; hard delete only when unreferenced
  (CLAR-004).
- Audit/ledger tables: insert-only; no `UPDATE`/`DELETE` grants at the application role.
- Every migration is reviewed for data-loss risk; destructive changes require approval.

### 8.3 Transaction boundaries (PROPOSED)

- One application service call = one transaction for its owned writes.
- Cross-module effects that must be atomic (e.g. reservation + order status) are sequenced
  through explicit application orchestration, not distributed transactions.
- Audit persistence consistency is **UNRESOLVED** (D-036) and must not be assumed.

### 8.4 Migration policy

- Forward-only migrations by default; rollback documented per migration.
- No migration runs against production-like data without a reviewed backup and dry run.
- Migration order follows module dependency layering.

---

## 9. API and Interface Conventions

> **PROPOSED.** API style is an engineering choice under ADR-0001 §3.

### 9.1 Style (PROPOSED)

- REST/JSON under `/api/v1`, OpenAPI 3.1 generated from FastAPI.
- Resource-oriented endpoints; command endpoints for non-CRUD transitions
  (e.g. `POST /orders/{id}:approve`).
- Cursor pagination for lists; explicit filtering and sorting.
- Consistent error envelope: `{ "error": { "code", "message", "details", "request_id" } }`.

### 9.2 Conventions

| Concern | Convention |
|---|---|
| Auth | Server-side session cookie (HttpOnly, Secure, SameSite); CSRF token for state changes. |
| Idempotency | `Idempotency-Key` header for unsafe commands that may retry. |
| Concurrency | `ETag`/`If-Match` or explicit `version` field on updates. |
| Validation | Pydantic v2 schemas; reject unknown fields. |
| Errors | Stable machine codes; no stack traces or secrets in responses. |
| Dates | ISO-8601; durations in explicit units. |
| Rates | Reason strings required on audited/config-changing commands. |

### 9.3 Interface classes per module

1. **Commands** — state-changing use cases, authorised, audited where required.
2. **Queries** — read models, authorised, never mutate.
3. **Events** — internal published facts for subscribers (audit, monitoring, batch).
4. **Ports** — repository/gateway interfaces implemented in infrastructure.

### 9.4 API contract governance

- Each module's API contract is reviewed before implementation.
- Contract changes are versioned; breaking changes require a new version.
- No endpoint may bypass backend authorisation even if the UI hides it.

---

## 10. Audit and Event Architecture

### 10.1 Fixed requirements

- Central, append-only audit trail covering the twelve PRD §19.3 categories.
- Recorded fields: user, action, entity, previous value, updated value, timestamp, reason,
  related production order (PRD §19.1).
- Corrections are compensating records; Admin cannot edit or delete history (CLAR-003).
- Read access and retention per CLAR-009 (N1–N7, M1–M9).

### 10.2 Audit-event contract (PROPOSED)

All modules emit a structured audit event through the FND-02 gateway. Modules never write
audit storage directly.

```json
{
  "event_id": "uuid",
  "occurred_at": "ISO-8601",
  "actor_id": "uuid",
  "action": "inventory.adjust",
  "entity_type": "inventory_item",
  "entity_id": "uuid",
  "related_order_id": "uuid|null",
  "reason": "string|null",
  "before": {},
  "after": {},
  "correlation_id": "uuid"
}
```

### 10.3 Event categories (FIXED list)

Inventory adjustments · material allocation · production deviations · workflow
modifications · operator assignments · machine assignments · scrap classification ·
byproduct classification · manual overrides · production approvals · rework creation ·
production configuration changes.

Modules must not extend this list unilaterally (FND-02 §6.1).

### 10.4 Open engineering questions (UNRESOLVED)

| ID | Question | Options (not decided) | Why it cannot be assumed |
|---|---|---|---|
| D-036 | Same DB transaction vs transactional outbox / after-commit | Same-txn; outbox; after-commit | Affects atomicity guarantees and failure modes; a business/security trade-off. |
| D-037 | Behaviour when audit persistence fails | Block operation; retry; compensate | Determines whether unaudited changes can occur. |
| D-038 | Idempotency and ordering | Unique event id; sequence numbers; dedupe window | Determines duplicate/out-of-order handling. |

These remain `UNRESOLVED` per ADR-0003 §4. No mechanism may be implemented before the
owner decides.

### 10.5 Event flow (PROPOSED, contingent on D-036/037/038)

```mermaid
sequenceDiagram
  participant S as Application service
  participant R as Repository
  participant A as Audit gateway
  participant DB as Database
  S->>R: write business change
  R->>DB: persist (txn open)
  S->>A: record(audit_event)
  Note over A,DB: Consistency model UNRESOLVED (D-036/037/038)
  A->>DB: persist audit (same txn OR outbox OR after commit)
  DB-->>S: commit
```

---

## 11. Identity, Authentication and Authorization

### 11.1 Fixed authentication rules (CLAR-006)

| Rule | Requirement |
|---|---|
| Credentials | Username + password only; no MFA/SSO/OTP (J1, J9) |
| Hashing | Argon2id (J5) |
| Provisioning | Admin creates accounts and initial passwords; individual accounts only (J2) |
| Reset | Admin-only reset; forced change after reset (J3, P-series) |
| Lockout | Login rate limiting + temporary lockout on repeated failures (J6) |
| Sessions | 30-minute idle timeout; 8-hour absolute lifetime |
| First login | Forced password change; account marked as requiring change |
| Deactivation | Immediately revokes active sessions (J4) |
| Audit | Account creation, resets, failed logins, lockouts, deactivation (J8) |

### 11.2 Authorisation model (FIXED)

- Three built-in roles (Admin, Manager, Operator) + custom roles from one permission set.
- Multiple roles per user; effective permission = union of roles.
- Module + action permission granularity; fixed business scoping only.
- System-administration grants require a second approver, reason and audit.
- Business-approval grants require explicit grant, reason and audit.
- Backend enforcement is the only security boundary.

```mermaid
flowchart LR
  U["User"] --> UR["UserRole"]
  UR --> R["Role (built-in/custom)"]
  R --> RP["RolePermission"]
  RP --> P["Permission (module.action)"]
  P --> ENF["Backend guard"]
  ENF --> API["Endpoint / service"]
```

### 11.3 Permission catalogue (PROPOSED structure, fixed source)

Permissions are expressed as `<module>.<action>` (e.g. `inventory.adjust`,
`audit.view_all`, `order.approve_plan`). The exact catalogue is derived from CLAR-001/002
and module scope; it is a `PROPOSED` artefact until reviewed.

### 11.4 Session storage (PROPOSED)

- Server-side DB-backed sessions; no Redis for v1.
- Session cookie `HttpOnly`, `Secure`, `SameSite=Lax`; CSRF token for unsafe methods.
- Idle timer refreshed on activity; absolute timer never extended.

---

## 12. Security Engineering Standards

> Security is mandatory (AGENTS.md §5). Items below are FIXED where cited; controls are
> PROPOSED where implementation detail is not yet approved.

### 12.1 Controls

| Area | Standard | Class |
|---|---|---|
| Password storage | Argon2id with tuned params | FIXED (CLAR-006) |
| Authz | Backend RBAC on every protected operation | FIXED |
| Input validation | Pydantic schemas; reject unknown fields | PROPOSED |
| Injection | Parameterised queries only (ORM/params) | FIXED principle |
| CSRF | Token for state-changing requests | PROPOSED |
| XSS | Output encoding; strict CSP | PROPOSED |
| Rate limiting | Login and sensitive endpoints | FIXED (CLAR-006 J6) |
| Secure uploads | Type/size/signature checks; private storage | FIXED (CLAR-008) |
| Secrets | Environment/secret store; never in repo | FIXED principle |
| Audit | Sensitive actions audited | FIXED (CLAR-009) |
| Least privilege | App DB role cannot alter ledger/audit | PROPOSED |
| Dependencies | Vulnerability checks in CI | PROPOSED |

### 12.2 File upload security (FIXED, CLAR-008)

- Accepted: JPEG, PNG, WebP, PDF.
- Limits: images ≤10 MB; PDFs ≤25 MB.
- Type verified by file signature, not extension.
- Private storage; retrieval only via authenticated app.
- No signed URLs, no virus scanning, no EXIF stripping in v1 (accepted risk).
- Orphaned uploads purged after 24 hours.
- Drawing uploads/downloads audited.

### 12.3 PII protection (FIXED, CLAR-005)

- Manager sees all operator fields except wage and home address.
- Wage visibility reserved to built-in Admin; custom roles cannot receive it.
- Every wage view and export audited.
- No operator profile screen in v1.

### 12.4 Threat boundaries

```mermaid
flowchart TB
  Internet["Untrusted client"] -->|HTTPS| Edge["TLS termination"]
  Edge --> App["FastAPI (authn/authz)"]
  App --> DB[("DB (least privilege)")]
  App --> FS[("Private files")]
  App -.no direct.-> Internet
```

- Frontend checks are UX only, never security.
- No production database or credentials may be accessed from development.

---

## 13. Manufacturing Domain and Calculation Engineering

### 13.1 Fixed domain rules

| Area | Rule | Source |
|---|---|---|
| Precedence | Product → workflow → operation → material requirement | PRD §4, CLAR-061 |
| Workflow shape | DAG; parallel branches with join synchronisation | CLAR-061.4–.6 |
| Versioning | Orders pin immutable workflow version | CLAR-061.3, PRD §24.2 |
| Calculation | Automatic; two typed methods | CLAR-061.7, CLAR-024 |
| Overrides | Manager/Admin; original preserved | CLAR-061.8, CLAR-027 |
| Geometry | Rectangular v1; 90° rotation; no optimiser | CLAR-087 |
| Surplus | No automatic surplus; overproduction = deviation | CLAR-087 |
| Consumption | issued − returned; scrap separate | CLAR-087 |
| Byproduct | Separate reusable stock; manual selection | CLAR-061.13, CLAR-035 |
| Precision | Decimal; integer pieces/sheets; single rounding | CLAR-026 |

### 13.2 Calculation pipeline (PROPOSED implementation of fixed rules)

```mermaid
flowchart LR
  IN["Inputs:<br/>product, material, sheet, qty, method"] --> VAL{"Minimum input set<br/>satisfied? (CLAR-025)"}
  VAL -->|no| BLOCK["Block + name missing input"]
  VAL -->|yes| CAND["Candidate-stock evaluation"]
  CAND --> SEL["Manager selects actual stock<br/>(no automatic substitution)"]
  SEL --> CALC["Final calculation<br/>Decimal, single round at commitment"]
  CALC --> OUT["Outputs:<br/>pieces, sheets, area, utilisation,<br/>leftover, weight, scrap, allowance"]
  OUT --> SNAP["Versioned snapshot"]
  OUT -. override .-> OVR["Override record<br/>(original + reason + approval)"]
```

### 13.3 Precision (FIXED, CLAR-026)

| Measure | Scale | Rounding |
|---|---|---|
| Pieces / sheets | integer | by derivation, never round a fraction |
| Mass (kg) | 3 dp | half-up at commitment |
| Length (mm) | 2 dp | half-up at commitment |
| Length (m) | 3 dp | half-up at commitment |
| Area (mm²) | 2 dp | half-up at commitment |
| Percentage | 2 dp | half-up at commitment |
| Time (h/min) | 2 dp | half-up at commitment |
| Money | 2 dp | line totals rounded, then summed |

No double rounding. Reversals mirror the original quantity. All arithmetic uses `Decimal`.

### 13.4 Override significance (FIXED, CLAR-027)

Significant if it (a) reduces the calculated requirement, (b) asserts an unverifiable
physical fact, or (c) substitutes a required input. Otherwise ordinary. Admin may perform
but never approve; authors never self-approve; a plan revision may serve as the second
approval when the approver is independent and authorised.

### 13.5 Calculation records (PROPOSED entities)

`CalculationMethod`, `CalculationRun`, `CalculationSnapshot`, `OverrideRecord`,
`LeftoverResult`, `ProxyShapeRecord`. Snapshots are immutable and linked to the order plan.

**Open blocker:** CLAR-028 (recalculation triggers; override survival) remains `OPEN`.

---

## 14. Workflow and Versioning Engineering

### 14.1 Fixed rules

- Workflows are product-scoped and versioned; orders pin a version.
- Operations form a DAG; parallel branches synchronise at joins.
- Operation properties include machine/operator/material requirements, expected durations,
  inputs/outputs, waste, quality checks and reporting fields (PRD §4.8).
- Quality checks and reporting fields are configured per operation (PRD §16, CLAR-061.24).
- Configuration changes create a new workflow version; approved orders retain theirs.

### 14.2 Version lifecycle (UNRESOLVED — CLAR-015)

The lifecycle (draft → published → superseded), who publishes, and in-flight switching
rules are **`OPEN`**. The EES models the definition and version identity only; it does not
encode a lifecycle policy. Implementation of transitions is blocked until CLAR-015 is
answered.

### 14.3 Model (PROPOSED)

```mermaid
erDiagram
  PRODUCT ||--o{ WORKFLOW : has
  WORKFLOW ||--o{ WORKFLOW_VERSION : versions
  WORKFLOW_VERSION ||--o{ OPERATION : contains
  OPERATION ||--o{ OPERATION_DEPENDENCY : depends_on
  OPERATION ||--o{ OPERATION_REQUIREMENT : requires
  OPERATION ||--o{ QUALITY_CHECK_DEFINITION : configures
  OPERATION ||--o{ REPORTING_FIELD_DEFINITION : configures
```

DAG validation rejects cycles at save time (PRD §4.7). Published versions are immutable.

---

## 15. Inventory and Ledger Engineering

### 15.1 Fixed rules

- Every movement is a permanent transaction; all ten types (CLAR-061.12).
- Balances derive from transactions; no manual balance edit.
- Reservation occurs on plan approval (CLAR-061.11).
- Byproduct and scrap are separate categories with distinct effects (CLAR-061.13–.14).
- Immutable ledger; corrections are compensating entries (CLAR-003).
- `INV-01` never depends on `ORD-01`; `order_id` is opaque.

### 15.2 Ledger model (PROPOSED)

```mermaid
erDiagram
  INVENTORY_ITEM ||--o{ INVENTORY_TRANSACTION : has
  INVENTORY_ITEM ||--o{ RESERVATION : has
  INVENTORY_TRANSACTION }o--|| STOCK_LOCATION : at
  INVENTORY_TRANSACTION }o--o| LOT : lot
  INVENTORY_TRANSACTION }o--o| ORDER_REF : references
```

### 15.3 Transaction types (FIXED set)

Receipt, reservation, issue, consumption, return, byproduct, scrap, adjustment,
finished-goods receipt, and the reversal/compensation counterpart — aligned with the ten
movement types referenced by CLAR-061.12. The exact enum names are PROPOSED.

### 15.4 Concurrency (PROPOSED)

- Reserve/issue/consume use row-level locking on the inventory item.
- Negative availability is rejected unless an approved override rule exists (none defined).
- Idempotency keys protect retried postings.

**Open blockers:** CLAR-029/030/031/032/033 (balance/lot/location/adjustment/returns),
CLAR-036/037 (scrap taxonomy), CLAR-058/059 (reclassification) remain `OPEN`.

---

## 16. Execution and Quality Engineering

### 16.1 Execution (FIXED rules)

- Planned and actual stored separately; plan immutable (CLAR-061.18).
- Operation status transitions and operator task surface (PRD §12, §16).
- Deviations recorded and managed without auto-blocking (CLAR-061.19).
- Consumption/issue through INV-01; output feeds QC and BAT.
- Attachments via optional FND-03.

### 16.2 Quality (FIXED rules)

- Checks configured per operation by WF-01 (CLAR-061.24).
- Inspection results, defect records and quality decisions owned by QC-01.
- Mandatory quality gate before finished-goods receipt (CLAR-061.25).
- Batch linked by `batch_id` only; no reverse dependency.

### 16.3 Execution → Quality flow (PROPOSED)

```mermaid
sequenceDiagram
  participant E as EXE-01
  participant W as WF-01 config
  participant Q as QC-01
  participant B as BAT-01
  participant I as INV-01
  E->>W: read configured checks for operation
  E->>E: record actual output (good/defective/scrap)
  E->>Q: ExecutionCompleted event
  Q->>Q: record inspection + decision
  alt accepted
    Q->>I: finished-goods receipt signal (gate passed)
    Q->>B: quality outcome event (data reference)
  else rework/scrap
    Q->>B: disposition event
  end
```

**Open blockers:** CLAR-049/050/051/052 (inspection semantics) and CLAR-019 (deviation
details) remain `OPEN`.

---

## 17. Batch and Traceability Engineering

### 17.1 Fixed rules

- Batch traceable to original production order (PRD §24.6).
- Supplementary batches linked to original order (CLAR-061.20).
- Partial production with recorded Manager decision (CLAR-061.21–.22).
- Batch owns identity and genealogy; quality owns decisions; rework references batches.
- `BAT-01` must not depend on `QC-01`.

### 17.2 Genealogy model (PROPOSED)

```mermaid
erDiagram
  PRODUCTION_ORDER ||--o{ BATCH : produces
  BATCH ||--o{ BATCH_GENEALOGY : parent
  BATCH ||--o{ BATCH_GENEALOGY : child
  BATCH ||--o{ TRACEABILITY_EDGE : links
  TRACEABILITY_EDGE }o--|| ORDER_REF : order
  TRACEABILITY_EDGE }o--|| OPERATION_REF : operation
  TRACEABILITY_EDGE }o--o| DEFECT_REF : defect
```

### 17.3 QC→BAT access (UNRESOLVED — D-040)

Whether QC-01 reads batches via a BAT-01 read-only lookup or a monitoring read model is
**`UNRESOLVED`**. Either way, batch data is read-only to QC and no reverse dependency is
created.

**Open blockers:** CLAR-053–056 (statuses, merge genealogy, yield propagation), CLAR-030
(lot linkage) remain `OPEN`.

---

## 18. Rework and Scheduling Engineering

### 18.1 Rework (FIXED rules)

- Rework is a separate manufacturing cycle with its own workflow, schedule, execution and
  final inspection (PRD §24.7, CLAR-061.7).
- Never reopens or overwrites the original operation.
- Links to original order, batch, defect, rework operations and final result.
- Scheduling is an **optional** integration.

### 18.2 Scheduling (FIXED rules)

- Recommendations are advisory; Manager makes final assignments (CLAR-061.9).
- Manager approves the resource plan before scheduling/production (CLAR-061.10).
- Respects real resource availability (PRD §24.12).
- Reads orders; writes schedule references through the order contract.

### 18.3 Rework lifecycle (PROPOSED)

```mermaid
stateDiagram-v2
  [*] --> Created : quality disposition = rework
  Created --> Calculated : material re-calculated
  Calculated --> Scheduled : optional schedule (SCH-01)
  Scheduled --> Executing : operations run
  Executing --> Inspecting : final inspection
  Inspecting --> Completed : accepted
  Inspecting --> Created : rework again (limits UNRESOLVED)
```

### 18.4 Open questions (UNRESOLVED)

- **D-039:** whether rework scheduling ever becomes mandatory (depends on CLAR-065/066).
- CLAR-065/066: advisory vs automatic assignment, authority, calendar/conflict rules —
  remain `OPEN`.
- CLAR-058/059: reclassification boundary — remains `OPEN`.

---

## 19. Monitoring, Gantt, ETA and Analytics Engineering

### 19.1 Fixed rules

- MON-01 is a pure read-side consumer; no module depends on it.
- Gantt shows orders, operations, planned/actual times, progress, resources, dependencies,
  delays, ETA, rework and supplementary batches (PRD §18.1).
- ETA derives from remaining durations, availability, delays, shortages, rework/batches
  (PRD §18.3).

### 19.2 Read-model strategy (PROPOSED)

- Projections built from domain events and periodic reconciliation.
- No write path; all source data owned by producing modules.
- Analytics metrics are derived and clearly labelled as such.
- ETA rules that depend on CLAR-065/066 remain `UNRESOLVED`.

### 19.3 Dashboard scope (PROPOSED)

Order status overview · resource utilisation · production health indicators · delay
alerts · rework/supplementary indicators · ETA by order. Exact metrics remain subject to
owner review.

---

## 20. Frontend and UI/UX Standards

> **PROPOSED.** React and Tailwind are FIXED (ADR-0001); structure and standards below are
> engineering recommendations pending review.

### 20.1 Stack (PROPOSED)

| Concern | Proposal |
|---|---|
| Framework | React 18+ with TypeScript |
| Build | Vite |
| Styling | Tailwind CSS |
| Routing | React Router |
| Server state | TanStack Query |
| Forms | React Hook Form + schema validation |
| Testing | Vitest + React Testing Library + Playwright |

### 20.2 UX principles

- Role-aware navigation; operators see only assigned tasks (CLAR-061.17).
- Planned vs actual clearly separated in every production view.
- Irreversible/audited actions require confirmation and a reason where mandated.
- Sensitive fields (wage, home address) never rendered for unauthorised roles.
- Empty, loading, error and permission-denied states designed explicitly.
- Gantt and dashboards are read-only.

### 20.3 Accessibility and responsiveness

- Target WCAG 2.1 AA: keyboard navigation, focus management, semantic landmarks, contrast.
- Responsive for shop-floor tablets and desktop; no public mobile app in v1.
- Touch-friendly controls for operator task screens.

### 20.4 Screen map (PROPOSED, indicative)

```mermaid
flowchart LR
  LOGIN["Login"] --> SHELL["App shell (role-aware)"]
  SHELL --> MASTER["Master data<br/>(products, materials, machines, operators)"]
  SHELL --> WF["Workflow designer"]
  SHELL --> ORDERS["Orders & plan approval"]
  SHELL --> TASKS["Operator task surface"]
  SHELL --> QUALITY["Quality & defects"]
  SHELL --> BATCH["Batches & traceability"]
  SHELL --> SCHED["Scheduling & recommendations"]
  SHELL --> MON["Gantt / dashboard / analytics"]
  SHELL --> ADMIN["Admin: users, roles, config, audit"]
```

### 20.5 Design system

- Shared Tailwind tokens for spacing, colour, typography and states.
- Reusable table, form, dialog, badge, timeline and empty-state components.
- Consistent permission-aware component guards (UX only; backend still enforces).

---

## 21. Non-Functional Engineering Requirements

> The PRD contains no NFR section (gap report §5.3). The following are **PROPOSED** targets
> requiring owner confirmation; they are not approved requirements.

| Area | Proposed target | Note |
|---|---|---|
| Performance | p95 API < 500 ms for standard reads; < 2 s for calculation | Needs business confirmation |
| Scale | Tens of concurrent users; thousands of orders/year | Shop-floor scale |
| Availability | Single-site; documented backup/RPO/RTO | RPO/RTO undecided |
| Backup | Daily full + WAL archiving; tested restore | Proposal |
| Retention | Per CLAR-009 for audit; F-R1 for others (OPEN) | Legal confirmation pending |
| Localisation | English; single currency/timezone configurable | Proposal |
| Browser support | Current evergreen Chromium/Firefox/Safari | Proposal |
| Accessibility | WCAG 2.1 AA | Proposal |
| Observability | Structured logs, request IDs, metrics | Proposal |

**UNRESOLVED:** performance targets, availability, RPO/RTO and non-audit retention are not
defined by the PRD and must not be treated as settled.

---

## 22. Testing Strategy and Verification

### 22.1 Principle (FIXED)

A task is complete only when acceptance criteria are satisfied and required tests pass
(AGENTS.md §6). Test results must never be fabricated.

### 22.2 Test layers (PROPOSED)

| Layer | Tool | Scope |
|---|---|---|
| Unit | pytest | Domain rules, precision, calculation |
| Integration | pytest + DB | Repositories, transactions, ledger integrity |
| API | httpx + pytest | Endpoint behaviour, authz, validation |
| Security | pytest + scanners | Authz bypass, injection, upload, CSRF |
| Frontend unit | Vitest + RTL | Components, hooks, permission-aware UI |
| E2E | Playwright | Critical workflows end-to-end |
| Migration | Alembic tests | Forward migration + data integrity |

### 22.3 Mandatory coverage areas (FIXED intent)

- Business logic: pricing-free manufacturing rules, precision, overrides.
- Data integrity: ledger immutability, compensating corrections, genealogy.
- Security: RBAC on every endpoint, upload validation, session lifecycle.
- Regression: every fixed defect gets a regression test.
- Traceability: each test references requirement IDs it verifies.

### 22.4 Acceptance criteria gap (UNRESOLVED — CLAR-086)

**0 of 168 requirements currently have approved acceptance criteria.** This is the single
largest testability blocker. The EES does not invent criteria. Before implementation of a
slice, either:
1. the owner approves criteria drafted for that slice (CLAR-086 option A), or
2. the specific record is raised under ADR-0002 P6 with context and options.

### 22.5 Test data and environments

- Deterministic seed data per module; no production data in tests.
- Isolated test database per run; migrations applied from scratch.
- Factories/builders for aggregates; no reliance on hidden global state.

---

## 23. Observability and Operations

> **PROPOSED.**

### 23.1 Logging

- Structured JSON logs with correlation/request IDs.
- No secrets, tokens, passwords or PII in logs.
- Domain audit events are separate from technical logs.

### 23.2 Metrics and health

- Liveness/readiness endpoints.
- Basic metrics: request latency, error rate, DB pool, job failures.
- No external monitoring stack mandated for v1; add under a future ADR.

### 23.3 Background jobs

- In-process scheduler/worker for retries, orphan-file cleanup, projections.
- No Celery/Redis in v1 unless an ADR approves it.
- Jobs are idempotent and observable.

### 23.4 Deployment (PROPOSED, not approved)

- Containerised FastAPI + static React build; PostgreSQL managed separately.
- Environment-based configuration; secrets injected at runtime.
- CI: lint, type-check, unit/integration/API/security tests, migration check.

> Deployment and infrastructure are **not approved** by this EES. They require a separate
> decision before any release activity.

---

## 24. Unresolved Engineering Decision Register

### 24.1 Engineering questions deferred by ADR-0003

| ID | Question | Blocked work | Resolution owner |
|---|---|---|---|
| D-036 | Audit same-transaction vs outbox/after-commit | Audit integration, transaction design | Project owner |
| D-037 | Audit-failure behaviour | Error handling, guarantees | Project owner |
| D-038 | Audit idempotency/ordering | Event handling | Project owner |
| D-039 | Rework scheduling mandatoriness | RWK-01 ↔ SCH-01 integration | Project owner + CLAR-065/066 |
| D-040 | QC→BAT lookup mechanism | QC/BAT interface | Engineering (after design review) |
| D-041 | FND-03 config/file split | FND-03 internal structure | Engineering (after design review) |

### 24.2 Business requirement blockers (preserved, not resolved)

| Area | Records | Effect |
|---|---|---|
| Workflow lifecycle | CLAR-015 | No publishing/activation policy |
| Order lifecycle/recalc | CLAR-019, CLAR-028 | No full state machine; recalc policy |
| Inventory | CLAR-029–033, 036/037, 058/059 | Balance/lot/location/adjustment/scrap/reclass |
| Machines/operators | CLAR-039/040/041/064 | Status/capacity/maintenance/availability |
| Quality | CLAR-049–052 | Inspection/gate/rejected-unit semantics |
| Batch | CLAR-053–056, 030 | Statuses, merge, yield, lot linkage |
| Scheduling | CLAR-065/066 | Advisory vs automatic, authority, conflicts |
| Reasons/retention/tolerance | CLAR-070, F-R1, G8 | Reason coverage, retention, tolerance |
| §26 unrecoverable | CLAR-061 P2/P4/P9 | Permanent `OPEN`; no reconstruction |
| CRM | Customer-scope records | CRM scope undecided |
| Acceptance criteria | CLAR-086 | No testable criteria baseline |

### 24.3 Rule

These items are not resolved by the EES. Implementation that depends on them must either
wait or be scoped so the unresolved decision is isolated behind an explicit seam. Any
targeted question is raised individually under ADR-0002 P6, never as a batch.

---

## 25. Requirement Traceability

### 25.1 Module → requirement families (FIXED mapping basis)

Traceability is mapped at gap-report area level; IDs recur, so counts overlap. Full mapping
is in `MODULE_CATALOGUE.md` §5. Summary:

| Module | Primary requirement families |
|---|---|
| FND-01 | REQ-FUNC-001…010, 028, 075; REQ-SEC-001…006; REQ-OPS-001/003 |
| FND-02 | REQ-OPS-001…005 |
| FND-03 | REQ-OPS-010…019 (platform subset) |
| MDM-01 | REQ-DATA-005; REQ-FUNC-040/048/049 |
| PRD-01 | REQ-FUNC-011…017; REQ-DATA-005; REQ-SEC-005 |
| MCH-01 | REQ-FUNC-024, 062…066, 075 |
| OPR-01 | REQ-FUNC-067…075; REQ-SEC-002 |
| WF-01 | REQ-FUNC-018…028, 057, 062, 106…111 |
| INV-01 | REQ-FUNC-048…061; REQ-DATA-002/003 |
| CALC-01 | REQ-FUNC-040…047; REQ-DATA-005 |
| ORD-01 | REQ-FUNC-029…039, 045, 105, 107, 109, 117 |
| EXE-01 | REQ-FUNC-024, 081…086; REQ-DATA-002 |
| QC-01 | REQ-FUNC-023, 081, 083, 087…092 |
| BAT-01 | REQ-FUNC-042, 049, 081, 093…098 |
| RWK-01 | REQ-FUNC-048, 081, 099…105 |
| SCH-01 | REQ-FUNC-032/033/049/062/064/067/072/075…080, 112…117 |
| MON-01 | REQ-FUNC-083, 112, 118…123 |
| CRM-01 | REQ-FUNC-031, 055, 124…129 |

**Coverage:** 22/22 gap-report areas mapped; 168/168 unique requirement IDs referenced.

### 25.2 Approved clarification → EES section

| Clarification | EES sections |
|---|---|
| CLAR-001, 002 | §11 |
| CLAR-003 | §7, §8, §15, §16 |
| CLAR-004 | §7, §12, §20 |
| CLAR-005 | §6.7, §12, §20 |
| CLAR-006 | §11 |
| CLAR-007 | §6.7, §11 |
| CLAR-008 | §6.3, §12 |
| CLAR-009 | §6.2, §10, §12 |
| CLAR-012 | §6.4, §13 |
| CLAR-024, 025, 026, 027, 087 | §13, §15 |
| CLAR-061.1–.25 | §6, §13, §14, §15, §16, §18 |

### 25.3 EES section → verification

| Section | Verification artefact (future) |
|---|---|
| §5 architecture | Architecture review, dependency lint |
| §6 modules | Module contract tests |
| §10 audit | Audit integration tests |
| §11 auth | Security tests |
| §13 calculation | Precision + calculation tests |
| §15 inventory | Ledger integrity tests |
| §20 UI | Accessibility + component tests |
| §22 testing | Test coverage report |

### 25.4 Traceability gaps

- Acceptance criteria absent (CLAR-086) — cannot verify "done".
- Several `OPEN` records block detailed traceability for their modules.
- Traceability is at family/area level; per-requirement mapping is a future task once
  criteria exist.

---

## 26. Implementation Readiness Gates and Phasing

### 26.1 Readiness gates (PROPOSED process)

No module slice may begin implementation until all gates pass:

| Gate | Criterion |
|---|---|
| G1 Requirements | Module requirements approved; blocking `OPEN` records either resolved or isolated behind a seam. |
| G2 Acceptance criteria | Testable acceptance criteria exist for the slice (CLAR-086). |
| G3 Architecture | Module contract reviewed; dependencies match ADR-0003. |
| G4 Schema | Migration reviewed for data integrity and reversibility. |
| G5 API | Contract reviewed; authz rules explicit. |
| G6 Security | Threat review complete; controls mapped. |
| G7 Tests | Test plan defined; CI gates configured. |
| G8 Documentation | Module doc and traceability updated. |

### 26.2 Phasing (dependency sequence, not a delivery commitment)

| Phase | Modules | Entry condition |
|---|---|---|
| 1 | FND-01, FND-02 (FND-03 optional) | Gates G1–G7 for foundation |
| 2 | MDM-01, MCH-01, PRD-01, OPR-01 | Phase 1 stable |
| 3 | WF-01, INV-01 | Master data stable |
| 4 | CALC-01 | WF-01 + INV-01 read contracts |
| 5 | ORD-01 | Calculation + workflow snapshots |
| 6 | EXE-01 | Orders + inventory ledger |
| 7 | QC-01, BAT-01 | Execution records |
| 8 | SCH-01 | Orders, resources, batches |
| 9 | RWK-01 | Quality + batch (scheduling optional) |
| 10 | MON-01 | Operational data present |
| — | CRM-01 | Customer scope decided |

### 26.3 Honest readiness statement

The approved baseline is sufficient to **start** foundation and master-data work, but
several slices cannot become production-ready until their specific `OPEN` records are
answered (see §24). The systemic absence of acceptance criteria (CLAR-086) means G2 cannot
be satisfied anywhere without an owner-approved criteria process. This is a genuine
blocker to declaring implementation "complete", not a reason to fabricate criteria.

---

## 27. Appendices

### Appendix A — Glossary

| Term | Meaning |
|---|---|
| EES | Engineering Execution Specification (this document) |
| ADR | Architecture Decision Record |
| RBAC | Role-Based Access Control |
| DAG | Directed Acyclic Graph |
| UoM | Unit of Measurement |
| WIP | Work In Progress |
| FG | Finished Goods |
| PII | Personally Identifiable Information |
| Txn | Database transaction |

### Appendix B — Open record impact index

| Record | Impacted modules | Impacted EES sections |
|---|---|---|
| CLAR-015 | WF-01 | §6.8, §14 |
| CLAR-019 | ORD-01, EXE-01 | §6.11, §6.12, §16 |
| CLAR-028 | CALC-01, ORD-01 | §6.10, §6.11, §13 |
| CLAR-029–033 | INV-01 | §6.9, §15 |
| CLAR-036/037 | INV-01 | §6.9, §15 |
| CLAR-039/040/041/064 | MCH-01, OPR-01 | §6.6, §6.7 |
| CLAR-049–052 | QC-01 | §6.13, §16 |
| CLAR-053–056, 030 | BAT-01, RWK-01 | §6.14, §6.16, §17, §18 |
| CLAR-058/059 | INV-01, RWK-01 | §6.9, §6.16 |
| CLAR-065/066 | SCH-01, RWK-01, MON-01 | §6.15, §6.17, §18, §19 |
| CLAR-070 | FND-02, EXE-01 | §6.2, §6.12, §10 |
| F-R1 | FND-02, FND-03 | §6.2, §6.3, §12, §21 |
| G8 | CALC-01 | §13 |
| CLAR-086 | all | §21, §22, §26 |
| CRM scope | CRM-01 | §6.18 |

### Appendix C — Six deferred engineering questions (verbatim intent)

1. Audit transaction consistency: same-transaction write vs transactional outbox.
2. Audit failure handling: block, retry, or compensate.
3. Audit event idempotency and ordering.
4. Whether rework scheduling ever becomes mandatory (dependent on CLAR-065/066).
5. Whether batch access by QC-01 uses a BAT read-only lookup or a monitoring read model.
6. Whether FND-03 configuration and file storage remain one module or split later.

These are recorded as D-036–D-041 and remain `UNRESOLVED`.

### Appendix D — Cross-section consistency checklist

| Check | Result |
|---|---|
| 18 module IDs match ADR-0003 | ✓ |
| Module boundaries unchanged | ✓ |
| Mandatory dependencies match catalogue | ✓ |
| Optional integrations not promoted | ✓ |
| No PRD contradiction introduced | ✓ |
| ADRs unmodified | ✓ |
| Clarification references valid | ✓ |
| `OPEN` records remain `OPEN` | ✓ |
| No invented manufacturing business rules | ✓ |
| Decisions classified FIXED/PROPOSED/UNRESOLVED | ✓ |
| Six deferred questions remain UNRESOLVED | ✓ |
| Implementation not started | ✓ |

### Appendix E — Document status

| Field | Value |
|---|---|
| Status | **PROPOSED DRAFT — AWAITING OWNER REVIEW** |
| Approved | **No** |
| Implementation authorised | **No** |
| Next action | Owner review of this EES; targeted corrections; then approval or revision |

---

*End of EES v0.1 (draft). This document is not approved. Do not implement from it until the
project owner approves it or approves the specific sections cited.*
