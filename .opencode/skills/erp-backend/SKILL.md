---
name: erp-backend
description: Implement, test and maintain the Niranjan Auto ERP backend using FastAPI, following approved architecture, business rules and API contracts.
---

# ERP Backend Engineering

## Purpose

Build a reliable, secure and maintainable FastAPI backend for Niranjan Auto ERP.

The backend is responsible for enforcing business rules, maintaining data
integrity, coordinating workflows and exposing stable APIs.

## 1. Technology Constraints

- Language: Python.
- Framework: FastAPI.
- Database: PostgreSQL 17 (16+ minimum) — approved by the project owner on
  2026-12-03 and recorded in ADR-0004 (ADR-0001 does not fix the database).
- Data access: SQLAlchemy 2.x with Alembic migrations and psycopg 3, using
  synchronous service-layer transactions (ADR-0004).
- Follow existing dependency and package conventions.

Do not introduce alternative frameworks, ORMs or major dependencies without
justification and approval.

Inspect the existing repository before implementing anything.

## 2. Core Engineering Principles

- Keep business logic independent of HTTP routes.
- Follow modular architecture.
- Validate all external input.
- Enforce authorisation on the backend.
- Use transactions for atomic operations.
- Preserve immutable business history.
- Avoid duplicated business rules.
- Use explicit request and response schemas.
- Handle errors consistently.
- Write tests alongside implementation.
- Avoid unnecessary abstractions.

## 3. Backend Module Structure

Organise backend code around approved business modules.

A module may contain:

- API routes.
- Request and response schemas.
- Services.
- Database models.
- Data access logic.
- Module-specific validations.
- Tests.

Keep shared infrastructure separate from business-specific logic.

Do not force every module to have unnecessary files or layers.

Follow the existing project structure and naming conventions.

## 4. API Route Responsibilities

API routes should:

1. Receive HTTP requests.
2. Validate request structures.
3. Apply authentication and permission dependencies.
4. Invoke the appropriate service.
5. Translate service outcomes into HTTP responses.
6. Return documented response schemas.

Routes should not contain large business workflows or complex database
operations.

Keep route handlers focused and readable.

## 5. Service Layer

Services implement application use cases and business rules.

A service should:

- Enforce relevant business validations.
- Coordinate related operations.
- Define transaction boundaries.
- Interact with the appropriate data access components.
- Preserve module ownership.
- Raise meaningful application errors.
- Avoid depending on frontend behaviour.

Do not duplicate the same business rule across multiple endpoints.

## 6. Request and Response Schemas

Use explicit Pydantic schemas for API contracts.

Define separate schemas where appropriate for:

- Creation.
- Updates.
- Responses.
- Search and filtering.
- Approval operations.
- Special business actions.

Validate:

- Required fields.
- Data types.
- Length and format.
- Numeric ranges.
- Allowed values.
- Cross-field constraints.

Never trust client-provided identifiers, ownership or permission claims
without backend verification.

Avoid exposing internal database models directly.

## 7. Authentication and Authorisation

Apply authentication and permission checks to protected endpoints.

Follow approved project decisions for:

- Username/password authentication.
- Password hashing.
- Session expiry.
- Account lockout.
- Roles and permissions.
- Account activation and deactivation.
- Separation of duties.

Enforce permissions at the service or API boundary as appropriate.

Never rely exclusively on frontend route guards or hidden buttons.

Never allow an operation to approve itself when the approved rules require
separation of duties.

## 8. Database Operations

- Use the approved ORM and database conventions.
- Keep transaction ownership clear.
- Use parameterised queries.
- Avoid N+1 queries.
- Handle integrity violations properly.
- Use appropriate locking for concurrent business operations.
- Preserve historical records.
- Use migrations for schema changes.

Follow the erp-database skill for database design and migration requirements.

Do not manipulate another module's data in ways that bypass its business rules.

## 9. Manufacturing Business Logic

Manufacturing calculations and workflows must follow approved decisions.

Important constraints include:

- Configurable workflows rather than hardcoded manufacturing processes.
- Versioned workflow definitions.
- Approved order snapshots.
- Explicit material selection by the user.
- Material calculations based on approved inputs.
- Decimal arithmetic for precision-sensitive calculations.
- No invented material properties or missing calculation inputs.
- Required manager overrides with reasons.
- Preservation of original calculations and history.
- Inventory changes through authoritative transactions.
- Physical manufacturing constraints must not be bypassed.

Do not implement speculative manufacturing rules.

When an essential rule is unresolved, follow the requirement-management skill.

## 10. Transaction Safety

Identify operations that must be atomic.

Examples:

- Production-order approval.
- Material reservation.
- Material consumption.
- Production completion.
- Inventory adjustment.
- Quality decisions.
- Workflow version activation.

For each operation:

1. Identify affected records.
2. Define the transaction boundary.
3. Validate preconditions.
4. Apply concurrency protection.
5. Perform all required writes.
6. Commit only when the complete operation succeeds.
7. Roll back on failure.

Protect against duplicate submissions and concurrent updates where relevant.

## 11. Error Handling

Use consistent error handling.

Distinguish:

- Invalid input.
- Unauthenticated requests.
- Forbidden operations.
- Missing records.
- Business-rule violations.
- Duplicate operations.
- Database conflicts.
- Unexpected internal failures.

Return useful error messages without exposing:

- Stack traces.
- Database credentials.
- Passwords.
- Tokens.
- Sensitive internal implementation details.

Log unexpected failures with enough context for debugging.

Never silently swallow exceptions.

## 12. API Contract Documentation

Maintain API documentation under:

.ai/engineering/api-contracts/

Document relevant endpoints, including:

- Method and path.
- Purpose.
- Authentication requirements.
- Permission requirements.
- Request schema.
- Response schema.
- Validation rules.
- Error cases.
- Related module.
- Requirement references.
- Implementation status.

Update existing documentation whenever an API contract changes.

## 13. Testing Requirements

Write tests for:

### Unit Tests
- Business calculations.
- Validation rules.
- Service behaviour.
- Permission decisions.
- Error handling.

### Integration Tests
- Database operations.
- Transaction rollback.
- Module interactions.
- API endpoints.
- Authentication and authorisation.

### Business Scenario Tests
- Successful workflows.
- Invalid transitions.
- Missing inputs.
- Duplicate operations.
- Concurrent updates.
- Approval restrictions.
- Historical record preservation.

Use isolated test data and a suitable test database.

Never use production data for routine tests.

Do not report tests as passed unless they were executed successfully.

## 14. Performance and Maintainability

- Use pagination for potentially large result sets.
- Avoid unnecessary database queries.
- Use appropriate indexes.
- Avoid synchronous blocking work in asynchronous request paths.
- Keep functions focused.
- Use clear names.
- Add type hints.
- Handle resource cleanup correctly.
- Avoid premature optimisation.

Measure before introducing complex performance solutions.

## 15. Backend Documentation and Tracking

Update relevant records when backend behaviour changes:

- Module documentation.
- API contracts.
- Database documentation.
- Architecture documentation.
- Task execution records.
- Engineering lessons.
- Project state.

Do not create duplicate documentation.

## 16. Backend Completion Checklist

- [ ] Relevant requirements and decisions reviewed.
- [ ] Existing implementation inspected.
- [ ] Module boundaries respected.
- [ ] API schemas defined.
- [ ] Business logic implemented in appropriate services.
- [ ] Authentication and permissions enforced.
- [ ] Transaction boundaries reviewed.
- [ ] Database integrity preserved.
- [ ] Errors handled consistently.
- [ ] Unit tests written and executed.
- [ ] Integration tests executed.
- [ ] API documentation updated.
- [ ] Task and project status updated.
- [ ] No secrets committed.

## 17. Boundaries

This skill governs backend engineering.

It does not authorise:
- Changing approved business requirements.
- Changing the technology stack.
- Bypassing permission checks.
- Weakening database integrity.
- Inventing unresolved business rules.
- Skipping required tests.
- Declaring unverified functionality complete.
