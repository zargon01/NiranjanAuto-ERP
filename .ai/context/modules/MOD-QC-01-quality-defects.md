# MOD-QC-01 — Quality and Defect Management

| Field | Value |
|---|---|
| Module ID | `MOD-QC-01` |
| Layer | Operations / Quality |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §13; CLAR-061 |

## 1. Purpose and business responsibility

Own inspection and defect records and quality decisions. Quality checks are configured per
operation by `MOD-WF-01`; this module records their outcomes and the resulting disposition
without altering original production results.

## 2. Functional scope

- Defect recording (quantity, category, description, photos, timestamp, operation,
  machine, batch) per PRD §13.1.
- Inspection result records against configured checks.
- Deviation recording, verification and approve/reject workflow (PRD §13.3).
- Quality disposition (accept/reject/rework referral/scrap) preserved historically.

## 3. Out-of-scope responsibilities

- Configuring inspection parameters (`MOD-WF-01`).
- Executing operations or changing actual quantities (`MOD-EXE-01`).
- Rework execution (`MOD-RWK-01`).
- Batch genealogy (`MOD-BAT-01`).

## 4. Data ownership

Owns inspection records, defect records and quality decisions. References execution,
batch, machine, operator and order by identifier; never mutates their records.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-EXE-01` | Inspected execution output |
| `MOD-WF-01` | Configured quality checks |
| `MOD-MCH-01`, `MOD-OPR-01` | Attribution |

**Optional integrations:**

| Integration | Purpose | Required when |
|---|---|---|
| `MOD-FND-03` | Defect/inspection photographs | Only when a configured inspection field requires a file |

**Data references:**

| Reference | Target | Access method |
|---|---|---|
| `batch_id` | `MOD-BAT-01` | Opaque identifier stored by QC. Batch details are read through BAT's read-only lookup; QC never mutates batch data and BAT never depends on QC. |

## 6. Interfaces and interactions

- Emits quality events consumed by `MOD-BAT-01`, `MOD-RWK-01`, `MOD-MON-01`.
- Batch context is linked by `batch_id` only (data reference). Quality decisions remain
  owned by this module; Batch never owns or rewrites them.
- No mandatory dependency on Batch or Rework internals.

## 7. Relevant PRD sections

§13.1–§13.3, §25 decisions 30, 32; §24.

## 8. Relevant approved clarification IDs

CLAR-061.24–.25, CLAR-003 (B1), CLAR-009 (audit).

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-049/050/051/052 (inspection result values, gate configuration, rejected-unit
routing). These block detailed quality semantics; record-keeping scope is otherwise defined.

## 10. Proposed implementation sequence

Phase 5, after execution records exist.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
