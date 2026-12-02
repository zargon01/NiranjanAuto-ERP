# MOD-EXE-01 — Production Execution

| Field | Value |
|---|---|
| Module ID | `MOD-EXE-01` |
| Layer | Operations |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §12, §16; CLAR-003, CLAR-061 |

## 1. Purpose and business responsibility

Own operation-level execution records: planned vs actual quantities, timing, assigned
resources, status transitions and the operator task surface. Actual records never
overwrite planned values.

## 2. Functional scope

- Operation execution records and statuses (PRD §12.1–§12.2).
- Planned/actual separation and deviation capture (PRD §12.3).
- Operator task list, start/pause/resume/complete and configured reporting fields.
- Material consumption/issue requests through the inventory ledger.
- Output, good/defective/scrap/byproduct quantity capture feeding quality and batch.
- Execution attachments and remarks (files via `MOD-FND-03`).

## 3. Out-of-scope responsibilities

- Quality inspection policy (`MOD-WF-01` config / `MOD-QC-01` records).
- Batch genealogy (`MOD-BAT-01`).
- Rework cycles (`MOD-RWK-01`).
- Inventory balances (`MOD-INV-01`).

## 4. Data ownership

Owns operation execution records, execution status history, actual quantities and
operator submissions. References order, workflow version, machine, operator and batch.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-WF-01` | Operation definitions and reporting fields |
| `MOD-ORD-01` | Order context and pinned plan |
| `MOD-INV-01` | Consumption/issue/return postings |
| `MOD-MCH-01`, `MOD-OPR-01` | Assigned resources |

**Optional integrations:**

| Integration | Purpose | Required when |
|---|---|---|
| `MOD-FND-03` | Attachment capability for execution photos/remarks | Only when a configured reporting field or workflow requires a file; execution proceeds without it |

**Data references:** none.

## 6. Interfaces and interactions

- Emits execution events consumed by `MOD-QC-01`, `MOD-BAT-01`, `MOD-MON-01`.
- Quality gating uses the quality-check configuration owned by `MOD-WF-01`, not a
  dependency on the Quality module's internals.

## 7. Relevant PRD sections

§12.1–§12.3, §16.3, §25 decisions 21–25.

## 8. Relevant approved clarification IDs

CLAR-003 (B1), CLAR-061.18–.22, CLAR-061.17, CLAR-005 (H7).

## 9. Known unresolved requirement dependencies

`OPEN`: execution deviation approval details and partial-production handling depend on
**CLAR-019**; mandatory-reason coverage (CLAR-070) is `OPEN`. Core planned/actual tracking
is defined by the approved baseline.

## 10. Proposed implementation sequence

Phase 5, after orders and inventory ledger.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
