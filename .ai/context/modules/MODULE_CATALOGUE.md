# Module Catalogue — Niranjan Auto ERP

| Field | Value |
|---|---|
| Document | Module catalogue and index |
| Status | **APPROVED (boundaries) — implementation NOT_STARTED** |
| Classification | Owner-approved module boundaries (ADR-0003); implementation and open requirements remain open |
| Date | 2026-12-01 |
| Approval | Project Owner, 2026-12-01 — `ADR-0003` |
| Branch | `docs/engineering-baseline` |
| Basis | `Project_PRD.1.1.md`, ADR-0001, ADR-0002, approved clarifications, `REQUIREMENT_GAP_REPORT.md` §6.2 |
| Scope | Owner-approved module catalogue (18 modules) |
| Review | Architecture-review amendments applied 2026-12-01; owner approved boundaries |

> **Governance.** Boundaries are approved by the project owner under `ADR-0003`. No
> `OPEN`/`DEFERRED` requirement or engineering design question is resolved here. Where an
> item is unresolved it remains listed as a blocker. Approving boundaries does **not**
> approve implementation, schema or API detail.

---

## 0. Relationship terminology

These four relationships are **not** interchangeable. Every dependency table in this
catalogue and in the module documents must classify each relationship.

| Term | Definition | Counted in the mandatory dependency graph? |
|---|---|---|
| **Mandatory module dependency** | The module cannot deliver its core responsibility without the target module's defined interface. Build ordering is constrained. | **Yes** |
| **Optional integration** | An enhancement used only when a feature is enabled (e.g. attachments, rework scheduling). Core operation must work when it is absent or unavailable. | **No** |
| **Data reference** | A stored identifier (e.g. `order_id`, `batch_id`) with no compile-time or runtime call dependency. Resolution happens at read/join time or via an explicitly optional lookup. | **No** |
| **Command/event interface** | A runtime call (command) or published event with a defined contract. An event subscription does **not** by itself create a reverse module dependency. | **Only if the publisher is a mandatory dependency for the caller** |

Rule: a target that is merely *referenced*, *optionally integrated* or *subscribed to* must
not be listed as a mandatory dependency.

---

## 1. Proposed modules

| ID | Module | Layer | Status | PRD | Depends on (mandatory only) |
|---|---|---|---|---|---|
| `MOD-FND-01` | Identity, Roles and Permissions | Foundation | APPROVED (boundaries) | §2, §24.9 | — |
| `MOD-FND-02` | Audit and Activity History | Foundation | APPROVED (boundaries) | §19 | FND-01 |
| `MOD-FND-03` | Platform Configuration, Files and Attachments | Foundation (optional capability) | APPROVED (boundaries) | §22, §24 | FND-01 |
| `MOD-MDM-01` | Material and Unit-of-Measure Master | Master Data | APPROVED (boundaries) | §6, §7 | FND-01, FND-02 |
| `MOD-PRD-01` | Product Management | Master Data | APPROVED (boundaries) | §3 | FND-01, FND-02, MDM-01 |
| `MOD-MCH-01` | Machine Management | Master Data | APPROVED (boundaries) | §9 | FND-01, FND-02 |
| `MOD-OPR-01` | Operator and Workforce Management | Master Data | APPROVED (boundaries) | §10 | FND-01, FND-02, MCH-01 |
| `MOD-WF-01` | Manufacturing Workflow and Versioning | Manufacturing Config | APPROVED (boundaries) | §4, §16 | FND-01, FND-02, PRD-01, MDM-01, MCH-01, OPR-01 |
| `MOD-INV-01` | Inventory and Ledger | Inventory | APPROVED (boundaries) | §7, §8 | FND-01, FND-02, MDM-01 |
| `MOD-CALC-01` | Material Calculation Engine | Manufacturing Config | APPROVED (boundaries) | §6 | FND-01, FND-02, MDM-01, WF-01, INV-01 |
| `MOD-ORD-01` | Production Order Management | Operations | APPROVED (boundaries) | §5 | FND-01, FND-02, PRD-01, WF-01, MDM-01, CALC-01, MCH-01, OPR-01, INV-01 |
| `MOD-CRM-01` | Customer and Order Management (CRM) | CRM | APPROVED (boundaries) | §20 | FND-01, FND-02, PRD-01, ORD-01 |
| `MOD-EXE-01` | Production Execution | Operations | APPROVED (boundaries) | §12, §16 | FND-01, FND-02, WF-01, ORD-01, INV-01, MCH-01, OPR-01 |
| `MOD-QC-01` | Quality and Defect Management | Operations / Quality | APPROVED (boundaries) | §13 | FND-01, FND-02, EXE-01, WF-01, MCH-01, OPR-01 |
| `MOD-BAT-01` | Batch and Traceability | Inventory / Traceability | APPROVED (boundaries) | §14 | FND-01, FND-02, ORD-01, EXE-01, INV-01 |
| `MOD-SCH-01` | Scheduling and Resource Recommendation | Operations / Planning | APPROVED (boundaries) | §11, §17 | FND-01, FND-02, WF-01, ORD-01, MCH-01, OPR-01, INV-01, BAT-01 |
| `MOD-RWK-01` | Rework Management | Operations | APPROVED (boundaries) | §15 | FND-01, FND-02, WF-01, MDM-01, CALC-01, INV-01, MCH-01, OPR-01, ORD-01, EXE-01, QC-01, BAT-01 |
| `MOD-MON-01` | Monitoring, Gantt, ETA and Analytics | Monitoring (read-side) | APPROVED (boundaries) | §18 | FND-01, ORD-01, EXE-01, BAT-01, MCH-01, OPR-01, SCH-01, RWK-01, QC-01 |

**Total: 18 modules.** Fourteen correspond to the §6.2 business matrix; four are foundation/
master-data capabilities the matrix treats as columns or omits (Identity, Audit, Platform/
Files, Material master).

### 1.1 Optional integrations and data references (not mandatory dependencies)

| Module | Relationship | Target | Purpose | Required when |
|---|---|---|---|---|
| `MOD-PRD-01` | Optional integration | `MOD-FND-03` | Product drawings/images | Only when a product uses file features |
| `MOD-EXE-01` | Optional integration | `MOD-FND-03` | Execution photos/attachments | Only when a configured field requires a file |
| `MOD-QC-01` | Optional integration | `MOD-FND-03` | Defect/inspection photos | Only when a configured inspection field requires a file |
| `MOD-QC-01` | Data reference | `MOD-BAT-01` | Stores `batch_id`; batch details via read-only lookup | Always a reference; lookup optional |
| `MOD-RWK-01` | Optional integration | `MOD-SCH-01` | Rework scheduling | Only when a rework cycle is scheduled; no rules defined here |
| `MOD-BAT-01` | Command/event interface | `MOD-QC-01` | Consumes quality events (subscription) | No reverse dependency; BAT never owns quality decisions |
| `MOD-INV-01` | Data reference | `MOD-ORD-01` | Order identifiers on ledger transactions | Opaque reference only; no dependency |

Rule reminder: none of the rows above are counted in the mandatory dependency graph.

---

## 2. Dependency direction (acyclic layering)

Dependencies point **only inward/downward**. This is the approved canonical order
(`ADR-0003`); it removes the cycles present in the source requirement matrix.

| Layer | Modules |
|---|---|
| 0 | `MOD-FND-01` |
| 1 | `MOD-FND-02`, `MOD-FND-03` |
| 2 | `MOD-MDM-01`, `MOD-MCH-01` |
| 3 | `MOD-PRD-01`, `MOD-OPR-01`, `MOD-INV-01` |
| 4 | `MOD-WF-01` |
| 5 | `MOD-CALC-01` |
| 6 | `MOD-ORD-01` |
| 7 | `MOD-EXE-01`, `MOD-CRM-01` |
| 8 | `MOD-QC-01`, `MOD-BAT-01` |
| 9 | `MOD-SCH-01`, `MOD-RWK-01` |
| 10 | `MOD-MON-01` |

```
FND-01 ──► FND-02 ──► (all)
   │          FND-03
   ├─► MDM-01 ─► PRD-01 ─► WF-01 ─► CALC-01 ─► ORD-01 ─► EXE-01 ─► QC-01 ─┐
   ├─► MCH-01 ──────────────────────┘            │          │              ├─► RWK-01
   ├─► OPR-01 ──────────────────────┘            │          └─► BAT-01 ────┤
   └─► INV-01 ────────────────────────────────────┴──────────────────────► SCH-01 ┘
                                                        (MON-01 reads all) ◄─────────
```

---

## 3. Circular dependencies

The **source matrix** (`REQUIREMENT_GAP_REPORT.md` §6.2) contains cycles. They are recorded
here and resolved by dependency direction. The resolved boundaries were approved by the
project owner under `ADR-0003`; the resolutions below are therefore approved engineering
boundaries, not requirement decisions.

| # | Cycle in source matrix | Proposed resolution |
|---|---|---|
| 1 | Workflow ↔ Machine | Workflow references machine *types*; Machine master is independent. Edge: WF → MCH. |
| 2 | Workflow ↔ Operator | Workflow references operator *skills*; Operator master independent. Edge: WF → OPR. |
| 3 | Machine ↔ Scheduling | Scheduling reads machine availability. Machine does not depend on scheduling. |
| 4 | Operator ↔ Scheduling | Scheduling reads operator availability/skills. Reverse edge removed. |
| 5 | Order ↔ Scheduling | Scheduling reads demand and writes schedule refs via the order contract; Order does not import scheduling. |
| 6 | Order ↔ Inventory | `ORD-01` requests reservations and reads availability **only** through INV-01 interfaces. `INV-01` never depends on orders; `order_id` is an opaque **data reference**. |
| 7 | Inventory ↔ Execution | Execution posts ledger transactions; Inventory never reads execution. |
| 8 | Execution ↔ Quality | Quality checks are configured in Workflow; Quality records depend on Execution. Execution depends on the *configuration*, not the Quality module. |
| 9 | Quality ↔ Batch | `QC-01` stores `batch_id` as a **data reference**; batch details are read through BAT-01's read-only lookup (optional integration). `BAT-01` consumes quality events but never owns quality decisions and never calls QC for a decision. |
| 10 | Quality ↔ Rework | Rework consumes quality outcomes via events; Quality does not depend on rework. |
| 11 | Batch ↔ Rework | Rework references batch; Batch does not depend on rework. |

Only **mandatory module dependencies** form the graph. Optional integrations, data
references and event subscriptions are excluded from the dependency edges (see §0).

**Result: the proposed 18-module mandatory-dependency graph is acyclic.** Independent
verification: the layer order in §2 is a valid topological ordering (every mandatory
dependency has a strictly lower layer).

---

## 4. Audit integration and transaction consistency

`MOD-FND-02` owns audit records and audit query capability. Domain modules interact only
through the **audit-event contract**; none writes audit storage directly, and audit never
owns business data.

| Question for the EES | Current state |
|---|---|
| Same DB transaction vs transactional outbox / after-commit | **Undecided** — recorded, not invented |
| Behaviour when audit persistence fails (block, retry, compensate) | **Undecided** |
| Idempotency and duplicate/out-of-order event handling | **Undecided** |
| Mandatory audited actions | Defined by CLAR-009; modules must not extend it |
| Retention of audit records | `OPEN` (F-R1); not resolved here |

These are engineering decisions for the Engineering Execution Specification. No audit
behaviour beyond the approved requirements is assumed. Domain modules list `MOD-FND-02` as
a mandatory dependency only for this contract.

---

## 5. Requirement traceability coverage

Traceability is mapped at the gap-report area level. IDs recur across areas, so counts
**overlap**; the totals are unique.

| Module | Primary gap-report area(s) | Requirement IDs (families) |
|---|---|---|
| `MOD-FND-01` | §3.1 Roles/Permissions | REQ-FUNC-001…010, 028, 075; REQ-SEC-001…006; REQ-OPS-001/003 |
| `MOD-FND-02` | §3.18 Audit | REQ-OPS-001…005 |
| `MOD-FND-03` | §3.20 Platform (subset) | REQ-OPS-010…019 (platform subset) |
| `MOD-MDM-01` | §3.5/§3.6 material, §3.21 | REQ-DATA-005, REQ-FUNC-040/048/049 |
| `MOD-PRD-01` | §3.2 Product | REQ-FUNC-011…017; REQ-DATA-005; REQ-SEC-005 |
| `MOD-MCH-01` | §3.8 Machine | REQ-FUNC-024, 062…066, 075 |
| `MOD-OPR-01` | §3.9 Operator | REQ-FUNC-067…075; REQ-SEC-002 |
| `MOD-WF-01` | §3.3 Workflow, §3.15 Interface | REQ-FUNC-018…028, 057, 062, 106…111 |
| `MOD-INV-01` | §3.6 Inventory, §3.7 Byproduct/Scrap | REQ-FUNC-048…061; REQ-DATA-002/003 |
| `MOD-CALC-01` | §3.5 Material Calculation | REQ-FUNC-040…047; REQ-DATA-005 |
| `MOD-ORD-01` | §3.4 Production Order | REQ-FUNC-029…039, 045, 105, 107, 109, 117 |
| `MOD-EXE-01` | §3.11 Execution | REQ-FUNC-024, 081…086; REQ-DATA-002 |
| `MOD-QC-01` | §3.12 Quality | REQ-FUNC-023, 081, 083, 087…092 |
| `MOD-BAT-01` | §3.13 Batch | REQ-FUNC-042, 049, 081, 093…098 |
| `MOD-RWK-01` | §3.14 Rework | REQ-FUNC-048, 081, 099…105 |
| `MOD-SCH-01` | §3.10 Recommendation, §3.16 Scheduling | REQ-FUNC-032/033/049/062/064/067/072/075…080, 112…117 |
| `MOD-MON-01` | §3.17 Gantt/Monitoring | REQ-FUNC-083, 112, 118…123 |
| `MOD-CRM-01` | §3.19 CRM | REQ-FUNC-031, 055, 124…129 |
| Cross-cutting | §3.20 Platform, §3.21 Data, §3.22 NFR | REQ-OPS, REQ-DATA, REQ-PERF (shared) |

**Coverage:** 22/22 gap-report areas mapped (including §3.20–§3.22 as cross-cutting);
**168/168 unique requirement IDs** referenced across the catalogue. No area is unmapped.

---

## 6. Unresolved blockers (not resolved by this catalogue)

| Module | Open record(s) | What is blocked |
|---|---|---|
| `MOD-WF-01` | CLAR-015 | Workflow version lifecycle/publishing/in-flight switching |
| `MOD-ORD-01` | CLAR-019, CLAR-028 | Order lifecycle/approval transition; recalculation |
| `MOD-CALC-01` | CLAR-028 | Recalculation triggers and override survival |
| `MOD-INV-01` | CLAR-029/030/031/032/033, CLAR-036/037, CLAR-058/059 | Balance/lot/location model, adjustment approval, scrap taxonomy, reclassification |
| `MOD-MCH-01` | CLAR-039/040/041/064 | Machine state/capacity/maintenance semantics |
| `MOD-OPR-01` | CLAR-039/040/041/064 | Shift/availability/capacity semantics |
| `MOD-QC-01` | CLAR-049/050/051/052 | Inspection results, gates, rejected-unit routing |
| `MOD-BAT-01` | CLAR-053–056, CLAR-030 | Batch statuses, merge genealogy, yield propagation, lot linkage |
| `MOD-RWK-01` | CLAR-053–056, CLAR-058/059, CLAR-065/066 | Rework/batch edge cases and reclassification; rework scheduling policy is `OPEN` (scheduling remains optional) |
| `MOD-SCH-01` | CLAR-065/066 | Advisory-vs-automatic, assignment authority, calendar/conflict rules |
| `MOD-CRM-01` | Customer scope records | Full CRM specification |
| Cross-cutting (audit) | Consistency/failure semantics for the audit-event contract | Engineering decision deferred to the EES; not a business rule |
| Cross-cutting | CLAR-070, F-R1, G8, CLAR-061 P2/P4/P9 | Reason coverage, retention, tolerance, unrecoverable §26 subjects |

Per ADR-0002 P6, raise only the single record that blocks the task in hand; do not batch.

---

## 7. Proposed implementation sequence

| Phase | Modules | Rationale |
|---|---|---|
| 1 | FND-01, FND-02 | Identity and audit are mandatory foundation; FND-03 is an optional capability that can land in parallel |
| 2 | MDM-01, MCH-01, PRD-01, OPR-01 | Shared master data before configuration |
| 3 | WF-01, INV-01 | Workflow definition and the inventory ledger |
| 4 | CALC-01 | Calculation over workflow + material + availability |
| 5 | ORD-01 | Orders pin workflow/calculation snapshots |
| 6 | EXE-01 | Execution posts to inventory and produces output |
| 7 | QC-01, BAT-01 | Quality records and batch traceability |
| 8 | SCH-01 | Scheduling needs orders, resources and batches |
| 9 | RWK-01 | Needs quality and batch; scheduling is an optional integration, not a prerequisite |
| 10 | MON-01 | Read-side; needs operational data |
| — | CRM-01 | Deferred until customer scope is decided |

This is a dependency sequence, not a delivery commitment; milestone slicing is a separate
planning activity.

---

## 8. Status vocabulary

`APPROVED` (owner-approved boundaries) · `PLANNED` · `IN_PROGRESS` · `IMPLEMENTED` · `TESTING` ·
`VERIFIED` · `COMPLETED` · `BLOCKED`. All modules: **boundaries APPROVED (ADR-0003);
implementation NOT_STARTED**.

---

## 9. Document index

| Document | Purpose |
|---|---|
| `MOD-FND-01-identity-access.md` | Identity, roles, permissions |
| `MOD-FND-02-audit-activity.md` | Audit and activity history |
| `MOD-FND-03-config-files.md` | Platform config, files, attachments |
| `MOD-MDM-01-material-uom.md` | Material and UoM master |
| `MOD-PRD-01-product-management.md` | Product management |
| `MOD-MCH-01-machine-management.md` | Machine management |
| `MOD-OPR-01-operator-management.md` | Operator/workforce management |
| `MOD-WF-01-workflow-versioning.md` | Workflow and versioning |
| `MOD-INV-01-inventory-ledger.md` | Inventory and ledger |
| `MOD-CALC-01-material-calculation.md` | Material calculation |
| `MOD-ORD-01-production-order.md` | Production orders |
| `MOD-EXE-01-production-execution.md` | Production execution |
| `MOD-QC-01-quality-defects.md` | Quality and defects |
| `MOD-BAT-01-batch-traceability.md` | Batch and traceability |
| `MOD-SCH-01-scheduling-recommendation.md` | Scheduling and recommendation |
| `MOD-RWK-01-rework-management.md` | Rework |
| `MOD-MON-01-monitoring-analytics.md` | Monitoring/Gantt/ETA/analytics |
| `MOD-CRM-01-customer-orders.md` | Customer/CRM |

---

## 10. Approval record

| Field | Value |
|---|---|
| Approved by | Project Owner |
| Approval date | 2026-12-01 |
| Decision record | `.ai/decisions/ADR-0003-MODULE-CATALOGUE-BASELINE.md` |
| Scope | 18-module catalogue, relationship classification, dependency boundaries |
| Not approved | Implementation, schema, API detail, any clarification or EES answer |
| Open items | All unresolved clarifications and design questions remain open |
