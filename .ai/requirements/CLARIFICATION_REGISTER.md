# Requirement Clarification Register

**Project:** Niranjan Auto ERP

**Purpose:** Track incomplete, ambiguous, conflicting, and unresolved
business requirements.

**Source document:** `Project_PRD.1.1.md` (v1.1)

**Companion analysis:** `.ai/requirements/REQUIREMENT_GAP_REPORT.md`

**Last updated:** 2026-12-01

## Status Definitions

- OPEN: Waiting for user clarification.
- ANSWERED: User has provided an answer.
- APPROVED: Final decision has been explicitly confirmed.
- DEFERRED: User has intentionally postponed the decision.

## How Records Are Stored

Records use the columnar form of the register template defined at the bottom of this
file. Column mapping:

| Table column | Template field |
|---|---|
| ID | Clarification ID |
| Req IDs | Requirement IDs |
| Question / Gap | Original Requirement + Identified Gap |
| Why It Matters | Why Clarification Is Needed |
| Options | Available Options |
| Recommendation | Agent Recommendation |
| Status | Status |
| (answered via Answer Log) | User Response + Final Approved Decision |

**Important:** A recommendation is not a decision. No row in this register may be
treated as an approved business rule until the Status column reads `APPROVED`.

## Clarification Records

**87 records.** Status as of 2026-12-01: 71 `OPEN`, 15 `APPROVED`, 1 `ANSWERED`.
Approved and answered records carry their confirmed rules in the detail sections below.

**Phase status: requirement analysis is PAUSED (2026-12-01).** See
`.ai/decisions/ADR-0002-ENGINEERING-PHASE-TRANSITION.md`. No new clarification
rounds are initiated. Record statuses above are frozen as recorded: a pause is not
an answer, so no record may be promoted because analysis has stopped. During
engineering, a specific record is raised only when it genuinely blocks the work in
hand. The 15 `APPROVED` records remain fully authoritative and binding.

### A. Roles, Permissions and Access Control

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-001 | REQ-FUNC-001, REQ-SEC-001 | Does the system keep exactly three fixed roles, or may the Admin create custom roles with a permission matrix? §2 names three roles; §2.2 makes Manager permissions configurable; §24.9 requires centrally managed permissions. | Decides whether authorisation is role-based or permission-based. Affects every endpoint guard and every screen. | A) Fixed three roles, permissions toggled per role. B) Fixed three roles plus custom roles built from permission sets. C) Per-user permission overrides. | **B** — satisfies §2 and §24.9 without per-user exceptions that blur accountability. | APPROVED — Option B (built-in + custom roles); rules D1–D8 recorded; G1 and G2 closed; G3 resolved through CLAR-005 |
| CLAR-002 | REQ-FUNC-007, REQ-SEC-001 | What exactly is configurable for a Manager: a fixed capability list toggled on/off, or grants limited by record (own orders, own products)? | "Configurable permissions" ranges from module toggles to row-level scope; the design cost differs by an order of magnitude. | A) Module-level toggles only. B) Module plus action toggles. C) A and B plus record-level scope. | **B** for v1; C only if departments must be isolated. | APPROVED — Option B (module + action); rules E1–E7 recorded; G1–G3 resolved; G4 closed 2026-12-01 |
| CLAR-003 | REQ-FUNC-002, REQ-FUNC-004, REQ-FUNC-005, REQ-OPS-003 | §2.1 and §25.34 give the Admin edit-anywhere rights; §19.3 requires historical records to be immutable. Which rule wins, and how is an Admin edit represented? | Determines the shape of every execution, inventory and audit table. This is the single most structural conflict in the PRD. | A) Append-only revisions: an Admin edit creates a new version, the original is preserved, both are auditable. B) Admin may mutate any row; audit stores old and new values. C) Admin may edit master and configuration data at any time but never execution, inventory or audit records. | **A** — satisfies both statements. C is acceptable if the owner regards execution data as untouchable. | APPROVED — Option C; B1–B10, S1–S6 and R1–R8 confirmed (2026-12-01) |
| CLAR-004 | REQ-FUNC-003, REQ-FUNC-017 | §2.1 says records "should generally" be archived rather than deleted. Which records may be hard-deleted, if any? | Ambiguous retention invites accidental data loss and breaks traceability. | A) No hard delete anywhere; archive only. B) Hard delete only for master data with zero transactions. C) Hard delete master data regardless; block transactional data. | **B** — protects traceability while letting an Admin correct genuine mistakes. | APPROVED — Option B (hard delete only if never referenced); rules F1–F8 recorded |
| CLAR-005 | REQ-SEC-002, REQ-FUNC-008 | Which operator profile fields are "sensitive", and may a Manager see wages, address and emergency contact? | §10.1 restricts PII to "authorized users" without naming them. Wage visibility is also an industrial-relations decision. | A) Admin sees all; Manager sees skills, availability and performance only. B) Admin and Manager see all except wage; wage is Admin-only. C) Admin only for all PII. | **B** — operations need contact and emergency data; wage is the genuinely sensitive item. | APPROVED — Option B (Manager sees all except wage and home address); rules H1–H8 recorded; G3 and G5 closed |
| CLAR-007 | REQ-FUNC-067, REQ-SEC-004 | How are user accounts created and linked to operator profiles, and what happens when an operator leaves the company? | §2.1 gives Admin "manage user accounts"; §10.1 has employment status; the link between the two is never stated. | A) Admin creates the account and links it to a profile; leaving deactivates the account and retains history. B) Account auto-created with the profile. C) Accounts exist independently of profiles. | **A** — keeps execution history attributable after departure. | APPROVED — Option A (account linked to profile); rules K1–K10 recorded; G7 closed |

### B. Authentication and Security Controls

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-006 | REQ-SEC-004, REQ-SEC-006 | The PRD defines no authentication. What mechanism and policy apply: password or SSO, MFA, session lifetime, lockout threshold? | `AGENTS.md` mandates Argon2id but no parameters. A shop-floor deployment changes the answer. | A) Username and password (Argon2id), no MFA, session aligned to an 8-hour shift. B) A plus optional TOTP MFA for Admin and Manager. C) Company SSO / directory integration. | **B** — low friction for operators, stronger protection for privileged roles. | APPROVED — revised to Option A (username/password only, no MFA); rules J1–J9 recorded; G6 withdrawn; G7 closed |
| CLAR-008 | REQ-SEC-005, REQ-FUNC-016, REQ-FUNC-110 | What are the upload rules: allowed file types, maximum size, storage location, retention, and who may download technical drawings? | Drawings are intellectual property; defect photographs may be numerous. | A) Images and PDF only, 10 MB cap, private object storage, signed URLs, role-restricted download. B) No size limit. C) Local filesystem storage. | **A**. | APPROVED — Option A simplified (images + PDF, private app-served storage); rules L1–L9 recorded |
| CLAR-009 | REQ-SEC-003, REQ-OPS-005 | Who may read the audit trail, and for how long is it retained? | §2.1 grants Admin access to all audit logs; nothing says whether managers see their own orders, or how long records live. | A) Admin only; retain indefinitely. B) Admin plus Manager (own orders); retain 7 years. C) Admin only; retain 24 months. | **B** — managers need deviation and override history; the retention period is ultimately a legal question for the owner. | APPROVED — read access N1–N7 and retention M1–M9 recorded |

### C. Product Management

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-010 | REQ-FUNC-012, REQ-FUNC-015 | What are the allowed product status values, and must the product code be unique? | "Status" is listed as a field with no values; code uniqueness affects search, integration and error handling. | A) Draft / Active / Archived, code globally unique. B) Active / Inactive only, code unique within category. C) Free-text status. | **A**. | OPEN |
| CLAR-011 | REQ-FUNC-013, REQ-FUNC-014 | How far does "additional fields should be configurable" go: a fixed extended attribute set, or user-defined custom fields on the product form? | Custom fields change schema, validation, reporting and the workflow designer. | A) Fixed extended attribute set defined now. B) Admin-defined custom fields (text, number, date) with no reporting integration. C) B plus custom fields usable in workflows and reports. | **A** for v1, **B** later. C is a platform feature with large cost. | OPEN |
| CLAR-012 | REQ-DATA-005, REQ-DATA-007, REQ-FUNC-012, REQ-FUNC-049 | There is no material master and no unit-of-measure master, yet products, inventory and calculations all reference material, thickness and units. How are these unified? | The calculation engine, inventory and recommendations all require one material entity with conversions between kg, sheets, pieces and mm. | A) Separate material master (code, grade, form, dimensions, base UoM) referenced by products and inventory. B) Material attributes duplicated per product. C) Free text. | **A** — B makes calculation and inventory reconciliation impossible. | APPROVED — Option A with UoM model 1 (base UoM + material-specific conversions); rules T1–T11 recorded |
| CLAR-013 | REQ-FUNC-016 | Are technical drawings mandatory, versioned, and visible to operators on the shop floor? | Operators "view operation instructions" (§2.3), but drawings exist only as a product field. | A) Optional, versioned, viewable in the operator interface. B) Mandatory before a workflow can be activated. C) Product-level only, never shown to operators. | **A**, with B for products flagged as drawing-controlled. | OPEN |

### D. Manufacturing Workflow

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-014 | REQ-FUNC-006, REQ-FUNC-022, REQ-FUNC-019 | §4.1 says the Admin creates workflows; §2.2 lists workflow creation under Manager capabilities. Who may create, edit and publish workflows? | Sets the permission matrix and the approval flow for the most important module. | A) Admin creates and publishes; Manager may draft proposals. B) Both may create; Admin approves publication. C) Manager has full control. | **A** — matches the documented product-first process in §4.1. B if managers must iterate quickly. | OPEN |
| CLAR-015 | REQ-FUNC-020, REQ-FUNC-021 | Workflow version lifecycle: when is a new version created, who activates it, and may an in-flight order switch versions? | §4.3 pins a version per order but never defines version creation or retirement. | A) Explicit "new version" action; versions are immutable once used; an order may switch only before production starts, with audit. B) Editing a used workflow auto-creates a version. C) In-flight orders can never switch. | **A** — explicit control and no silent change. | OPEN |
| CLAR-016 | REQ-FUNC-023, REQ-FUNC-088, REQ-FUNC-106 | Who owns operation-level quality checks and reporting fields: the Admin in the workflow designer (§4.4) or the Manager (§13.2, §16.1)? | Three PRD statements grant the same capability to different roles; without a decision the code will settle it arbitrarily. | A) Admin defines them in the workflow version; Manager selects from the approved set per order. B) Manager defines them freely per operation. C) Admin defines them; Manager may add order-specific extra fields. | **A** — preserves workflow-version integrity. C if per-order flexibility is genuinely needed. | OPEN |
| CLAR-017 | REQ-FUNC-026 | Parallel branches: if one branch yields 40 units and another 60, what quantity does the join operation consume, and is the mismatch a deviation? | Join semantics decide whether parallel production is usable at all. | A) Join waits for all branches; consumes the sum of good output; a shortfall becomes a deviation. B) Join proceeds at the minimum branch quantity; surplus is held. C) Manager decides per case. | **A**, with C available as an override. | OPEN |
| CLAR-018 | REQ-FUNC-028, REQ-FUNC-064 | May a single operation be split across several machines or operators concurrently (for example 500 units on two presses)? | §9.3 allows multiple machines per operation but does not say whether they are alternatives or run in parallel. | A) Multiple machines are alternatives; one is chosen. B) Multiple machines run concurrently and the quantity is split. C) Both, configured per operation. | **A** for v1. C is the realistic factory answer but needs split-quantity rules. | OPEN |

### E. Production Orders and Planning

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-019 | REQ-FUNC-037, REQ-FUNC-036 | No production-order lifecycle is defined. What statuses exist and what approval steps apply? | Order status drives scheduling, execution, Gantt and every dashboard figure. | A) Draft / Planned / Approved / Scheduled / In Progress / Completed / Closed / Cancelled. B) A plus On Hold. C) Minimal: Open / In Progress / Completed. | **A** — matches the documented pipeline in §5.3. | OPEN |
| CLAR-020 | REQ-FUNC-039 | How are production order, batch, rework and transaction numbers generated? | §5.1 lists the order number as input; §14.2 shows "Batch A". Manual entry invites duplicates. | A) System-generated sequential numbers with configurable prefix (for example PO-2026-0001). B) Manual entry with uniqueness check. C) Both. | **A**, with B available for migrating legacy orders. | OPEN |
| CLAR-021 | REQ-FUNC-030 | What are the priority values, and what effect does priority actually have? | "High" appears once, in an example; scheduling needs a sortable, weighted value. | A) High / Medium / Low used as the scheduling sort key. B) Numeric scale 1-10. C) Priority plus deadline decides sequence. | **A**, with the deadline as tiebreaker. | OPEN |
| CLAR-022 | REQ-FUNC-029 | Is the required completion date mandatory? §5.2 shows "Configurable". What happens when an order has no deadline? | ETA, at-risk detection (§18.5) and on-time reporting all need a target date. | A) Mandatory. B) Optional; such orders are excluded from at-risk reporting. C) Optional; the system assigns a computed date. | **A** — §18.5 explicitly requires deadline-risk indicators. | OPEN |
| CLAR-023 | REQ-FUNC-038 | How is a production order cancelled or closed, and what happens to reserved material, work in progress and scrap? | An unspecified cancellation leaks reservations and corrupts inventory balances. | A) Cancellation releases reservations; WIP moves to scrap or stock by manager decision; audited. B) Cancellation allowed only before scheduling. C) No cancellation; closure only. | **A**. | OPEN |

### F. Material Calculation

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-024 | REQ-FUNC-040, REQ-OPS-015 | How is a calculation formula defined: a library of built-in formula types with parameters, or an Admin-authored expression? | §6.3 requires configurable formulas but no mechanism. This is the difference between a parameter table and a scripting engine. | A) Library of built-in formula types with parameters (yield percentage, kerf, nesting efficiency). B) Admin-authored expressions over named variables. C) Both. | **A** — predefined typed methods only; no expression language or scripting engine (decision C1). | APPROVED — decisions C1–C23 recorded; two calculation types; inventory-driven estimation flow |
| CLAR-025 | REQ-FUNC-041 | §6.1 says the engine "can consider" ten inputs. Which are mandatory for a valid calculation, and what happens when one is missing? | Optional inputs let the engine silently produce a wrong quantity, which §5.3 warns against. | A) A minimum required set (material, dimensions, quantity, yield) with an explicit block when absent. B) Best effort with a warning. C) All inputs mandatory. | **A** — minimum required set per method, with candidate-stock and final-calculation stages treated separately. | APPROVED — rules I1–I11 recorded |
| CLAR-026 | REQ-DATA-004, REQ-FUNC-042 | What numerical precision applies per unit of measure: stored decimal scale, rounding direction and money scale? Scope narrowed to precision only — physical utilisation, cutting yield and whole-sheet derivation are CLAR-087. | Different scales are needed for kg, mm, pieces and money. `AGENTS.md` requires Decimal. The earlier premise that a fractional theoretical sheet requirement is rounded up was rejected by the owner as physically wrong. | A) Per-UoM stored scale; rounding only at the commitment boundary; money at two decimals. B) Global three decimals. C) No rule. | **A** for the precision layer only. | APPROVED — Option A restricted to numerical precision; rules Z1–Z10 recorded |
| CLAR-027 | REQ-FUNC-045, REQ-FUNC-046 | "Significant adjustments can require additional approval" — what threshold applies, who approves, and is a reason mandatory for every override? | Without a threshold the rule cannot be implemented; with the wrong one it blocks legitimate work. | A) Reason always mandatory; second approval above a configurable percentage or absolute quantity, set by the Admin. B) Reason always mandatory; no second approval. C) Audit only, no approval. | **A**, with the threshold supplied by the owner. | APPROVED — Option A (consequence-based significance); rules AA1–AA13 recorded |
| CLAR-028 | REQ-FUNC-047 | When is recalculation triggered, and does it alter reservations already made? | A recalculation that silently changes reservations invalidates an approved plan. | A) Manual trigger only; produces a new revision; reservations unchanged until the manager approves. B) Automatic on quantity change. C) Automatic on inventory change. | **A**. | OPEN |
| CLAR-087 | REQ-FUNC-040, REQ-FUNC-041, REQ-FUNC-042, REQ-FUNC-057, REQ-FUNC-058 | How does the system determine how many complete pieces can be cut from a sheet, and how are leftover, waste and scrap derived from that result? | §6.3 names cutting patterns, nesting efficiency, kerf, thickness, tolerances and leftover dimensions but defines no calculation method. §6.2's 1.67-sheet example cannot be implemented as naive division rounded up, which the owner rejected as physically wrong. | A) Configured pieces-per-sheet or yield factor per product, material and sheet size. B) Rectangular grid calculation with kerf and edge trim, falling back to a configured factor for non-rectangular parts. C) Full nesting optimisation. | **B**, with A as the fallback for non-rectangular parts. C is out of scope and must not be invented. | APPROVED — rules V1–V37 recorded; U1–U9, W1–W14 and X1–X10 resolved |

### G. Inventory

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-029 | REQ-FUNC-054 | Single warehouse, or multiple warehouses and storage locations? | §7.2 has one "storage location" field, but §27.3 asks about transfers, which implies several. | A) Multiple locations on one site, no transfer workflow. B) Multiple warehouses with transfer transactions. C) Single location. | **A** for v1; **B** if the company runs more than one store. | OPEN |
| CLAR-030 | REQ-DATA-006, REQ-FUNC-095 | Raw material has no lot number anywhere, yet batch traceability is required. How are material lots tracked? | §24.6 traceability is unachievable without lots; recall analysis and customer complaints become impossible. | A) Every receipt creates a lot (internal lot number, supplier lot, date); consumption records the lot. B) Lot tracking for selected materials only. C) No lot tracking. | **A** — B is cheaper but leaves traceability gaps. | OPEN |
| CLAR-031 | REQ-FUNC-050 | §7.3 lists five states. Are quarantine, rejected, damaged and in-transit states also needed? | Defective and rejected material currently has no state to occupy (see C-10 in the gap report). | A) Add Quarantine and Rejected. B) Keep the five states. C) Allow configurable states. | **A**. | OPEN |
| CLAR-032 | REQ-FUNC-051 | Who verifies returned material, against what criteria, and where does it go if rejected? | "After verification" (§7.4) has no owner, no criteria and no failure path. | A) Manager verifies; accepted material returns to available, rejected material goes to quarantine then scrap. B) Any supervisor may verify. C) Automatic return without verification. | **A**. | OPEN |
| CLAR-033 | REQ-FUNC-052 | Who may approve stock adjustments, and is a reason mandatory? | §27.3 asks this directly; stock adjustment is the classic internal-control risk. | A) Admin approves; reason mandatory; audit entry. B) Manager below a threshold, Admin above. C) Anyone. | **B** if managers must correct shop-floor counts quickly; otherwise **A**. | OPEN |
| CLAR-034 | REQ-FUNC-055, REQ-FUNC-056 | Work-in-progress and finished-goods inventory are named but have no fields or behaviour. What is modelled? | Finished-goods receipt is a transaction type (§7.5) with no defined trigger or content. | A) WIP as quantity at each operation by batch; FG as finished quantity with batch link, location and inspection status. B) FG only, no WIP. C) Neither; quantities live on orders only. | **A** — B loses the batch linkage required by §14. | OPEN |
| CLAR-035 | REQ-FUNC-057, REQ-FUNC-058 | How is a byproduct reused: as an input material in the next calculation, as separate consumable stock, or manually? | §8.1 says byproducts are "considered for future production orders if technically compatible" with no mechanism. | A) Byproduct is a material-like stock item with dimensions that the calculation engine may select. B) Separate stock with manual issue only. C) Informational record only. | **A substance with manual selection** — resolved by CLAR-087 V5, W6–W8 and X3; supersedes the earlier "B for v1" recommendation. | ANSWERED — resolved by CLAR-087; automatic selection remains out of scope |

### H. Byproducts and Scrap

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-036 | REQ-FUNC-059, REQ-FUNC-061 | What is the scrap category taxonomy, and what does "disposal status" mean operationally? | The Admin "manages scrap categories" but no list exists, and disposal has no workflow. | A) Admin-defined categories; disposal status Pending / Disposed with date and method. B) Fixed categories. C) Free text. | **A**. | OPEN |
| CLAR-037 | REQ-FUNC-060 | May a classification be changed later (scrap to byproduct), within what window, and by whom? | Reclassification changes inventory and cost; unbounded changes destroy the audit value of the original decision. | A) Reclassifiable until disposal, by a Manager, reason required, audited. B) Reclassifiable any time by Admin. C) Final once submitted. | **A**. | OPEN |
| CLAR-038 | REQ-FUNC-059, REQ-OPS-023 | Do scrap and byproducts carry a monetary value for costing and recovery reporting? | §27.7 costing is unresolved; without a value, byproduct recovery cannot be reported meaningfully. | A) Value equals pro-rata material cost; byproduct is credited, scrap is written off. B) No value. C) Owner-defined fixed rates. | **A** if costing is in scope; otherwise **B**. | OPEN |

### I. Machine Management

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-039 | REQ-FUNC-063, REQ-FUNC-065 | What do the seven machine statuses mean and who may change them? Specifically Available versus Idle, and Reserved versus Running. | Overlapping statuses produce contradictory dashboards and utilisation figures. | A) Available = free for assignment; Idle = powered but unassigned; Reserved = booked for a future order; Running = executing now; transitions driven by schedule and operator actions. B) Simplify to Available / Busy / Maintenance / Breakdown / Inactive. C) Manual status only. | **A**; **B** is a legitimate simplification if the owner prefers fewer states. | OPEN |
| CLAR-040 | REQ-FUNC-062, REQ-FUNC-077 | "Manufacturing capacity" — what unit and basis (units per hour, units per cycle, kg per hour)? | Recommendations and scheduling compare capacities; incomparable units break both. | A) Units per hour per operation type, configured per machine. B) Cycle time per unit. C) Free text. | **A**. | OPEN |
| CLAR-041 | REQ-FUNC-066 | Maintenance scope: preventive schedules, who schedules them, and does downtime block scheduling automatically? | §27.5 is unresolved, yet §9.4 and §17 both assume maintenance data exists. | A) Preventive schedule plus breakdown log; maintenance blocks scheduling automatically. B) Breakdown log only. C) Full maintenance module. | **A**. | OPEN |

### J. Operator Management

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-042 | REQ-FUNC-069, REQ-FUNC-070 | Does "wage tracking" mean storing a wage structure, or computing what an operator earned per operation or shift? | A scope decision: the second option requires attendance and time capture, and conflicts with §10.2 deferring payroll. | A) Store the structure only; earnings out of scope. B) Compute earnings from operation time multiplied by rate. C) Compute from attendance. | **A** for v1 — B and C depend on CLAR-043 and payroll rules the PRD defers. | OPEN |
| CLAR-043 | REQ-FUNC-074 | Are attendance, clock-in/out and shift management in scope? | §27.4 leaves it open; scheduling (§17) needs shifts and wage computation needs attendance. | A) Shifts and working calendar in scope; attendance out. B) Both in scope. C) Neither. | **A** — shifts are needed for scheduling regardless; attendance can wait. | OPEN |
| CLAR-044 | REQ-FUNC-073 | How are productivity and performance defined and normalised across different operations? | §10.5 requires comparisons to account for complexity but gives no method. | A) Standard time versus actual time per operation, normalised by a difficulty factor. B) Raw quantity and time only, no comparison. C) Manager rating. | **A**, with difficulty factors configured per operation. | OPEN |
| CLAR-045 | REQ-FUNC-072, REQ-FUNC-086 | May several operators work one operation at once (a crew), and may one operator work several operations simultaneously? | §12.1 says "Assigned operator" singular, while §9.3 allows multiple machines. | A) One primary operator per operation, with optional helpers recorded. B) Many-to-many. C) Strictly one-to-one. | **A** — B complicates time and productivity attribution. | OPEN |

### K. Production Execution

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-046 | REQ-FUNC-082 | What are the legal operation status transitions, and who may perform each? | Ten statuses without a transition graph cannot be implemented safely. | A) System-driven (Ready when dependencies complete, Assigned on assignment), operator-driven (In Progress, Paused, Completed) and manager-driven (On Hold, Cancelled, Failed). B) All transitions manual. C) Minimal status set. | **A**. | OPEN |
| CLAR-047 | REQ-FUNC-010, REQ-FUNC-084, REQ-FUNC-109 | Who may pause, hold, fail or cancel an operation, and what happens to downstream operations? | An operator pause and a manager hold have different scheduling consequences. | A) Operator may pause and resume own operation; Manager may hold or cancel; downstream recalculated on resume. B) Operator may also cancel. C) Manager only. | **A**. | OPEN |
| CLAR-048 | REQ-FUNC-081, REQ-FUNC-085 | Are durations captured automatically from start and stop events, or entered manually? What if an operator forgets to stop an operation? | Drives utilisation, ETA and productivity accuracy. | A) Automatic from events, with manager correction and audit. B) Manual entry only. C) Automatic with no correction. | **A**. | OPEN |

### L. Quality Control and Defects

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-049 | REQ-FUNC-087, REQ-FUNC-091 | What is the inspection result model: pass or fail only, or measured values against tolerances? | Dimensional, thickness and weight checks (§13.2) imply numeric tolerances. | A) Per-check definition: boolean, numeric with minimum and maximum, or selectable result. B) Pass or fail only. C) Free text. | **A**. | OPEN |
| CLAR-050 | REQ-FUNC-090 | Is inspection mandatory after every operation, and who approves quality before finished goods enter inventory? | §25.30 says quality is integrated into every operation, while §27.6 asks whether inspection should be required. | A) Configurable per operation; finished-goods receipt blocked until the final inspection passes. B) Mandatory everywhere. C) Advisory only. | **A** — honours both statements. | OPEN |
| CLAR-051 | REQ-FUNC-092 | What happens to rejected units: automatic scrap, rework, or hold for review? | Decides whether rework is created automatically and where units sit meanwhile. | A) Hold in quarantine; Manager chooses rework or scrap. B) Automatic scrap. C) Automatic rework. | **A**. | OPEN |
| CLAR-052 | REQ-FUNC-089 | When a deviation is rejected, what happens: operator re-entry, manager correction, or escalation? | §13.3 defines approve and reject but not the rejection path. | A) Rejection returns the report to the operator with a reason; no inventory change until approval. B) Manager edits directly. C) Escalate to Admin. | **A**. | OPEN |

### M. Batch Management

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-053 | REQ-FUNC-093, REQ-FUNC-097 | What is the batch status set and numbering? | Only "In Progress" and "Completed" appear, in an example table. | A) Planned / In Progress / Completed / Closed / Cancelled, numbered per order. B) Two states. C) Free text. | **A**. | OPEN |
| CLAR-054 | REQ-FUNC-094, REQ-FUNC-098 | For a 2-unit supplementary batch, how is material calculated and rounded (0.03 of a sheet)? Is there a minimum batch size? | §14.2 shows a 2-unit batch, but §6.2's arithmetic only works at sheet granularity. | A) Minimum batch equals one material unit; small shortfalls accumulate until enough exist. B) Allow fractional material drawn from a shared sheet pool. C) No minimum; always round up. | **A** or **B** — B is more accurate but requires a shared-sheet concept. | OPEN |
| CLAR-055 | REQ-FUNC-095, REQ-FUNC-096 | When batches merge downstream, what is the resulting genealogy? | §14.4 permits merging without any rule for which materials or operators belong to the merged output. | A) The merged batch keeps parent-child links to all source batches; traceability is the union. B) Merge creates a new batch with no links. C) No merging. | **A**. | OPEN |
| CLAR-056 | REQ-FUNC-024, C-09 | If operation 1 yields 98 of a planned 100, what input does operation 2 receive, and is the shortfall a deviation or a partial-production decision? | Every downstream quantity, ETA and material calculation depends on this rule. | A) Downstream receives 98; the shortfall raises a deviation for manager decision. B) Downstream receives 98 silently. C) Operation 1 must be topped up to 100 first. | **A**. | OPEN |

### N. Rework Management

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-057 | REQ-FUNC-100, REQ-FUNC-105 | Who may initiate and approve a rework cycle? | §15.1 says "create a separate rework cycle" with no actor and no gate. | A) Manager initiates; Admin approves above a quantity threshold. B) Manager initiates, no approval. C) Automatically created on defect. | **B** for v1; **A** if rework cost is significant. | OPEN |
| CLAR-058 | REQ-FUNC-104 | Where do defective units physically sit between rejection and rework? | No inventory state exists for them (C-10), so quantities either vanish or are double-counted. | A) A quarantine or WIP-hold state tied to the batch. B) They remain part of the original batch quantity. C) Scrap immediately and rework from scrap. | **A**. | OPEN |
| CLAR-059 | REQ-FUNC-100 | How is "additional material requirements" for rework calculated when the part already exists? | §15.1 requires the calculation, but rework frequently adds no material. | A) Optional per rework operation, defaulting to zero. B) Always recalculated like new production. C) Manual entry only. | **A**. | OPEN |
| CLAR-060 | REQ-FUNC-105 | May rework be reworked, and is there a limit? | Unbounded loops distort cost, ETA and scrap figures. | A) Allowed, with a configurable attempt limit (for example two) before mandatory scrap. B) Unlimited. C) Single attempt. | **A**. | OPEN |

### O. Operator Interface and Configurable Fields

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-061 | §26, C-11 | The 34 letter answers in §26 are unmappable. Can the original question and option text be supplied? | 34 potential decisions are unusable as written, and re-asking risks contradicting them. | A) Supply the original question and option text. B) Discard §26 and rely on §25. C) Re-ask all 34. | **A** — it is the only way to know whether work is being re-litigated. | OPEN |
| CLAR-062 | REQ-FUNC-107, REQ-FUNC-108 | What does a "Measurement" field capture: value plus unit plus tolerance, or just a number? | It is only distinct from Number or Decimal if it carries a unit and tolerance. | A) Numeric value with fixed unit and optional minimum and maximum tolerance. B) Same as Decimal. C) Value with free-text unit. | **A**. | OPEN |
| CLAR-063 | REQ-FUNC-107, REQ-FUNC-111 | How expressive are "validation rules" and "visibility conditions"? | Both could mean a dropdown of predefined rules or a scripting language. | A) Predefined rule types (range, required-if, pattern, equals) with no scripting. B) Full expression language. C) Fixed per field type. | **A**. | OPEN |

### P. Scheduling

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-064 | REQ-FUNC-116 | What is the working calendar: shifts per day, shift times, working days, holidays and plant closures? | §17 schedules "if configured" shifts, but no shift master exists; ETA and Gantt cannot be computed without it. | A) Configurable shifts (name, start, end, working days) plus a holiday calendar. B) Single 24/7 calendar. C) Single fixed day shift. | **A**. | OPEN |
| CLAR-065 | REQ-FUNC-117 | What scheduling horizon and granularity apply, and what triggers rescheduling? | Decides whether scheduling is a day-level plan or a minute-level optimiser. | A) 30-day horizon, 15-minute granularity, reschedule on deviation, breakdown or priority change. B) Infinite horizon. C) Manual only. | **A**. | OPEN |
| CLAR-066 | REQ-FUNC-113, REQ-FUNC-114 | When a manager overrides a schedule into a conflict, is it blocked or allowed with a warning? | §17.2 says conflicts are identified; §17.1 says managers may modify schedules. | A) Block hard conflicts such as double-booking; warn on soft conflicts such as overtime. B) Warn only. C) Block all conflicts. | **A**. | OPEN |

### Q. Monitoring, ETA and Reporting

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-067 | REQ-FUNC-120, REQ-FUNC-123 | How are ETA, efficiency, productivity and utilisation defined mathematically? | §18 lists them as outputs with no formula; two developers would produce different numbers. | A) Define each formula explicitly and treat it as a versioned calculation. B) Let each dashboard define its own. C) Defer analytics. | **A**. | OPEN |
| CLAR-068 | REQ-FUNC-122 | How fresh must the dashboard be: live, per minute, or on refresh? | Drives architecture (polling versus streaming) and running cost. | A) Automatic refresh every 60 seconds. B) Manual refresh. C) Live streaming. | **A**. | OPEN |
| CLAR-069 | REQ-OPS-021 | What export formats are needed (PDF, Excel, CSV, print)? | §27.9 lists reports without formats; shops usually need printed travellers and operation sheets. | A) PDF and Excel for reports, plus printable operation sheets. B) CSV only. C) On-screen only. | **A**. | OPEN |

### R. Audit Trail

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-070 | REQ-OPS-001, REQ-OPS-002 | For which actions is a "reason" mandatory, and is it free text? | §19.1 lists reason as an audit field; §6.4 requires it for overrides. | A) Mandatory for overrides, adjustments, cancellations, reclassification and configuration edits; optional elsewhere. B) Always mandatory. C) Optional. | **A**. | OPEN |
| CLAR-071 | REQ-OPS-003, REQ-OPS-005 | How is audit immutability enforced: append-only table, hash chain, or database permissions? | §19.3 requires immutability without saying how, and it conflicts with CLAR-003. | A) Append-only table with no update or delete grants, optional hash chaining. B) Standard table with application-level restrictions. C) External log store. | **A**. | OPEN |

### S. Customer Relationship Management

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-072 | REQ-FUNC-125 | Which CRM modules are actually in scope for the first release? | §20 says "potential modules" and defers to a "finalized business scope" that does not yet exist. | A) Customer master plus a customer reference on orders only. B) A plus customer purchase orders and delivery tracking. C) Full CRM including communication history. | **A** for the first release — the PRD itself defers the rest. | OPEN |
| CLAR-073 | REQ-FUNC-126, REQ-FUNC-127 | How are customer orders received and converted into production orders? | §27.1 asks directly; without an answer the CRM has no entry point. | A) Manual entry by a Manager; one customer order maps to many production orders. B) Import from Excel. C) Customer portal. | **A**, with B as a later convenience. | OPEN |
| CLAR-074 | REQ-FUNC-128 | Do customers receive login access? | §27.1 asks; it changes the authentication model and the role set. | A) No customer logins in v1. B) Read-only order status portal. C) Full customer portal. | **A**. | OPEN |
| CLAR-075 | REQ-FUNC-129 | Is delivery tracking required, and does it include dispatch and goods-out? | §20 lists delivery tracking; §7.1 has finished goods but no dispatch transaction. | A) Delivery date and status on the customer order, with no dispatch module. B) Full dispatch with goods-out notes. C) None. | **A** for v1. | OPEN |

### T. Platform, Performance and Non-Functional

| ID | Req IDs | Question / Gap | Why It Matters | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-076 | REQ-OPS-010, REQ-OPS-022, REQ-OPS-026 | Which browsers and devices must be supported, and to what accessibility level? | Operators may use shop-floor tablets; §22.1 says only "responsive". | A) Modern evergreen browsers, tablets at 1024px and above, WCAG AA for operator screens. B) Desktop only. C) Full mobile support now. | **A**. | OPEN |
| CLAR-077 | REQ-OPS-020 | What currency, language, timezone and number/date formats apply? | Affects money fields, audit timestamps and scheduling boundaries. | A) INR, English, single plant timezone (Asia/Kolkata), dd-MMM-yyyy. B) Multi-currency. C) Multi-language. | **A**. | OPEN |
| CLAR-078 | REQ-OPS-019, REQ-PERF-003 | Hosting, backup and recovery: where does it run, what are RPO and RTO, and who owns the data? | §27.10 is unresolved; losing a day of production data is unacceptable for a manufacturing system. | A) Single cloud VM with managed PostgreSQL, nightly backup, RPO 24 hours, RTO 8 hours. B) On-premise server. C) Managed platform with point-in-time recovery. | **A** for v1; **C** if budget allows point-in-time recovery. | OPEN |
| CLAR-079 | REQ-PERF-001, REQ-PERF-002 | What scale must the system handle: users, concurrent operators, orders per month, operations per day? | Without numbers, performance cannot be designed or tested. | A) 50 users, 20 concurrent operators, 100 orders per month, 500 operations per day. B) Ten times that. C) Owner-supplied figures. | **C** — only the owner knows the plant size; A is a safe starting envelope. | OPEN |
| CLAR-080 | REQ-OPS-018, REQ-OPS-025 | Notifications: which events, to whom, and by what channel? | §13.3 requires notifying managers; §27.8 leaves the area open; no phase includes it. | A) In-app notifications for deviations, breakdowns, delays and low stock, plus a manager email digest. B) In-app only. C) Email, SMS or WhatsApp. | **A**. | OPEN |
| CLAR-081 | REQ-FUNC-010 | What happens when an operator reports a machine breakdown or a material shortage? | §2.3 grants the capability; no process, status change or recipient is defined. | A) Creates an event, sets the machine to Breakdown, notifies the Manager and blocks affected operations. B) Log entry only. C) The operator calls the manager outside the system. | **A**. | OPEN |
| CLAR-082 | REQ-OPS-024 | Procurement and supplier scope: purchase orders, supplier accounts, material cost tracking? | §7.2 has supplier and purchase fields, but §27.2 leaves procurement open and Phase 7 includes it. | A) Supplier master plus manual purchase receipt, with no PO generation. B) Full procurement with purchase orders. C) No supplier data. | **A** — supports inventory without building a purchasing module. | OPEN |
| CLAR-083 | REQ-OPS-023 | Is production costing in scope, and if so which cost components? | §27.7 lists five costing questions; costing depends on wages, machine hours and inventory valuation. | A) Out of scope for v1. B) Material cost only. C) Full cost per product. | **A** for v1 — B is cheap once CLAR-038 is answered. | OPEN |
| CLAR-084 | REQ-DATA-008 | How long are closed orders, batches and inventory history retained, and is there an archive tier? | §19.3 requires historical accessibility without defining a period. | A) Retain indefinitely; archive read-only after three years. B) Retain seven years then purge. C) Retain indefinitely online. | **A**. | OPEN |
| CLAR-085 | REQ-OPS-017 | The phase plan has sequencing conflicts (P-1 to P-7 in the gap report): wages before attendance, quality after defect reporting, finished goods before batches, Gantt before a calendar. How should the phases be resequenced? | Building in the stated order forces rework of the inventory, quality and batch models. | A) Keep the phases but move the shift calendar into Phase 3 and quality gates into Phase 4. B) Keep the plan exactly as written. C) Re-plan after clarifications are answered. | **A**. | OPEN |
| CLAR-086 | §5.4 | Who writes and approves acceptance criteria, and in what form? | No requirement currently has testable criteria, so the Engineering Execution Specification cannot be written. | A) Agent drafts criteria per approved requirement; owner approves. B) Owner writes them. C) Criteria are derived during sprint planning. | **A**, with owner approval, consistent with `AGENTS.md` §6. | OPEN |

## CLAR-061 Resolution — Section 26 Reconstruction

**Owner decision (2026-12-01):** the nine partially recovered findings were accepted as
**provisional**; the twenty-five unrecoverable answers were treated as **undecided** and
were re-asked from reconstructed context in groups of five. Section B records the
outcome: 25 answered, 0 pending. CLAR-061.P2, .P4 and .P9 remain permanently `OPEN`
because their original subjects cannot be recovered; no further reconstruction is
planned under the analysis pause (ADR-0002, P1).

**Critical limitation:** the recorded letters (`A`/`B`/`C`/`D`) are **not decoded**.
No letter is used as evidence for any answer below. The "candidate slot" column is an
inferential link to a §26 row and is not proof of topic.

### A. Nine provisional findings (verification recorded 2026-12-01)

| ID | §26 row | Recorded | Provisional meaning | Evidence | Confidence | Verification |
|---|---|---|---|---|---|---|
| CLAR-061.P1 | 2 | Operator profiles maintained; remaining scope deferred | Operator profiles are maintained; further employee-profile categories deferred | §26 text, §2.4, §25 #38 | HIGH | VERIFIED 2026-12-01 |
| CLAR-061.P2 | 4 | Yes, provided resources are available | Approval conditional on resource availability; object of "yes" unstated | §26 text, §5.4, §25 #31 | MEDIUM | OPEN — subject unknown |
| CLAR-061.P3 | 11 | Only operator profiles should exist | Only operator profiles should exist in the system | §26 text, §2.4, §25 #17/#38 | HIGH | VERIFIED 2026-12-01 |
| CLAR-061.P4 | 12 | Admin should decide | The Admin holds the decision; subject unstated | §26 text only | LOW | OPEN — subject unknown |
| CLAR-061.P5 | 19 | A; PWA planned for the future | Web application now; PWA in a future phase | §26 text, §22.2, §25 #35/#36 | HIGH | VERIFIED 2026-12-01 |
| CLAR-061.P6 | 22 | Gantt chart and comprehensive production monitoring required | Gantt and comprehensive monitoring are required | §26 text, §18, §25 #26/#37 | HIGH | VERIFIED 2026-12-01 |
| CLAR-061.P7 | 24 | Rework will have a separate cycle | Rework is a separate manufacturing cycle | §26 text, §15, §25 #32 | HIGH | VERIFIED 2026-12-01 |
| CLAR-061.P8 | 25 | Modifications allowed before production starts; admin can edit at any stage | Config editable before start; Admin may edit at any stage | §26 text, §5.5, §25 #33/#34 | HIGH | PARTIAL — constraint recorded, boundary via CLAR-003 |
| CLAR-061.P9 | 33 | A; editable by admin | Item is editable, with Admin edit rights; object of "editable" unstated | §26 text, §5.5, §25 #34 | MEDIUM | OPEN — object unknown |

### B. Twenty-five reconstructed questions (25 answered, 0 pending)

| ID | Candidate slot | Reconstructed question | PRD basis | Options | Recommendation | Status |
|---|---|---|---|---|---|---|
| CLAR-061.1 | 1 | Should products be created first, with workflows attached to them? | §3, §4.1 | A) Product-first. B) Workflow-first. C) Either order. D) No product-workflow link. | **A** — §25 #1 | APPROVED (A) |
| CLAR-061.2 | 3 | May one product have more than one manufacturing workflow? | §4.2 | A) One only. B) Several, one active. C) Several, selectable per order. D) Several with a default. | **C** — §25 #2; §4.2 requires per-order selection | APPROVED (C) |
| CLAR-061.3 | 5 | Must workflow changes be versioned so existing orders keep the version they used? | §4.3, §24.2 | A) No versioning. B) Versioned, orders pinned. C) Versioned, orders auto-upgrade. D) Versioned with manual upgrade approval. | **B** — §25 #3, §4.3 | APPROVED (B) |
| CLAR-061.4 | 6 | Must the system support sequential operations? | §4.5 | A) No. B) Yes, manual sequencing. C) Yes, dependency-enforced. D) Yes, auto-scheduled. | **C** — §25 #4; §4.5 requires predecessor completion | APPROVED (C) |
| CLAR-061.5 | 7 | Must the system support parallel operations? | §4.6 | A) No. B) Independent branches only. C) Branches with join synchronisation. D) Future scope. | **C** — §25 #5; §4.6 requires joins to wait | APPROVED (C) |
| CLAR-061.6 | 8 | How should workflows be represented internally? | §4.7 | A) Linear list. B) Tree. C) Directed acyclic graph. D) Free-form graph. | **C** — §25 #6 | APPROVED (C) |
| CLAR-061.7 | 9 | Should material requirements be calculated automatically? | §6 | A) Yes, automatic. B) Manual entry. C) Automatic with manual override. D) Spreadsheet import. | **A** — §25 #7; override is a separate decision (#8) | APPROVED (A) |
| CLAR-061.8 | 10 | May managers and admins override calculated material quantities? | §6.4 | A) No. B) Admin only. C) Yes, original preserved. D) Yes, overwriting. | **C** — §25 #8; §6.4 requires preservation | APPROVED (C) |
| CLAR-061.9 | 15 | Should the system recommend suitable resources during planning? | §11 | A) No. B) Recommendations only. C) Automatic assignment. D) Future scope. | **B** — §25 #9; §11.4 forbids auto-assignment by default | APPROVED (B) |
| CLAR-061.10 | 16 | Must a manager approve the resource plan before production? | §5.3 | A) No approval. B) Admin approves. C) Manager approves. D) Approval only above a quantity threshold. | **C** — §25 #10; §5.3 | APPROVED (C) |
| CLAR-061.11 | 17 | Should materials be reserved against an approved order? | §7.3, §7.4 | A) No reservation. B) Reserved at order creation. C) Reserved at plan approval. D) Reserved at production start. | **C** — §25 #11; §7.3 ties reserved stock to an approved order | APPROVED (C) |
| CLAR-061.12 | 18 | Must every stock movement create a permanent transaction record? | §7.5, §24.4 | A) All movements. B) Purchases and issues only. C) Current balance only. D) Periodic snapshots. | **A** — §25 #12; §7.5 | APPROVED (A) |
| CLAR-061.13 | 20 | Should byproducts be managed as a separate inventory category? | §8.1 | A) No. B) Informational only. C) Yes, reusable stock. D) Yes, with automatic reuse in planning. | **C** — §25 #13; §8.1 | APPROVED (C) |
| CLAR-061.14 | 21 | Should scrap be managed separately from byproducts? | §8.2 | A) Yes, separate categories. B) Single waste category. C) Informational only. D) No scrap tracking. | **A** — §25 #14 | APPROVED (A) |
| CLAR-061.15 | 23 | Is a machine master with status, maintenance and utilisation required? | §9 | A) Full master. B) Name and code only. C) No machine tracking. D) Spreadsheet. | **A** — §25 #15; §9.1 | APPROVED (A) |
| CLAR-061.16 | 26 | Is operator master data required? | §10 | A) Full profiles. B) Names only. C) No operator records. D) External HR integration. | **A** — §25 #16/#17 | APPROVED (A) |
| CLAR-061.17 | 27 | What may an operator access? | §2.3 | A) Assigned tasks only. B) All orders, read-only. C) Full production module. D) Admin functions too. | **A** — §25 #20; §2.3 | APPROVED (A) |
| CLAR-061.18 | 28 | Must planned and actual values be stored separately? | §12.3, §24.3 | A) Both stored. B) Actual only. C) Actual overwrites planned. D) Single value with notes. | **A** — §25 #21 | APPROVED (A) |
| CLAR-061.19 | 29 | How should production deviations be handled? | §13.3 | A) Ignore. B) Log only. C) Log, notify, approve/reject, update inventory. D) Block completion until resolved. | **C** — §25 #22; §13.3 | APPROVED (C) |
| CLAR-061.20 | 30 | Should supplementary batches be supported when output falls short? | §14 | A) Yes, linked to the order. B) New independent order. C) No. D) Edit the original quantity. | **A** — §25 #23; §14.3 | APPROVED (A) |
| CLAR-061.21 | 31 | Should partial production be allowed? | §14.4 | A) All-or-nothing. B) Yes, with manager decision. C) Yes, automatic. D) Scrap the remainder. | **B** — §25 #24/#25 | APPROVED (B) |
| CLAR-061.22 | 32 | Who decides how a shortfall is handled? | §14.4 | A) Operator. B) Manager. C) Admin. D) Fixed system rule. | **B** — §25 #25 | APPROVED (B) |
| CLAR-061.23 | 34 | Is a centralised audit trail required? | §19 | A) All sensitive actions. B) Approvals only. C) Inventory only. D) Not required. | **A** — §25 #28; §19.3 | APPROVED (A) |
| CLAR-061.24 | 13 | Should quality control be integrated into every operation? | §13, §25 #30 | A) Every operation. B) Final inspection only. C) Optional per operation. D) Separate QC module only. | **A** — §25 #30; §13 | APPROVED (A) |
| CLAR-061.25 | 14 | Must quality approval be mandatory before finished goods enter inventory? | §13, §27.6 | A) Mandatory gate. B) Optional per product. C) No gate. D) Manager discretion. | **A** — consistent with §13; note §27.6 still lists this as open | APPROVED (A) |

## CLAR-003 Boundary Items (B1–B10)

**Owner decision (2026-12-01): APPROVED.** Option C — immutable ledger with compensating
corrections. All ten boundary rules, all six defaults and all eight residual resolutions
are confirmed. B1–B10 and S1–S6 remain intact as recorded.

### Confirmed boundary rules

| ID | Confirmed rule | Depends on | Status |
|---|---|---|---|
| B1 | Forward state transitions are permitted and audited. Reversals are corrections requiring a compensating entry, a reason and appropriate approval. | CLAR-019, CLAR-053 | CONFIRMED 2026-12-01 |
| B2 | Definitions become immutable at first use. Later changes create a new version. | CLAR-061.3, CLAR-049, CLAR-062/063 | CONFIRMED 2026-12-01 |
| B3 | Descriptive fields may be edited in place with audit history. Measurement and behavioural fields require versioning. | CLAR-012, CLAR-026, CLAR-042 | CONFIRMED 2026-12-01 |
| B4 | Drafts remain mutable until the first approval or the first dependent transaction, whichever occurs first. | CLAR-004, CLAR-019 | CONFIRMED 2026-12-01 |
| B5 | Frozen at approval: product, quantity, workflow version, material plan, operation sequence and assigned resources. Due date and priority may change through audited scheduling updates without plan reapproval. Customer reference may change audited; a change of customer or order ownership requires a controlled revision and approval. | CLAR-019, CLAR-061.10 | CONFIRMED 2026-12-01 |
| B6 | Plan revisions require Manager approval, recalculate material requirements and scheduling, and adjust reservations through compensating inventory entries. | CLAR-002, CLAR-061.11 | CONFIRMED 2026-12-01 |
| B7 | Admin-created orders require the normal Manager approval gate. The creator cannot approve their own order. Admin privileges do not grant business approval authority. | CLAR-001, CLAR-002, CLAR-061.10 | CONFIRMED 2026-12-01 |
| B8 | Attachments are append-only after parent-record finalisation. Replacements create linked superseding attachments. | CLAR-070 | CONFIRMED 2026-12-01 |
| B9 | User accounts are deactivated, never deleted. Role and permission changes are versioned and audited. | CLAR-001, CLAR-007, CLAR-071 | CONFIRMED 2026-12-01 |
| B10 | Inventory balances are derived from the transaction ledger. Opening stock is recorded through an audited opening-balance transaction. Derived values are not manually editable. | CLAR-033, CLAR-034 | CONFIRMED 2026-12-01 |

### Confirmed defaults

| ID | Confirmed default | Status |
|---|---|---|
| S1 | Corrections to corrections are permitted through new linked entries. | CONFIRMED 2026-12-01 |
| S2 | System timestamps are never editable. | CONFIRMED 2026-12-01 |
| S3 | Document and sequence numbers are never reused or renumbered. | CONFIRMED 2026-12-01 |
| S4 | Archival is a recorded state transition. | CONFIRMED 2026-12-01 |
| S5 | Configurable reporting values become immutable when their parent record is finalised. | CONFIRMED 2026-12-01 |
| S6 | Imported go-live data is identified and immutable, with corrections made through compensating entries. | CONFIRMED 2026-12-01 |

### Residual items (R1–R8)

| ID | Ambiguity | Proposed resolution | Affects | Status |
|---|---|---|---|---|
| R1 | What counts as a "dependent transaction" that ends draft mutability? | Any record that consumes or commits stock, or produces an execution, quality or inventory record. Planning assignments alone do not end draft mutability. | B4, CLAR-061.9/.11 | CONFIRMED 2026-12-01 |
| R2 | May assigned resources change after approval without a revision? | Reassignment after approval is a plan revision requiring Manager approval, because B5 freezes assigned resources. Timeline-only rescheduling is a scheduling update. **An audited emergency resource-reassignment procedure must exist for machine breakdowns so production is not unnecessarily blocked.** | B5, B6, CLAR-065 | CONFIRMED 2026-12-01 |
| R3 | Does "creator cannot approve" apply to all orders or only Admin-created ones, and what happens when only one Manager exists? | Separation of duties applies to **all orders and all revisions**. Where only one authorised approver exists, a configured exception is permitted with a **mandatory reason, a prominent audit flag, and subsequent independent review when available**. | B6, B7, CLAR-001/.002 | CONFIRMED 2026-12-01 |
| R4 | Which fields are "identifier" fields, and are operational state fields versioned? | Identifier fields (codes, numbers) are immutable after first use. Operational state fields (machine status, employment status) are transitions under B1, not versioned definitions. | B3, S3 | CONFIRMED 2026-12-01 |
| R5 | If an event time is recorded wrongly, may it be corrected? | The system timestamp is immutable (S2). A corrected business event time is carried on the compensating entry, never by editing the original timestamp. | S2, CLAR-070 | CONFIRMED 2026-12-01 |
| R6 | Can plan-approval authority be configured away, and can the last Admin be deactivated? | Plan approval is a non-removable capability of at least one role. At least one active Admin must always remain. **A secure administrative recovery procedure must exist if the last active Admin loses access or becomes unavailable.** | B6, B9, CLAR-002 | CONFIRMED 2026-12-01 |
| R7 | What does "finalised" mean for B4, B8 and S5? | The same point of no return as B4: first approval or first dependent transaction, whichever is earlier. | B4, B8, S5 | CONFIRMED 2026-12-01 |
| R8 | Does a draft reference to a workflow version count as "first use" and freeze it? | No. Draft references do not freeze a definition. At approval, if the definition has changed, the Manager confirms which version to pin. | B2, B4, CLAR-061.3 | CONFIRMED 2026-12-01 |

### PRD conflicts recorded (no PRD change made)

| PRD statement | Conflicts with | Resolution required |
|---|---|---|
| §2.1 "complete CRUD access across all modules" | B7, B10 | PRD change proposal: Admin authority exercised through approved transitions and transactions, not unrestricted mutation |
| §25.34 "Admin can edit at any stage" | B5, B6, B7 | PRD change proposal: "edit" means create a revision or compensating entry |
| §5.5 "Admin retains the ability to modify production configurations" after production starts | B2, B5 | PRD change proposal: modification creates a new version or revision; the running plan is unchanged |
| §7.5 ten inventory movement types | B10 | PRD change proposal: add opening-balance and correction entry types |
| §19.3 "should be immutable" | Option C | PRD change proposal: strengthen to "must be immutable" |
| §7.5 "Material consumption" listed as an inventory transaction | CLAR-087 V9, B10 | PRD change proposal: consumption is a derived figure (issued − returned); the only quantity movements are issue, return and scrap. Candidate W1. |

**Status of these conflicts (2026-12-01):** recorded for a **future controlled change
proposal**. The PRD has **not** been modified. Any change requires the owner's explicit
approval under `AGENTS.md` §2 and §12.

### Cross-references updated

| Record | Effect of CLAR-003 |
|---|---|
| CLAR-001 | The role model must expose a non-removable plan-approval capability (R6) and support separation of duties (R3) |
| CLAR-002 | Manager permission configuration cannot remove plan-approval authority (R6) |
| CLAR-004 | Pre-approval deletion is settled by B4; post-approval deletion remains open |
| CLAR-007 | Account deactivation is confirmed by B9; provisioning and profile linking remain open |
| CLAR-019 | The order lifecycle must include approval, revision and reversal transitions (B1, B5, B6) |
| CLAR-033 | Stock adjustment is a compensating transaction, not a balance edit (B10) |
| CLAR-034 | WIP and finished-goods balances are ledger-derived (B10) |
| CLAR-065 | Breakdown rescheduling must honour the emergency reassignment procedure (R2) |
| CLAR-070 | A reason is mandatory for every historical correction (decision 5), every reversal (B1) and the single-approver exception (R3) |
| CLAR-071 | Append-only audit enforcement is mandatory, not advisory (the §19.3 conflict) |

## CLAR-001 Role Model (APPROVED 2026-12-01)

**Decision:** Option B — three built-in roles plus custom roles composed from a shared permission set.

| ID | Confirmed rule |
|---|---|
| D1 | Admin, Manager and Operator always exist and cannot be deleted; their foundational identity is preserved. |
| D2 | A user may hold multiple roles; effective permissions are the union of assigned roles. |
| D3 | Separation of duties is enforced per individual user, regardless of how many roles they hold. |
| D4 | System-administration permissions — user management, permission management and privileged audit administration — are reserved to the built-in Admin role. |
| D5 | Custom roles may receive authorised business approval capabilities, including production-plan approval. |
| D6 | The Operator role keeps a protected, narrowly scoped baseline; additional capabilities require a custom role. |
| D7 | At least one active role must retain the non-removable plan-approval capability (CLAR-003 R6). |
| D8 | Permission changes, role assignments and role-definition changes are versioned and audited (CLAR-003 B9). |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-002 | Consistent. CLAR-001 fixes the role structure; CLAR-002 must fix permission granularity. The two must be answered together. |
| CLAR-003 R6 | Consistent at role level. **Gap G1:** a role can retain the capability while having no active user, leaving the gate unusable. |
| CLAR-003 R3 / B7 | Consistent. Approval is a permission; separation of duties remains a separate per-user check. |
| CLAR-003 B9 | Consistent. Role and permission changes are versioned and audited. |
| §2.1 / §2.3 | Consistent. Admin keeps system control; Operator keeps a protected floor. |
| CLAR-009 | **Tension:** privileged audit *administration* is reserved to Admin, but CLAR-009 may grant Managers read access to the audit history of their own orders. Administration must be distinguished from read access. |
| CLAR-004 | **Gap G2:** custom-role deletion is undefined. A role that has ever been assigned should be deactivated, not deleted, so audit attribution survives. |
| CLAR-005 | **Gap G3:** action permissions do not express field-level visibility (for example, wages). CLAR-005 must define field-level rules separately. |

### Residual gaps

| ID | Gap | Proposed resolution | Status |
|---|---|---|---|
| G1 | Role-level plan-approval retention does not guarantee that an active user holds it. | Block any permission change, role change, user deactivation or other action that would leave no **active user** holding plan approval. The check evaluates actual active users, not roles. | APPROVED 2026-12-01 |
| G2 | Custom-role deletion is undefined. | A custom role that has ever been assigned is deactivated, never deleted. A role never assigned may be deleted. Historical role attribution is preserved in all audit records. | APPROVED 2026-12-01 |
| G3 | Field-level visibility is outside the permission model. | Deferred to CLAR-005. Action permissions are explicitly insufficient for wages, costs and personal contact data. | CLOSED — CLAR-005 approved |

## CLAR-002 Permission Granularity (APPROVED 2026-12-01)

**Decision:** Option B — module-level and action-level permissions.

| ID | Confirmed rule |
|---|---|
| E1 | Permissions are granted at module and action level. No configurable record-level permission scopes in v1. |
| E2 | Record scoping is a fixed business rule enforced independently of role permissions (for example, operators see assigned tasks only). |
| E3 | Grants only. Effective permissions are the union of all assigned roles. No explicit deny overrides. |
| E4 | Default permission templates are provided for Admin, Manager, Operator, Quality Inspector and Store Keeper. Templates are customisable within protected system constraints and never bypass auditing or approval requirements. |
| E5 | System-administration permissions require a second authorised approver, a mandatory reason and an audit record. |
| E6 | Business-approval permissions require an explicit grant, a mandatory reason and an audit record. They are never inherited from system-administration privileges. |
| E7 | Granting a business-approval permission never bypasses CLAR-003 separation-of-duties rules. |

**Admin-approval interpretation confirmed:** the built-in Admin role does not automatically inherit business-approval permissions. Plan approval is an explicitly granted business capability. System administration and business approval remain separate.

**G1 resolution:** the active-user check is enforced on every permission, role and user-status change.
**G2 resolution:** custom roles are deactivated once assigned; deletion is allowed only if never assigned.
**G3 resolution:** field-level visibility is deferred to CLAR-005.

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-001 D1–D8 | Consistent. The action catalogue is shared by built-in and custom roles; templates implement the D1 and D6 defaults. |
| CLAR-003 R6 | Consistent, with G1. Plan approval is an action permission; the active-user check makes the retention rule enforceable. |
| CLAR-003 R3 / B7 | Consistent. Separation of duties remains a per-user rule evaluated after permission checks. |
| CLAR-003 B9 | Consistent. Template application, grants and role changes are versioned and audited. |
| CLAR-005 | Consistent, with G3 deferred. |
| CLAR-009 | Audit read is an action permission (`audit.view_own` / `audit.view_all`); audit administration remains Admin-only. |
| CLAR-029 | With fixed scoping only, a multi-warehouse decision does not force configurable record scopes. |
| §2.2 / §24.9 | Satisfied. Manager capabilities are configurable at action level; permissions are managed centrally. |
| **E5 vs R6** | **Contradiction G4:** a second authorised approver for system-administration grants requires at least two Admins, while R6 permits a single active Admin. |

### Residual gap

| ID | Gap | Proposed resolution | Status |
|---|---|---|---|
| G4 | System-administration grants require a second approver, but only one Admin may exist. | R3-style single-Admin exception approved: mandatory reason, prominent audit flag and independent review when another authorised Admin becomes available. Two active Admins are not required. | APPROVED 2026-12-01 |

## CLAR-004 Archive versus Hard Delete (APPROVED 2026-12-01)

**Decision:** Option B — hard delete only for records never referenced by any business record.

| ID | Confirmed rule |
|---|---|
| F1 | A record is eligible for hard deletion only if it has never been referenced by any business record. References include drafts, orders, workflow definitions, reports and other dependent business records. Transaction history alone is insufficient. |
| F2 | Records that have ever been used or referenced are archived or deactivated, never hard-deleted. |
| F3 | Audit entries are not business references. They retain denormalised identity and label snapshots, plus sufficient information to preserve historical traceability after deletion. |
| F4 | Every hard deletion requires a mandatory reason and an append-only audit entry. |
| F5 | Archived records are hidden from normal selection lists but remain accessible through historical records, audit history and as-of reports. |
| F6 | Personal data is pseudonymised rather than deleted from operational history where legally permitted. Legal requirements are not assumed; jurisdiction-specific erasure and retention requirements are flagged for verification before implementation. |
| F7 | Applicable statutory retention requirements override ordinary deletion rules. Records subject to mandatory retention remain protected until the period expires. Exact periods require business/legal confirmation. |
| F8 | Deleting a record never frees its identifier or number for reuse (CLAR-003 S3). |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-003 B4 | Consistent. Deleting a draft first can make a master record unreferenced; the order of operations matters. |
| CLAR-003 B2 | Consistent. "First use" and "first reference" are the same test, so a frozen definition is undeletable. |
| CLAR-003 B9 | Consistent. Users remain excluded: deactivated, never deleted. |
| CLAR-001 G2 | Consistent. Assigned custom roles are deactivated; never-assigned roles may be deleted. |
| CLAR-003 B8 | Consistent. Attachments are append-only after finalisation and are excluded from this rule. |
| CLAR-003 decision 6 | Consistent. F3 ensures audit entries do not block deletion; F4 keeps the audit trail append-only. |
| CLAR-003 B10 | Consistent. A material with ledger entries is referenced and cannot be deleted. |
| CLAR-003 S3 | Consistent, with F8 making the no-reuse rule explicit. |
| CLAR-030 | Consistent. A lot references a material, so a material with lots is undeletable. |
| CLAR-070 | Consistent. F4 adopts the mandatory reason. |
| CLAR-009 | Consistent. Audit retention is separate and unaffected by record deletion. |
| §2.1 | Consistent. The PRD's "generally" is now precise: unused records may be deleted, used records may not. |

**No approved decision is contradicted.**

### Residual item

| ID | Gap | Proposed resolution | Status |
|---|---|---|---|
| F-R1 | Jurisdiction-specific erasure and retention periods are unconfirmed. | Owner/legal verification before implementation; until confirmed, pseudonymise and retain. | OPEN |

## CLAR-005 Sensitive Operator Fields (APPROVED 2026-12-01)

**Decision:** Option B — field-level visibility with wage and home address reserved to Admin.

| ID | Confirmed rule |
|---|---|
| H1 | Field-level visibility is a control layer separate from action permissions. |
| H2 | Admin sees all operator profile fields. |
| H3 | Manager sees operational fields (name, employee ID, skills, qualifications, experience, departments, joining date, employment status), contact information, emergency contact and performance data. |
| H4 | Home address is Admin-only. |
| H5 | Wage visibility is exclusively reserved to the built-in Admin role in v1. Custom roles cannot receive it. Any future HR-specific access requires a separate controlled requirement change. |
| H6 | Every view and export of wage information is audited, recording the user, timestamp and access action. |
| H7 | Operators have no profile screen in v1. They access assigned tasks and the information necessary to execute them. |
| H8 | If labour costing is approved, Managers may view derived labour cost figures without access to individual wage structures. |

### Visibility matrix

| Field | Admin | Manager | Operator |
|---|---|---|---|
| Full name, Employee ID | Yes | Yes | Task screen only |
| Contact information | Yes | Yes | No |
| Home address | Yes | No | No |
| Emergency contact | Yes | Yes | No |
| Joining date, employment status | Yes | Yes | No |
| Skills, qualifications, experience | Yes | Yes | No |
| Assigned departments | Yes | Yes | No |
| Wage structure | Yes | No | No |
| Work history, productivity, defects | Yes | Yes | No |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-002 G3 | **Closed.** Field visibility is now defined as a separate layer from action permissions. |
| CLAR-003 B3 | **Consistent.** B3 governs editability and versioning; H1–H8 govern visibility. They are independent. |
| CLAR-061.16 | **Consistent.** Full profiles are stored; visibility does not reduce storage. |
| CLAR-061.17 | **Consistent.** H7 keeps operators on the task surface. |
| CLAR-001 D2 | **Consistent.** A user holding the Admin role sees wages through the union of roles; H5 restricts roles, not users. |
| CLAR-001 D5 / E6 | **Consistent.** D5 covers business capabilities; H5 keeps wage visibility out of custom roles. |
| CLAR-002 E4 | **Consistent.** The Admin template cannot be applied to a custom role, because system administration and wage visibility are reserved. |
| CLAR-007 | **Open dependency.** Account–profile linking determines whether own-record access is possible in a future release. |
| CLAR-042 / CLAR-043 | **Open dependency.** Earnings computation and attendance would extend the sensitive-field set. |
| CLAR-083 | **Consistent.** H8 permits derived labour cost without exposing wage structures. |
| CLAR-009 | **Open dependency.** Wage read-audit interacts with who may read the audit trail. |
| §10.1 | **Consistent.** "Authorized users" is now defined by the matrix. |

**No approved decision is contradicted.**

### G5 — closed

Wage visibility is exclusively reserved to the built-in Admin role in v1. Custom roles cannot receive it. Any future HR-specific access requirement must be handled through a separate controlled requirement change. Status: **CLOSED 2026-12-01**.

## CLAR-006 Authentication (APPROVED 2026-12-01, revised)

**Decision:** Username and password only. No MFA, no SSO, no external identity provider in v1.

| ID | Confirmed rule |
|---|---|
| J1 | Authentication is username and password only. No TOTP, authenticator apps, recovery codes or any second factor. |
| J2 | Admin creates all employee accounts and assigns initial passwords. Employees log in with individual credentials. Shared accounts are prohibited. |
| J3 | Forgotten passwords are reset by Admin. No self-service recovery, email OTP, SMS OTP or external identity-provider dependency in v1. |
| J4 | Admin deactivates accounts when employees leave. Deactivation immediately revokes active sessions. |
| J5 | Passwords are stored using Argon2id hashing. |
| J6 | Basic login rate limiting and temporary lockout apply to repeated failed attempts. |
| J7 | Sessions expire after a reasonable idle period and a reasonable absolute lifetime. |
| J8 | Account creation, password resets, failed logins, lockouts and account deactivation are audited. |
| J9 | No external identity provider is introduced in v1. |

### Password and session policy (simplified)

| Control | Value |
|---|---|
| Hashing | Argon2id with baseline parameters tuned to deployment hardware and recorded in an ADR |
| Minimum length | 8 characters |
| Composition rules | None (length only) |
| Forced rotation | None; reset only on compromise or request |
| Lockout | 5 failed attempts → 15-minute temporary lockout; Admin may unlock early |
| Rate limiting | Login endpoint |
| Session — all roles | 30-minute idle timeout, 8-hour absolute lifetime |
| Session revocation | On deactivation and on password reset |
| Shared accounts | Prohibited |

A single session policy applies to all roles to avoid unnecessary complexity. The 8-hour absolute lifetime is a placeholder aligned to one shift and may be adjusted once CLAR-064 fixes shift length.

### G6 — withdrawn

MFA recovery is removed from scope because MFA is not part of the approved business model. No recovery codes, authenticator reset or second-factor break-glass procedure is required.

### G7 — password custody and non-repudiation

Admin creates and resets employee passwords, so the Admin can know an employee's credentials and could act as that employee. That weakens non-repudiation and the separation-of-duties rule (CLAR-003 B7/R3), because an action could appear to be the Manager's while the Admin performed it.

**Confirmed mitigation (2026-12-01):**

| ID | Confirmed rule |
|---|---|
| P1 | Force a password change on first login. |
| P2 | Force a password change after every Admin-initiated password reset. |
| P3 | Mark accounts as requiring a password change until it is completed. |
| P4 | Audit every password reset. |
| P5 | Admin must not use another employee's account to perform operational actions. |

Residual risk accepted by the owner: an Admin with database access could still reset credentials, but P1–P5 make routine impersonation detectable and auditable.

| ID | Gap | Resolution | Status |
|---|---|---|---|
| G7 | Admin knows initial and reset passwords, enabling impersonation. | P1–P5 confirmed; residual risk accepted. | CLOSED 2026-12-01 |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-003 R6 | **Consistent.** The sole Admin's own password recovery is handled by the R6 administrative recovery procedure, not self-service. |
| CLAR-003 B7 / R3 | **Weakened, not contradicted.** G7 records the impersonation risk and proposes forced changes. |
| CLAR-004 B9 | **Consistent.** Deactivation revokes sessions; accounts are never deleted. |
| CLAR-001 D2 | **Consistent.** With MFA removed, the per-role MFA question no longer applies. |
| CLAR-002 E5 / G4 | **Consistent.** The single-Admin exception remains available for system-administration grants. |
| CLAR-005 H6 | **Consistent.** Wage views remain audited; no re-authentication is introduced. |
| CLAR-007 | **Consistent.** Account creation, profile linking and deactivation are settled by CLAR-007 (`APPROVED`, K1–K10). |
| CLAR-064 | **Open dependency.** Session absolute lifetime may be tuned to shift length. |
| CLAR-074 | **Open dependency.** Customer logins, if approved, need a separate realm. |
| `AGENTS.md` §5 | **Compliant.** Argon2id, session management, rate limiting and audit are all retained. |

**No approved decision is contradicted.** G7 requires an explicit decision.

## CLAR-007 Account and Profile Lifecycle (APPROVED 2026-12-01)

**Decision:** Option A — Admin creates the account and links it to an operator profile; leaving deactivates the account and retains history.

| ID | Confirmed rule |
|---|---|
| K1 | An operator account is 1:1 with an operator profile. The link is mandatory for anyone performing manufacturing operations. |
| K2 | Admin and Manager accounts do not require an operator profile unless those individuals also perform manufacturing operations. |
| K3 | A profile may exist before its account, marked "no login". It cannot be assigned operational work until the account exists and is linked. |
| K4 | Deactivation is immediate. Sessions are revoked at once and outstanding assignments are flagged for reassignment. Deactivation is never delayed to clear tasks. |
| K5 | Rehire reactivates the existing account and profile, preserves history, and resets the password before access is restored. |
| K6 | One employee has one continuous identity and operational history. |
| K7 | A role change never creates a duplicate account. |
| K8 | Accounts and profiles with historical references are never deleted. |
| K9 | Execution and audit attribution is preserved after deactivation. |
| K10 | The account/profile relationship remains simple and transparent. |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-006 J2–J4 | **Consistent.** This record defines what the account is linked to and what deactivation does to work in progress. |
| CLAR-006 P1–P5 | **Consistent.** The forced password change applies to reactivated accounts (K5). |
| CLAR-003 B9 | **Consistent.** Accounts and profiles are deactivated, never deleted. |
| CLAR-004 F1/F2 | **Consistent.** A referenced profile is archived, not deleted. |
| CLAR-005 H7 | **Consistent.** The link is a data relationship; operators still have no profile screen. |
| CLAR-001 D2 | **Consistent.** One account may hold several roles; the profile remains singular. |
| CLAR-002 E4 | **Consistent.** Role templates are applied at account creation. |
| CLAR-003 R3 / B7 | **Consistent.** One continuous identity per employee is what makes separation of duties meaningful. |
| CLAR-061.17 | **Consistent.** The account identity scopes task access. |
| §2.1 / §10.1 | **Consistent.** Both entities exist and are now related. |

**No approved decision is contradicted.**

## CLAR-008 File Uploads (APPROVED 2026-12-01, simplified)

**Decision:** Option A with simplifications — images and PDF only, private storage served through the authenticated application.

| ID | Confirmed rule |
|---|---|
| L1 | Allowed types are JPEG, PNG and WebP images and PDF documents. DXF, DWG and STEP are not supported in v1. |
| L2 | Size limits are 10 MB for images and 25 MB for PDF documents. |
| L3 | Uploads receive basic file type and size validation. Type is checked by file signature, not extension alone. |
| L4 | Storage is private and never publicly accessible. Files are served only through the authenticated application. No signed-URL infrastructure is introduced. |
| L5 | No virus scanning in v1. Residual risk accepted by the owner. |
| L6 | No EXIF or metadata stripping in v1. Residual risk accepted by the owner. |
| L7 | Uploads never attached to a record are cleaned up after 24 hours. |
| L8 | Retention and replacement follow CLAR-003 B8 and CLAR-004. |
| L9 | Technical drawing uploads and downloads are audited. |

### Drawing access

| Role | Access |
|---|---|
| Admin | All drawings |
| Manager | All drawings |
| Operator | Only drawings attached to an operation assigned to them |
| Customer | None in v1 |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-003 B8 | **Consistent.** Replacement before finalisation is allowed; after finalisation it is a linked superseding attachment. |
| CLAR-004 F1 | **Consistent.** An attached file is referenced and cannot be hard-deleted; an unattached orphan may be purged after 24 hours. |
| CLAR-005 | **Consistent and separate.** PII visibility and document access are different rules. |
| CLAR-002 | **Consistent.** Upload and download are action permissions; the document rule narrows which files. |
| CLAR-061.17 | **Consistent.** Operator drawing access is limited to assigned operations. |
| CLAR-078 | **Open dependency.** Storage technology is deferred; the private-access rule applies either way. |
| CLAR-063 | **Consistent.** Photograph and file-upload field types are supported. |
| CLAR-070 | **Consistent.** Automated orphan cleanup is logged; manual deletion of an attached file is not permitted. |
| CLAR-074 | **Consistent.** No customer logins, so no customer drawing access. |
| `AGENTS.md` §5 | **Compliant.** Secure upload is satisfied by type and size validation, private storage and authenticated access. |

**No approved decision is contradicted.**

### Accepted risks (recorded, not re-litigated)

- No malware scanning: a malicious PDF could be stored and later opened by a user. Accepted for v1.
- No metadata stripping: uploaded photographs may retain device or location metadata. Accepted for v1.

## CLAR-009 Audit Access and Retention (APPROVED 2026-12-01)

**Retention decision (revised):** default indefinite, Admin-configurable, system-purged.

| ID | Confirmed rule |
|---|---|
| M1 | Default audit retention is indefinite. |
| M2 | Admin may change the retention period through system settings. |
| M3 | Every retention-policy change requires a mandatory reason and an immutable audit entry. |
| M4 | Records exceeding the configured retention period may be purged automatically by the system. |
| M5 | Admin cannot manually select individual audit records for deletion. |
| M6 | Retention changes must comply with applicable statutory requirements. |
| M7 | The retention setting and its effective date are visible to Admin. |
| M8 | Retention-policy changes are preserved in the audit history and are never purged. |
| M9 | Each purge run is audited with the cutoff date, record count and system actor. Purged content is not retained. |

### Amendment to CLAR-003

This is a controlled system-level exception to CLAR-003 decision 6 (append-only, never deleted). The exception is deliberately narrow:

- Purge is automatic and policy-driven, never manual.
- Only records older than the configured period are eligible.
- Every policy change and every purge run is audited.
- The policy-change history itself is never purged.
- No other part of CLAR-003 decision 6 changes.

### Retention dependency check

| Check | Result |
|---|---|
| CLAR-003 decision 6 | **Amended by a controlled exception**, recorded above. |
| CLAR-003 B9 | **Consistent.** Settings changes are audited. |
| CLAR-004 F4 | **Consistent.** Purge runs are audited with system actor and metadata. |
| CLAR-070 | **Consistent.** M3 adopts the mandatory reason. |
| CLAR-001 D4 | **Consistent.** Only Admin may change retention. |
| F-R1 | **Consistent.** M6 defers statutory minimums to legal confirmation. |
| CLAR-006 | **Consistent.** No new authentication or approval workflow is introduced. |

### Read access (Option B)

| ID | Confirmed rule |
|---|---|
| N1 | Admin can view all audit entries. |
| N2 | Manager can view operational audit entries for orders they are responsible for only. This includes deviations, overrides, approvals, material allocation, batch events and workflow changes affecting their orders. |
| N3 | Operators have no audit access. |
| N4 | Audit export is Admin only, and every export is audited. |
| N5 | Manager-visible audit entries respect existing field-level visibility. |
| N6 | Wage values and other Admin-only information are never exposed in Manager-visible entries. |
| N7 | Routine viewing is not audited; exports are audited. |

**Manager exclusions:** login and security events, permission and role changes, wage views, other managers' orders and system configuration.

### Read-access dependency check

| Check | Result |
|---|---|
| CLAR-005 H5 / H6 | **Consistent.** Wage entries are Admin-only and payloads are redacted. |
| CLAR-006 J8 | **Consistent.** Security events are Admin-only. |
| CLAR-002 E2 | **Consistent.** "Own orders" is a fixed business rule, not a configurable record scope. |
| CLAR-001 D4 | **Consistent.** Reading is not administration. |
| CLAR-003 decision 6 | **Consistent.** Reading does not alter the trail. |
| CLAR-070 | **Consistent.** Reason remains a recorded field. |

**No approved decision is contradicted.**

## CLAR-012 Material Master and Units of Measure (APPROVED 2026-12-01)

**Decision:** Option A with UoM model 1 — one shared material master, one base UoM per material, material-specific conversion factors.

| ID | Confirmed rule |
|---|---|
| T1 | One shared material master is referenced by products, operations and inventory. Material attributes are never duplicated per product. |
| T2 | The material master holds code, name, material type, grade, form, dimensions, thickness, density, base UoM, status and the inventory fields required by §7.2. |
| T3 | A product has a primary material. Individual operations may specify additional material requirements. |
| T4 | Each material has exactly one base UoM. Planning may use other units through conversion factors defined against that material. |
| T5 | Once a material has been used in a business transaction, its base UoM cannot change. A different base UoM requires a new material record. |
| T6 | Admin alone maintains material properties and conversion definitions. Manager has read access to material data needed for planning. |
| T7 | Where density, dimensions and thickness are known, weight conversions are calculated from them rather than entered manually. |
| T8 | Admin may review and maintain the resulting conversion values, including overriding a derived factor where the physical material differs. |
| T9 | Conversion definitions are versioned under CLAR-003 B3. A historical calculation keeps the conversion version it used. |
| T10 | No global UoM management module is introduced. Units are a simple fixed reference set; only per-material conversions are maintained. |
| T11 | A material referenced by any business record cannot be hard-deleted (CLAR-004 F1). |

### Attachment model

| Level | Purpose |
|---|---|
| Product — primary material | Supplies the calculation engine's default material for the product. |
| Operation — additional material requirements | Allows a product to consume more than one material, or different materials at different operations. |

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-003 B3 | **Consistent.** Dimensions, thickness, density and conversions are behavioural fields; changes create a new version. |
| CLAR-003 B2 | **Consistent.** A material used by an approved order is frozen at the version in use. |
| CLAR-003 B10 | **Consistent.** Balances are ledger-derived in the base UoM, which is why T5 makes the base UoM immutable after use. |
| CLAR-004 F1 | **Consistent.** T11 restates the no-delete rule for materials. |
| CLAR-026 | **Finalised.** Precision rules Z1–Z10 govern the quantities defined here. |
| CLAR-025 | **Consistent.** The approved minimum input set (I1–I11) draws on the material master fields defined here. |
| CLAR-030 | **Consistent.** Lots are tracked against a material, so the master must exist first. |
| CLAR-031 / CLAR-034 | **Consistent.** Inventory states and WIP/FG quantities reference material and base UoM. |
| CLAR-082 | **Consistent.** Supplier and purchase records reference the material master. |
| CLAR-083 | **Consistent.** Costing uses material cost per base UoM. |
| CLAR-061.7 / .8 | **Consistent.** Automatic calculation with preserved overrides applies to material requirements derived from this master. |
| CLAR-005 H1–H8 | **Consistent and separate.** Material data is not personal data; field visibility rules are unaffected. |
| §3 / §6.1 / §7.2 | **Consistent.** "Material specifications" becomes a reference to the master rather than free text. |
| §6.2 / §7.4 | **Consistent.** The sheet-versus-kilogram example is now implementable through material-specific conversions. How the sheet *count* is derived is CLAR-087, not a conversion question. |

**No approved decision is contradicted.**

### Residual note

Materials with no density recorded cannot have weight derived. T7/T8 resolve this: the conversion falls back to a manually maintained factor, and the missing density is visible to Admin as incomplete master data.

### Scope boundary recorded 2026-12-01

CLAR-012 governs **identity, attributes and units** — what a material is, how it is measured, and how its units convert. It does **not** govern how many pieces a sheet yields or how leftover and waste are derived. That belongs to CLAR-087.

The owner rejected the earlier framing in which a theoretical 1.67-sheet requirement was rounded up to 2 sheets. Material requirements must come from physical cutting yield, not from rounding a fractional division.

## CLAR-024 Calculation Method Configuration (APPROVED 2026-12-01)

**Status:** `APPROVED`. Decisions C1–C23 recorded. The engine estimates requirements and helps identify suitable inventory; it never assigns stock or records consumption.

### Mechanism and types

| ID | Confirmed rule |
|---|---|
| C1 | Calculation methods are predefined and typed. There is no Admin-authored expression language, scripting engine or advanced formula builder. |
| C2 | Calculation settings are configured inside the relevant workflow operation while creating or editing a workflow. |
| C3 | Admin creates and edits these settings as part of workflow configuration. No separate formula-management module exists. |
| C4 | Settings may be copied from an existing workflow or product. No shared named formula library exists. |
| C5 | A change to workflow calculation settings creates a new workflow version. Approved production orders retain the configuration they were approved with. |
| C6 | Sheet layout and configured yield are retained per CLAR-087. Other processes use a simple material quantity-per-unit factor where necessary. No specialised welding, moulding, casting, machining or polishing formula systems in this stage. |
| C7 | The system calculates **estimated** material requirements for the planned quantity. Actual consumption is recorded through actual inventory movements, independently of the estimate. |
| C8 | No formula libraries, scripting, advanced builders, duplicate configuration layers or complicated interfaces. |
| C9 | Two calculation types only: **sheet material requirement** (geometric or declared-yield mode) and **quantity per unit** for non-sheet materials. |

### Declared yield

| ID | Confirmed rule |
|---|---|
| C10 | Declared yield is expressed as whole pieces per sheet and tied to a specific sheet size. A different sheet size is never silently reused: it requires a Manager order override with a mandatory reason, or an updated declaration through a new workflow version. The original declared value is preserved. |

### Operation settings

| ID | Confirmed rule |
|---|---|
| C11 | Kerf and edge trim are stored in the workflow operation. Material/thickness-based values may be offered as defaults during authoring but never silently replace saved workflow values at runtime. |
| C12 | Copying is supported per operation, as an optional copy-all-operations action, and from an existing workflow or product. No shared named libraries. |
| C14 | For declared yield, utilisation and leftover geometry display as "Not calculated" — never zero and never an estimate. |

### Overrides

| ID | Confirmed rule |
|---|---|
| C13 | Manager overrides belong to the production order. They preserve the original calculation and workflow configuration, require a mandatory reason, never modify the workflow, and follow the applicable approval rules. |

### Material estimation and inventory recommendation

| ID | Confirmed rule |
|---|---|
| C15 | The calculation engine estimates how much raw material a production order requires and helps the user identify suitable available inventory. |
| C16 | Responsibilities stay separate: the workflow defines the process, product dimensions and calculation settings; the engine estimates requirements; inventory provides actual properties, dimensions, quantities and availability; the user selects the stock. |
| C17 | Inventory lookup matches the required material type and thickness and returns actual stock data including type, thickness, sheet height, sheet width, available quantity and other relevant properties. Standard dimensions are never assumed. |
| C18 | Using the product dimensions and the actual available sheet dimensions, the engine calculates: blanks per sheet, estimated sheets required, utilisation where geometrically calculable, expected leftover dimensions where calculable, and kerf, trim and proxy allowances. Bounding-rectangle proxies apply to non-circular or complex parts. |
| C19 | The system presents suitable inventory options with dimensions, estimated pieces per sheet and estimated sheets required. Options may be ranked by utilisation, producible quantity and wastage. These are advisory recommendations, never automatic assignments. |
| C20 | The user must select the stock to be used. The system never selects or substitutes stock without confirmation. The selected stock feeds the production plan and reservation under the approved inventory rules. |
| C21 | If no suitable material exists, the system explains why instead of producing an unreliable estimate. |
| C22 | The engine must not require Admin to maintain a separate formula for every product and sheet-size combination. |
| C23 | Every change to workflow calculation settings creates a new workflow version. Approved orders retain their original workflow and calculation configuration. Order-specific overrides remain separate from workflow configuration. |

### Type set

| Type | Method | Used when | Produces |
|---|---|---|---|
| Sheet material requirement | Geometric | Blank dimensions known, sheet or plate stock | Pieces per sheet, sheets required, blank area, utilisation, leftover, proxy allowance |
| Sheet material requirement | Declared | Blank unmodelled or geometry knowingly pessimistic | Whole pieces per sheet, sheets required; utilisation and leftover "Not calculated" |
| Quantity per unit | — | Non-sheet stock: wire, gas, fasteners, melt | Quantity per unit × planned quantity, optional wastage % |

The material's **form** (CLAR-012 T2) selects the type. Two types, three behaviours.

### Calculation flow

| Step | Actor | Action |
|---|---|---|
| 1 | User | Creates the production order for the planned quantity |
| 2 | **Admin** | Creates a workflow or selects an existing one; enters component dimensions and material type/thickness; configures calculation settings inside the operations |
| 3 | Engine | Looks up available inventory matching material type and thickness and retrieves actual sheet dimensions and availability |
| 4 | Engine | Calculates blanks per sheet, sheets required, utilisation and leftover where calculable, with kerf, trim and proxy allowances |
| 5 | Engine | Presents ranked, advisory inventory options |
| 6 | User | Selects the stock; the selection feeds planning and reservation |

### Responsibility boundaries

| Boundary | Owns |
|---|---|
| Workflow | Process steps, product and component dimensions, calculation settings |
| Calculation engine | Estimated requirement from product requirements and actual stock dimensions |
| Inventory | Actual material properties, dimensions, quantities, availability |
| User | Selection of the material actually used |

### Wording amendments applied to CLAR-087

| Rule | Previous | Now |
|---|---|---|
| **V3** | Product + material + sheet size | Workflow version + material + sheet size (product implied by §4.1) |
| **V34** | Per product and cutting operation | Per workflow operation |

### Derived readings (CONFIRMED 2026-12-01)

| ID | Reading | Basis |
|---|---|---|
| DR1 | Workflow creation and configuration remain **Admin-only**. Step 2's "user" is read as the Admin; a Manager creating an order selects an existing workflow. | §4.1 "Admin creates manufacturing workflows" and C3 |
| DR2 | A declaration is valid only for the exact sheet dimensions it was configured against. It is validated against the actual selected stock and never reused for different dimensions, even when the alternative sheet is larger. | C10 "never silently reused" and V18 "never overestimate" |
| DR3 | Inventory matching includes material **grade**, not only type and thickness. | CLAR-012 T2 grade; §6.1 material specifications |

### Final dependency check

| Record | Result |
|---|---|
| **CLAR-012** | Consistent. Form selects the type (T2); operation-level materials host the settings (T3); Admin authorship (T6); versioning (B3); actual sheet dimensions and derived weight (T4/T7 as amended by W2). Standard master dimensions are never used for the calculation. |
| **CLAR-015** | Consistent and dependent. Workflow version lifecycle governs how a settings change produces a version. §4.3 already requires orders to retain the version used, which supports C5 and C23. |
| **CLAR-016** | Consistent with a constraint: its outcome must not extend Manager authority to calculation settings (C3, V34). |
| **CLAR-026** | Consistent. Integer pieces and sheets (Z2); utilisation two decimals (Z8); "Not calculated" is a display state, not a zero value. |
| **CLAR-027** | **Resolved.** C13 now defers to AA1–AA13: significance by consequence, second approval by a non-author holding business-approval authority. |
| **CLAR-028** | Consistent and dependent. If the selected stock is consumed or its dimensions change, recalculation and re-approval follow W4. The recalculation trigger is still open. |
| **CLAR-087** | Consistent. V1/V8 methods, V4 actual dimensions, V28 proxy flag, V32 utilisation, V36 bounding rectangle, W4 reservation, W12 overrides, X3 cut-out remnants. |

### Specific checks requested

| Check | Result |
|---|---|
| Actual inventory dimensions feed geometric calculations | Yes — C17 and V4; the selected lot's dimensions drive the grid, and derived weight uses them (W2) |
| Declared yield valid only for its sheet size | Yes — C10 plus DR2 validation against the selected lot |
| Stock selection and reservation follow inventory rules | Yes — C20 hands the selection to W4 and §7.3/§7.4; no automatic assignment |
| Estimates remain separate from actual movements | Yes — C7, V9, W1, B10; the estimate drives reservations only |
| Overrides respect separation of duties | Yes — C13 with B7/R3 and AA5–AA8; Manager cannot edit the workflow, and a significant override needs a non-author approver |
| Workflow versioning protects approved orders | Yes — C23, §4.3, V3, B2/B3 |

### Accepted tension

C22 forbids a formula per product and sheet-size combination, while C10 ties a declared yield to one sheet size. This applies only to the **declared** mode, which is the deliberate fallback for parts whose geometry is unusable. Geometric mode satisfies C22 fully and needs no per-size configuration.

### Open dependencies

| Record | Still open |
|---|---|
| CLAR-015 | How a new workflow version is created and whether pre-production orders may switch |
| CLAR-016 | Operation-level ownership of quality checks and reporting fields |
| CLAR-025 | **Resolved.** Required inputs per method (I1–I11), including the candidate-versus-final stage split. |
| CLAR-027 | **Resolved.** Significance by consequence (AA1–AA2); no threshold configured. |
| CLAR-028 | Recalculation triggers when stock availability changes |
| CLAR-019 | Order lifecycle, including where plan approval blocks |
| CLAR-083 | Costing treatment of the estimate and the proxy allowance |

**No approved decision is contradicted.**

## CLAR-025 Mandatory Calculation Inputs (APPROVED 2026-12-01)

**Status:** `APPROVED`. Rules I1–I11 recorded.

### Decisions

| ID | Confirmed rule |
|---|---|
| I1 | A minimum required input set applies to each calculation method. If a required input is missing or invalid, the affected calculation is blocked and the missing input is identified. No estimate is ever produced from invented or assumed values. |
| I2 | Two calculation stages exist: **candidate stock evaluation** before selection, and **final calculation** after selection. Requiring a selected stock line must not prevent candidate evaluation. |
| I3 | Candidate stage: read the material requirements from the workflow; find available inventory matching material type, grade, form and thickness; retrieve actual dimensions and available quantities; evaluate each candidate using its actual dimensions; compute producible pieces, sheets required and utilisation where applicable; present the options. |
| I4 | Final stage: validate the selected stock against the workflow requirements; validate declared yield against the actual selected dimensions; finalise the estimate; pass the selected material into reservation and production planning. |
| I5 | The user selects the material. The system never assigns or silently substitutes stock. |
| I6 | Density is optional for piece count, sheet count and geometric utilisation. Without density, calculations that do not need weight continue, weight displays "Not calculated", weight-dependent costing is blocked, and density is never invented. |
| I7 | §6.1 mapping: product weight is derived from blank area, thickness and density; expected yield comes from declared yield or geometry; expected scrap comes from kerf, trim and proxy difference; historical consumption data is not used in v1. |
| I8 | A draft order may be created and saved with incomplete calculation inputs. Plan approval is blocked until all mandatory inputs exist and the required calculations are valid. |
| I9 | Admin corrects workflow configuration and material master data. A Manager may supply order-specific overrides only where the override rules permit, with a mandatory reason and the original calculation preserved. |
| I10 | An override never bypasses physical producibility, material compatibility or inventory constraints, and the system never invents dimensions, yield, density or material properties. |
| I11 | In declared mode a declaration applies only to stock lines whose actual dimensions match it. Other lines are shown as not evaluable, with the reason, and are never estimated. They become usable only through a Manager order override that states the pieces per sheet for that sheet size (C10), or through a new workflow version. |

### Candidate evaluation — required inputs

| Input | Geometric | Declared | Quantity per unit |
|---|---|---|---|
| Active workflow version | Required | Required | Required |
| Planned quantity (whole) | Required | Required | Required |
| Material type, grade, form | Required | Required | Required |
| Material thickness | Required | Required | — |
| Candidate stock line: actual height × width and available quantity | Required, per candidate | Required, per candidate | — |
| Blank dimensions and shape | Required | — | — |
| Kerf | Required | — | — |
| Edge trim | Required | — | — |
| Declared pieces per sheet | — | Required | — |
| Quantity per unit and UoM | — | — | Required |
| Wastage % | — | — | Optional, default 0 |
| Density | Optional | Optional | — |

### Final calculation — additional inputs

| Input | Geometric | Declared | Quantity per unit |
|---|---|---|---|
| Selected stock line | Required | Required | Required |
| Material compatibility validation | Required | Required | Required |
| Declared yield validation against actual dimensions | — | Required | — |
| Reservation input | Selected stock | Selected stock | Selected stock |

### §6.1 input mapping

| §6.1 input | Status |
|---|---|
| Product dimensions | Blank dimensions on the operation |
| Product weight | Derived from blank area, thickness and density; never independently entered |
| Material specifications | Material master: type, grade, form |
| Raw material dimensions | Candidate or selected stock line, actual |
| Material thickness | Master, refined by the selected stock |
| Manufacturing workflow | The approved workflow version |
| Operation-specific material requirements | The operation's calculation settings |
| Expected production yield | Declared mode value, or computed geometrically |
| Expected scrap | Kerf, edge trim and proxy difference |
| Historical consumption data | Not used in v1 |

### Missing-input behaviour

| Situation | Behaviour |
|---|---|
| Core input missing at candidate stage | The candidate is excluded or the comparison is blocked, with the missing input named |
| Core input missing at final stage | The calculation is blocked and the missing input named |
| Admin path | Correct the workflow configuration or material master |
| Manager path | Order-specific override where permitted, with a reason, preserving the original |
| Density missing | Count, sheets and utilisation continue; weight "Not calculated"; costing blocked |
| No declared value for the selected dimensions | C10 path — override with reason or new workflow version |
| No suitable stock | C21 — explain, never estimate |
| Order state | Draft may exist; plan approval blocked (I8) |

### Dependency and contradiction check

| Record | Result |
|---|---|
| CLAR-012 | Consistent. T2 supplies type, grade, form and thickness; T6 keeps master correction with Admin; V4/W2 supply actual dimensions and derived weight. |
| CLAR-024 | Consistent. I2–I4 refine C18–C20 into two stages without adding infrastructure; I5 restates C20. |
| CLAR-026 | Consistent. Whole pieces and sheets (Z2); weight at 3 dp when available; "Not calculated" is a state, not a value. |
| CLAR-027 | **Resolved.** I9 now defers to AA1–AA13, which define significance, actors and approval. |
| CLAR-028 | Consistent and dependent. Candidate evaluation is a snapshot of availability; if stock changes before issue, W4 requires recalculation and re-approval. |
| CLAR-087 | Consistent. V14 (no invented yield), V18 (never overestimate), V31 (override with reason), W4 (specific stock lines), W13 (block with alternatives), C21. |
| CLAR-019 | Consistent and dependent. The gate maps to the transition into the approved or scheduled state; the lifecycle itself is still open. |
| §5.3 | Consistent. "The manager reviews and approves the plan" is the blocking point in I8. |

### Citation note

The request cited **PRD §20.2** for plan approval. In `Project_PRD.1.1.md` §20 is Customer Relationship Management and has no §20.2 plan-approval clause. The plan-approval requirement is §5.3. I8 is anchored to §5.3. If §20.2 refers to a different document or numbering, the anchor should be corrected rather than assumed.

### Open dependencies

| Record | Still open |
|---|---|
| CLAR-015 | Workflow version creation and pre-production switching |
| CLAR-016 | Operation-level ownership of quality checks and reporting fields |
| CLAR-019 | Full order lifecycle and the exact approval transition |
| CLAR-027 | **Resolved.** Consequence-based significance and the second-approval path (AA1–AA8). |
| CLAR-028 | Recalculation triggers when availability changes between evaluation and issue |
| CLAR-083 | Costing treatment when weight is unavailable or the proxy allowance applies |

**No approved decision is contradicted.**

## CLAR-026 Precision and Rounding (APPROVED 2026-12-01)

**Decision:** Option A restricted to numerical precision. Whole-number quantities arise from the calculation model in CLAR-087, never from rounding a fractional area requirement.

| ID | Confirmed rule |
|---|---|
| Z1 | Each unit of measure has a defined stored decimal scale. Display precision is presentation only and never feeds back into stored values. |
| Z2 | Pieces, sheets and other indivisible units are integers **by derivation**: pieces per sheet is the whole number that fits, and sheets required is the whole number needed to obtain the required whole pieces. No fractional sheet or piece quantity is ever produced, and no area ratio is rounded into a quantity. |
| Z3 | Divisible measurements (kg, mm, m, area, time, percentage) are rounded once, at the commitment boundary, to the nearest value with halves rounded up. |
| Z4 | Intermediate calculations keep full Decimal precision and are never rounded. A value is never rounded twice. |
| Z5 | A compensating correction mirrors the quantity originally posted exactly and is never re-rounded. |
| Z6 | The commitment boundary is the point at which a quantity is posted to the ledger, reserved, issued, returned, received or written into a production record. |
| Z7 | Money is stored at two decimals. Line totals are rounded, then summed. |
| Z8 | Utilisation is stored as a percentage at two decimals, computed from actual cut blank area ÷ sheet area allocated to the operation (V32). |
| Z9 | Areas are stored in square millimetres at two decimals. Internal constants such as π are carried at full working precision and are never stored as rounded operands. |
| Z10 | Kerf and trim are stored in millimetres at two decimals. |

### Stored scales

| Quantity | Scale | Rounding |
|---|---|---|
| Pieces, sheets, units | integer | None — derived as whole units (Z2) |
| Mass (kg, g) | 3 decimals | Nearest, half-up at commitment |
| Length (mm) | 2 decimals | Nearest, half-up at commitment |
| Length (m) | 3 decimals | Nearest, half-up at commitment |
| Area (mm²) | 2 decimals | Nearest, half-up at commitment |
| Percentage (utilisation, yield, variance) | 2 decimals | Nearest, half-up at commitment |
| Time (hours, minutes) | 2 decimals | Nearest, half-up at commitment |
| Money | 2 decimals | Half-up; line totals rounded, then summed |

### What the calculation engine outputs

| Output | Type | Governed by |
|---|---|---|
| Pieces per sheet | integer | Z2, CLAR-087 V1/V36 |
| Sheets required | integer | Z2 |
| Blank area per piece | mm², 2 dp | Z9, V32 |
| Sheet area allocated | mm², 2 dp | Z9, V32 |
| Utilisation | %, 2 dp | Z8, V32 |
| Leftover dimensions | mm, 2 dp | Z1, V11 |
| Leftover weight | kg, 3 dp | Z1 |
| Kerf and trim | mm, 2 dp | Z10 |
| Scrap weight (physical) | kg, 3 dp | Z1, V28 |
| Proxy allowance (non-physical) | kg, 3 dp | Z1, V28 |

### Rounding worked example

A part fits 48 pieces per sheet and 100 pieces are required. Sheets required = ⌈100 ÷ 48⌉ = 3. The integer 3 comes from whole pieces per whole sheet, not from rounding 100 ÷ 48 = 2.08 sheets. A different part fits 60 per sheet and needs 100 pieces → 2 sheets. Neither figure is a rounded area ratio.

### Dependency and contradiction check

| Check | Result |
|---|---|
| CLAR-012 T4/T5 | **Consistent.** Scales follow the base UoM, which is immutable after use. |
| CLAR-087 V2 | **Consistent.** Z2 is the numerical expression of V2. |
| CLAR-087 V9 / W1 | **Consistent.** Consumption inherits the mass scale; derived figures are not re-rounded. |
| CLAR-087 V32 | **Consistent.** Z8 stores the utilisation definition fixed there. |
| CLAR-003 B10 | **Consistent.** Rounding at posting keeps ledger-derived balances exact. |
| CLAR-003 C | **Consistent.** Z5 protects reversals. |
| `AGENTS.md` §3 | **Compliant.** Decimal throughout; no floating point for stored quantities. |
| CLAR-027 | **Resolved, and no threshold exists.** Significance is consequence-based, so no percentage is computed and no scale is inherited (AA2). |
| CLAR-083 | **Open dependency.** Money scale fixed here; costing scope still open. |

**No approved decision is contradicted.**

### Known limitation

Stored precision is not measurement accuracy. A reading recorded to 2 decimals may have been measured to 0.5 mm. Instrument resolution and acceptance tolerance remain open under G8.

## CLAR-027 Override Significance and Second Approval (APPROVED 2026-12-01)

**Status:** `APPROVED`. Rules AA1–AA13 recorded. Option A — significance by consequence, with no threshold to configure.

### Decisions

| ID | Confirmed rule |
|---|---|
| AA1 | An override is **significant** when it does one of three things: **reduces** the calculated material requirement; **asserts a physical fact the system could not verify** (producibility where the geometric model rejects the part, or a yield for sheet dimensions the declaration was not made against); or **supplies a required input** when no calculation was possible. Any other override that changes the requirement upward, or is otherwise permitted, is **ordinary**. |
| AA2 | Significance is decided by consequence, not magnitude. There is **no percentage threshold, no configurable threshold and no fixed tolerance**. |
| AA3 | An **ordinary** override is performed by a holder of the material-estimate override permission, requires a mandatory reason, and is audited. It needs no second approval and is confirmed by the plan approval. |
| AA4 | A **significant** override requires the author's reason and attestation plus approval by a **different** authorised user before it takes effect. |
| AA5 | The Admin **may perform** an override (§6.4) but **may never approve** one. Business-approval authority is an explicit grant and is never inherited from system-administration privileges (B7, E6). |
| AA6 | An author may never approve their own override. Self-approval is never recorded as an approval, whatever roles the author holds. |
| AA7 | Where no second authorised approver exists, the **CLAR-003 R3 exception** applies unchanged: mandatory reason, prominent audit flag and independent review when available. No additional exception mechanism is introduced. The event is recorded as an exception, not as a normal approval. |
| AA8 | When a plan revision contains an override, the revision approval may also serve as the override's second approval, provided the approver is not the author, holds business-approval authority, and explicitly reviews and approves the override as part of the revision. Two separate approvals are never required for one authorised decision. |
| AA9 | Density, grade, thickness, material conversions and every other material-master property remain Admin responsibility (CLAR-012 T6). A Manager can neither supply nor override them. |
| AA10 | A downward override is **not** rejected merely because it falls below the calculated estimate. It proceeds through the significant path with a physical-producibility justification and a second approval. |
| AA11 | Approval never permits physically impossible production, incompatible material, unavailable inventory or invented material properties. An approval authorises a business decision; it does not create physical feasibility. |
| AA12 | The original calculation and the complete override history are always preserved. An override never modifies workflow configuration and never silently alters an approved record. |
| AA13 | Each override record contains: original calculated value; calculation or workflow version that produced it; revised value; unit and stored precision; mandatory reason; author; author timestamp; classification (ordinary or significant); approver and approval timestamp where applicable; attestation text where applicable; constraint-check results; R3 exception details where used; and the linked revision reference. |

### Significance test

Applied in order:

| Step | Question | Result |
|---|---|---|
| 1 | Does it reduce the material to be reserved or issued below the calculated figure? | Significant |
| 2 | Does it assert a physical fact the system could not verify — producibility (V31), or a yield for dimensions the declaration was not made against (C10)? | Significant |
| 3 | Does it supply a required input when no calculation was possible, so the plan rests on a number the system did not produce? | Significant |
| — | None of the above | Ordinary |

### Overrides governed by this record

| Override | Scope |
|---|---|
| Change a calculated material quantity (§6.4) | In scope |
| Supply an order-specific input the calculation needs (W12) | In scope |
| Assert producibility where the proxy rejects the part (V31) | In scope |
| Apply a declared yield to different sheet dimensions (C10) | In scope |
| Stock-line selection among suitable candidates (C20) | Not an override |
| Leftover reusable or scrap (V27) | CLAR-037 |
| Overproduction disposition (W11) | Deviation approval, CLAR-051 / CLAR-061.19 |
| Scrap reclassification | CLAR-037 |
| Stock adjustment | CLAR-033 |
| Schedule conflict | CLAR-066 |
| Workflow or calculation settings change (C3, C5, C23) | Configuration, Admin only |
| Plan revision after approval (B6) | CLAR-003 |

The remaining categories inherit the no-self-approval principle but not this threshold.

### Actors

| Action | Who | Basis |
|---|---|---|
| Perform an ordinary override | Holder of the material-estimate override permission | §6.4, §2.2 |
| Perform a significant override | Same, plus attestation | §6.4 |
| Approve a significant override | A different holder of business-approval authority for material allocation | §2.2, E6, B7, AA6 |
| Approve under the sole-approver condition | R3 exception path | AA7 |
| Change workflow or calculation settings | Admin only | C3, V34, CLAR-012 T6 |
| Change a material-master property | Admin only | AA9, CLAR-012 T6 |

### Must never be permitted by an override or its approval

| Forbidden | Rule |
|---|---|
| Physically impossible production | AA11, I10 |
| Incompatible material type, grade, form or thickness | AA11, I10, DR3 |
| Unavailable inventory, or silent substitution | AA11, I5, C20, W13 |
| Invented dimensions, yield, density or material properties | AA11, I10, V14 |
| A Manager supplying a material-master property | AA9, CLAR-012 T6 |
| Modification of the workflow or its calculation settings | AA12, C13, C5 |
| Silent change to an approved record | AA12, B5, §19.3 |
| A declaration applied to dimensions it was not made against, without the C10 path | C10, I11 |
| Breach of the precision or UoM rules | Z1–Z10 |

### Worked examples

| Scenario | Classification and path |
|---|---|
| 200 bowls, engine says 10 sheets, Manager sets 11 | Ordinary — reason recorded, 11 reserved |
| Same order, Manager sets 9 because the parts interlock | Significant — attestation plus second approval; accepted, because AA10 forbids automatic rejection |
| Part rejected by the bounding-rectangle proxy, Manager confirms producibility | Significant — V31 attestation, second approval |
| Blank dimension missing and the calculation blocked, Manager supplies it | Significant — the plan rests on an unverified number |
| Declared 60 per sheet against 1000×2000, applied to 1200×2000 for 72 | Significant — yield for undeclared dimensions |
| Manager enters a density figure | Refused — material-master property (AA9) |
| Manager reduces below what the sheet physically allows, with no justification | Refused — AA11; approval cannot create feasibility |
| Significant override inside a plan revision approved by another authorised Manager | One approval, not two (AA8) |

### Dependency and contradiction check

| Record | Result |
|---|---|
| **CLAR-003 B1** | Consistent. Reversals and corrections keep their compensating-entry requirement; an override is a recorded business decision, not a mutation. |
| **CLAR-003 B5** | Consistent. The frozen-at-approval fields still freeze; an override after approval is a revision, not an edit. |
| **CLAR-003 B6** | Consistent, and AA8 uses its approval as the single second signature. |
| **CLAR-003 B7** | Consistent and decisive. Admin privileges do not grant business approval; AA5 restates it for overrides. |
| **CLAR-003 R3** | Consistent and reused unchanged (AA7). No parallel exception mechanism. |
| **CLAR-003 R7** | Consistent. "Finalised" is unchanged; override history is append-only. |
| **CLAR-002 E6** | Consistent. Approval authority is an explicit grant, never inherited — the mechanism by which AA5 is enforced. |
| **CLAR-002 E7** | Consistent. A grant never bypasses separation of duties; AA6 enforces the author exclusion. |
| **CLAR-012 T3** | Consistent. Overrides act on the operation's material requirement, never on the material master. |
| **CLAR-012 T6** | Consistent, and AA9 makes the boundary explicit. |
| **CLAR-012 T4/T7** | Consistent. Density and thickness remain master data; the calculation uses actual lot values (W2). |
| **CLAR-024 C13** | Consistent. The override lives on the order, preserves the original, needs a reason, never edits the workflow, and now has a defined approval path. |
| **CLAR-024 C20** | Consistent. Stock selection is not an override. |
| **CLAR-024 C22** | Consistent. Repeated significant overrides signal a configuration defect to be fixed by Admin rather than patched per order. |
| **CLAR-025 I1** | Consistent. AA1's third step blocks any estimate resting on an invented value. |
| **CLAR-025 I9** | Consistent. Manager overrides are permitted only under these rules, with reason and the original preserved. |
| **CLAR-025 I10** | Consistent, and AA11 restates it for the approval step. |
| **CLAR-025 I11** | Consistent with step 2 of the significance test. |
| **CLAR-026 Z1/Z3** | Consistent. Revised values carry a unit and stored scale; no threshold exists to inherit one. |
| **CLAR-026 Z5** | Consistent. Corrections mirror the posted quantity; overrides never re-round an existing posted value. |
| **CLAR-087 V14** | Consistent. No yield is ever invented; a substituted input is significant. |
| **CLAR-087 V18** | Consistent. AA10 permits a justified downward override but AA11 keeps physical limits intact. |
| **CLAR-087 V31** | Consistent, now placed in the significant path with its attestation. |
| **CLAR-087 W12** | Consistent. Authorised order-specific input with a reason; Admin alone changes configured yields. |
| **CLAR-087 W13** | Consistent. A block is explained and alternatives offered; it is never lifted by an ordinary override. |
| **CLAR-061.8** | Consistent. Override supported; the original is preserved. |
| **§6.4 / §25.8** | Consistent. "Significant" is now defined and the record is a superset of §6.4's five fields. |
| **§2.2** | Consistent. Manager holds "Override calculated material requirements" and "Approve material allocation". |
| **§19.1 / §19.3** | Consistent. The record carries user, action, entity, previous and updated values, timestamp and reason, append-only. |
| **§6.5** | Consistent with AA12. Recalculation must not silently overwrite an approved override. |

### Accepted residual risks

| Risk | Consequence |
|---|---|
| Ordinary upward overrides are unapproved by design | Over-reservation is possible; it costs money but cannot stop production. Visible through the audit trail. |
| A single-Manager plant generates an R3 exception on every significant override | The control becomes a review activity rather than a gate; the exception report must actually be read. |
| AA10 lets an approved downward override go below the estimate | Accepted deliberately. Physical impossibility is still blocked by AA11, so the worst case is a plan that is feasible on the manager's judgement and wrong on the model's — recoverable through a revision or supplementary batch. |

### Open dependencies

| Record | Still open |
|---|---|
| CLAR-028 | Recalculation triggers, and confirmation that an approved override survives recalculation |
| CLAR-070 | Whether the override reason is mandatory free text for every override type |
| CLAR-033 | Stock-adjustment approval thresholds — related control, separate record |
| CLAR-037 | Reclassification window — inherits the no-self-approval principle only |
| CLAR-066 | Schedule conflict override — separate record |
| CLAR-083 | Costing treatment of an approved override |

**No approved decision is contradicted.**

## CLAR-087 Physical Material Utilisation (APPROVED 2026-12-01)

**Status:** `APPROVED`. Rules V1–V37 record the owner's decisions. U1–U9, W1–W14 and X1–X10 are resolved.

### Why this record exists

§6.3 states that "dimensions alone should not be assumed sufficient for every manufacturing calculation" and lists cutting patterns, nesting efficiency, kerf, material thickness, manufacturing tolerances and actual leftover dimensions as inputs. §6.2's 1.67-sheet arithmetic is illustrative only. Material requirements are physical resources, not numbers to be rounded.

### Owner decisions — calculation model

| ID | Confirmed rule |
|---|---|
| V1 | Rectangular sheet-metal parts are calculated geometrically from actual sheet dimensions, part dimensions, kerf and edge trim. Non-rectangular parts use a configured yield **or an enclosing proxy shape (V16–V23)**. No nesting optimisation in v1. |
| V2 | Finished-product quantities are always whole numbers. A fractional theoretical sheet requirement is never rounded into a purchase, reservation or issue quantity. |
| V3 | Yield is keyed on workflow version + material + sheet size (product identity is implied by the workflow, §4.1). An approved order preserves the calculation assumptions and material version it used. |
| V4 | The material master holds standard dimensions. Inventory holds the actual dimensions of available sheets. The Manager selects the material for an order, and the calculation uses the selected material's actual dimensions. |
| V5 | Reusable leftovers may be selected for future production under the manual byproduct selection rule (CLAR-035). |
| V6 | There is no automatic surplus production. The target is the approved order quantity. Actual output above that quantity is recorded as an overproduction deviation for Manager disposition. |
| V7 | Kerf and unusable edge trim are scrap. Reusable leftovers are separate reusable material stock, recorded with actual dimensions and weight. Identical leftovers may be grouped; differently sized leftovers remain distinguishable. Scrap fragments are not individually tracked. |
| V8 | v1 coverage: rectangular sheet-metal parts geometric; non-rectangular parts configured yield **or proxy-shape geometry**; other processes configured yield or manually maintained calculation inputs until their specific rules are defined. 90-degree rotation is allowed where material and product requirements permit. No nesting optimiser. |
| V9 | Consumption = material issued − reusable material returned to stock. Scrap is recorded separately. Costing uses actual consumption including unavoidable manufacturing waste, never finished-product weight alone. |
| V10 | The calculation must never assert that a part fits a sheet without validating the applicable dimensions and manufacturing constraints. |
| V11 | Actual leftover dimensions are preserved for use in future production. |
| V12 | A theoretical yield is not the same as actual production output. |
| V13 | Planned and actual material quantities are preserved separately. |
| V14 | When required manufacturing information is unavailable, the system requests clarification or an authorised input. It never invents a yield. |
| V15 | No CAD integration, nesting optimisation or manufacturing simulation is introduced. |

### Owner decisions — proxy shapes

| ID | Confirmed rule |
|---|---|
| V16 | The system may represent a complex part by a simpler enclosing proxy shape when calculating material utilisation. A circular disk may be represented by a square whose side equals the circle's diameter. |
| V17 | The calculation model need not reproduce the exact geometry of the finished component. |
| V18 | The proxy shape must conservatively represent the material required. It must never overestimate the number of producible parts. |
| V19 | Actual finished component dimensions and shape remain separate from the proxy dimensions. |
| V20 | Material remaining between the proxy boundary and the actual component is accounted for as cutting waste where applicable. Whether that waste is physical is fixed per cutting operation by V28. |
| V21 | Different products and manufacturing processes may use different calculation approaches. |
| V22 | No full geometric nesting or optimisation engine is introduced in v1 (consistent with V15). |
| V23 | Where the appropriate calculation method is unclear, the system asks for clarification rather than assuming. |

### Owner decisions — safeguards

| ID | Confirmed rule |
|---|---|
| V24 | Material is never silently substituted after plan approval. |
| V25 | Actual dimensions and material genealogy are preserved. |
| V26 | Minimum leftover size configuration and complex leftover classification algorithms are not introduced. |
| V27 | The classification interface stays simple; the Manager decides leftover versus scrap per leftover. |

### Owner decisions — proxy refinements

| ID | Confirmed rule |
|---|---|
| V28 | The cutting operation carries a `proxy_difference_physically_removed` setting. Admin maintains it and it is versioned with the workflow. Yes → the proxy difference is recorded as scrap. No → it is a planning and costing allowance only: never recorded as physical scrap and never deducted from inventory. Managers are not asked to make this decision per order. |
| V29 | Actual cut blank dimensions belong to the cutting operation and are stored separately from the finished product dimensions. |
| V30 | Remnants with internal cut-outs are never treated as solid rectangular stock for geometric yield. They are used through a configured yield or an authorised manual quantity. |
| V31 | A Manager may override a conservative proxy-based rejection only with a mandatory reason and an explicit confirmation that the part is physically producible. The override never bypasses actual material or dimensional constraints. |
| V32 | Utilisation = actual cut blank area ÷ sheet area allocated to the operation. Circular blanks use the circular area, never the enclosing square. The proxy difference is reported separately as a planning and costing allowance. Kerf and trim remain separately identifiable. |
| V33 | A proxy configuration that does not fully enclose the actual blank is rejected. Admin maintains the versioned configuration. |
| V34 | Admin selects the calculation method per workflow operation. A Manager may supply an order-specific override with a mandatory reason. |
| V35 | Scrap records carry a source field distinguishing kerf, trim, proxy difference and other scrap, consistent with CLAR-036. A non-physical proxy allowance is never classified as scrap. |
| V36 | The v1 proxy is the axis-aligned bounding rectangle of the blank. No shape library, shape authoring or nesting optimiser is introduced. |
| V37 | Proxy variance alone never triggers a production deviation. Deviations arise only from actual production or material-consumption differences. |

### Resolution of the U1–U9 inventory

| ID | Missing rule | Resolution |
|---|---|---|
| U1 | Yield source and granularity | V3 — product + material + sheet size |
| U2 | Calculation method | V1, V16–V21 — geometry, proxy or configured yield |
| U3 | Which sheet is used | V4 — actual dimensions of the selected available material |
| U4 | Whole-number semantics | V2 — integer by derivation, never by rounding a fraction |
| U5 | Surplus output | V6 — overproduction deviation, no automatic surplus |
| U6 | Waste split | V7, V20, V28 — kerf/trim scrap; leftovers recorded; proxy difference per the operation flag |
| U7 | Process coverage | V8 — geometry only for sheet-metal parts in v1 |
| U8 | Orientation | V8, W14 — 90-degree rotation permitted unless restricted |
| U9 | Consumption basis | V9, W1 — issued minus returned; scrap separate |

### Resolution of W1–W14

| ID | Gap | Owner decision |
|---|---|---|
| W1 | Consumption derived versus posted | **Accepted.** Issue, return and scrap are the only quantity movements. Consumption is a derived record linked to them. |
| W2 | Conversion factor granularity | **Approved.** T4/T7 wording amended: the master keeps nominal properties and standard conversion information; the specific sheet calculation uses actual dimensions and properties. |
| W3 | Where actual sheet dimensions live | **Accepted.** On the stock receipt line, becoming part of the lot where CLAR-030 applies. |
| W4 | Reservation granularity | **Accepted.** Reserve the specific stock lines used in the approved plan. If unavailable, recalculation and re-approval are required. |
| W5 | Kerf ownership | **Accepted.** Kerf belongs to the cutting operation in the workflow version, with material/thickness defaults maintained by Admin. |
| W6 | Leftover granularity and minimum size | **Amended.** No universal minimum. Actual dimensions are recorded and the Manager decides reusable versus scrap per leftover. Reusable leftovers become available for future production. Scrap is recorded separately. |
| W7 | Recursive leftovers | **Accepted.** Reusable leftovers may be cut again; parent–child traceability is preserved. |
| W8 | Definition of identical | **Accepted.** Group only when material version, grade, thickness and exact dimensions match. |
| W9 | Scrap quantity basis | **Accepted.** Theoretical scrap from kerf and trim; the Manager may correct it with a mandatory reason. |
| W10 | Reclassification of kerf | **Accepted.** Kerf is permanently scrap and cannot be reclassified as reusable. |
| W11 | Overproduction disposition | **Accepted.** Manager chooses finished goods, scrap or WIP; the decision is recorded against the deviation. |
| W12 | Authorised input | **Accepted.** Manager may supply order-specific inputs as overrides with a reason. Admin alone changes configured yields. |
| W13 | Part does not fit | **Accepted.** Block, explain why, show suitable available alternatives, Manager selects. |
| W14 | Rotation permission | **Refined.** Rotation is permitted by default. Product requirements define the default; material grain or finish restrictions may override it. |

### Resolution of X1–X10

| ID | Gap | Resolution |
|---|---|---|
| X1 | Proxy waste physical or allowance | V28 — per-operation flag, Admin-maintained, versioned |
| X2 | Cut blank layer | V29 — blank dimensions on the cutting operation |
| X3 | Remnants with cut-outs | V30 — no geometric yield; configured yield or manual quantity |
| X4 | Proxy rejects a part that fits | V31 — override with reason and producibility confirmation |
| X5 | Utilisation definition | V32 — actual blank area ÷ allocated sheet area; circular area for disks |
| X6 | Proxy enclosure unenforced | V33 — reject non-enclosing configuration |
| X7 | Method ownership | V34 — Admin per product + operation; Manager override |
| X8 | Scrap source invisible | V35 — source field; allowance never scrap |
| X9 | Proxy library needed | V36 — bounding rectangle only |
| X10 | Proxy variance as deviation | V37 — never a deviation |

### Final contradiction check

| Check | Result |
|---|---|
| CLAR-012 T2/T4/T7 | **Consistent.** W2 amendment recorded. Blank dimensions are operation data, not material attributes. |
| CLAR-012 T6 | **Consistent.** Admin maintains the proxy flag, enclosure validation and method selection, matching T6 authority. |
| CLAR-026 | **Finalised above.** Outputs and scales match Z1–Z10. |
| CLAR-035 | **Consistent, and it supersedes the earlier "B for v1" recommendation.** Leftovers are reusable stock with actual dimensions, manually selected, and used as calculation input. |
| CLAR-036 | **Consistent.** V35 adds the source field without pre-empting the category taxonomy. |
| CLAR-037 | **Consistent.** W10 keeps kerf permanent; a physically removed proxy difference is likewise not reclassifiable; a non-physical allowance is not a classification at all. |
| CLAR-061.7 / .8 / .12 | **Consistent.** Calculation remains automatic, overrides preserve the original, and the only quantity movements remain issue, return and scrap. |
| CLAR-003 B10 | **Consistent.** The allowance never touches balances; balances stay ledger-derived. |
| §6.2 / §6.3 / §6.4 / §7.5 / §8 / §13.3 | **Consistent**, with the §7.5 consumption clarification already recorded as a change-proposal candidate. |

**No approved decision is contradicted.**

### Dependencies

| Record | Relationship |
|---|---|
| CLAR-012 T1–T11 | Material identity and units. T4/T7 amended by W2. |
| CLAR-024 | Calculation method configuration — settings live in the workflow operation; two types (sheet material requirement with geometric or declared mode, and quantity per unit). There is no shared formula library. |
| CLAR-025 | Mandatory inputs; W12 and W13 define the failure paths. |
| CLAR-027 | Override significance and second approval; V31 now sits in the significant path (AA4). |
| CLAR-026 | Precision of the outputs: pieces (integer), sheets (integer), leftover mm, weight kg, utilisation %. |
| CLAR-028 | Recalculation and re-approval when reservations cannot be honoured (W4). |
| CLAR-029 / CLAR-030 | Stock locations and lots (W3). |
| CLAR-034 | Surplus pieces and WIP/FG balances (W11). |
| CLAR-035 | Manual byproduct selection, recursive leftovers, cut-out remnants (W6, W7, X3). |
| CLAR-036 / CLAR-037 | Scrap taxonomy and reclassification boundary (W9, W10, X8). |
| CLAR-061.7 / .8 | Calculation is automatic; overrides preserve the original (W12). |
| CLAR-083 | Costing uses consumption (V9, W1) and the proxy allowance (X1, X5). |
| §6.3 / §6.4 / §7.5 / §8 / §13.3 | Configurable formulas, override history, transaction types, scrap classification, deviations. |

## Answer Log

Responses are recorded here, then reflected in the record's Status column.
Statuses progress `OPEN` → `ANSWERED` → `APPROVED` (or `DEFERRED`).

| Clarification ID | Date | User Response | Final Approved Decision | Status |
|---|---|---|---|---|
| CLAR-061.P1 | 2026-12-01 | Confirmed as presented | Operator profiles maintained; other employee-profile categories deferred | APPROVED |
| CLAR-061.P2 | 2026-12-01 | Kept open — subject of the approval unknown | — | OPEN |
| CLAR-061.P3 | 2026-12-01 | Confirmed as presented | Only operator profiles exist in the system | APPROVED |
| CLAR-061.P4 | 2026-12-01 | Kept open — subject of the Admin decision unknown | — | OPEN |
| CLAR-061.P5 | 2026-12-01 | Confirmed as presented | Web application now; PWA in a future phase | APPROVED |
| CLAR-061.P6 | 2026-12-01 | Confirmed as presented | Gantt chart and comprehensive production monitoring required | APPROVED |
| CLAR-061.P7 | 2026-12-01 | Confirmed as presented | Rework is a separate manufacturing cycle | APPROVED |
| CLAR-061.P8 | 2026-12-01 | Partially confirmed: configuration may be editable by Admin, but historical production, inventory and execution records must not be silently overwritten; exact boundary via CLAR-003 | Admin-editable configuration approved; historical-record boundary deferred to CLAR-003 | ANSWERED |
| CLAR-061.P9 | 2026-12-01 | Kept open — editable object unknown | — | OPEN |
| CLAR-061.1 | 2026-12-01 | A — Product-first | Product-first approach confirmed; aligns with §25 #1 | APPROVED |
| CLAR-061.2 | 2026-12-01 | C — Multiple workflows, selectable per order | Multiple workflows per product, selectable per production order; aligns with §25 #2 | APPROVED |
| CLAR-061.3 | 2026-12-01 | B — Versioned, orders pinned | Workflow versioning with orders pinned to their version; aligns with §25 #3 | APPROVED |
| CLAR-061.4 | 2026-12-01 | C — Sequential, dependency-enforced | Sequential operations with dependency-enforced starts; aligns with §25 #4 | APPROVED |
| CLAR-061.5 | 2026-12-01 | C — Parallel branches with join synchronisation | Parallel operations with join synchronisation; aligns with §25 #5 | APPROVED |
| CLAR-061.6 | 2026-12-01 | C — Directed acyclic graph | Workflows represented as a DAG; aligns with §25 #6 | APPROVED |
| CLAR-061.7 | 2026-12-01 | A — Fully automatic material calculation | Material requirements calculated automatically; aligns with §25 #7 | APPROVED |
| CLAR-061.8 | 2026-12-01 | C — Manager and Admin may override; preserve original calculation, user, timestamp and reason | Override permitted for Manager and Admin with full override record preserved; aligns with §25 #8 | APPROVED |
| CLAR-061.9 | 2026-12-01 | B — Recommend resources; Manager makes final assignments | Recommendations are advisory; Manager assigns; aligns with §25 #9 | APPROVED |
| CLAR-061.10 | 2026-12-01 | C — Manager explicitly approves the resource plan | Manager approval is a required gate before scheduling/production; aligns with §25 #10 | APPROVED |
| CLAR-061.11 | 2026-12-01 | C — Reserve raw materials at plan approval | Reservation occurs on plan approval, reducing available stock; aligns with §25 #11 | APPROVED |
| CLAR-061.12 | 2026-12-01 | A — Every inventory movement creates a permanent transaction record, all ten types | Permanent transaction history for every movement; aligns with §25 #12 | APPROVED |
| CLAR-061.13 | 2026-12-01 | C — Track reusable byproducts as a separate inventory category; automatic reuse in planning deferred | Separate reusable byproduct stock; automatic reuse deferred pending compatibility and nesting rules | APPROVED |
| CLAR-061.14 | 2026-12-01 | A — Track scrap separately from reusable byproducts, with distinct inventory treatment | Scrap and byproduct are separate categories with distinct inventory effects; aligns with §25 #14 | APPROVED |
| CLAR-061.15 | 2026-12-01 | A — Complete machine master covering status, capabilities, maintenance history and utilisation | Full machine master required; aligns with §25 #15 | APPROVED |
| CLAR-061.16 | 2026-12-01 | A — Full operator profiles including skills, qualifications, experience, status, department and wage structure | Full operator master data confirmed; aligns with §25 #16/#17 | APPROVED |
| CLAR-061.17 | 2026-12-01 | A — Assigned tasks only, with the information necessary to execute them | Operator access limited to assigned tasks; aligns with §25 #20 | APPROVED |
| CLAR-061.18 | 2026-12-01 | A — Store planned and actual separately; never overwrite the original plan | Planned and actual stored separately; plan immutable; aligns with §25 #21 | APPROVED |
| CLAR-061.19 | 2026-12-01 | C — Record, notify, support approval/rejection, update inventory and scheduling; no automatic block | Managed deviation workflow without automatic production blocking; aligns with §25 #22 | APPROVED |
| CLAR-061.20 | 2026-12-01 | A — Supplementary batches linked to the original production order | Linked supplementary batches for shortfalls; aligns with §25 #23 | APPROVED |
| CLAR-061.21 | 2026-12-01 | B — Partial production permitted; continuation requires an explicit recorded Manager decision | Partial production allowed with a recorded Manager decision; aligns with §25 #24 | APPROVED |
| CLAR-061.22 | 2026-12-01 | B — Manager decides continuation, holding, supplementary batches or batch merging | Manager holds shortfall-handling authority; aligns with §25 #25 | APPROVED |
| CLAR-061.23 | 2026-12-01 | A — Centralised audit trail for all twelve categories in §19.3 | Centralised audit trail required for all twelve sensitive-action categories; aligns with §25 #28 | APPROVED |
| CLAR-061.24 | 2026-12-01 | A — Integrate configurable quality checks into every operation | Quality checks integrated into every operation, content configurable; aligns with §25 #30 | APPROVED |
| CLAR-061.25 | 2026-12-01 | A — Quality approval required before finished-goods receipt | Mandatory quality gate before finished-goods inventory | APPROVED |
| CLAR-003 | 2026-12-01 | Option C — immutable ledger with compensating corrections. Seven governing decisions recorded: (1) configuration/master data editable with version history; (2) transactional/historical records immutable, corrected only by linked compensating entries; (3) approved plan preserved as an immutable snapshot, later changes create an approved revision; (4) reports show latest valid state by default with full history accessible; (5) reason mandatory for every historical correction; (6) audit trail append-only, Admin cannot edit or delete; (7) corrections record initiator, approver, timestamp, reason, original reference and correction reference. No editable historical annotation fields. | Immutable ledger with compensating corrections; boundary items B1–B10 must be resolved before final approval | ANSWERED |
| CLAR-003 (boundary) | 2026-12-01 | B1–B10 confirmed; B5 clarified (frozen commitments; due date/priority audited scheduling updates; customer-ownership change requires revision); B7 clarified (Admin-created orders still need Manager approval; creator cannot self-approve). S1–S6 confirmed. Residual R1–R8 identified for resolution. | Option C plus B1–B10 and S1–S6 confirmed; final approval pending R1–R8 | ANSWERED |
| CLAR-003 (approved) | 2026-12-01 | Approved Option C; confirmed R1–R8 with refinements — R2 adds an audited emergency resource-reassignment procedure for breakdowns; R3 adds a configured single-approver exception with mandatory reason, prominent audit flag and later independent review; R6 adds a secure administrative recovery procedure for loss of the last Admin | CLAR-003 APPROVED: immutable ledger with compensating corrections; B1–B10, S1–S6 and R1–R8 confirmed | APPROVED |
| CLAR-001 | 2026-12-01 | Option B — three built-in roles plus custom roles from a shared permission set. Multiple roles per user allowed (union). Built-in roles non-deletable. System administration reserved to Admin. Operator keeps a protected baseline. Custom roles may hold business approval capabilities including plan approval. At least one active role retains plan approval. Separation of duties per user. Role and permission changes versioned and audited. | CLAR-001 APPROVED: Option B role model with rules D1–D8; gaps G1–G3 open | APPROVED |
| CLAR-001 (gaps) | 2026-12-01 | G1 approved — active-user check on every change. G2 approved — custom roles deactivated once assigned. G3 approved — field-level visibility deferred to CLAR-005. Admin-approval interpretation confirmed. | G1 and G2 resolved; G3 deferred to CLAR-005 | APPROVED |
| CLAR-002 | 2026-12-01 | Option B — module and action permissions. Fixed business scoping only; grants only with union of roles; default templates for five roles; system-administration grants need a second approver, reason and audit; business-approval grants need explicit grant, reason and audit. | CLAR-002 APPROVED: module + action permissions with rules E1–E7; gap G4 open | APPROVED |
| CLAR-002 (G4) | 2026-12-01 | Approved the R3-style single-Admin exception: mandatory reason, prominent audit flag and independent review when another authorised Admin becomes available. Two active Admins are not required. | G4 resolved: single-Admin exception approved | APPROVED |
| CLAR-004 | 2026-12-01 | Option B — hard delete only if never referenced by any business record. Audit entries are not references and keep denormalised snapshots. Deletion needs a reason and audit entry. Archived records hidden from selection lists but visible in history. Pseudonymise personal data where legally permitted; statutory retention overrides deletion. | CLAR-004 APPROVED: rules F1–F8 recorded; legal confirmation item F-R1 open | APPROVED |
| CLAR-005 | 2026-12-01 | Option B — field-level visibility. Manager sees all except wage and home address. Wage visibility reserved exclusively to the built-in Admin role; custom roles cannot receive it. Every wage view and export is audited. No operator profile screen in v1. Derived labour cost may be shown to Managers if costing is approved. | CLAR-005 APPROVED: rules H1–H8 recorded; G3 and G5 closed | APPROVED |
| CLAR-006 | 2026-12-01 | Revised: username/password only, no MFA, no SSO, no external identity provider. Admin creates accounts, assigns initial passwords, resets on request and deactivates on departure. Individual accounts only. Argon2id, login rate limiting, temporary lockout, 30-minute idle / 8-hour absolute sessions. Audit creation, resets, failed logins, lockouts and deactivation. | CLAR-006 APPROVED: rules J1–J9 recorded; G6 withdrawn; G7 open | APPROVED |
| CLAR-006 (G7) | 2026-12-01 | Confirmed: force password change on first login and after every Admin reset; mark accounts as requiring change; audit every reset; Admin must not use another employee's account for operational actions. | G7 closed with rules P1–P5; residual risk accepted | CLOSED |
| CLAR-007 | 2026-12-01 | Option A — Admin creates the account and links it to an operator profile. Operator accounts 1:1 with profiles; Admin/Manager need no profile unless they operate. Profiles may precede accounts but cannot be assigned work. Immediate deactivation with flagged reassignment. Rehire reactivates the same identity. Role changes never duplicate accounts. Never delete accounts or profiles with history. | CLAR-007 APPROVED: rules K1–K10 recorded; G7 closed | APPROVED |
| CLAR-008 | 2026-12-01 | Option A simplified: JPEG/PNG/WebP and PDF only; 10 MB images, 25 MB PDF; basic type and size validation; private storage served through the authenticated app; no signed URLs, no virus scanning, no EXIF stripping; unattached uploads cleaned after 24 hours; retention per B8 and CLAR-004; drawing uploads and downloads audited. | CLAR-008 APPROVED: rules L1–L9 recorded; accepted risks noted | APPROVED |
| CLAR-009 (retention) | 2026-12-01 | Default retention indefinite; Admin may change the period in system settings with a mandatory reason and immutable audit entry; automatic purge of records beyond the period; no manual per-record deletion; statutory compliance; setting and effective date visible to Admin; policy-change history never purged. Recorded as a controlled exception to CLAR-003 decision 6. | Retention policy M1–M9 recorded; read access pending | ANSWERED |
| CLAR-009 (read access) | 2026-12-01 | Option B — Admin views all; Manager views operational audit for own orders only; operators have none. Export Admin-only and audited. Manager-visible entries respect field-level visibility. Routine viewing not audited; exports audited. | CLAR-009 APPROVED: read access N1–N7 and retention M1–M9 | APPROVED |
| CLAR-012 | 2026-12-01 | Option A with UoM model 1 — one shared material master referenced by products, operations and inventory; product primary material plus operation-level additional requirements; one base UoM per material with material-specific conversions; base UoM immutable after first business use; Admin alone maintains material properties and conversions; weight derived from density, dimensions and thickness where possible with Admin review of the resulting values; no global UoM module; versioning per CLAR-003. | CLAR-012 APPROVED: rules T1–T11 recorded | APPROVED |
| CLAR-026 (scope) | 2026-12-01 | Owner rejected the proposed rounding rules: material requirements are physical resources, not numerical quantities. A theoretical 1.65 sheets must not become 2 sheets; actual cutting yield must be derived from dimensions, thickness and process. Finished products are whole numbers; weight and other divisible measures may be decimal. CLAR-026 to remain precision-only; utilisation raised separately. | Scope narrowed to numerical precision; physical utilisation, cutting yield and waste moved to CLAR-087; CLAR-026 not finalised | ANSWERED |
| CLAR-087 | 2026-12-01 | Q1 = B with A fallback; Q2 = product + material + sheet size; Q3 = actual available material dimensions selected by the Manager; Q4 = no automatic surplus, overproduction becomes a deviation; Q5 = kerf/trim scrap, leftovers recorded with dimensions and weight, groupable; Q6 = rectangular geometry only in v1, 90-degree rotation permitted, no optimiser; Q7 = consumption = issued − returned, scrap separate, costing uses actual consumption. Plus requirements on validation, leftover dimensions, planned vs actual, authorised inputs and no CAD/nesting/simulation. | CLAR-087 ANSWERED: rules V1–V15 recorded; U1–U9 resolved; W1–W14 subsequently resolved; proxy rules V16–V27 added | ANSWERED |
| CLAR-087 (W1–W14) | 2026-12-01 | W1–W5 accepted; W6 amended (no universal minimum, Manager classifies each leftover); W7–W13 accepted; W14 refined (rotation permitted by default, product default, material grain/finish override). Safeguards added: no silent material substitution after approval, preserve actual dimensions and genealogy, no nesting optimisation, no minimum-size configuration. | W1–W14 resolved; V24–V27 recorded | ANSWERED |
| CLAR-087 (proxy shapes) | 2026-12-01 | Proxy shapes permitted for complex parts: a simpler enclosing shape may replace exact geometry, must be conservative and must never overestimate producible parts; actual and proxy dimensions stay separate; proxy waste accounted for appropriately; no nesting engine; ask when the method is unclear. | Proxy rules V16–V27 recorded; interpretation gaps X1–X10 opened | ANSWERED |
| CLAR-087 (X1–X10) | 2026-12-01 | X1 accepted with per-operation `proxy_difference_physically_removed` flag (Admin, versioned; yes = scrap, no = allowance only); X2 blank dimensions on the cutting operation; X3 cut-out remnants excluded from geometric yield; X4 override with reason and producibility confirmation; X5 utilisation = actual blank area ÷ allocated sheet area, circular area for disks, allowance reported separately; X6 reject non-enclosing proxies; X7 Admin selects method, Manager override; X8 scrap source field, allowance never scrap; X9 bounding rectangle only; X10 proxy variance never a deviation. | CLAR-087 APPROVED: rules V28–V37 recorded; X1–X10 resolved | APPROVED |
| CLAR-024 | 2026-12-01 | Revised scope: predefined typed methods only, configured inside the workflow operation, authored by Admin as part of workflow configuration, copy-from supported, no shared library. Changes create a new workflow version; approved orders retain their configuration. Sheet layout and configured yield retained; a simple quantity-per-unit factor covers other processes. The system estimates requirements; actual consumption stays with inventory movements. | CLAR-024 ANSWERED: decisions C1–C8 recorded; type-set and detail questions Q1–Q6 open | ANSWERED |
| CLAR-024 (final) | 2026-12-01 | Q1–Q6 accepted: two calculation types; declared yield tied to its sheet size with override or new version; kerf/trim stored in the operation with authoring defaults only; per-operation and copy-all copying; overrides on the order preserving the original; "Not calculated" for declared-yield utilisation. Inventory-driven flow: lookup by type, grade and thickness, actual dimensions used, per-sheet estimates, ranked advisory options, user selection with no automatic substitution, explicit explanation when no stock suits. Versioning per C23. | CLAR-024 APPROVED: decisions C1–C23 recorded; V3/V34 amended | APPROVED |
| CLAR-025 | 2026-12-01 | Option A accepted: minimum required input set per method, explicit block naming the missing input. Candidate-stock evaluation and final selected-stock calculation treated as two stages so that requiring a selected stock line never prevents comparison. Density optional for count and utilisation, weight "Not calculated", costing blocked. §6.1 mapping confirmed. Draft orders allowed; plan approval blocked. Missing-input paths: Admin corrects config, Manager overrides with reason where permitted, never inventing values. DR1–DR3 confirmed. | CLAR-025 APPROVED: rules I1–I11 recorded | APPROVED |
| CLAR-027 | 2026-12-01 | Option A accepted. Significance by consequence: reduction of the calculated requirement, assertion of an unverifiable physical fact, or substitution of a required input — otherwise ordinary. No percentage, configurable threshold or one-unit tolerance. Admin may perform but never approve; approval is an explicit grant, never inherited; authors never approve their own. Single-approver cases reuse R3 unchanged. A plan revision approval may serve as the second approval when the approver is not the author, holds the authority and explicitly approves the override. Material-master properties stay with Admin. A downward override is not rejected merely for falling below the estimate, but approval can never create physical impossibility, incompatible material, unavailable inventory or invented properties. Original calculation and full history preserved; workflow configuration never modified. | CLAR-027 APPROVED: rules AA1–AA13 recorded | APPROVED |
| CLAR-026 | 2026-12-01 | Finalised: per-UoM stored scale; integer pieces and sheets by derivation, never by rounding a fraction; divisible measures rounded once at commitment, half-up; no double rounding; reversals mirror the original quantity; money 2 dp; utilisation 2 dp from actual blank area; areas mm² 2 dp; kerf/trim mm 2 dp. | CLAR-026 APPROVED: rules Z1–Z10 recorded | APPROVED |
| CLAR-035 | 2026-12-01 | Byproduct reuse settled by CLAR-087: separate reusable stock with actual dimensions, manually selected by the Manager and used as calculation input; automatic selection remains out of scope. | CLAR-035 ANSWERED — resolved by CLAR-087 V5/W6–W8/X3 | ANSWERED |

**Constraint recorded against CLAR-003 (from CLAR-061.P8):** the Admin may edit
production configuration, but historical production, inventory and execution records
must not be silently overwritten. The precise boundary between editable configuration
and immutable history remains open under CLAR-003.

**Constraints recorded from Group 2 (CLAR-061.7–.10):**

- Against **CLAR-024 / CLAR-025**: calculation is automatic (CLAR-061.7). Both records
  are now approved: the method-configuration mechanism is settled by C1–C23 and the
  mandatory input set by I1–I11.
- Against **CLAR-027**: an override record must contain the original calculation, the
  user, the timestamp and the reason — all required by AA13. The "significant
  adjustment" threshold is settled by AA1–AA2 and the approval rule by AA4–AA8.
- Against **CLAR-019**: manager approval of the resource plan is a confirmed gate; where
  it sits in the order lifecycle remains open.

**Constraints recorded from Group 3 (CLAR-061.11–.15), with dependencies left OPEN:**

- Against **CLAR-023**: reservation is released on cancellation — the release rule itself
  remains open.
- Against **CLAR-029 / CLAR-031 / CLAR-032**: the warehouse model, additional inventory
  states (quarantine, rejected) and the return-verification procedure remain open.
- Against **CLAR-030**: material lot traceability remains open. A permanent transaction
  history is a precondition for lot traceability, not a substitute for it.
- Against **CLAR-033**: stock-adjustment approval authority remains open.
- Against **CLAR-035**: automatic byproduct reuse in planning is **explicitly deferred**
  by the owner pending compatibility and nesting rules. Manual selection remains the
  v1 behaviour.
- Against **CLAR-036 / CLAR-037 / CLAR-038**: scrap taxonomy, reclassification rules and
  scrap/byproduct valuation remain open.
- Against **CLAR-039 / CLAR-040 / CLAR-041**: machine status semantics, capacity units
  and maintenance scope remain open.

**Constraints recorded from Group 4 (CLAR-061.16–.20), with dependencies left OPEN:**

- Against **CLAR-042 / CLAR-043**: full operator profiles include a wage structure, but
  whether the system computes earnings, and whether attendance or shifts are in scope,
  both remain open.
- Against **CLAR-005 / CLAR-007**: the wage and PII visibility rules, and operator account
  provisioning and deactivation, remain open.
- Against **CLAR-052**: the consequence of rejecting a deviation remains open; the
  owner has confirmed that rejection must not automatically block production.
- Against **CLAR-080**: deviation notification is confirmed as required, but channels
  and recipients remain open.
- Against **CLAR-053 / CLAR-054 / CLAR-055 / CLAR-056**: batch statuses, minimum batch
  size and rounding, merge genealogy, and yield propagation between operations remain
  open.

**Constraints recorded from Group 5 (CLAR-061.21–.25), with dependencies left OPEN:**

- Against **CLAR-052**: deviation rejection consequences remain open. The Group 4 decision
  that deviations must not auto-block production does not define what rejection does.
- Against **CLAR-053 / CLAR-054 / CLAR-055 / CLAR-056**: batch status set, minimum batch
  size and rounding, merge genealogy and yield propagation remain open. Approving
  supplementary batches and partial production confirms the *policy*, not these rules.
- Against **CLAR-049 / CLAR-050 / CLAR-051**: the inspection result model, gate
  configuration and rejected-unit routing remain open.
- Against **CLAR-058 / CLAR-059 / CLAR-060**: the defective-unit holding state, rework
  material calculation and rework limits remain open.
- Against **CLAR-009 / CLAR-070 / CLAR-071**: audit access, retention, mandatory-reason
  scope and immutability enforcement remain open.
- Against **CLAR-003**: the audit decision reinforces, but does not resolve, the
  admin-edit versus immutable-history boundary.

**Note:** these confirmations record decisions already documented in §25 of the PRD.
They create no new requirement and required no PRD change.

## Register Template

| Field | Details |
|---|---|
| Clarification ID | CLAR-001 |
| Requirement IDs | |
| Module | |
| Original Requirement | |
| Identified Gap | |
| Why Clarification Is Needed | |
| Available Options | |
| Agent Recommendation | |
| User Response | |
| Final Approved Decision | |
| Status | OPEN |
| Date | |
