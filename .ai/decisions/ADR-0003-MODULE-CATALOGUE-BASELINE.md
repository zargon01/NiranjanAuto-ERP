# ADR-0003: Module Catalogue and Dependency Boundaries

**Project:** Niranjan Auto ERP
**Status:** ACCEPTED
**Decision type:** Engineering architecture (module boundaries)
**Decision Authority:** Project Owner
**Date:** 2026-12-01
**Supersedes:** none
**Related:** ADR-0001 (technology stack), ADR-0002 (engineering phase transition)

## 1. Context

A first engineering module catalogue was produced on `docs/engineering-baseline` under
ADR-0002. It proposed 18 modules derived from `Project_PRD.1.1.md`, the §6.2 dependency
matrix in `REQUIREMENT_GAP_REPORT.md`, and the `APPROVED` clarification records.

An architecture review raised six amendments:

1. `FND-03` file/attachment capability must be optional, not a mandatory prerequisite.
2. `INV-01` owns balances/reservations/transactions; `ORD-01` consumes inventory
   interfaces; `INV-01` must not depend on `ORD-01`.
3. `BAT-01` owns batch identity/genealogy; `QC-01` owns quality decisions; batch access
   must not create a reverse dependency.
4. `RWK-01 → SCH-01` scheduling must be optional unless an approved requirement makes it
   mandatory.
5. Audit integration is defined by an event contract; consistency/failure semantics are
   deferred to the EES.
6. Relationships must be explicitly classified as mandatory dependency, optional
   integration, data reference, or command/event interface.

The project owner has reviewed and approved the revised catalogue and boundaries.

## 2. Decision

The proposed 18-module catalogue and its revised dependency boundaries are **APPROVED**
as the engineering module baseline.

Approved elements:

- Module IDs and names (`MOD-FND-01` … `MOD-MON-01`).
- Module purposes, scope and out-of-scope responsibilities as documented.
- The four-way relationship classification.
- The mandatory dependency graph and its acyclic layering.
- The treatment of `FND-03` and `RWK-01 → SCH-01` as optional integrations.
- The one-way data references `QC-01 → BAT-01` (`batch_id`) and `INV-01 → ORD-01`
  (`order_id`).
- The audit-event contract ownership by `MOD-FND-02`.

Authoritative record: `.ai/context/modules/MODULE_CATALOGUE.md`.

## 3. Scope of this approval

This approval covers **module boundaries and dependencies only**. It does **not**:

- approve application implementation or any delivery milestone;
- approve a database schema, API contract, or technology selection beyond ADR-0001;
- resolve, promote or close any clarification record;
- approve any engineering answer to the open EES questions;
- replace the PRD or any prior ADR.

Implementation remains `NOT_STARTED`.

## 4. Items intentionally left open

### Requirement clarifications (unchanged status)

CLAR-015, CLAR-019, CLAR-028, CLAR-029/030/031/032/033, CLAR-036/037, CLAR-039/040/041,
CLAR-049/050/051/052, CLAR-053–056, CLAR-058/059, CLAR-064, CLAR-065/066, CLAR-070,
F-R1, G8, CLAR-061 P2/P4/P9, and the CRM customer-scope records remain `OPEN` exactly as
recorded. This ADR does not answer them.

### Engineering design questions (deferred to the EES)

1. Audit transaction consistency: same-transaction write vs transactional outbox.
2. Audit failure handling: block, retry, or compensate.
3. Audit event idempotency and ordering.
4. Whether rework scheduling ever becomes mandatory (dependent on CLAR-065/066).
5. Whether batch access by `QC-01` uses a BAT read-only lookup or a monitoring read model.
6. Whether `FND-03` configuration and file storage remain one module or split later.

## 5. Consequences

### Positive

- Engineering can proceed against a stable, owner-approved module baseline.
- Optional capabilities no longer constrain unrelated core work.
- The dependency graph is acyclic and machine-verifiable.

### Negative and accepted

- Some module boundaries may need revision when open clarifications are answered.
- The EES must still settle the deferred integration questions before implementation.

## 6. Approval record

| Field | Value |
|---|---|
| Approved by | Project Owner |
| Approval date | 2026-12-01 |
| Basis | Architecture review of the 18-module catalogue and six required amendments |
| Status after approval | Catalogue: APPROVED (boundaries); implementation: NOT_STARTED |
| Open requirements | Unchanged; none resolved by this decision |

## 7. Final decision

The 18-module catalogue and its revised dependency boundaries are accepted as the
engineering module baseline. All unresolved requirements and engineering design questions
remain open.
