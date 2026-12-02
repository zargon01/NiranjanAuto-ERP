# MOD-INV-01 — Inventory and Ledger

| Field | Value |
|---|---|
| Module ID | `MOD-INV-01` |
| Layer | Inventory |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §7, §8; CLAR-003, CLAR-061, CLAR-087 |

## 1. Purpose and business responsibility

Own stock states and the authoritative inventory transaction ledger. Every balance is
derived from transactions; there is no manual balance edit. Byproduct and scrap
classification (PRD §8) is handled here because it changes inventory state.

## 2. Functional scope

- Inventory categories and states (raw material, byproduct, scrap, WIP, finished goods).
- Transaction types (receipt, reservation, issue, consumption, return, byproduct, scrap,
  adjustment, finished-goods receipt).
- Derived availability: available, reserved, issued, consumed, returned.
- Reservation and consumption integrity under concurrency.
- Byproduct/scrap recording and manager classification with audit.

## 3. Out-of-scope responsibilities

- Deciding material requirements (`MOD-CALC-01`).
- Production execution (`MOD-EXE-01`).
- Material master definitions (`MOD-MDM-01`).
- Automatic stock substitution (prohibited).

## 4. Data ownership

Owns inventory transactions and derived balances, reservations, byproduct and scrap
records. All other modules post movements through this module's ledger contract.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-MDM-01` | Material/UoM references |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Ledger posting contract consumed by `MOD-ORD-01` (reservation), `MOD-EXE-01`
  (issue/consumption/return), `MOD-QC-01` (scrap), `MOD-RWK-01`, `MOD-BAT-01`.
- Read-only availability contract consumed by `MOD-CALC-01`, `MOD-SCH-01`, `MOD-MON-01`.
- `MOD-INV-01` does **not** depend on `MOD-ORD-01`. Production-order identifiers stored on
  inventory transactions are opaque **data references** only; they create no module
  dependency and no reverse call.

## 7. Relevant PRD sections

§7.1–§7.5, §8.1–§8.3, §24; §25 decisions 11–14.

## 8. Relevant approved clarification IDs

CLAR-003 (B6, B10), CLAR-061.11–.14, CLAR-087 (W4, V7/V28/V35), CLAR-026 (precision).

## 9. Known unresolved requirement dependencies

`OPEN`: **CLAR-033** (stock-adjustment approval), CLAR-029/030/031/032 (locations, lots,
balance model detail), CLAR-036/037 (scrap taxonomy), CLAR-058/059 (reclassification).
These block the related sub-capabilities only; the ledger core is defined by the approved
baseline.

## 10. Proposed implementation sequence

Phase 3, after material master; foundation for orders and execution.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
