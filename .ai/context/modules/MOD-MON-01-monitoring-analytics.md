# MOD-MON-01 — Monitoring, Gantt, ETA and Analytics

| Field | Value |
|---|---|
| Module ID | `MOD-MON-01` |
| Layer | Monitoring (read-side) |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §18; CLAR-061 |

## 1. Purpose and business responsibility

Provide the Gantt chart, production dashboard and ETA/analytics read models. This is a
consumer of other modules' data; it owns no operational source of truth.

## 2. Functional scope

- Gantt view: orders, operations, planned/actual times, progress, resources, dependencies,
  delays, ETA, rework and supplementary batches (PRD §18.1).
- ETA calculation from remaining durations, availability, delays, shortages, rework/batches
  (PRD §18.3).
- Dashboard metrics and production health indicators (PRD §18.4–§18.5).

## 3. Out-of-scope responsibilities

- Any write to operational records.
- Business decisions or approvals.
- Owning execution, schedule, inventory or quality data.

## 4. Data ownership

Owns derived read models, projections and cached analytics only. All source data belongs
to the producing modules.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01` | Access control |
| `MOD-ORD-01`, `MOD-EXE-01`, `MOD-BAT-01` | Order/execution/batch facts |
| `MOD-MCH-01`, `MOD-OPR-01` | Utilisation/workload facts |
| `MOD-SCH-01`, `MOD-RWK-01`, `MOD-QC-01` | Schedule/ETA, rework, quality facts |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Pure downstream consumer; no module depends on `MOD-MON-01`, preventing cycles.
- Read/query contracts plus event-driven projections.

## 7. Relevant PRD sections

§18.1–§18.5, §25 decisions 26–27, 37.

## 8. Relevant approved clarification IDs

CLAR-061 (monitoring references), CLAR-009 (audit views).

## 9. Known unresolved requirement dependencies

`OPEN`: analytics/performance metrics detail; ETA rules depend on CLAR-065/066. Read-only
reporting scope is defined by the PRD.

## 10. Proposed implementation sequence

Phase 7 (after operational modules produce data).

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
