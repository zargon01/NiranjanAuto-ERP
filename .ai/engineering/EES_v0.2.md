# Engineering Execution Specification (EES) v0.2 — Niranjan Auto ERP

> **STATUS: APPROVED — ENGINEERING BASELINE (2026-12-03).** Unresolved decisions and clarifications remain open exactly as recorded.
> This is the concise central engineering reference. It records what is approved, how the system is engineered, how the 18 modules fit together, and what remains undecided. Approval of this EES authorises the engineering baseline, not application implementation; module-level and milestone-level gates still apply. EES v0.1 is retained as a historical draft.

| Field | Value |
|---|---|
| Document | Engineering Execution Specification |
| Version | v0.2 (approved engineering baseline) |
| Status | **APPROVED — ENGINEERING BASELINE (2026-12-03)** |
| Date | 2026-12-03 |
| Branch | `docs/engineering-baseline` |
| Basis | `Project_PRD.1.1.md`; ADR-0001/0002/0003/0004/0005; `CLARIFICATION_REGISTER.md`; `MODULE_CATALOGUE.md`; 18 module documents |
| Predecessor | `EES_v0.1.md` (historical draft, retained) |
| Approval | **Project Owner, 2026-12-03 — A11** |
| Implementation | **NOT STARTED** |

## 1. Document Control and Authority

### 1.1 Purpose and scope

The EES is the engineering bridge between approved business decisions and implementation. It defines architecture, the module baseline, cross-cutting constraints, unresolved decisions and readiness conditions. It deliberately **does not** restate the PRD, the clarification register or the 18 module contracts; those remain authoritative.

**In scope:** engineering architecture, module integration, engineering constraints, unresolved decisions and readiness gates. **Out of scope:** changing requirements, resolving open clarifications, approving milestones, and writing code, schemas or migrations.

### 1.2 Authoritative sources

| Rank | Source | Location | Authority |
|---|---|---|---|
| 1 | Approved business decisions | `.ai/decisions/` (`ACCEPTED` ADRs); `APPROVED` register records | Binding |
| 2 | Product requirements | `Project_PRD.1.1.md` | Authoritative scope |
| 3 | Approved module boundaries | `.ai/context/modules/MODULE_CATALOGUE.md`; ADR-0003 | Binding boundaries |
| 4 | Clarification status | `.ai/requirements/CLARIFICATION_REGISTER.md` | Status source of truth |
| 5 | Requirement analysis | `.ai/requirements/REQUIREMENT_GAP_REPORT.md` | Analysis aid |
| — | Historical PRD | `Project_PRD.1.0.md` | Reference only |

### 1.3 Decision classification

| Class | Meaning | Implementable? |
|---|---|---|
| **FIXED** | Established by the PRD, an `APPROVED` clarification or an `ACCEPTED` ADR. Source cited. | Yes, within cited scope. |
| **PROPOSED** | Engineering recommendation awaiting owner review or an ADR. | **No** until approved. |
| **UNRESOLVED** | Business rule or design decision deliberately left open. | **No**; dependent work waits or is scoped conservatively. |

A `PROPOSED` item is never promoted to `FIXED` by this document, by code or by repetition. Promotion requires explicit owner approval; significant engineering choices require an ADR. **Proposed technical decisions are not approved merely because they appear in this EES.**

### 1.4 Change control

- A `FIXED` statement changes only when its authoritative source changes first; a `PROPOSED` statement changes only with owner approval.
- `OPEN` and `DEFERRED` records keep their recorded status under ADR-0002 P3.
- The PRD and ADRs are never modified without explicit approval; approved EES versions are versioned.

### 1.5 Approval boundary

The project owner approved this EES as the engineering baseline on 2026-12-03 (A11). That approval makes the baseline usable for planning and design. It does **not** approve implementation of any module, schema, API or milestone, and it does **not** resolve any open clarification or engineering question. Module design, module acceptance criteria and milestone criteria require separate owner approval before implementation.

## 2. Approved Baseline and Constraints

### 2.1 Technology decisions

| Layer | Technology | Class | Source |
|---|---|---|---|
| Backend | Python + FastAPI | **FIXED** | ADR-0001 §2, §7 |
| Frontend | React | **FIXED** | ADR-0001 §2, §7 |
| Styling | Tailwind CSS | **FIXED** | ADR-0001 §2, §7 |
| Database | PostgreSQL 17 (16+ minimum) | **FIXED** | Owner approval 2026-12-03 (A1); ADR-0004 |
| Database access | SQLAlchemy 2.x + Alembic + psycopg 3, synchronous service pattern | **FIXED** | Owner approval 2026-12-03 (A2); ADR-0004 |
| API style | REST/JSON `/api/v1` + OpenAPI 3.1 + Pydantic v2 | **FIXED** | Owner approval 2026-12-03 (A3); ADR-0004 |
| Authentication implementation | DB-backed server sessions + Argon2id + CSRF | **FIXED** | Owner approval 2026-12-03 (A4); ADR-0004 |
| Frontend tooling | TypeScript, Vite, React Router, TanStack Query, React Hook Form, Zod, Recharts, selective Radix primitives | **FIXED** | Owner approval 2026-12-03 (A5); ADR-0004 |
| Scheduling visualisation | Custom read-only SVG/CSS Gantt; interactive scheduling deferred | **FIXED** | Owner approval 2026-12-03 (A6); ADR-0004 |
| Testing | pytest, httpx, PostgreSQL integration tests, Vitest, React Testing Library, Playwright, migration tests | **FIXED** | Owner approval 2026-12-03 (A7); ADR-0004 |
| Developer tooling | uv, npm, Ruff, mypy, ESLint, Prettier, GitHub Actions | **FIXED** | Owner approval 2026-12-03 (A8); ADR-0004 |
| File storage | Private local filesystem behind a storage adapter | **FIXED** | Owner approval 2026-12-03 (A9); ADR-0004 |
| Production hosting | Not selected | **UNRESOLVED (deferred)** | Owner decision 2026-12-03 (A10) |

**Approval record and classification check.** ADR-0001 fixed only FastAPI, React and Tailwind CSS and delegated database technology, ORM, migrations and related tooling to engineering. PostgreSQL did **not** become fixed through ADR-0001. On 2026-12-03 the owner explicitly approved A1–A9, and ADR-0004 records those selections; PostgreSQL and the related stack are therefore `FIXED` by that owner decision. A10 (production hosting and deployment) remains `UNRESOLVED`. Approval of the storage technology (A9) does not settle FND-03 module ownership, which remains D-041. Background processing was not approved and requires a separate decision if needed.

### 2.2 ADR-0002 governance (FIXED)

- **P1** No new clarification rounds or speculative analysis.
- **P2** All existing `APPROVED` decisions remain binding.
- **P3** Unresolved records keep their statuses; a pause is not an answer.
- **P4** Neither PRD is modified.
- **P5** The pause creates no implementation tasks.
- **P6** When a specific open requirement blocks the task in hand, raise only that record, with context, dependencies and recommended options.
- **P7** Unrelated work is not blocked by unresolved requirements.
- **P8** Agents never invent missing business rules or make business decisions silently.

### 2.3 ADR-0003 module baseline (FIXED)

- 18 owner-approved module IDs and boundaries (`MOD-FND-01` … `MOD-MON-01`).
- Four-way relationship classification: mandatory dependency, optional integration, data reference, command/event interface.
- Acyclic mandatory dependency graph, layered 0–10 (see §4).
- `FND-03` and `RWK-01 → SCH-01` are **optional integrations**, not mandatory.
- `QC-01 → BAT-01` (`batch_id`) and `INV-01 → ORD-01` (`order_id`) are data references.
- `FND-02` owns the audit-event contract; its consistency semantics are deferred to the EES.
- Approval covers boundaries only; it does not approve implementation, schema, API or any clarification.

### 2.4 Approved business and engineering constraints

| Constraint | Source |
|---|---|
| Operational history is immutable; corrections are compensating records with reason and approval | CLAR-003 |
| Records are archived unless never referenced; hard deletion needs reason and audit; identifiers are never reused | CLAR-004 |
| Inventory balances derive from the transaction ledger; no manual balance edit | CLAR-003, CLAR-061.12 |
| Workflow, material and conversion definitions are versioned; approved orders stay pinned | CLAR-003, CLAR-012, CLAR-024, CLAR-061.3 |
| Decimal precision and rounding are fixed per unit; no double rounding; no fractional pieces | CLAR-026 Z1–Z10 |
| Material selection is explicit; the engine estimates, never assigns or substitutes | CLAR-024 C15–C23, CLAR-025, CLAR-087 |
| Manager overrides preserve the original and require a reason; significant overrides need an independent approver | CLAR-027 AA1–AA13 |
| Workflows are configurable, never hardcoded per product or process | PRD §4, AGENTS.md §3 |
| Operator surfaces are simple and task-oriented for non-technical users | PRD §16, CLAR-061.17 |
| Roles are built-in plus custom from one permission set; business approval is never inherited from system administration | CLAR-001, CLAR-002 |

### 2.5 Requirement baseline

| Status | Count |
|---|---|
| `APPROVED` — binding | 15 |
| `ANSWERED` — resolved by reference (CLAR-035) | 1 |
| `OPEN` — frozen unless a task is blocked | 71 |
| **Total** | **87** |

Approved records: CLAR-001, 002, 003, 004, 005, 006, 007, 008, 009, 012, 024, 025, 026, 027, 087. The register is the only authority for status; no status is changed by this EES. CLAR-061.1–.25 are approved reconstructed decisions; the parent CLAR-061 remains `OPEN`.

## 3. Architecture and Technology Stack

### 3.1 Architecture style (PROPOSED)

A **modular monolith** with four internal layers per module:

- **Domain** — entities, value objects, business rules, repository/gateway ports.
- **Application** — use-case services, transaction boundaries, orchestration.
- **Infrastructure** — repositories, event dispatch, storage, configuration.
- **Presentation** — FastAPI routers and the React SPA.

Business logic stays independent of FastAPI, React and the database. Modules communicate through explicit contracts, never by importing another module's internals.

### 3.2 Runtime topology (PROPOSED)

```mermaid
flowchart LR
  UI["React SPA<br/>(Tailwind)"] -->|HTTPS / JSON| API["FastAPI<br/>/api/v1"]
  API --> DB[("PostgreSQL<br/>(proposed)")]
  API --> FS[("Private file storage")]
  API --> WORKER["In-process worker /<br/>scheduler"]
  WORKER --> DB
  WORKER --> FS
```

Single deployable backend, one relational database, private file store behind an adapter. No message broker, cache or external queue in v1 unless an ADR approves one.

### 3.3 Responsibilities

| Layer | Responsibilities |
|---|---|
| Frontend | UI, interaction, usability, client state, API calls, permission-aware presentation. Never the security boundary. |
| Backend | Business rules, authentication/authorisation, validation, transactions, workflow execution, inventory integrity, audit, API contracts, module coordination. |
| Database | Persistence, referential integrity, constraints, transactional consistency, indexes, migration-controlled schema. |

### 3.4 Module communication (PROPOSED)

| Type | Use |
|---|---|
| Command | State-changing use case invoked by another module or the API. |
| Query | Read-only contract; never mutates. |
| Event | Published fact consumed by subscribers (audit, monitoring, batch). |
| Port | Repository/gateway interface implemented by infrastructure. |

Dependencies point only inward/downward per the approved layering. No module writes another module's owned data.

### 3.5 Approved versus unresolved technology

FastAPI, React and Tailwind CSS are `FIXED` under ADR-0001 §2. PostgreSQL, SQLAlchemy 2.x + Alembic + psycopg 3, REST/JSON `/api/v1` + OpenAPI 3.1 + Pydantic v2, the authentication implementation, frontend tooling, testing stack, developer tooling and private local file storage are `FIXED` under the owner's 2026-12-03 approval (A1–A9) and ADR-0004. Production hosting and deployment remain `UNRESOLVED` under A10. Background processing is not approved; it requires a separate decision only if a concrete need arises. Detailed conventions in §5.2 remain engineering choices within the approved stack.

### 3.6 Intentionally excluded from v1

Microservices · external message broker · Redis/cache · email/SMS notification infrastructure (channels unresolved, CLAR-080) · MFA/SSO/OTP (CLAR-006) · signed upload URLs (CLAR-008) · virus scanning / EXIF stripping (CLAR-008) · nesting optimiser (CLAR-087) · payroll computation (PRD §10.2) · customer-facing portal (CRM scope open).

## 4. Module Catalogue and Dependencies

The 18 modules and their exact boundaries are authoritative in `MODULE_CATALOGUE.md` and the per-module documents. This table summarises integration facts only; detailed interfaces and responsibilities stay in those documents.

| Module | Name / primary responsibility | Source-of-truth ownership | Mandatory dependencies | Optional integration | Data reference / event | Major blockers |
|---|---|---|---|---|---|---|
| `MOD-FND-01` | Identity, Roles and Permissions — authentication, accounts, roles, permissions, enforcement | Users, credentials, roles, permissions, sessions | — | — | Emits audit/security events to FND-02 | — |
| `MOD-FND-02` | Audit and Activity History — append-only audit and activity history | Audit entries, retention policy | FND-01 | — | Consumes audit events from all modules | D-036/037/038; F-R1; CLAR-070 |
| `MOD-FND-03` | Platform Configuration, Files and Attachments — optional config and private files | Config entries, file/attachment metadata | FND-01 | PRD-01, EXE-01, QC-01 (file capability) | Storage/config contracts | D-041; F-R1 |
| `MOD-MDM-01` | Material and Unit-of-Measure Master — shared material and UoM master | Materials, UoM, conversions | FND-01, FND-02 | — | Read-only to PRD-01, WF-01, CALC-01, INV-01, ORD-01 | Material-property detail `OPEN` |
| `MOD-PRD-01` | Product Management — product master, product-first | Products, specifications, product–workflow link | FND-01, FND-02, MDM-01 | FND-03 (drawings/images) | Read by WF-01, ORD-01, CALC-01, CRM-01 | CLAR-010/011/013 |
| `MOD-MCH-01` | Machine Management — machine master, capability, status, maintenance | Machines, capabilities, status, maintenance | FND-01, FND-02 | — | Emits machine-status events to MON-01 | CLAR-039/040/041/064 |
| `MOD-OPR-01` | Operator and Workforce Management — profiles, skills, availability, PII | Operator profiles, skills, wage structure, availability | FND-01, FND-02, MCH-01 | — | Read by WF-01, SCH-01, EXE-01, MON-01 | CLAR-039/040/041/064 |
| `MOD-WF-01` | Manufacturing Workflow and Versioning — configurable versioned DAG workflows | Workflow definitions/versions, operations, dependencies, requirements, checks, fields | FND-01, FND-02, PRD-01, MDM-01, MCH-01, OPR-01 | — | Versioned read contract to CALC/ORD/EXE/QC/RWK/SCH | CLAR-015 |
| `MOD-INV-01` | Inventory and Ledger — stock states, authoritative ledger, scrap/byproduct | Inventory items, transactions, reservations, locations, lots, scrap/byproduct | FND-01, FND-02, MDM-01 | — | `order_id` → ORD-01 (opaque data reference); ledger/availability contracts | CLAR-029–033, 036/037, 058/059 |
| `MOD-CALC-01` | Material Calculation Engine — calculation, snapshots and overrides | Calculation runs/snapshots, overrides, leftovers | FND-01, FND-02, MDM-01, WF-01, INV-01 | — | Calculation contract to ORD-01, RWK-01 | CLAR-028 |
| `MOD-ORD-01` | Production Order Management — lifecycle to plan approval; pinned snapshots | Orders, revisions, approvals, snapshots | FND-01, FND-02, PRD-01, WF-01, MDM-01, CALC-01, MCH-01, OPR-01, INV-01 | — | Emits order events; schedule references via contract | CLAR-019, CLAR-028 |
| `MOD-CRM-01` | Customer and Order Management — customers and customer orders | Customers, customer orders | FND-01, FND-02, PRD-01, ORD-01 | — | Read by ORD-01 (optional customer reference), MON-01 | CLAR-072–075 |
| `MOD-EXE-01` | Production Execution — operation execution, planned vs actual, operator tasks | Execution records, status history, actuals, deviations | FND-01, FND-02, WF-01, ORD-01, INV-01, MCH-01, OPR-01 | FND-03 (attachments) | Emits execution events to QC/BAT/MON | CLAR-019, CLAR-070 |
| `MOD-QC-01` | Quality and Defect Management — inspections, defects, quality decisions | Inspection/defect records, quality decisions | FND-01, FND-02, EXE-01, WF-01, MCH-01, OPR-01 | FND-03 (photos) | Data reference `batch_id` → BAT-01 with optional read-only lookup; emits quality events | CLAR-049–052 |
| `MOD-BAT-01` | Batch and Traceability — batches, supplementary batches, genealogy | Batch records, genealogy, traceability edges | FND-01, FND-02, ORD-01, EXE-01, INV-01 | — | Consumes quality events; provides read-only batch lookup; never owns or rewrites quality decisions | CLAR-053–056, 030; D-040 |
| `MOD-SCH-01` | Scheduling and Resource Recommendation — recommendations, schedules, conflicts | Recommendation rules, schedules, assignments, conflicts | FND-01, FND-02, WF-01, ORD-01, MCH-01, OPR-01, INV-01, BAT-01 | — | Serves RWK-01 optional scheduling; feeds MON-01/EXE-01 | CLAR-065/066; D-039 |
| `MOD-RWK-01` | Rework Management — separate cycle linked to original order/batch/defect | Rework cycles and links | FND-01, FND-02, WF-01, MDM-01, CALC-01, INV-01, MCH-01, OPR-01, ORD-01, EXE-01, QC-01, BAT-01 | SCH-01 (rework scheduling) | Emits rework events to EXE/MON | CLAR-053–056, 058/059, 065/066 |
| `MOD-MON-01` | Monitoring, Gantt, ETA and Analytics — read-only views and analytics | Derived read models only | FND-01, ORD-01, EXE-01, BAT-01, MCH-01, OPR-01, SCH-01, RWK-01, QC-01 | — | Pure downstream consumer; no writes | CLAR-065/066 |

**Acyclic layering (FIXED):** L0 FND-01 · L1 FND-02, FND-03 · L2 MDM-01, MCH-01 · L3 PRD-01, OPR-01, INV-01 · L4 WF-01 · L5 CALC-01 · L6 ORD-01 · L7 EXE-01, CRM-01 · L8 QC-01, BAT-01 · L9 SCH-01, RWK-01 · L10 MON-01.

**Preserved classifications:** `FND-03` file capability and `RWK-01 → SCH-01` scheduling are optional; `QC-01 → BAT-01` (`batch_id`) and `INV-01 → ORD-01` (`order_id`) are data references; `BAT-01` consumes quality events without a reverse dependency. No optional edge is promoted. `ORD-01 → INV-01` remains mandatory for reservations and availability.

## 5. Data Ownership and Persistence

### 5.1 Ownership principles (FIXED + PROPOSED)

- **FIXED:** each module owns its data; no module writes another module's data.
- **FIXED:** planned and actual values are stored separately and never merged (PRD §24.3).
- **FIXED:** historical/transactional records are immutable; corrections are compensating entries with reason, initiator, approver, timestamp and original reference (CLAR-003).
- **FIXED:** configuration/master data is editable with version history; approved orders pin immutable workflow versions and calculation snapshots (CLAR-003, CLAR-024, CLAR-061.3).
- **PROPOSED:** cross-module reads use snapshot copies pinned at commit, not live joins against mutable master data.
- **PROPOSED:** opaque UUID identifiers internally; separate human-readable, immutable, non-reused document numbers.

### 5.2 Database conventions (approved stack; engineering details)

The engine and access stack are approved by A1–A2 and ADR-0004. The remaining conventions are engineering choices within that stack and are reviewed during module design.

| Concern | Convention |
|---|---|
| Engine | PostgreSQL 17 (16+ minimum) — approved (ADR-0004) |
| Access / migrations | SQLAlchemy 2.x typed models; Alembic migrations; psycopg 3; synchronous service pattern — approved (ADR-0004) |
| Schema | One schema, module-prefixed tables; boundaries enforced by review/import rules |
| Keys | UUID primary keys; separate document numbers |
| Concurrency | Optimistic `version` column; `SELECT … FOR UPDATE` on reservation/consumption |
| Time | `timestamptz`, UTC storage |
| Numeric | `NUMERIC` per CLAR-026 scales; never floating point for business values |
| Retention | `status` + `archived_at`; hard delete only when unreferenced (CLAR-004) |
| Immutable tables | Insert-only; application role cannot `UPDATE`/`DELETE` ledger/audit rows |

### 5.3 Transaction and migration principles (approved stack; engineering policy)

- One application service call owns one transaction for its module's writes; cross-module effects are sequenced by explicit orchestration, with no distributed transactions.
- Audit persistence consistency remains `UNRESOLVED` (D-036/037/038) and is not assumed.
- Migrations are forward-only by default and reviewed for data-loss risk. Reversibility is never assumed: rollback is by a reviewed corrective migration or by restoring a verified backup, and destructive migrations require explicit approval. Migrations are never run against production-like data without a verified backup and dry run.

## 6. Backend and API Conventions

### 6.1 Backend structure (engineering details; module designs pending)

FastAPI application organised by business module, each with routes, request/response schemas, services, database models and data access. Routes stay thin; services own business rules and transaction boundaries; data access encapsulates queries. Business logic is independent of HTTP.

### 6.2 API conventions (approved style; engineering details)

| Concern | Convention |
|---|---|
| Style | REST/JSON under `/api/v1`; OpenAPI 3.1 generated from FastAPI |
| Versioning | URL version; breaking changes require a new version |
| Commands | Resource endpoints plus explicit action endpoints for state transitions |
| Validation | Pydantic v2 schemas; reject unknown fields; backend is authoritative |
| Errors | Consistent envelope with stable machine code, message, details, request id |
| Concurrency | `ETag`/`If-Match` or explicit `version` on updates |
| Idempotency | `Idempotency-Key` for retryable unsafe commands |
| Auth | Server-side session cookie (HttpOnly/Secure/SameSite); CSRF token for state changes |
| Data exposure | Explicit response schemas; never expose ORM models or internals |

### 6.3 Interface classes

Commands (authorised, audited where required) · Queries (read-only) · Events (internal facts) · Ports (repository/gateway interfaces). Module boundaries are crossed only through these contracts. No endpoint may bypass backend authorisation even if the UI hides it. Detailed endpoint catalogues belong in `.ai/engineering/api-contracts/`, not in the EES.

## 7. Security and Audit

### 7.1 Authentication and sessions (FIXED, CLAR-006)

Username/password only · Argon2id hashing · no MFA/SSO/OTP/external identity provider · Admin-created accounts and resets · individual accounts only · forced password change on first login and after every reset · login rate limiting and temporary lockout · 30-minute idle and 8-hour absolute sessions (the absolute lifetime is a placeholder pending CLAR-064 shift definition) · immediate session revocation on deactivation · security events audited.

### 7.2 Authorisation (FIXED, CLAR-001/002)

Three built-in roles plus custom roles built from one permission set · multiple roles union · module + action permissions · backend enforcement on every protected operation · system-admin grants need a second approver, reason and audit · business-approval grants need explicit grant, reason and audit · separation of duties; no self-approval · default deny. Frontend visibility is never a security boundary.

### 7.3 Sensitive operator information (FIXED, CLAR-005)

Manager sees all operator fields except wage and home address · wage visibility reserved to the built-in Admin role; custom roles cannot receive it · every wage view and export audited · no operator profile screen in v1.

### 7.4 File uploads (FIXED, CLAR-008)

JPEG/PNG/WebP/PDF only · images ≤10 MB, PDFs ≤25 MB · type checked by file signature, not extension · private storage served only through the authenticated app · no signed URLs · no virus scanning or EXIF stripping in v1 (accepted risk) · unattached uploads purged after 24 hours · drawing uploads and downloads audited. Generated storage names and path-traversal protection are mandatory engineering controls, not business rules.

### 7.5 Audit (FIXED, CLAR-009 + CLAR-003)

Central append-only trail covering the twelve PRD §19.3 categories · records actor, action, entity, before/after values, timestamp, reason and related order · Admin views all; Manager views operational entries for own orders only; operators none · export is Admin-only and audited; routine viewing is not · default retention indefinite, Admin-configurable with mandatory reason and immutable audit entry · records exceeding the configured period may be purged automatically; each purge run is audited with cutoff date, record count and system actor; retention-policy changes are preserved and never purged · no per-record manual deletion · history is immutable through normal operations.

### 7.6 Unresolved audit questions (UNRESOLVED)

| ID | Question |
|---|---|
| D-036 | Same database transaction vs transactional outbox / after-commit |
| D-037 | Behaviour when audit persistence fails: block, retry or compensate |
| D-038 | Event idempotency and duplicate/out-of-order handling |

No consistency or failure mechanism may be implemented before the owner decides. `F-R1` (statutory retention) and `CLAR-070` (mandatory-reason coverage) also remain `OPEN`.

## 8. Manufacturing-Specific Engineering Constraints

The detailed rules live in the PRD and approved clarifications. This section records only the engineering implications that implementations must respect.

### 8.1 Geometry, utilisation and material selection (FIXED, CLAR-087)

- Rectangular parts use actual part dimensions, sheet dimensions, kerf and edge trim.
- Non-rectangular parts use a configured yield or an enclosing proxy shape; full nesting optimisation is excluded from v1.
- A circular disk may use a square bounding rectangle whose side equals the diameter for fit, while actual circular area is used for utilisation.
- The proxy difference is physical scrap or a planning/costing allowance according to the operation's `proxy_difference_physically_removed` setting; it is never both.
- There is no automatic overproduction; output above the approved quantity is an overproduction deviation for Manager disposition.
- Leftovers retain actual dimensions and are separate reusable stock; kerf, trim and scrap remain separate. Reusable leftovers may be cut again with traceability.
- Stock selection is user-controlled. The system presents candidates and explains why a stock is unsuitable; it never selects, substitutes or silently overproduces.
- Overrides and approvals cannot bypass physical producibility, material compatibility, availability or dimensional constraints.

### 8.2 Other manufacturing implications

| Area | Engineering implication | Source |
|---|---|---|
| Product and workflow | Separate entities; one product may have multiple workflows, selectable per order | PRD §24.1, CLAR-061.1–.2 |
| Workflow versioning and DAG | Operations form an acyclic graph with parallel branches and join synchronisation; orders pin an immutable version | PRD §24.2, CLAR-061.3–.6 |
| Material calculation | Two typed methods configured inside the workflow operation; per-method minimum inputs; candidate vs final stages; automatic calculation; no shared formula library | CLAR-024, CLAR-025, CLAR-061.7 |
| Overrides | Manager/Admin overrides preserve the original; significance by consequence; independent approval; no self-approval | CLAR-027, CLAR-061.8 |
| Precision | Decimal arithmetic; integer pieces/sheets by derivation; single half-up rounding at commitment; no double rounding; reversals mirror the original | CLAR-026 Z1–Z10 |
| Inventory ledger | Every movement is a permanent transaction; balances derive from the ledger; reservation on plan approval; byproduct and scrap are separate categories | CLAR-003, CLAR-061.11–.14 |
| Production orders | Creation and plan approval pin workflow and calculation snapshots; Manager approves the resource plan; reserved only through INV-01 interfaces | CLAR-003, CLAR-061.10–.11 |
| Execution | Planned and actual stored separately; deviations recorded and managed without automatic blocking; consumption posted to the ledger | CLAR-061.18–.19 |
| Quality gates | Configurable checks integrated into every operation; mandatory quality gate before finished-goods receipt; quality owns decisions | CLAR-061.24–.25 |
| Batches and genealogy | Batches traceable to the original order; supplementary batches linked; partial production requires a recorded Manager decision | PRD §24.6, CLAR-061.20–.22 |
| Rework | Separate manufacturing cycle with its own workflow, schedule, execution and final inspection; never overwrites original history | PRD §24.7, CLAR-061.P7 |
| Scheduling | Recommendations are advisory; Manager makes final assignments; scheduling respects real resource availability | CLAR-061.9–.10, PRD §24.12 |

**Prohibition:** no missing manufacturing value, status set, threshold, lifecycle transition or workflow rule may be invented. Where a rule is required and unresolved, apply ADR-0002 P6.

## 9. Frontend and UX

### 9.1 Approved and proposed technology

React and Tailwind CSS are **FIXED** (ADR-0001 §2). TypeScript, Vite, React Router, TanStack Query, React Hook Form, Zod, Recharts and selective Radix primitives are **FIXED** by A5/ADR-0004; the custom read-only SVG/CSS Gantt is **FIXED** by A6/ADR-0004; the testing stack is **FIXED** by A7/ADR-0004. Detailed component conventions remain engineering choices.

### 9.2 UX principles

- **Role-aware interfaces:** Admin (configuration, users, permissions, audit), Manager (planning, orders, approvals, monitoring), Operator (assigned tasks only, CLAR-061.17).
- **Operator focus:** factory users are non-technical. Screens must be exceptionally simple, task-oriented and minimal: current task, next action, clear quantities/units, minimal typing, no technical jargon, explicit confirmations for irreversible actions.
- **Planned vs actual** clearly separated in every production view.
- **Sensitive fields** (wage, home address) never rendered for unauthorised roles.
- **States:** loading, empty, error and permission-denied states designed explicitly.
- **Read-only views:** Gantt and dashboards do not write operational data.

### 9.3 Accessibility and responsiveness (PROPOSED)

Proposed target: WCAG 2.1 AA — semantic HTML, keyboard navigation, visible focus, sufficient contrast, status not conveyed by colour alone. Support shop-floor tablets and desktop; no public mobile app in v1. CLAR-076 remains `OPEN`; these are not yet approved requirements.

### 9.4 Security boundary

Frontend permission checks and hidden controls are **usability aids only**. The backend independently enforces every protected operation and field-level rule.

## 10. Testing and Quality Strategy

### 10.1 Approved stack

`pytest` (unit/integration), `httpx` (API), PostgreSQL integration tests, `Vitest` + React Testing Library (frontend), `Playwright` (E2E), and Alembic migration tests are approved by A7 and recorded in ADR-0004. Existing project tooling takes precedence once established.

### 10.2 Test layers

Unit (domain rules, precision, calculation, permissions, validators) · Integration (repositories, transactions, ledger integrity, module interactions) · API (endpoints, validation, authentication, authorisation, errors) · Security (RBAC bypass, injection, upload, session lifecycle, self-approval) · Frontend (components, hooks, forms, permission-aware visibility, states) · E2E (critical workflows) · Regression (every fixed defect) · Migration (forward migration and data integrity).

### 10.3 Data integrity and traceability

Tests must cover immutable history, compensating corrections, derived inventory balances, reservation concurrency, snapshot pinning, decimal rounding boundaries and genealogy. Each test should reference the requirement IDs it verifies. Requirement-to-module traceability is maintained in `MODULE_CATALOGUE.md` §5 (22/22 areas, 168/168 requirement IDs); the EES does not duplicate it.

### 10.4 Acceptance criteria (approved process; CLAR-086 register status OPEN)

On 2026-12-03 the owner approved the acceptance-criteria process (A12; ADR-0005). Before implementation of any module or milestone:

1. Draft acceptance criteria for every module before implementation.
2. Draft acceptance criteria for every milestone before milestone implementation begins.
3. Trace every criterion to approved PRD requirements, ADRs and approved clarifications.
4. Do not invent business rules or silently resolve open clarifications to satisfy criteria.
5. Obtain explicit owner approval of the criteria before implementation.
6. Include applicable unit, integration, API, UI, security, permission, data-integrity and regression tests.
7. Require owner live-preview inspection and explicit acceptance before milestone completion.

CLAR-086 remains `OPEN` in the clarification register unless the owner separately authorises a status change; the approved process governs how criteria are produced and approved. Test results must never be fabricated.

## 11. Implementation Phases and Readiness

### 11.1 Dependency sequence (approved baseline; roadmap pending approval)

The dependency sequence below is not itself a delivery commitment. The master roadmap is maintained in `.ai/planning/MASTER_MILESTONE_PLAN.md` and is `DRAFT — AWAITING OWNER APPROVAL`.

| Phase | Modules |
|---|---|
| 1 | FND-01, FND-02 (FND-03 optional, parallel) |
| 2 | MDM-01, MCH-01, PRD-01, OPR-01 |
| 3 | WF-01, INV-01 |
| 4 | CALC-01 |
| 5 | ORD-01 |
| 6 | EXE-01 |
| 7 | QC-01, BAT-01 |
| 8 | SCH-01 |
| 9 | RWK-01 |
| 10 | MON-01 |
| — | CRM-01 deferred until customer scope is decided |

### 11.2 Readiness gates (approved process — A12)

No module slice may begin implementation until all gates pass:

| Gate | Criterion |
|---|---|
| G1 Requirements | Module requirements approved; blocking `OPEN` records resolved or isolated behind a seam |
| G2 Acceptance criteria | Owner-approved criteria exist for the module/milestone slice (A12; ADR-0005) |
| G3 Architecture | Module contract reviewed; dependencies match ADR-0003 |
| G4 Schema | Migration reviewed for data integrity, data-loss risk and a documented recovery/rollback plan; reversibility is not assumed |
| G5 API | Contract reviewed; authorisation explicit |
| G6 Security | Threat review complete; controls mapped |
| G7 Tests | Test plan defined; CI gates configured |
| G8 Documentation | Module doc and traceability updated |

Milestone acceptance additionally requires the G9 live-preview gate in §11.5.

### 11.3 Readiness statement

The approved baseline is sufficient for **design and planning**. Implementation of a module may begin only after that module's design, acceptance criteria and readiness gates are approved. A milestone may be declared complete only after integration, tests, documentation, live-preview inspection and explicit owner acceptance. Do not claim that all modules are implementation-ready: module-specific `OPEN` records still apply and must be isolated or resolved under ADR-0002 P6.

### 11.4 Known blockers

Workflow lifecycle (CLAR-015) · order lifecycle/recalculation (CLAR-019, CLAR-028) · inventory model (CLAR-029–033, 036/037, 058/059) · machine/operator semantics (CLAR-039/040/041/064) · quality semantics (CLAR-049–052) · batch genealogy (CLAR-053–056, 030) · scheduling policy (CLAR-065/066) · reasons/retention/tolerance (CLAR-070, F-R1, G8) · CRM scope (CLAR-072–075). CLAR-086 remains `OPEN` in the register, but the approved A12 process governs acceptance criteria and is no longer an absence-of-process blocker. Apply ADR-0002 P6 to one record at a time.

### 11.5 Milestone live-preview gate (approved process — A12)

A milestone is not complete until the owner has inspected the integrated application, exercised the milestone's demonstration plan, and explicitly accepted the result. The preview must be verified as running, and the owner must be given its actual URLs, test accounts, available features and known limitations. No milestone is pushed to `main`; accepted checkpointing follows the approved Git workflow.

## 12. Unresolved Decisions and Traceability

### 12.1 Engineering decisions (UNRESOLVED, ADR-0003 §4)

| ID | Question | Blocked work |
|---|---|---|
| D-036 | Audit same-transaction vs transactional outbox / after-commit | Audit integration, transaction design |
| D-037 | Audit-failure behaviour: block, retry or compensate | Error handling and guarantees |
| D-038 | Audit event idempotency and ordering | Event handling |
| D-039 | Whether rework scheduling itself is mandatory (depends on CLAR-065/066) | RWK-01 ↔ SCH-01 integration; the optional integration does not settle it |
| D-040 | QC→BAT batch access: BAT read-only lookup or monitoring read model | QC-01 / BAT-01 interface |
| D-041 | Whether FND-03 configuration and file storage remain one module or split | FND-03 structure |

### 12.2 Business clarifications (preserved as `OPEN`)

| Area | Records |
|---|---|
| Workflow lifecycle | CLAR-015 |
| Order lifecycle and recalculation | CLAR-019, CLAR-028 |
| Inventory, lots, locations, adjustments, scrap, reclassification | CLAR-029–033, 036/037, 058/059 |
| Machine and operator semantics | CLAR-039/040/041/064 |
| Quality inspection and routing | CLAR-049–052 |
| Batch status, merge, yield, lot linkage | CLAR-053–056, 030 |
| Scheduling advisory/automatic and conflicts | CLAR-065/066 |
| Reasons, retention, tolerance | CLAR-070, F-R1, G8 |
| Unrecoverable §26 subjects | CLAR-061 P2/P4/P9 |
| Customer/CRM scope | CLAR-072–075 |
| Acceptance criteria | CLAR-086 (register `OPEN`; A12 process approved) |

These records are **not** resolved by the EES. Targeted clarification under ADR-0002 P6 is the only permitted route when one blocks current work.

### 12.3 Traceability references

- Requirement IDs, areas and dependency matrix: `.ai/requirements/REQUIREMENT_GAP_REPORT.md`.
- Requirement status and approved rules: `.ai/requirements/CLARIFICATION_REGISTER.md`.
- Module boundaries and requirement mapping: `.ai/context/modules/MODULE_CATALOGUE.md` and the 18 `MOD-*.md` documents.
- Business requirements: `Project_PRD.1.1.md` (§1–§29).
- Technology and governance: ADR-0001, ADR-0002, ADR-0003, ADR-0004, ADR-0005.
- Milestone roadmap: `.ai/planning/MASTER_MILESTONE_PLAN.md`.
- Audit evidence: `.ai/requirements/CLAR-061-SECTION26-RECONSTRUCTION.md`.

### 12.4 Document status

**APPROVED — ENGINEERING BASELINE (2026-12-03).** Implementation is not authorised by this document alone. Next action: owner review of the milestone roadmap; module design and acceptance criteria require separate approval.

*End of EES v0.2. Approved as the engineering baseline. All unresolved decisions, clarifications and restrictions remain open. Do not treat approval of this EES as approval of any module, schema, API, milestone or clarification.*
