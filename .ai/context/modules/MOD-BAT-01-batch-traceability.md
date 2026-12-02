# MOD-BAT-01 — Batch and Traceability

| Field | Value |
|---|---|
| Module ID | `MOD-BAT-01` |
| Layer | Inventory / Traceability |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §14; CLAR-061, CLAR-003 |

## 1. Purpose and business responsibility

Own production batches, supplementary batches and the traceability links between order,
operations, material consumption, output and downstream batches. Quantities and genealogy
are authoritative here; quality and rework reference batches rather than owning them.

## 2. Functional scope

- Batch records: quantities, good/defective, status, parent order.
- Supplementary batch creation linked to the original order/batch (PRD §14.1–§14.2).
- Partial-production batch structure and merge/split references where approved.
- Material/machine/operator/operation/defect traceability links (PRD §14.5).
- Finished-goods association.

## 3. Out-of-scope responsibilities

- Inventory balances (`MOD-INV-01`).
- Quality decisions (`MOD-QC-01`).
- Rework execution (`MOD-RWK-01`).
- Scheduling (`MOD-SCH-01`).

## 4. Data ownership

Owns batch records, supplementary-batch links and traceability edges. References execution,
inventory and quality records; does not mutate them.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-ORD-01` | Batch belongs to an order |
| `MOD-EXE-01` | Operation output forms batches |
| `MOD-INV-01` | Material/output references |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Exposes a **read-only batch lookup** (`batch_id` → identity/genealogy) used by
  `MOD-QC-01`, `MOD-RWK-01`, `MOD-SCH-01`, `MOD-MON-01`.
- Quality results are received as **events / data references**; this module does not own
  inspection results, defects or quality decisions, and never calls the Quality module to
  obtain a decision.
- Quality and rework link by `batch_id`; Batch does not import their internals.

## 7. Relevant PRD sections

§14.1–§14.5, §15.3, §18.1.

## 8. Relevant approved clarification IDs

CLAR-061.20–.21, CLAR-003 (B1), CLAR-087 (V-series batch linkage).

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-053–056 (batch statuses, merge genealogy, yield propagation), CLAR-030
(lot linkage). These block detailed genealogy rules; the batch record and link model can
be scoped conservatively.

## 10. Proposed implementation sequence

Phase 5, after execution; before rework and scheduling refinement.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
