# MOD-PRD-01 — Product Management

| Field | Value |
|---|---|
| Module ID | `MOD-PRD-01` |
| Layer | Master Data |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §3; CLAR-061.1/.2 |

## 1. Purpose and business responsibility

Own the product master. Product-first: products are created before workflows, and one
product may have multiple workflows and versions.

## 2. Functional scope

- Product identity: name, code, category, description, status.
- Configurable specifications: dimensions, weight, thickness, UoM, data.
- Technical drawings, images, quality requirements and manufacturing notes (files via
  `MOD-FND-03`).
- Product–workflow association (workflow owned by `MOD-WF-01`).

## 3. Out-of-scope responsibilities

- Workflow definition and versioning (`MOD-WF-01`).
- Material master records (`MOD-MDM-01`).
- Production orders (`MOD-ORD-01`).
- Customer-specific product configuration (CRM scope).

## 4. Data ownership

Owns product records and product specifications. References material/UoM master and file
attachments; does not own them.

## 5. Dependencies

**Mandatory module dependencies** (required for core product operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01` | Access control |
| `MOD-FND-02` | Audit |
| `MOD-MDM-01` | Material/UoM references |

**Optional integrations:**

| Integration | Purpose | Required when |
|---|---|---|
| `MOD-FND-03` | Product drawings and images | Only when a product uses file/attachment features; never a prerequisite for core product CRUD |

**Data references:** none.

See `MODULE_CATALOGUE.md` §0 for relationship terminology.

## 6. Interfaces and interactions

- Read contract consumed by `MOD-WF-01`, `MOD-ORD-01`, `MOD-CALC-01`, `MOD-CRM-01`.
- Product status/archival changes must not rewrite historical orders.

## 7. Relevant PRD sections

§3 (product management), §3.3, §25 decisions 1–2.

## 8. Relevant approved clarification IDs

CLAR-061.1, CLAR-061.2; CLAR-004 (archive vs delete).

## 9. Known unresolved requirement dependencies

`OPEN`: CLAR-010/011/013 (product detail fields, uniqueness, custom fields) — not needed
for the catalogue but may affect field-level scope later.

## 10. Proposed implementation sequence

Phase 1 (master data), after `MOD-MDM-01`.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
