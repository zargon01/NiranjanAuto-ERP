---
name: erp-database
description: Design, implement and maintain PostgreSQL database schemas, migrations, relationships, transactions and data integrity for Niranjan Auto ERP.
---

# ERP Database Engineering

## Purpose

Maintain a reliable PostgreSQL database that preserves business data,
supports manufacturing workflows and protects historical records.

Database design must follow approved requirements, decisions and architecture.

## 1. Core Principles

- PostgreSQL 17 (16+ minimum) is the authoritative persistent database. It was
  approved by the project owner on 2026-12-03 and is recorded in ADR-0004;
  ADR-0001 does not fix the database technology.
- Design schemas around business entities and ownership.
- Preserve referential integrity.
- Use appropriate constraints and indexes.
- Use migrations for schema changes.
- Avoid duplicated sources of truth.
- Protect immutable business history.
- Use transactions for atomic business operations.
- Design for concurrent users.
- Never sacrifice data integrity for implementation convenience.

## 2. Before Database Changes

Before creating or modifying database structures:

1. Inspect the existing schema.
2. Inspect existing ORM models.
3. Inspect migration history.
4. Review related module documentation.
5. Review applicable requirements and approved decisions.
6. Identify existing tables and relationships.
7. Identify data migration implications.
8. Check whether the change affects existing functionality.

Never assume a table or column does not exist without checking.

## 3. Schema Design

For each entity, identify:

- Business purpose.
- Owning module.
- Primary key.
- Required attributes.
- Data types.
- Nullability.
- Default values.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Index requirements.
- Audit requirements.
- Historical behaviour.

Use consistent naming conventions across tables and columns.

Avoid:
- Unnecessary duplicated columns.
- Unstructured JSON for core relational data.
- Overly generic tables that obscure business meaning.
- Unnecessary nullable fields.
- Storing calculated values without a clear reason.
- Deleting historical business records.

Use JSONB only when the data is genuinely flexible and relational modelling
is not the better choice.

## 4. Data Types and Precision

Choose data types according to business meaning.

Important rules:

- Use integer types for whole-number quantities.
- Use NUMERIC/DECIMAL for money, mass and precision-sensitive calculations.
- Avoid FLOAT and DOUBLE PRECISION for financial or business-critical
  calculations.
- Use appropriate date, timestamp and timezone-aware types.
- Define string length and format constraints where appropriate.
- Use explicit units of measurement.

Follow the approved precision and rounding decision:

- Whole pieces and sheets: integer.
- Mass: 3 decimal places.
- Length and area: 2 decimal places.
- Percentages: 2 decimal places.
- Money: 2 decimal places.
- Kerf and trim: 2 decimal places.
- Use decimal arithmetic for intermediate calculations.
- Apply approved rounding at the commitment boundary.

Do not introduce different precision rules without approval.

## 5. Relationships and Constraints

Use:
- Primary keys.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Appropriate indexes.

Define deletion behaviour deliberately.

Respect the approved record lifecycle:

- Never hard-delete referenced business records.
- Archive records that have been used.
- Hard-delete only records that have never been referenced and where
  deletion is permitted.
- Preserve historical references.
- Deactivate accounts rather than deleting historical identities.

Do not use cascading deletion where it could destroy required business history.

## 6. Immutable Records and History

Follow approved immutability decisions.

Production, inventory, execution, quality and audit history must not be edited
or deleted through normal operations.

Corrections must use appropriate:
- Reversals.
- Compensating transactions.
- Adjustments.
- Revision records.

Preserve original records and record correction reasons where required.

Drafts may remain mutable only within their approved lifecycle.

Approved plans and definitions must follow their approved versioning and
immutability rules.

## 7. Inventory and Ledger Integrity

Inventory balances must follow the approved ledger-based model.

- Record stock movements as transactions.
- Do not treat a manually editable balance as the authoritative source.
- Preserve transaction history.
- Use appropriate references for receipts, consumption, reservations,
  adjustments and reversals.
- Prevent duplicate transaction posting.
- Protect concurrent stock allocation.
- Maintain unit-of-measure consistency.
- Preserve traceability between stock and production records.

Use transactions and concurrency controls to prevent overselling or
double allocation.

Never silently overwrite an inventory balance.

## 8. Transaction Management

Use database transactions for operations that must succeed or fail together.

Examples include:
- Approving production orders.
- Reserving materials.
- Posting inventory consumption.
- Recording production completion.
- Recording quality decisions.
- Performing stock adjustments.

For each operation:

1. Identify the atomic business operation.
2. Identify all affected records.
3. Define transaction boundaries.
4. Select appropriate locking or concurrency controls.
5. Validate data before committing.
6. Ensure rollback on failure.
7. Prevent duplicate submissions where necessary.

Do not hold database transactions open while waiting for unrelated external
services or user interaction.

## 9. Concurrent Operations

Assume multiple users may access the ERP simultaneously.

Evaluate concurrency risks for:

- Inventory reservations.
- Stock consumption.
- Production order updates.
- Machine scheduling.
- Operator assignments.
- Workflow approvals.
- Sequence generation.

Use appropriate PostgreSQL mechanisms such as:
- Transactions.
- Row-level locks.
- Unique constraints.
- Optimistic version checks.
- Atomic updates.

Choose the simplest mechanism that correctly protects the business operation.

Do not assume frontend checks prevent concurrent database conflicts.

## 10. ORM and Data Access

Follow the ORM and database access conventions already established by the
project.

- Keep database models consistent with the actual schema.
- Avoid hidden database queries inside unrelated presentation logic.
- Prevent N+1 query problems.
- Use eager loading where appropriate.
- Keep transaction ownership clear.
- Avoid exposing ORM objects directly as public API contracts.
- Use explicit response schemas.
- Keep complex queries understandable and testable.

Do not introduce a second ORM or database access framework without approval.

## 11. Database Migrations

All schema changes must be managed through the project's migration system.

Before creating a migration:

1. Inspect the current migration head.
2. Inspect existing migration files.
3. Confirm the current database schema.
4. Identify the intended schema change.
5. Check migration dependencies.

Migration requirements:

- Use descriptive names.
- Keep migrations focused.
- Preserve existing data.
- Define safe upgrade behaviour.
- Define downgrade behaviour where feasible.
- Avoid destructive operations without explicit approval.
- Test migrations against a suitable database.
- Check for migration conflicts.

Never manually modify a production database schema to bypass migrations.

Never rewrite an already-applied migration casually.

## 12. Database Security

- Use parameterised queries.
- Avoid SQL injection.
- Apply least-privilege database credentials.
- Never commit credentials.
- Keep production credentials outside source code.
- Avoid logging sensitive information.
- Restrict database access to authorised application components.
- Do not rely on frontend validation for data security.

## 13. Performance

Evaluate:

- Query execution plans.
- Index usefulness.
- Table growth.
- Join complexity.
- Pagination.
- Aggregation cost.
- Transaction duration.
- Lock contention.

Create indexes based on real query patterns.

Avoid adding indexes without considering write overhead.

Do not optimise prematurely without evidence.

## 14. Database Documentation

Maintain documentation under:

.ai/engineering/database/

Document:

- Entity relationship diagrams.
- Table definitions.
- Relationships.
- Constraints.
- Indexes.
- Transaction boundaries.
- Ledger behaviour.
- Versioning and immutability.
- Migration history.
- Important query patterns.

Update existing documentation after meaningful schema changes.

Documentation must match actual models and migrations.

## 15. Testing Requirements

Test relevant database behaviour, including:

- Valid and invalid data.
- Foreign-key integrity.
- Unique constraints.
- Check constraints.
- Transaction rollback.
- Concurrent updates.
- Duplicate submissions.
- Migration upgrade and downgrade behaviour.
- Historical record preservation.
- Inventory ledger consistency.
- Decimal precision and rounding.

Never report database verification as successful without executing the
relevant tests.

## 16. Database Change Checklist

- [ ] Existing schema inspected.
- [ ] Requirements and decisions checked.
- [ ] Data ownership identified.
- [ ] Relationships defined.
- [ ] Constraints defined.
- [ ] Appropriate data types selected.
- [ ] Precision rules respected.
- [ ] Historical integrity preserved.
- [ ] Transaction boundaries considered.
- [ ] Concurrency risks addressed.
- [ ] Migration created and tested.
- [ ] Relevant tests pass.
- [ ] Database documentation updated.

## 17. Boundaries

This skill governs database engineering.

It does not authorise:
- Changing business requirements.
- Weakening approved immutability rules.
- Changing approved precision rules.
- Replacing PostgreSQL.
- Destructive production migrations.
- Bypassing audit or inventory ledgers.
- Reporting untested migrations as successful.
