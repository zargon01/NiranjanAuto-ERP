# MOD-CALC-01 — Material Calculation Engine

| Field | Value |
|---|---|
| Module ID | `MOD-CALC-01` |
| Layer | Manufacturing Configuration / Calculation |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §6; CLAR-024, 025, 026, 027, 012, 087 |

## 1. Purpose and business responsibility

Compute required raw material for a product/workflow/quantity using approved,
configurable calculation rules. Estimates are explainable, versioned and preserved;
actual consumption is never overwritten by a recalculation.

## 2. Functional scope

- Candidate-stage and final-stage calculation inputs and outputs.
- Sheet/stock fit evaluation and simple-shape proxies per approved rules.
- Decimal precision and single-rounding-boundary behaviour (CLAR-026).
- Manager/admin overrides with preserved original values, reason and approval rules.
- Reproducible, versioned calculation records and recalculation that does not mutate
  approved values or actual consumption.

## 3. Out-of-scope responsibilities

- Automatic stock selection/substitution (explicitly prohibited).
- Full nesting optimisation (not approved).
- Inventory balances (`MOD-INV-01`).
- Manufacturing workflow definition (`MOD-WF-01`).

## 4. Data ownership

Owns calculation definitions/snapshots and override records. Reference-only access to
material master, workflow versions and inventory availability.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-MDM-01` | Material/UoM properties |
| `MOD-WF-01` | Operation material requirements |
| `MOD-INV-01` | Availability read for fit/selection context |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Calculation contract consumed by `MOD-ORD-01` (planning) and `MOD-RWK-01` (rework).
- Preserves an immutable snapshot referenced by the order.

## 7. Relevant PRD sections

§6.1–§6.5, §25 decisions 7–8; §24.

## 8. Relevant approved clarification IDs

CLAR-024, CLAR-025, CLAR-026, CLAR-027, CLAR-012, CLAR-087 (W/V series relevant to
material), CLAR-003 (B1/B2–B5).

## 9. Known unresolved requirement dependencies

`OPEN`: **CLAR-028** (recalculation triggers; override survival across recalculation).
This blocks automatic recalc policy; manual calculation and snapshot preservation can
still be scoped to the approved rules.

## 10. Proposed implementation sequence

Phase 3, after workflow, material master and inventory read contracts.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
