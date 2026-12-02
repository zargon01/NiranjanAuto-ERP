# MOD-RWK-01 — Rework Management

| Field | Value |
|---|---|
| Module ID | `MOD-RWK-01` |
| Layer | Operations |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §15; CLAR-061, CLAR-003 |

## 1. Purpose and business responsibility

Own rework as a separate manufacturing cycle linked to the original order, batch and
defect. Rework never reopens or overwrites the original operation; it has its own
workflow, schedule, execution and final inspection.

## 2. Functional scope

- Rework-cycle creation from a quality/defect outcome (PRD §15.1).
- Rework workflow selection, additional material calculation and resource needs.
- Separate schedule and execution history (via shared modules).
- Traceability links: original order, batch, operation, defect, rework operations,
  final result (PRD §15.3).
- Final inspection outcome feeding disposition.

## 3. Out-of-scope responsibilities

- Original production execution (`MOD-EXE-01`).
- Quality inspection recording policy (`MOD-QC-01`).
- Batch genealogy ownership (`MOD-BAT-01`).
- Inventory balances (`MOD-INV-01`).

## 4. Data ownership

Owns rework-cycle records and their links. References original order/batch/defect and
rework workflow/execution; does not own those records.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-WF-01` | Rework workflow definition |
| `MOD-MDM-01`, `MOD-CALC-01` | Additional material requirements |
| `MOD-INV-01` | Material issue/consumption |
| `MOD-MCH-01`, `MOD-OPR-01` | Resources |
| `MOD-ORD-01` | Original order |
| `MOD-EXE-01` | Original execution reference |
| `MOD-QC-01` | Defect/disposition input |
| `MOD-BAT-01` | Original/supplementary batch |

**Optional integrations:**

| Integration | Purpose | Required when |
|---|---|---|
| `MOD-SCH-01` | Rework scheduling | Only when a rework cycle requires scheduling; the rework cycle itself must not presuppose any scheduling or assignment rule |

**Data references:** none.

## 6. Interfaces and interactions

- Creates a rework cycle consumed via events by `MOD-EXE-01`, `MOD-MON-01`, and
  optionally `MOD-SCH-01`.
- All mandatory dependencies point inward to the original records; no reverse dependency
  exists.
- Rework scheduling is **not** a mandatory dependency. No rework scheduling, sequencing or
  assignment rules are defined here; automation policy remains `OPEN` under CLAR-065/066.

## 7. Relevant PRD sections

§15.1–§15.3, §25 decision 32.

## 8. Relevant approved clarification IDs

CLAR-061.20–.21, CLAR-087 (V-series rework), CLAR-003 (B1), CLAR-009.

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-053–056 (batch linkage/status) and CLAR-058/059 (reclassification) affect
rework edge cases; not the core separate-cycle model.

## 10. Proposed implementation sequence

Phase 6 (most dependent business module; after batch, quality, scheduling).

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
