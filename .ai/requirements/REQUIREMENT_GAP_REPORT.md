# Requirement Gap Report — Niranjan Auto ERP

**Project:** Niranjan Auto Manufacturing Management & CRM System

**Analysed document:** `Project_PRD.1.1.md` (Version 1.1, Last Updated 30 November 2026,
Status: *Requirements Gathering – Business Decisions Partially Finalized*)

**Analysis date:** 2026-12-01

**Analysis type:** Read-only requirement gap analysis. No PRD content was modified.

**Authoritative PRD status:** Unchanged. This report is an analysis artefact, not a
requirement change.

**Companion document:** `.ai/requirements/CLARIFICATION_REGISTER.md`

---

## 0. Executive Summary

The PRD is a strong *scope* document and a weak *specification* document.

- **Coverage of intent is high.** All 17 modules named in §1.1 have at least one
  substantive section. The document defines the right entities (product, workflow,
  order, resource, batch) and the right architectural principles (§24).
- **Coverage of behaviour is low.** There are **no acceptance criteria** anywhere,
  **no status-transition rules**, **no numbering schemes**, **no permission matrix**,
  and **no non-functional requirements** except the platform statement in §22.
- **One confirmed-decision list exists (§25, 38 items)** and is usable as the
  authoritative confirmation baseline. It confirms *scope*, not *rules*.
- **One answer register (§26) is unusable as written.** It records 34 answers as
  bare letters (`A`, `B`, `C`, `D`) with no question text or option text. The PRD
  itself concedes this at line 1682. These answers cannot be treated as requirements.
- **The PRD lists 10 of its own open areas (§27).** This analysis independently
  found those 10 plus additional gaps the PRD does not acknowledge, notably:
  batch/material lot traceability, yield propagation between operations, defective-unit
  holding location, finished-goods model, metric formulas, unit-of-measure conversion,
  and rounding/precision policy.

### Headline numbers

| Metric | Value |
|---|---|
| PRD sections analysed | 29 of 29 |
| Requirements extracted (unique IDs) | 168 |
| `CONFIRMED` | 119 |
| `PROPOSED` | 1 |
| `ASSUMPTION` | 0 (no business assumption was made) |
| `CLARIFICATION_REQUIRED` | 44 |
| `DEFERRED` | 4 |
| Requirements with gap severity `MAJOR` | 68 |
| Requirements with gap severity `PARTIAL` | 83 |
| Requirements with gap severity `NONE` | 17 |
| Requirements with acceptance criteria | 0 |
| Requirements with partial (example-derived) criteria | 4 |
| Identified contradictions | 12 |
| Open clarification questions | 86 |
| Implied master-data entities with no definition | 12 |

> **Counting note:** the class figures sum to 168 and the severity figures sum to 168.
> No requirement ID appears twice in the catalogue. See §7 for reconciliation.

### The five findings that matter most

1. **§26 cannot be used.** 34 business answers exist but are unmappable. Every one
   of them is a potential requirement the project already believes it has decided.
2. **The admin/immutability conflict is structural, not cosmetic.** §2.1 and §25.34
   grant admin edit-anywhere; §19.3 requires historical records to be immutable.
   Every execution, inventory and audit design depends on how this is resolved.
3. **Traceability is claimed but not modelled.** §14.5 and §24.6 require batch
   traceability, but raw-material lots are not a field anywhere (§7.2 has no lot
   number), and batch merging (§14.4) has no genealogy rule.
4. **Scheduling has no calendar.** §17 depends on "shift timings, if configured",
   but no shift, working-hours, or holiday master exists in the PRD, and §27.4 leaves
   attendance/shifts unresolved. Phase 6 (Gantt, ETA) cannot be specified without it.
5. **Zero acceptance criteria.** No requirement in the document can currently be
   tested as written. The six numeric examples (§3.2, §6.2, §12.3, §14.2, §18.2) are
   illustrations, not criteria.

---

## 1. Method and Classification Rules

### 1.1 What was done

1. The complete PRD was read end to end (all 1,853 lines, §1–§29 plus the closing
   design principle). No section was skipped, including the tables and the ASCII
   diagrams.
2. Section structure was extracted and every section was mapped to requirement IDs
   (§2 of this report).
3. Functional requirements, business rules, roles, permissions, workflows,
   calculations, inventory behaviour, production execution, quality, batch, rework,
   exceptional cases and non-functional areas were extracted.
4. Each extracted requirement was assigned a stable ID, a source reference, a
   classification, a gap severity, an acceptance-criteria status, dependencies and
   open questions.
5. Contradictions were recorded with both sides of the conflict and the evidence.
6. Missing requirements were derived by comparing the PRD's own claims (e.g. §24.6
   "every batch must be traceable") against the entities the PRD actually defines.
7. Open questions were written to the clarification register with options and a
   recommendation each.

### 1.2 Classification rules applied

| Class | Rule applied |
|---|---|
| `CONFIRMED` | The PRD states the requirement explicitly, **or** the requirement appears in the §25 confirmed-decision table, **or** it is mandated by `AGENTS.md` (security/testing governance). |
| `PROPOSED` | This analysis recommends it; the PRD does not state it. **Not a decision.** |
| `ASSUMPTION` | A temporary engineering assumption. **None were created** — no business behaviour was assumed to fill a gap. |
| `CLARIFICATION_REQUIRED` | The PRD is silent, ambiguous, or self-contradictory on behaviour that a developer would have to decide. |
| `DEFERRED` | The PRD explicitly postpones it (§21.3, §22.2, §10.2, §28 Phase 8). |

### 1.3 Important interpretation boundary

The document header says *"Business Decisions Partially Finalized"*, while §25 says
*"The following decisions have been established"*. This analysis therefore treats
§25 as **scope confirmation only**. For example, §25.8 confirms that manual override
is *supported*; it does not define when an override needs a second approval. The
override *scope* is `CONFIRMED`; the override *rule* is `CLARIFICATION_REQUIRED`.

No behaviour was inferred from §26. Where a §26 answer happens to contain prose
(e.g. "Operator profiles maintained; remaining scope deferred"), it is recorded as
*corroborating* §25, never as a new rule.

### 1.4 Gap severity

| Severity | Meaning |
|---|---|
| `NONE` | Requirement is stated specifically enough to test. |
| `PARTIAL` | Intent is clear; one or more parameters (enumeration, threshold, authority) are missing. |
| `MAJOR` | Behaviour is undefined, internally contradictory, or depends on an undefined entity. Blocks design or implementation. |

---

## 2. Section Coverage Map

Proves that the entire document was analysed. Every section resolves to at least one
requirement or a recorded deferral.

| § | Section | Requirement IDs | Note |
|---|---|---|---|
| 1 | Project overview / core concept | REQ-FUNC-018, REQ-OPS-014 | Five-entity model adopted as architecture input |
| 2 | Roles and permissions | REQ-FUNC-001 … 010, REQ-SEC-001 … 003 | Manager permission mechanism undefined |
| 3 | Product management | REQ-FUNC-011 … 017, REQ-DATA-001 | Custom-field scope undefined |
| 4 | Workflow management | REQ-FUNC-018 … 027 | Ownership conflict (see C-02) |
| 5 | Production order management | REQ-FUNC-028 … 036 | No order lifecycle defined |
| 6 | Material calculation engine | REQ-FUNC-037 … 044, REQ-DATA-004 | Formula mechanism undefined |
| 7 | Inventory management | REQ-FUNC-045 … 051, REQ-DATA-002, 003 | No lot tracking, no warehouse master |
| 8 | Byproduct and scrap | REQ-FUNC-052 … 056 | Reuse mechanics undefined |
| 9 | Machine management | REQ-FUNC-057 … 061 | Status semantics overlap |
| 10 | Operator management | REQ-FUNC-062 … 068 | Wage scope contradiction (C-03) |
| 11 | Recommendation engine | REQ-FUNC-069 … 074 | Compatibility-matrix granularity undefined |
| 12 | Production execution | REQ-FUNC-075 … 080 | Status transitions undefined |
| 13 | Quality control / defects | REQ-FUNC-081 … 086 | Inspection model undefined |
| 14 | Batch management | REQ-FUNC-087 … 092 | Merge genealogy undefined |
| 15 | Rework management | REQ-FUNC-093 … 098 | Defective-unit location undefined |
| 16 | Operator interface | REQ-FUNC-099 … 104 | "Visibility conditions" undefined |
| 17 | Production scheduling | REQ-FUNC-105 … 110 | No calendar (§27.4) |
| 18 | Gantt / monitoring / ETA | REQ-FUNC-111 … 116 | No metric formulas |
| 19 | Audit trail | REQ-OPS-001 … 005 | Conflicts with §2.1 (C-01) |
| 20 | CRM | REQ-FUNC-117 … 121 | Scope unconfirmed |
| 21 | Future manufacturing models | REQ-OPS-015 | `DEFERRED` |
| 22 | Platform and deployment | REQ-OPS-010, 011 | PWA deferred |
| 23 | High-level architecture | REQ-OPS-012, 013 | Module list only |
| 24 | Architectural principles | REQ-DATA-001 … 006, REQ-OPS-014 | Directly testable statements |
| 25 | Confirmed business decisions | 38 decisions → requirement classes | Treated as confirmation baseline |
| 26 | Additional answer register | — | **Unusable**, see C-11 / CLAR-061 |
| 27 | Requirements still to be clarified | 10 areas → CLAR-032 … CLAR-060 | PRD's own open list |
| 28 | Development approach | REQ-OPS-016 … 019 | Phase/dependency conflicts found |
| 29 | Final vision | — | No new requirements; vision statement only |

---

## 3. Requirement Catalogue

Column meanings: **§** = PRD source; **Class** = §1.2 classification;
**Gap** = §1.4 severity; **AC** = acceptance criteria status (`None`, `Partial`);
**Deps** = requirement IDs this depends on; **Q** = clarification IDs.

### 3.1 Roles, Permissions and Access Control (§2, §24.9, §25.18–20)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-001 | The system has exactly three login roles: Admin, Manager, Operator | 2 | CONFIRMED | PARTIAL | None | REQ-SEC-001 | CLAR-001 |
| REQ-FUNC-002 | Admin has complete CRUD access across all modules | 2.1, 25.18 | CONFIRMED | MAJOR | None | REQ-OPS-003 | CLAR-003 |
| REQ-FUNC-003 | Records already used in production are archived or deactivated rather than permanently deleted | 2.1 | CONFIRMED | MAJOR | None | — | CLAR-004 |
| REQ-FUNC-004 | Admin may modify production configuration after production has started | 2.1, 5.5, 25.34 | CONFIRMED | MAJOR | None | REQ-OPS-001 | CLAR-003 |
| REQ-FUNC-005 | Configuration changes must not silently modify historical execution records | 2.1 | CONFIRMED | PARTIAL | None | REQ-OPS-003 | CLAR-003 |
| REQ-FUNC-006 | Manager performs the 23 listed day-to-day manufacturing capabilities | 2.2 | CONFIRMED | PARTIAL | None | REQ-FUNC-028 | CLAR-014, CLAR-016 |
| REQ-FUNC-007 | Manager permissions are configurable by the Admin | 2.2, 24.9 | CONFIRMED | MAJOR | None | REQ-SEC-001 | CLAR-002 |
| REQ-FUNC-008 | Operators see only the information required to perform assigned tasks | 2.3, 25.20 | CONFIRMED | PARTIAL | None | — | CLAR-005 |
| REQ-FUNC-009 | Operators cannot access administrative functions | 2.3 | CONFIRMED | NONE | None | REQ-SEC-001 | — |
| REQ-FUNC-010 | Operator capability set: login, view tasks/machines/instructions/quantities/material requirements, start/pause/resume/complete, enter quantities/defects/consumption, report scrap/byproducts/breakdowns/shortages, upload photographs, submit remarks | 2.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-075 | CLAR-047, CLAR-081 |
| REQ-SEC-001 | Permissions are managed centrally and enforced by the backend (RBAC) | 24.9, AGENTS.md §5 | CONFIRMED | PARTIAL | None | REQ-FUNC-001 | CLAR-001, CLAR-002 |
| REQ-SEC-002 | Sensitive personal information in operator profiles is accessible only to authorised users | 10.1 | CONFIRMED | MAJOR | None | REQ-SEC-001 | CLAR-005 |
| REQ-SEC-003 | Admin can access all audit logs | 2.1 | CONFIRMED | PARTIAL | None | REQ-OPS-001 | CLAR-009 |
| REQ-SEC-004 | Authentication mechanism, password policy, MFA, session lifetime, lockout | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-006 |
| REQ-SEC-005 | Uploaded files (drawings, photographs) are type/size limited and safely stored | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-008 |
| REQ-SEC-006 | Rate limiting, CSRF, XSS and injection protection on sensitive endpoints | AGENTS.md §5 | CONFIRMED | PARTIAL | None | — | CLAR-006 |

> Note on REQ-SEC-006: mandated by project governance (`AGENTS.md` §5), not by the
> PRD. It is recorded as `CONFIRMED` because the governance document is binding, but
> its parameters are still open.

### 3.2 Product Management (§3)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-011 | Products are created before workflows and act as the root entity | 3, 4.1, 25.1 | CONFIRMED | NONE | None | — | — |
| REQ-FUNC-012 | Product master stores name, code, category, description, dimensions, weight, material specification, thickness, length, width, height, UoM, drawings, images, quality requirements, manufacturing notes, status | 3.1 | CONFIRMED | PARTIAL | None | REQ-DATA-005 | CLAR-010 |
| REQ-FUNC-013 | Additional product fields are configurable | 3.1, 3.3 | CONFIRMED | MAJOR | None | — | CLAR-011 |
| REQ-FUNC-014 | Product specifications are configurable, not hardcoded, and may differ per product | 3.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-013 | CLAR-011 |
| REQ-FUNC-015 | Product status field exists | 3.1 | CONFIRMED | MAJOR | None | — | CLAR-010 |
| REQ-FUNC-016 | Technical drawings and product images can be attached | 3.1 | CONFIRMED | PARTIAL | None | REQ-SEC-005 | CLAR-008, CLAR-013 |
| REQ-FUNC-017 | Product can be edited and archived by Admin | 2.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-003 | CLAR-004 |

### 3.3 Manufacturing Workflow Management (§4)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-018 | A workflow defines the operations required to manufacture a product | 4 | CONFIRMED | NONE | None | REQ-FUNC-011 | — |
| REQ-FUNC-019 | One product may have multiple workflows, with different operation chains and durations | 4.2, 25.2 | CONFIRMED | NONE | None | REQ-FUNC-018 | — |
| REQ-FUNC-020 | Workflows are versioned; each production order retains the exact version used at creation | 4.3, 24.2, 25.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-028 | CLAR-015 |
| REQ-FUNC-021 | Modifying a workflow must not affect existing production orders automatically | 4.3, 5.5 | CONFIRMED | PARTIAL | None | REQ-FUNC-020 | CLAR-015 |
| REQ-FUNC-022 | Workflow designer supports add/remove/edit/arrange operations and dependency definition | 4.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-023 | CLAR-014 |
| REQ-FUNC-023 | Workflow designer supports configuring machines, operator requirements, material requirements, expected times, expected outputs, scrap, byproducts, quality checks and reporting fields | 4.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-024 | CLAR-016 |
| REQ-FUNC-024 | Operation property set: name, description, dependencies, machine requirements, operator requirements, material requirements, expected duration, expected input, expected output, expected waste, quality checks, reporting fields | 4.8 | CONFIRMED | PARTIAL | None | REQ-FUNC-023 | CLAR-055 |
| REQ-FUNC-025 | Sequential operations execute in order; an operation starts only after required predecessors complete | 4.5, 25.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-023 | CLAR-017 |
| REQ-FUNC-026 | Parallel operations execute independently; a join operation waits for all required dependencies | 4.6, 25.5 | CONFIRMED | MAJOR | None | REQ-FUNC-025 | CLAR-017 |
| REQ-FUNC-027 | Workflows are stored as a DAG; circular dependencies are prevented | 4.7, 25.6 | CONFIRMED | NONE | None | REQ-FUNC-022 | — |
| REQ-FUNC-028 | The workflow defines resource *requirements*; actual machine/operator assignment happens at scheduling | 4.9, 24.5 | CONFIRMED | PARTIAL | None | REQ-FUNC-057, REQ-FUNC-062 | CLAR-018 |

### 3.4 Production Order Management (§5)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-029 | Manager can create a production order with: order number, product, workflow, workflow version, required quantity, priority, required completion date, customer (if applicable), instructions, remarks | 5.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-020 | CLAR-019 … CLAR-022 |
| REQ-FUNC-030 | Production order carries a priority | 5.1, 5.2 | CONFIRMED | MAJOR | None | REQ-FUNC-109 | CLAR-021 |
| REQ-FUNC-031 | Production order may optionally reference a customer | 5.1, 20 | CONFIRMED | MAJOR | None | REQ-FUNC-117 | CLAR-073 |
| REQ-FUNC-032 | Planning pipeline: identify workflow → calculate material → check inventory → identify machines → identify operators → check availability → generate recommendations → estimate duration → propose schedule → present to manager | 5.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-037, REQ-FUNC-069, REQ-FUNC-105 | CLAR-028 |
| REQ-FUNC-033 | Manager reviews and approves the plan; the system must not assume its calculations are always correct | 5.3, 25.10 | CONFIRMED | PARTIAL | None | REQ-FUNC-032 | CLAR-027 |
| REQ-FUNC-034 | Planning considers actual availability of raw materials, machines and operators | 5.4, 24.12, 25.31 | CONFIRMED | PARTIAL | None | REQ-FUNC-045 | CLAR-029 |
| REQ-FUNC-035 | Resource conflicts are identified before a schedule is confirmed | 5.4, 17.2 | CONFIRMED | PARTIAL | None | REQ-FUNC-107 | CLAR-065 |
| REQ-FUNC-036 | Configuration may be edited freely before production starts; after start, manager edits follow configured restrictions while admin retains edit rights; all changes recorded; execution history preserved | 5.5, 25.33, 25.34 | CONFIRMED | MAJOR | None | REQ-OPS-001 | CLAR-003, CLAR-019 |
| REQ-FUNC-037 | Production order status lifecycle and status set | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-019 |
| REQ-FUNC-038 | Order cancellation / closure behaviour (material release, WIP treatment, scrap) | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-045 | CLAR-023 |
| REQ-FUNC-039 | Order, batch and rework numbering schemes | — | CLARIFICATION_REQUIRED | PARTIAL | None | — | CLAR-020 |

### 3.5 Material Calculation Engine (§6)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-040 | A configurable material calculation engine determines raw material required for a quantity | 6, 25.7 | CONFIRMED | PARTIAL | None | REQ-DATA-005 | CLAR-024 |
| REQ-FUNC-041 | Calculation may consider product dimensions/weight, material specification, raw material dimensions/thickness, workflow, operation-specific requirements, expected yield, expected scrap, historical consumption | 6.1 | CONFIRMED | MAJOR | None | REQ-FUNC-040 | CLAR-025 |
| REQ-FUNC-042 | Whole-unit rounding: 100 units at 60 units/sheet = 1.67 sheets → 2 sheets, theoretical capacity 120 | 6.2 | CONFIRMED | PARTIAL | Partial (6.2) | REQ-FUNC-040 | CLAR-026 |
| REQ-FUNC-043 | The system distinguishes reusable physical leftover, unusable material, scrap and finished product | 6.2 | CONFIRMED | MAJOR | None | REQ-FUNC-052 | CLAR-035, CLAR-037 |
| REQ-FUNC-044 | Managers and admins may override calculated quantities; the original calculation is preserved | 6.4, 25.8 | CONFIRMED | PARTIAL | None | REQ-FUNC-040 | CLAR-027 |
| REQ-FUNC-045 | Override history records original quantity, final approved quantity, user, timestamp and reason | 6.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-044 | CLAR-027 |
| REQ-FUNC-046 | "Significant" adjustments can require additional approval | 6.4 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-045 | CLAR-027 |
| REQ-FUNC-047 | Recalculation is supported and must not silently overwrite approved values or actual consumption | 6.5 | CONFIRMED | PARTIAL | None | REQ-FUNC-044 | CLAR-028 |

### 3.6 Inventory Management (§7)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-048 | Five inventory categories: raw materials, byproducts, scrap, work in progress, finished goods | 7.1 | CONFIRMED | PARTIAL | None | — | CLAR-034 |
| REQ-FUNC-049 | Raw material inventory tracks name, code, type, grade, dimensions, thickness, weight, UoM, available/reserved/issued/consumed quantities, supplier and purchase info, storage location, stock history | 7.2 | CONFIRMED | PARTIAL | None | REQ-DATA-003 | CLAR-030, CLAR-029 |
| REQ-FUNC-050 | Five inventory states tracked separately: available, reserved, issued, consumed, returned | 7.3 | CONFIRMED | PARTIAL | None | REQ-DATA-002 | CLAR-031 |
| REQ-FUNC-051 | Reservation reduces available stock; issue occurs when production starts; actual consumption is recorded during production; unused material returns after verification | 7.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-075 | CLAR-032 |
| REQ-FUNC-052 | Every stock movement creates an inventory transaction; history is auditable | 7.5, 24.4, 25.12 | CONFIRMED | PARTIAL | None | REQ-OPS-001 | CLAR-033 |
| REQ-FUNC-053 | Ten transaction types exist: purchase receipt, reservation, issue, consumption, return, byproduct creation, scrap generation, stock adjustment, finished-goods receipt | 7.5 | CONFIRMED | PARTIAL | None | REQ-FUNC-052 | CLAR-033 |
| REQ-FUNC-054 | Warehouse / storage-location model | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-049 | CLAR-029 |
| REQ-FUNC-055 | Finished-goods inventory model (fields, receipt, dispatch) | 7.1 (named only) | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-048 | CLAR-034 |
| REQ-FUNC-056 | Work-in-progress inventory model | 7.1 (named only) | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-048 | CLAR-034 |

### 3.7 Byproduct and Scrap Management (§8)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-057 | Byproduct records capture material type, grade, dimensions, weight, quantity, source order, source operation, reusability status, storage location | 8.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-043 | CLAR-035 |
| REQ-FUNC-058 | Byproducts enter a separate reusable inventory category and may be considered for future orders if technically compatible | 8.1, 25.13 | CONFIRMED | MAJOR | None | REQ-FUNC-048 | CLAR-035 |
| REQ-FUNC-059 | Scrap records capture category, material type, quantity, weight, source operation, order, reason, classifying user, timestamp, disposal status | 8.2 | CONFIRMED | PARTIAL | None | REQ-FUNC-048 | CLAR-036, CLAR-038 |
| REQ-FUNC-060 | Managers classify leftover material as reusable byproduct or scrap; classification updates inventory and is audited | 8.3, 25.14 | CONFIRMED | PARTIAL | None | REQ-OPS-001 | CLAR-037 |
| REQ-FUNC-061 | Scrap category master data (admin "manages scrap categories") | 2.1, 8.2 | CONFIRMED | MAJOR | None | — | CLAR-036 |

### 3.8 Machine Management (§9)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-062 | Central machine database with name, code, type, manufacturer, model, serial, capacity, supported operations, specifications, status, maintenance history, location, availability | 9.1, 25.15 | CONFIRMED | PARTIAL | None | — | CLAR-040 |
| REQ-FUNC-063 | Seven machine statuses: available, reserved, running, idle, under maintenance, breakdown, inactive | 9.2 | CONFIRMED | MAJOR | None | REQ-FUNC-062 | CLAR-039 |
| REQ-FUNC-064 | Managers may assign machines to operations; multiple machines per operation are supported and each assignment is tied to an operation | 9.3, 24.5 | CONFIRMED | PARTIAL | None | REQ-FUNC-024 | CLAR-018 |
| REQ-FUNC-065 | Machine tracking: assigned orders, current operation, operating duration, idle duration, downtime, breakdown history, maintenance schedules, utilisation | 9.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-075 | CLAR-039, CLAR-041 |
| REQ-FUNC-066 | Machine maintenance scope (preventive scheduling, breakdown reporting, downtime effect on scheduling) | 2.1, 27.5 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-063 | CLAR-041 |

### 3.9 Operator Management (§10)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-067 | Operator profile stores name, employee ID, contact, address, emergency contact, joining date, employment status, skills, qualifications, experience, departments, wage structure, work history | 10.1, 25.17 | CONFIRMED | PARTIAL | None | REQ-SEC-002 | CLAR-005, CLAR-007 |
| REQ-FUNC-068 | Only operator profiles are maintained; broader employee/workforce profiles are future scope | 2.4, 26 (answer 2, 11) | DEFERRED | NONE | None | — | — |
| REQ-FUNC-069 | Configurable wage structures: hourly, daily, monthly, overtime, shift-based | 10.2 | CONFIRMED | MAJOR | None | REQ-FUNC-070 | CLAR-042 |
| REQ-FUNC-070 | Payroll calculation is a separate future module | 10.2 | DEFERRED | NONE | None | REQ-FUNC-069 | CLAR-042 |
| REQ-FUNC-071 | Operator skills and qualifications are configurable with experience | 10.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-067 | — |
| REQ-FUNC-072 | Managers assign operators to operations, considering skills, availability, workload, machine compatibility, qualifications | 10.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-071 | CLAR-045 |
| REQ-FUNC-073 | Operator performance is tracked: quantity, defects, completion time, productivity, history; comparisons account for complexity and conditions | 10.5 | CONFIRMED | MAJOR | None | REQ-FUNC-075 | CLAR-044 |
| REQ-FUNC-074 | Attendance / clock-in / shift management | 27.4 | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-043 |

### 3.10 Intelligent Resource Recommendation Engine (§11)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-075 | The system recommends suitable resources during planning; the engine is configurable | 11, 25.9 | CONFIRMED | PARTIAL | None | REQ-FUNC-032 | CLAR-024 |
| REQ-FUNC-076 | Materials are classified preferred / compatible alternative / incompatible; technical compatibility outranks preference | 11.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-049 | CLAR-046 |
| REQ-FUNC-077 | Machine recommendations consider capability, capacity, availability, maintenance status, technical compatibility | 11.2 | CONFIRMED | PARTIAL | None | REQ-FUNC-062 | CLAR-040 |
| REQ-FUNC-078 | Operator recommendations consider skills, experience, qualifications, availability, workload, machine familiarity, historical performance | 11.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-067 | CLAR-044 |
| REQ-FUNC-079 | Admin configures preferred/alternative materials, preferred machines and operators, machine and operator-machine compatibility, product-specific preferences | 11.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-076 | CLAR-046 |
| REQ-FUNC-080 | Managers retain final assignment control; recommendations do not auto-become assignments unless explicitly configured | 11.4 | CONFIRMED | PARTIAL | None | REQ-FUNC-033 | CLAR-046 |

### 3.11 Production Execution (§12)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-081 | Every operation maintains its own execution record: planned/actual start and end, planned/actual input, planned/actual output, good, defective, consumption, scrap, byproduct, machine, operator, status, remarks | 12.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-024 | CLAR-045, CLAR-048 |
| REQ-FUNC-082 | Ten operation statuses: pending, ready, assigned, in progress, paused, completed, on hold, delayed, failed, cancelled | 12.2 | CONFIRMED | MAJOR | None | REQ-FUNC-081 | CLAR-046 |
| REQ-FUNC-083 | Planned and actual values are stored separately and never overwrite each other | 12.3, 24.3, 25.21 | CONFIRMED | NONE | Partial (12.3) | REQ-DATA-002 | — |
| REQ-FUNC-084 | Operators can start, pause, resume and complete their assigned operations | 2.3, 16.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-081 | CLAR-047 |
| REQ-FUNC-085 | Actual operation durations are captured | 12.1, 9.4 | CONFIRMED | MAJOR | None | REQ-FUNC-081 | CLAR-048 |
| REQ-FUNC-086 | An operation may be executed by more than one operator simultaneously | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-081 | CLAR-045 |

### 3.12 Quality Control and Defect Management (§13)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-087 | Operators can report defective quantity, defect category, description, photographs, timestamp, related operation, machine and batch | 13.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-081 | CLAR-049 |
| REQ-FUNC-088 | Managers configure quality checks per operation (dimensional, surface, weight, thickness, welding, visual) | 13.2, 25.30 | CONFIRMED | PARTIAL | None | REQ-FUNC-023 | CLAR-016, CLAR-049 |
| REQ-FUNC-089 | Deviation workflow: record deviation → notify manager → verify → approve/reject → update actual consumption → recalculate downstream requirements → update schedule → record audit history | 13.3, 25.22 | CONFIRMED | MAJOR | None | REQ-FUNC-083 | CLAR-052 |
| REQ-FUNC-090 | Quality control is integrated into every manufacturing operation | 13, 25.30 | CONFIRMED | MAJOR | None | REQ-FUNC-088 | CLAR-050 |
| REQ-FUNC-091 | Inspection result model (pass/fail vs measured value with tolerance) | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-088 | CLAR-049 |
| REQ-FUNC-092 | Routing of rejected units (auto-scrap vs rework vs further review) | 27.6 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-087 | CLAR-051 |

### 3.13 Batch Management (§14)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-093 | The system supports production batches; a batch tracks actual quantities manufactured | 14, 1.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-081 | CLAR-053 |
| REQ-FUNC-094 | Supplementary batches can be created to cover shortfalls, linked to the original production order | 14.1, 14.3, 25.23 | CONFIRMED | PARTIAL | Partial (14.2) | REQ-FUNC-093 | CLAR-054 |
| REQ-FUNC-095 | Batch traceability links order, batch, supplementary batches, operations, material consumption, defects, finished goods | 14.3, 14.5, 24.6 | CONFIRMED | MAJOR | None | REQ-FUNC-049 | CLAR-030, CLAR-055 |
| REQ-FUNC-096 | Partial production is supported; the manager decides between continuing with available good parts, holding downstream operations, creating supplementary batches, or merging batches downstream | 14.4, 25.24, 25.25 | CONFIRMED | MAJOR | None | REQ-FUNC-095 | CLAR-055, CLAR-056 |
| REQ-FUNC-097 | Batch status set and batch lifecycle | — | CLARIFICATION_REQUIRED | PARTIAL | None | REQ-FUNC-093 | CLAR-053 |
| REQ-FUNC-098 | Minimum batch size and material rounding for small supplementary batches | 6.2, 14.2 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-042 | CLAR-054 |

### 3.14 Rework Management (§15)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-099 | Rework is a separate manufacturing cycle and must not reopen or overwrite the original operation | 15, 24.7, 25.32 | CONFIRMED | NONE | None | REQ-FUNC-081 | — |
| REQ-FUNC-100 | Rework cycle steps: identify quantity → record defect and reason → create cycle → define operations → allocate machines → assign operators → calculate additional material → schedule → execute → record final quality result | 15.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-099 | CLAR-057, CLAR-059 |
| REQ-FUNC-101 | A rework cycle may use a different operation set from the original workflow | 15.2 | CONFIRMED | NONE | None | REQ-FUNC-099 | — |
| REQ-FUNC-102 | Rework traceability links original order, batch, defective quantity, original operation, rework workflow, machines, operators, additional material, final inspection result | 15.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-099 | CLAR-058 |
| REQ-FUNC-103 | Rework has its own execution history and schedule | 15.3 | CONFIRMED | NONE | None | REQ-FUNC-099 | — |
| REQ-FUNC-104 | Holding location/state for defective units awaiting rework | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-048 | CLAR-058 |
| REQ-FUNC-105 | Rework approval authority and rework-of-rework termination | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-100 | CLAR-057, CLAR-060 |

### 3.15 Configurable Operator Interface (§16)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-106 | Reporting fields are configurable per operation and not hardcoded | 16, 25.29 | CONFIRMED | PARTIAL | None | REQ-FUNC-024 | CLAR-016 |
| REQ-FUNC-107 | Each field supports name, type, description, required/optional, default, validation rules, UoM, min, max, visibility conditions | 16.2 | CONFIRMED | MAJOR | None | REQ-FUNC-106 | CLAR-062, CLAR-063 |
| REQ-FUNC-108 | Field types: text, number, decimal, dropdown, checkbox, date, time, photograph, file upload, measurement | 16.2 | CONFIRMED | PARTIAL | None | REQ-FUNC-107 | CLAR-062 |
| REQ-FUNC-109 | Operator execution flow: login → view operations → select task → view machine and instructions → start → submit configured fields → pause/resume → complete → submit report | 16.3 | CONFIRMED | PARTIAL | None | REQ-FUNC-084 | CLAR-047 |
| REQ-FUNC-110 | Operators upload photographs where required | 2.3, 13.1 | CONFIRMED | PARTIAL | None | REQ-SEC-005 | CLAR-008 |
| REQ-FUNC-111 | Validation-rule expressiveness and visibility-condition capability | 16.2 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-107 | CLAR-063 |

### 3.16 Production Scheduling (§17)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-112 | Scheduling considers workflow dependencies, machine availability, operator availability, priorities, durations, material availability, shift timings (if configured), maintenance schedules, existing orders, rework cycles, supplementary batches | 17 | CONFIRMED | MAJOR | None | REQ-FUNC-064, REQ-FUNC-072 | CLAR-064 |
| REQ-FUNC-113 | The system suggests schedules; managers modify them within their permissions | 17.1 | CONFIRMED | PARTIAL | None | REQ-FUNC-112 | CLAR-066 |
| REQ-FUNC-114 | The system detects machine double-booking, operator double-booking, insufficient material, maintenance conflicts and dependency conflicts | 17.2 | CONFIRMED | PARTIAL | None | REQ-FUNC-112 | CLAR-066 |
| REQ-FUNC-115 | Production is scheduled only when required resources are available | 17.2, 24.12 | CONFIRMED | PARTIAL | None | REQ-FUNC-034 | CLAR-065 |
| REQ-FUNC-116 | Working calendar: shifts, working hours, holidays, non-working days | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-064 |
| REQ-FUNC-117 | Scheduling horizon, granularity and rescheduling triggers | — | CLARIFICATION_REQUIRED | PARTIAL | None | REQ-FUNC-112 | CLAR-065 |

### 3.17 Gantt Chart, Monitoring, ETA and Analytics (§18)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-118 | A Gantt chart is a core requirement (not optional reporting) | 18, 25.26 | CONFIRMED | NONE | None | REQ-FUNC-112 | — |
| REQ-FUNC-119 | Gantt displays orders, operations, planned/actual start and end, progress, machines, operators, dependencies, delays, ETA, rework cycles, supplementary batches | 18.1 | CONFIRMED | PARTIAL | Partial (18.2) | REQ-FUNC-118 | CLAR-067 |
| REQ-FUNC-120 | The system calculates estimated completion times considering remaining durations, dependencies, machine/operator availability, delays, shortages, supplementary batches and rework; ETA is recalculated when actuals differ from plan | 18.3, 25.27 | CONFIRMED | MAJOR | None | REQ-FUNC-083 | CLAR-067 |
| REQ-FUNC-121 | Dashboard shows 14 listed production metrics | 18.4 | CONFIRMED | MAJOR | None | REQ-FUNC-120 | CLAR-067 |
| REQ-FUNC-122 | Dashboard communicates production health: on-schedule, delayed, blocking operations, unavailable machines, bottlenecks, at-risk orders | 18.5 | CONFIRMED | PARTIAL | None | REQ-FUNC-121 | CLAR-068 |
| REQ-FUNC-123 | Metric formulas (efficiency, productivity, utilisation, on-time performance) | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-121 | CLAR-067 |

### 3.18 Audit Trail (§19)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-OPS-001 | A centralised audit trail records user, action, entity, previous value, updated value, timestamp, reason, related production order | 19.1, 25.28 | CONFIRMED | PARTIAL | None | — | CLAR-070 |
| REQ-OPS-002 | Audited actions include inventory adjustments, material allocation, deviations, workflow modifications, operator and machine assignments, scrap and byproduct classification, manual overrides, production approvals, rework creation, configuration changes | 19.3 | CONFIRMED | PARTIAL | None | REQ-OPS-001 | CLAR-070 |
| REQ-OPS-003 | Important historical records are immutable through normal application operations | 19.3 | CONFIRMED | MAJOR | None | — | CLAR-003 |
| REQ-OPS-004 | Every important action is traceable | 19 | CONFIRMED | PARTIAL | None | REQ-OPS-001 | CLAR-070 |
| REQ-OPS-005 | Audit retention period, tamper-evidence and read access rules | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-OPS-001 | CLAR-009, CLAR-071 |

### 3.19 Customer Relationship Management (§20)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-FUNC-124 | The system must support customer-driven production and internal production | 20 | CONFIRMED | PARTIAL | None | REQ-FUNC-031 | CLAR-073 |
| REQ-FUNC-125 | CRM module scope: customer management, contacts, customer-specific products, customer purchase orders, quantities, delivery deadlines, production-order association, delivery tracking, order history, communication history | 20 | PROPOSED | MAJOR | None | REQ-FUNC-124 | CLAR-072 |
| REQ-FUNC-126 | Customer master data model | 20 (implied) | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-125 | CLAR-073 |
| REQ-FUNC-127 | Customer order intake channel and order-to-production-order conversion | 27.1 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-126 | CLAR-073 |
| REQ-FUNC-128 | Customer login / portal access | 27.1 | CLARIFICATION_REQUIRED | PARTIAL | None | — | CLAR-074 |
| REQ-FUNC-129 | Delivery tracking and dispatch | 27.1, 20 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-055 | CLAR-075 |

### 3.20 Platform, Architecture and Delivery (§21–§24, §28)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-OPS-010 | Initial release is a responsive web application | 22.1, 25.35 | CONFIRMED | PARTIAL | None | — | CLAR-076 |
| REQ-OPS-011 | PWA support is future scope; architecture must not block it | 22.2, 25.36 | DEFERRED | NONE | None | — | — |
| REQ-OPS-012 | The application contains the modules listed in the architecture diagram plus authentication, authorisation, recommendation engine, calculation engine, audit trail, notification, reporting, rework and batch services | 23 | CONFIRMED | PARTIAL | None | — | CLAR-080 |
| REQ-OPS-013 | External/subcontracted processing (suppliers, subcontractors, dispatch, outsourced tracking, incoming inspection) | 21.3 | DEFERRED | NONE | None | — | CLAR-082 |
| REQ-OPS-014 | Products and workflows are separate entities; a product has multiple workflows | 24.1 | CONFIRMED | NONE | None | — | — |
| REQ-OPS-015 | Manufacturing formulas, reporting fields and recommendation preferences are configurable | 24.8 | CONFIRMED | PARTIAL | None | REQ-FUNC-040 | CLAR-024 |
| REQ-OPS-016 | The architecture supports additional manufacturing processes without major structural change | 24.11, 1.1 | CONFIRMED | PARTIAL | None | REQ-OPS-015 | — |
| REQ-OPS-017 | Development proceeds in eight phases as listed | 28 | CONFIRMED | PARTIAL | None | — | CLAR-085 |
| REQ-OPS-018 | Notification system (in architecture §23, deferred in §27.8, but required by §13.3) | 23, 13.3, 27.8 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-089 | CLAR-080 |
| REQ-OPS-019 | Backup, recovery, hosting and deployment model | 27.10 | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-078 |

### 3.21 Data Requirements (§6, §7, §24)

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-DATA-001 | Product and workflow are separate data entities | 24.1 | CONFIRMED | NONE | None | — | — |
| REQ-DATA-002 | Every inventory movement is recorded; planned and actual values are stored separately | 24.3, 24.4 | CONFIRMED | NONE | None | — | — |
| REQ-DATA-003 | Every batch is traceable to its original production order | 24.6 | CONFIRMED | PARTIAL | None | REQ-FUNC-095 | CLAR-030 |
| REQ-DATA-004 | Decimal precision and rounding policy for quantities and financial values | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-026 |
| REQ-DATA-005 | Unit-of-measure master and conversion rules (kg, sheets, pieces, mm) | 3.1, 6.1, 7.2 | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-012 |
| REQ-DATA-006 | Raw-material lot / batch traceability (lot number, supplier lot, receipt date) | 14.5, 24.6 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-049 | CLAR-030 |
| REQ-DATA-007 | Material master entity (distinct from product and from inventory rows) | 28 Phase 1 ("Material master data"), 7.2 | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-012 |
| REQ-DATA-008 | Data retention and archival policy for closed orders, batches and audits | 19.3 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-OPS-005 | CLAR-084 |

### 3.22 Non-Functional Requirements

| ID | Requirement | § | Class | Gap | AC | Deps | Q |
|---|---|---|---|---|---|---|---|
| REQ-PERF-001 | Performance targets (response time, dashboard load, Gantt render) | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-079 |
| REQ-PERF-002 | Scale targets (users, concurrent operators, orders, operations per day) | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-079 |
| REQ-PERF-003 | Availability target and maintenance windows | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-OPS-019 | CLAR-078 |
| REQ-OPS-020 | Localisation: currency, language, timezone, date/number formats | — | CLARIFICATION_REQUIRED | MAJOR | None | — | CLAR-077 |
| REQ-OPS-021 | Reporting and export formats (print, PDF, Excel, CSV) | 27.9 | CLARIFICATION_REQUIRED | PARTIAL | None | REQ-FUNC-121 | CLAR-069 |
| REQ-OPS-022 | Browser and device support matrix (shop-floor tablets/terminals) | — | CLARIFICATION_REQUIRED | MAJOR | None | REQ-OPS-010 | CLAR-076 |
| REQ-OPS-023 | Production costing scope | 27.7 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-069 | CLAR-083 |
| REQ-OPS-024 | Procurement and supplier scope (needed by §7.2 supplier fields) | 27.2 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-FUNC-049 | CLAR-082 |
| REQ-OPS-025 | Notification channels and recipients | 27.8 | CLARIFICATION_REQUIRED | MAJOR | None | REQ-OPS-018 | CLAR-080 |
| REQ-OPS-026 | Accessibility requirements for the operator interface | — | CLARIFICATION_REQUIRED | PARTIAL | None | — | CLAR-076 |

---

## 4. Contradictions

Each contradiction records both sides, the impact, and what must be decided.
**None of these have been resolved by this analysis.**

### C-01 — Admin "complete control" vs historical-record immutability (CRITICAL)

- §2.1: *"Admin should have complete CRUD access across all modules."*
- §25.34: *"Admin can edit at any stage."*
- §19.3: *"Important historical records should be immutable through normal application operations."*

These cannot both be true in a single mutable table. Either the admin mutates history
(violating §19.3) or the admin creates a superseding revision (which is not "CRUD
across all modules" in the naive sense). Every execution, inventory and audit design
depends on the answer. → `CLAR-003`

### C-02 — Who owns workflow and operation configuration (HIGH)

- §4.1: *"Admin creates manufacturing workflows."*
- §2.2: Manager capability list includes *"Create manufacturing workflows"* and
  *"Configure manufacturing operations."*
- §4.4: The designer includes *"Defining quality checks"* and *"Configuring reporting fields."*
- §13.2: *"Managers should be able to configure quality checks for each operation."*
- §16.1: *"Managers should be able to define which fields operators must submit."*

Three statements give the same configuration capability to different roles.
→ `CLAR-014`, `CLAR-016`

### C-03 — Wage tracking scope (HIGH)

- §1.1 lists *"Operator wage tracking"* as a system capability.
- §10.2 says wage structures are supported but *"actual payroll calculations can be
  developed as a separate module."*
- §25.16 confirms operator management is required but says nothing about earnings.

If wage tracking means only storing a wage structure, it is master data. If it means
computing what an operator earned, it requires time capture (attendance), which is
unresolved in §27.4. → `CLAR-042`, `CLAR-043`

### C-04 — Notifications required but unconfirmed (HIGH)

- §13.3 (deviation workflow): *"Notify the manager."*
- §23 lists "Notification System" as a centralised service.
- §27.8: notifications are listed as *still to be clarified*.
- §28 Phase 5 requires deviation handling; notifications appear in no phase.

→ `CLAR-080`

### C-05 — Operator PII and wage visibility (MEDIUM)

§10.1 restricts sensitive personal information to "authorized users", but §2 defines
only three roles and does not say whether a Manager may see wages, addresses or
emergency contacts, or whether Admin-only access applies. → `CLAR-005`

### C-06 — Single operator per operation vs multi-resource assignment (MEDIUM)

- §12.1 lists *"Assigned operator"* (singular) and §12.1 also lists *"Assigned machine"* (singular).
- §9.3 explicitly allows *multiple* machine assignments per operation.

The PRD is explicit about multiple machines but silent on multiple operators, and
§10.4 uses plural phrasing ("assign operators"). → `CLAR-045`

### C-07 — Automatic capacity maths vs "do not trust calculations" (MEDIUM)

- §5.3: *"The system must not assume that its calculations are always correct."*
- §6.2: The system derives capacity (2 sheets → 120 bowls → 20 remaining).
- §14.2: A supplementary batch of 2 units is created from that arithmetic.

The document treats derived capacity as authoritative for batch creation while
warning that calculations must be reviewed. → `CLAR-027`, `CLAR-054`

### C-08 — "Generally archived" vs a fixed archival list (MEDIUM)

§2.1 says records *"should generally be archived or deactivated rather than
permanently deleted"*, then gives examples. "Generally" leaves every non-example
case undecided (e.g. a production order cancelled before any operation started, or a
product created by mistake with no orders). → `CLAR-004`

### C-09 — Yield propagation between operations (HIGH)

§4.8 defines *Expected Input* and *Expected Output* per operation; §12.3 shows a
planned 100 / actual 98 good outcome. The PRD never states what happens to the next
operation's expected input when the upstream operation yields fewer good units, nor
whether the shortfall is automatically a deviation (§13.3) or a partial-production
decision (§14.4). → `CLAR-056`

### C-10 — Overlapping "returned", "byproduct" and "leftover" concepts (HIGH)

- §7.3 defines a *Returned Stock* state (material returned after production).
- §7.4 says unused material returns to inventory after verification.
- §8.1 says leftover sections become *byproducts* in a separate category.

Unused issued material and reusable offcut material are different things but the
PRD does not separate them cleanly, and §7.1's categories do not include "returned". → `CLAR-032`, `CLAR-035`

### C-11 — §26 answer register is unmappable (CRITICAL, documentary)

§26 records 34 answers as bare letters. Line 1682 states: *"The letter selections are
retained as supplied. Their exact descriptions should be mapped against the original
clarification questions before being treated as additional formal business rules."*

The mapping document is not in the repository. Until it is supplied, 34 answers —
potentially including decisions on roles, PWA, rework, configuration editing — cannot
be used. Notably, answer 2, 11, 19, 22, 24, 25 and 33 contain prose that corroborates
§25, which suggests the letter register overlaps §25 rather than adding to it, but
this is inference and is **not** treated as confirmed. → `CLAR-061`

### C-12 — Phase plan vs "quality integrated into every operation" (MEDIUM)

- §13/§25.30: quality control is integrated into *every* operation.
- §28: defect reporting is Phase 4; quality management is Phase 5.

If quality is integrated into every operation, the quality gate must exist when
operations are first executed (Phase 4), not one phase later. → `CLAR-085`

---

## 5. Missing Requirements

Grouped by type. These are absences, not proposals.

### 5.1 Missing business rules

| Area | What is absent | Impact |
|---|---|---|
| Production order lifecycle | No status set, no transition rules, no approval step for the order itself (only the *plan* is approved, §5.3) | Order module cannot be modelled |
| Operation lifecycle | Ten statuses listed with no legal transitions, no actor per transition | Execution module cannot be modelled |
| Machine lifecycle | Seven statuses with overlapping meanings (`Available` vs `Idle`; `Reserved` vs `Running`) | Scheduling and utilisation calculations ambiguous |
| Batch lifecycle | Only "In Progress" and "Completed" appear, in an example table | Batch module cannot be modelled |
| Deviation resolution | "Approve or reject" with no defined consequence of rejection | Operator re-entry and inventory correction undefined |
| Partial production | Four options offered, no criteria for choosing, no downstream merge rule | Core manufacturing behaviour undefined |
| Rework initiation | No approval authority, no limit on rework attempts | Unbounded rework loops possible |
| Archival | "Generally" — no rule for which records may be hard-deleted | Data-integrity risk |

### 5.2 Missing master data

These entities are referenced by the PRD but never defined. All are `CLARIFICATION_REQUIRED`.

| Master | Referenced by | Why it matters |
|---|---|---|
| Unit of measurement | §3.1, §7.2, §16.2 | No conversion between kg / sheets / pieces / mm |
| Material master | §7.2, §28 Phase 1 | Products carry material specs; inventory carries material rows; no shared master |
| Material grade | §7.2, §8.1 | Free text or controlled list? |
| Warehouse / storage location | §7.2, §8.1 | Single site or multiple? |
| Raw material lot | §14.5, §24.6 | Traceability is impossible without lots |
| Defect category | §13.1 | No taxonomy |
| Scrap category | §2.1, §8.2 | Admin "manages" it; values undefined |
| Machine type / capability | §9.1, §11.2 | Needed for recommendations |
| Skill / qualification | §10.3 | Needed for assignment rules |
| Department | §10.1 | Referenced only |
| Shift / working calendar | §17 | Scheduling cannot run without it |
| Customer | §5.1, §20 | Optional reference only |

### 5.3 Missing non-functional requirements

The PRD contains **no** NFR section. Absent: performance targets, scale targets,
availability, backup/RPO/RTO, data retention, localisation, browser/device support,
accessibility, audit retention, file-size limits, and any security control
specification beyond "sensitive information restricted".

`AGENTS.md` §5 supplies the security *principles* (Argon2id, RBAC, rate limiting,
CSRF, parameterised queries, secure uploads, audit logging, least privilege), but not
the parameters (password length, session timeout, lockout threshold, upload caps).
Those are recorded in `CLAR-006` and `CLAR-008`.

### 5.4 Missing acceptance criteria — systemic

**0 of 168 requirements have acceptance criteria.** The PRD's numeric examples
(§3.2 product fields, §5.2 order fields, §6.2 sheet maths, §12.3 planned/actual table,
§14.2 batch table, §18.2 Gantt rows) are illustrations of *shape*, not pass/fail
conditions. Four requirements are marked `Partial` because their examples could seed a
test, but even those lack thresholds, tolerances and edge cases.

This is the single largest barrier to a testable Engineering Execution Specification
and is recorded as `CLAR-086`.

### 5.5 Missing data-model requirements

- No relationship cardinalities are stated anywhere (product→workflow is 1:N by
  implication only; order→batch is not stated; batch→operation is not stated).
- No identifier schemes (§CLAR-020).
- No soft-delete / archival flag model, despite §2.1 requiring archival.
- No versioning model for formulas, quality checks or reporting-field definitions,
  although §4.3 versions workflows. A reporting field changed mid-order is an
  unhandled case.

---

## 6. Dependency Analysis

### 6.1 Requirement dependency chains

| Chain | Path | Consequence if unresolved |
|---|---|---|
| D1 | Material calc → UoM master → material master → formula definitions | Calculation engine cannot be built |
| D2 | Inventory states → inventory transactions → execution actuals | Inventory cannot reconcile with production |
| D3 | Batch → execution actuals → raw-material lots | Traceability claim (§24.6) is unachievable |
| D4 | Rework → defective-unit holding state → batch → workflow versioning | Defective units have nowhere to live |
| D5 | ETA / Gantt → working calendar → scheduling → operation actuals | Phase 6 blocked |
| D6 | Wage earnings → attendance → shift calendar | Wage scope undecidable |
| D7 | Costing (unresolved) → inventory values + machine hours + wages | Cannot be scoped at all |
| D8 | CRM → customer master → order intake | CRM unbuildable |
| D9 | Quality gate → finished-goods receipt → finished-goods inventory | FG may be received without inspection |
| D10 | Recommendations → compatibility matrix → machine/skill masters | Engine has no input data |

### 6.2 Module dependency matrix

`X` = row depends on column.

| Module | Product | Workflow | Material | Inventory | Machine | Operator | Order | Execution | Quality | Batch | Rework | Schedule | Audit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Product | | | X | | | | | | | | | | |
| Workflow | X | | X | | X | X | | | | | | | |
| Material calc | X | X | X | X | | | | | | | | | |
| Inventory | | | X | | | | X | X | | | | | X |
| Machine | | X | | | | | | X | | | | X | X |
| Operator | | X | | | X | | | X | | | | X | X |
| Production order | X | X | X | X | X | X | | | | | | X | X |
| Execution | | X | | X | X | X | X | | X | X | | | X |
| Quality | | X | | | X | X | X | X | | X | X | | X |
| Batch | | | | X | | | X | X | X | | X | | X |
| Rework | | X | X | X | X | X | X | X | X | X | | X | X |
| Scheduling | | X | X | X | X | X | X | | | X | X | | |
| Gantt / ETA | | | | | X | X | X | X | | X | X | X | |
| CRM | X | | | | | | X | | | | | | |

**Reading:** Rework and Scheduling are the most dependent modules. Rework depends on
eleven other modules, yet it appears in Phase 5 alongside batch management. Any change
to batch, inventory or workflow semantics propagates into rework.

### 6.3 Phase-plan conflicts (§28)

| # | Finding | Severity |
|---|---|---|
| P-1 | Phase 1 includes "Operator management" including wage structure, but wage *computation* depends on attendance/shifts, which are unresolved and appear in no phase | HIGH |
| P-2 | Phase 4 introduces defect reporting; Phase 5 introduces quality management, yet §13 requires quality integrated into *every* operation (C-12) | HIGH |
| P-3 | Phase 3 introduces finished-goods receipt; Phase 5 introduces batch tracking, so FG could be received before batches exist | HIGH |
| P-4 | Phase 6 (Gantt, ETA) requires a working calendar that is never specified | HIGH |
| P-5 | Phase 4 creates production orders with an optional customer, but customer master arrives in Phase 7 | MEDIUM |
| P-6 | Phase 3 requires formula configuration (§6.3) but no formula-authoring UI is scheduled | MEDIUM |
| P-7 | "Notification System" is in the architecture (§23) and required by §13.3, but appears in no phase | MEDIUM |

---

## 7. Classification Reconciliation

| Class | Rows | Notes |
|---|---|---|
| `CONFIRMED` | 119 | Includes requirements whose scope is confirmed while a rule is separately logged as `CLARIFICATION_REQUIRED` |
| `PROPOSED` | 1 | REQ-FUNC-125 (CRM module scope) |
| `ASSUMPTION` | 0 | Deliberate: no business rule was assumed |
| `CLARIFICATION_REQUIRED` | 44 | Each has at least one CLAR record |
| `DEFERRED` | 4 | REQ-FUNC-068, REQ-FUNC-070, REQ-OPS-011, REQ-OPS-013 |
| **Total** | **168** | 168 unique requirement IDs, no duplicates |

Gap severity across the same 168 rows: `MAJOR` 68, `PARTIAL` 83, `NONE` 17.

Requirement IDs are stable and must not be renumbered. New requirements receive the
next number in their series.

### 7.1 Engineering assumptions used by this analysis

These are **analysis assumptions**, not business rules, and they do not change the PRD:

1. §25 is a valid confirmation baseline for *scope* only.
2. §26 letters are unusable until the original question set is supplied.
3. Where §25 and a body section conflict on *detail* (not scope), the body section is
   treated as the richer statement and the conflict is logged.
4. `AGENTS.md` §5 security mandates are treated as project requirements even though
   they are absent from the PRD.

---

## 8. Highest-Risk Areas

| Rank | Area | Why |
|---|---|---|
| 1 | Admin edit vs immutability (C-01) | Determines the shape of every historical table |
| 2 | §26 answer register (C-11) | 34 answers may already exist; re-asking wastes the owner's time, ignoring them risks contradiction |
| 3 | Traceability without lots (REQ-DATA-006) | A headline promise of the PRD is currently unimplementable |
| 4 | Yield propagation and partial production (C-09, REQ-FUNC-096) | Core manufacturing arithmetic |
| 5 | Defective-unit holding (REQ-FUNC-104) | Rework has no inventory anchor |
| 6 | No working calendar (REQ-FUNC-116) | Blocks scheduling, ETA and Gantt |
| 7 | No acceptance criteria (5.4) | Nothing is testable |
| 8 | Wage scope (C-03) | Affects scope, data model and costing |

---

## 9. What This Report Does Not Do

- It does not modify `Project_PRD.1.1.md` or `Project_PRD.1.0.md`.
- It does not invent business rules. Where behaviour was missing, a question was
  recorded instead of an assumption.
- It does not create implementation tasks, sprints, milestones or tickets.
- It does not approve anything. `PROPOSED` items remain proposals.
- It does not treat agent recommendations as decisions.

---

## 10. Next Steps

**Superseded in part on 2026-12-01.** Requirement analysis is paused
(`.ai/decisions/ADR-0002-ENGINEERING-PHASE-TRANSITION.md`). Bulk answering of the
register has stopped; unresolved records keep their current statuses.

1. ~~Owner answers the questions in the register~~ — replaced by ADR-0002 P6: a
   single record is raised only when it actually blocks the work in hand.
2. Answers are recorded in the register with status `ANSWERED`, then `APPROVED`.
3. Only approved answers may be promoted into a PRD change proposal
   (`.ai/requirements/proposals/`), following `AGENTS.md` §2.
4. Acceptance criteria are written per requirement once behaviour is approved.
5. The Engineering Execution Specification is produced from the approved baseline.
   Requirements whose behaviour is unresolved are marked as such rather than
   filled in.

---

**End of Requirement Gap Report**
