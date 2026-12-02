# MOD-MCH-01 — Machine Management

| Field | Value |
|---|---|
| Module ID | `MOD-MCH-01` |
| Layer | Master Data |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §9; CLAR-005, CLAR-007, CLAR-061 |

## 1. Purpose and business responsibility

Own the central machine master and the machine facts used by workflow requirements,
scheduling and execution: capabilities, status, availability, maintenance and utilisation.

## 2. Functional scope

- Machine identity and technical specifications (PRD §9.1).
- Configurable machine status and availability.
- Assignment of machines to workflow operations (records; actual selection by schedule).
- Maintenance history/schedules and breakdown/downtime records.
- Utilisation facts derived from execution (read model).

## 3. Out-of-scope responsibilities

- Deciding which machine an order uses (`MOD-SCH-01`).
- Production execution records (`MOD-EXE-01`).
- Workflow operation definitions (`MOD-WF-01`).

## 4. Data ownership

Owns machine master records, machine status/availability and maintenance records.
Execution owns the actual operating records that reference machines.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Read contract for machine capability/availability consumed by `MOD-WF-01`,
  `MOD-SCH-01`, `MOD-EXE-01`, `MOD-MON-01`.
- Machine status changes emitted as events for monitoring.

## 7. Relevant PRD sections

§9.1–§9.4, §11.2, §17, §18.4; §25 decisions 15–16.

## 8. Relevant approved clarification IDs

CLAR-007, CLAR-005, CLAR-061.15–.17, CLAR-003 (B-series resource boundaries).

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-039/040/041/064 (machine states, capacity units, maintenance semantics).
These block detailed state machines, not the master record and reference contract.

## 10. Proposed implementation sequence

Phase 1 (master data), alongside product/material masters.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
