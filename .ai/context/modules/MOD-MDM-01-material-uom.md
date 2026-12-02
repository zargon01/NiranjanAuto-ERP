# MOD-MDM-01 — Material and Unit-of-Measure Master

| Field | Value |
|---|---|
| Module ID | `MOD-MDM-01` |
| Layer | Master Data |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §6, §7, §24; CLAR-012, CLAR-024, CLAR-026 |

## 1. Purpose and business responsibility

Provide the single, shared material master and units of measurement used by calculation,
inventory, workflow and production. Material and UoM definitions are singular; other
modules reference them rather than redefining them.

## 2. Functional scope

- Material identity, type, grade and dimensions; supplier/purchase fields where approved.
- Base units and approved conversion factors.
- Versioned material properties needed by calculation (e.g. density, thickness) where approved.
- Activation/archival status.

## 3. Out-of-scope responsibilities

- Stock quantities and balances (`MOD-INV-01`).
- Material selection or substitution decisions (`MOD-CALC-01` / manager).
- Product definitions (`MOD-PRD-01`).

## 4. Data ownership

Owns material master records, UoM definitions and conversion factors. Inventory owns the
quantities that reference these records.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01` | Access control |
| `MOD-FND-02` | Audit of master-data changes |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Read contract for material/UoM facts consumed by `MOD-PRD-01`, `MOD-WF-01`,
  `MOD-CALC-01`, `MOD-INV-01`, `MOD-ORD-01`.
- No other module writes material master data.

## 7. Relevant PRD sections

§6.1 (calculation inputs), §7.2 (raw material inventory), §24, §25.

## 8. Relevant approved clarification IDs

CLAR-012 (T1–T11), CLAR-024, CLAR-026 (precision), CLAR-003 (versioning of definitions).

## 9. Known unresolved requirement dependencies

Material-property and conversion details beyond the approved baseline remain `OPEN`;
missing physical properties must never be assumed (see `manufacturing-domain-engineering`).

## 10. Proposed implementation sequence

Phase 1 (master data), before calculation and inventory.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
