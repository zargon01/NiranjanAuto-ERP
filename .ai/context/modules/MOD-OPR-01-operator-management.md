# MOD-OPR-01 — Operator and Workforce Management

| Field | Value |
|---|---|
| Module ID | `MOD-OPR-01` |
| Layer | Master Data |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §10; CLAR-005, CLAR-007, CLAR-061 |

## 1. Purpose and business responsibility

Own operator profiles, skills, availability and assignment facts used by scheduling and
execution, while protecting sensitive personal data. Exposes a simple task-oriented view
to operators through `MOD-EXE-01`.

## 2. Functional scope

- Operator profile data (PRD §10.1) with field-level access restriction.
- Configurable skills/qualifications and experience.
- Wage structure (data only; payroll computation is out of scope per PRD §10.2).
- Availability/workload facts for scheduling.
- Performance facts derived from execution (read model).

## 3. Out-of-scope responsibilities

- Payroll calculation (PRD §10.2 — separate future module).
- Account authentication (`MOD-FND-01`).
- Assigning operators to operations (`MOD-SCH-01`).
- Full HR/workforce management (future scope).

## 4. Data ownership

Owns operator profiles, skills, wage structure and availability. Execution owns actual
operation assignments and results.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-MCH-01` | Machine familiarity/compatibility references |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Read contract for skills/availability consumed by `MOD-WF-01`, `MOD-SCH-01`,
  `MOD-EXE-01`, `MOD-MON-01`.
- Sensitive fields never exposed through the operator view.

## 7. Relevant PRD sections

§10.1–§10.5, §11.3, §17; §25 decisions 17, 20.

## 8. Relevant approved clarification IDs

CLAR-005, CLAR-007, CLAR-061.15–.17, CLAR-003 (B7/R3 separation of duties).

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-039/040/041/064 (shift model, capacity, availability semantics) and operator
PII visibility boundaries where not already settled. Wage *computation* remains out of scope.

## 10. Proposed implementation sequence

Phase 1 (master data), alongside machine master.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
