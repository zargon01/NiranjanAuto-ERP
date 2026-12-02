# MOD-WF-01 — Manufacturing Workflow and Versioning

| Field | Value |
|---|---|
| Module ID | `MOD-WF-01` |
| Layer | Manufacturing Configuration |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §4, §12, §16; CLAR-003, CLAR-024, CLAR-061 |

## 1. Purpose and business responsibility

Own configurable manufacturing workflows: operations, DAG dependencies, resource and
material requirements, quality checks and per-operation reporting-field configuration.
Workflows are product-scoped, versioned and never hardcoded.

## 2. Functional scope

- Workflow designer model: add/edit/remove/arrange operations, define dependencies (DAG).
- Operation properties from PRD §4.8, including machine/operator/material requirements,
  expected durations, inputs/outputs, waste, quality checks and reporting fields.
- Workflow versioning; immutable versions once used by an order.
- Operator interface field configuration (PRD §16) attached to operations.

## 3. Out-of-scope responsibilities

- Selecting a workflow for an order (`MOD-ORD-01`).
- Computing material quantities (`MOD-CALC-01`).
- Actual machine/operator assignment (`MOD-SCH-01` / `MOD-EXE-01`).
- Workflow lifecycle policy beyond the approved baseline (see §9).

## 4. Data ownership

Owns workflow definitions, versions, operations, operation dependencies, operation
requirements and reporting-field definitions. Orders own their pinned snapshots.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-PRD-01` | Workflows belong to a product |
| `MOD-MDM-01` | Material references |
| `MOD-MCH-01` | Machine-type references |
| `MOD-OPR-01` | Operator-skill references |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Versioned read contract consumed by `MOD-CALC-01`, `MOD-ORD-01`, `MOD-EXE-01`,
  `MOD-QC-01`, `MOD-RWK-01`, `MOD-SCH-01`.
- DAG validation rejects circular operation dependencies (PRD §4.7).

## 7. Relevant PRD sections

§4.1–§4.9, §12, §16.1–§16.2, §25 decisions 2–6.

## 8. Relevant approved clarification IDs

CLAR-061.2–.6, CLAR-003 (B2/B4/B5/R8), CLAR-024 (C1–C5, C23), CLAR-005 (H7, operator
surface).

## 9. Known unresolved requirement dependencies

`OPEN`: **CLAR-015** (workflow-version lifecycle: who publishes, in-flight switching).
This blocks publishing/activation semantics, not the definition model. Do not encode a
lifecycle policy before it is decided.

## 10. Proposed implementation sequence

Phase 2 (manufacturing configuration), after master data.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
