# MOD-FND-02 — Audit and Activity History

| Field | Value |
|---|---|
| Module ID | `MOD-FND-02` |
| Layer | Foundation |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §19, §24; CLAR-009, CLAR-003 |

## 1. Purpose and business responsibility

Provide the central, append-only record of significant actions. Audit records support
traceability and immutability of operational history. Corrections are compensating
records with a reason and approval, never in-place edits.

## 2. Functional scope

- Record user, action, entity, previous/updated values, timestamp, reason, related order.
- Cover the audited actions listed in PRD §19.3 (inventory adjustments, allocations,
  deviations, workflow changes, assignments, classifications, overrides, approvals,
  rework creation, configuration changes).
- Provide read access to authorised roles only.

## 3. Out-of-scope responsibilities

- Enforcing business rules in other modules.
- Application logging/telemetry (technical observability is separate infrastructure).
- Editing or deleting history through normal application operations.

## 4. Data ownership

Owns audit entries and their indexes. References external entities by identifier; does
not duplicate their business data.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01` | Actor identity and access control |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- **Audit-event contract** (`record(event)`) consumed by every domain module. Modules do
  not write audit storage directly; they submit events through this contract.
- Read/query contract for audit views, restricted by permission.
- Audit remains the owner of records; consuming modules retain ownership of their own
  business data and transactions.

### 6.1 Open engineering questions for the EES (not business decisions)

These are recorded, not resolved:

1. **Transaction consistency** — must a business write and its audit event commit in the
   same database transaction, or is a transactional-outbox / after-commit model required?
2. **Failure handling** — if audit persistence fails, does the business operation fail,
   retry, or proceed with a compensating record? This must follow approved audit
   requirements, not be invented here.
3. **Idempotency and ordering** — how duplicate or out-of-order events are detected.
4. **Coverage boundary** — which actions are mandatory-audited is defined by CLAR-009;
   modules must not extend that list unilaterally.

Do not implement a consistency mechanism before the EES decides it.

## 7. Relevant PRD sections

§19 (audit trail), §24 (architectural principles).

## 8. Relevant approved clarification IDs

CLAR-009 (M1–M9, N1–N7), CLAR-003 (decision 6), CLAR-061.23.

## 9. Known unresolved requirement dependencies

Retention/erasure periods (F-R1) remain `OPEN`; they affect retention policy, not the
ability to record audit events. Mandatory-reason coverage (CLAR-070) is `OPEN`.

## 10. Proposed implementation sequence

Phase 1 (foundation), immediately after `MOD-FND-01`.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
