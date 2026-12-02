# MOD-CRM-01 — Customer and Order Management (CRM)

| Field | Value |
|---|---|
| Module ID | `MOD-CRM-01` |
| Layer | CRM |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §20 |

## 1. Purpose and business responsibility

Own customer records and customer orders, and associate customer demand with production
orders. Supports customer-driven and internal production; the detailed CRM scope is not
finalised.

## 2. Functional scope

- Customer identity and contact information (per finalised scope).
- Customer purchase orders, quantities, delivery deadlines.
- Customer-specific products and order history.
- Association of customer orders with production orders.
- Delivery tracking and communication history where approved.

## 3. Out-of-scope responsibilities

- Production execution and scheduling.
- Product master ownership (`MOD-PRD-01`).
- Customer-facing portal capabilities (future scope).

## 4. Data ownership

Owns customer records and customer orders. References products and production orders;
does not own them.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01`, `MOD-FND-02` | Access control, audit |
| `MOD-PRD-01` | Products referenced by orders |
| `MOD-ORD-01` | Production-order association |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Read contract for customer/order context consumed by `MOD-ORD-01` (optional customer
  reference) and `MOD-MON-01`.
- No production module depends on CRM, keeping the dependency direction one-way.

## 7. Relevant PRD sections

§20, §25 decisions 18–20; §21 (future models).

## 8. Relevant approved clarification IDs

None specifically approved for CRM; governed by PRD §20 and general records
(CLAR-004 archive, CLAR-009 audit).

## 9. Known unresolved requirement dependencies

**CRM requirements are largely unresolved** (`OPEN` records for customer scope). This
module cannot be fully specified until the customer scope is decided; only the
customer-reference link to orders is clearly implied by the PRD.

## 10. Proposed implementation sequence

Deferred within the first delivery. Implement after the manufacturing core and once the
customer scope is decided.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`; scope `CLARIFICATION_REQUIRED`.
