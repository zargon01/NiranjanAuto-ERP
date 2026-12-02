# MOD-ORD-01 — Production Order Management

| Field | Value |
|---|---|
| Module ID | `MOD-ORD-01` |
| Layer | Operations |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §5; CLAR-003, CLAR-025, CLAR-061 |

## 1. Purpose and business responsibility

Own the production order lifecycle: creation, plan approval, pinned workflow version and
calculation snapshot, and the planning hand-off for resources and schedule. Preserves the
original plan separately from actual execution.

## 2. Functional scope

- Order creation fields (PRD §5.1): number, product, workflow+version, quantity, priority,
  completion date, customer reference, instructions.
- Planning orchestration: request calculation, availability and recommendations.
- Manager plan review/approval (PRD §5.3).
- Revision and cancellation handling within approved boundaries.
- Pinned snapshot of workflow version and approved material plan.

## 3. Out-of-scope responsibilities

- Defining workflows (`MOD-WF-01`) or calculating material (`MOD-CALC-01`).
- Executing operations (`MOD-EXE-01`).
- Owning schedule slots (`MOD-SCH-01`).
- Owning inventory balances (`MOD-INV-01`).

## 4. Data ownership

Owns production orders, order plan revisions, approval history and pinned snapshots.
References product, workflow version, materials and schedule by identifier.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-PRD-01` | Product selection |
| `MOD-WF-01` | Workflow/version to pin |
| `MOD-MDM-01`, `MOD-CALC-01` | Material requirements |
| `MOD-MCH-01`, `MOD-OPR-01` | Resource candidates |
| `MOD-INV-01` | Availability queries and reservation requests through INV-01's defined interfaces |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Requests reservations and reads availability **only** through `MOD-INV-01` interfaces;
  it never writes inventory records directly.
- Emits order events consumed by `MOD-SCH-01`, `MOD-EXE-01`, `MOD-MON-01`, `MOD-CRM-01`.
- Does **not** depend on scheduling internals; schedule references are attached by
  `MOD-SCH-01` through the order contract.

## 7. Relevant PRD sections

§5.1–§5.5, §14.4, §25 decisions 9–10, 21–25.

## 8. Relevant approved clarification IDs

CLAR-003 (B5–B7), CLAR-061.10–.11, CLAR-025 (I8), CLAR-024 (C5/C23), CLAR-004.

## 9. Known unresolved requirement dependencies

`OPEN`: **CLAR-019** (production-order lifecycle and approval transition) and **CLAR-028**
(recalculation). These block the full state machine; creation and snapshotting can be
scoped conservatively.

## 10. Proposed implementation sequence

Phase 4, after workflow, calculation and inventory.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
