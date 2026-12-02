# MOD-SCH-01 — Scheduling and Resource Recommendation

| Field | Value |
|---|---|
| Module ID | `MOD-SCH-01` |
| Layer | Operations / Planning |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §11, §17; CLAR-003, CLAR-061 |

## 1. Purpose and business responsibility

Produce explainable material/machine/operator recommendations and proposed schedules, and
detect resource conflicts. Recommendations are advisory; managers retain final assignment
control unless a rule is explicitly configured otherwise (PRD §11.4).

## 2. Functional scope

- Recommendation rules and preferred/alternative/incompatible classification (PRD §11).
- Schedule proposal from workflow dependencies, durations, availability, priority,
  maintenance, existing orders, rework and supplementary batches (PRD §17).
- Conflict detection: machine/operator double-booking, material shortage, maintenance,
  dependency conflicts (PRD §17.2).
- ETA inputs for monitoring (with `MOD-MON-01`).

## 3. Out-of-scope responsibilities

- Approving or owning the production order (`MOD-ORD-01`).
- Executing operations (`MOD-EXE-01`).
- Owning machine/operator master data (`MOD-MCH-01`, `MOD-OPR-01`).
- Owning inventory balances (`MOD-INV-01`).

## 4. Data ownership

Owns recommendation rules, schedule proposals, schedule slots/assignments and conflict
records. References orders and resource masters by identifier.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-WF-01` | Operation dependencies/durations |
| `MOD-ORD-01` | Demand to schedule |
| `MOD-MCH-01`, `MOD-OPR-01` | Availability/skills |
| `MOD-INV-01` | Material availability |
| `MOD-BAT-01` | Supplementary/rework batch context |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Reads orders; writes schedule references back through the order contract. Order does
  **not** import scheduling internals, avoiding a cycle.
- Schedule/ETA feed `MOD-MON-01`; assignments feed `MOD-EXE-01`.

## 7. Relevant PRD sections

§11.1–§11.4, §17.1–§17.2, §18.3.

## 8. Relevant approved clarification IDs

CLAR-061.9–.10, CLAR-003 (R2), CLAR-024 (selection is explicit, never automatic).

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-065/066 (advisory vs automatic, assignment authority, calendar/conflicts).
These block automation policy; advisory recommendation scope is defined by the PRD.

## 10. Proposed implementation sequence

Phase 6, after orders, inventory and batch context.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
