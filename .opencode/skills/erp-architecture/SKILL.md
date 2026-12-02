---
name: erp-architecture
description: Design, evaluate and maintain the system architecture of Niranjan Auto ERP while enforcing approved technology, module boundaries and architectural decisions.
---

# ERP Architecture

## Purpose

Maintain a consistent, maintainable and reliable architecture for Niranjan
Auto ERP.

Architecture must support the actual manufacturing workflows and business
requirements without introducing unnecessary complexity.

## 1. Approved Technology Stack

The current approved stack is:

- Backend: Python with FastAPI (ADR-0001).
- Frontend: React (ADR-0001).
- Styling: Tailwind CSS (ADR-0001).
- Database: PostgreSQL 17 (16+ minimum) — approved by the project owner on
  2026-12-03 (A1) and recorded in ADR-0004, not by ADR-0001.
- Data access: SQLAlchemy 2.x, Alembic and psycopg 3 with a synchronous
  service pattern (ADR-0004).
- API: REST/JSON under `/api/v1` with OpenAPI 3.1 and Pydantic v2 (ADR-0004).
- File storage: private local filesystem behind a storage adapter (ADR-0004).

Do not replace these technologies or introduce additional major frameworks
without explicit project-owner approval. ADR-0001 alone does not fix the
database: cite ADR-0004 for PostgreSQL and the related tooling.

Inspect the existing repository before deciding implementation structure.

Do not assume that a planned architecture has already been implemented.

## 2. Architectural Principles

- Prefer clear modular boundaries.
- Keep business logic separate from presentation logic.
- Follow separation of concerns.
- Avoid unnecessary abstraction.
- Prefer simple, maintainable solutions.
- Design for data integrity and transaction safety.
- Make important business operations auditable.
- Enforce security on the backend.
- Avoid duplicated business rules.
- Keep interfaces explicit.
- Design for testability.
- Follow established project conventions unless there is a justified reason
  to change them.

## 3. Application Architecture

Maintain a clear separation between:

### Frontend
Responsible for:
- User interface.
- User interaction.
- Form validation for usability.
- Displaying backend validation errors.
- Managing client-side state.
- Calling backend APIs.
- Presenting permissions appropriately.

The frontend must not be trusted to enforce security or business-critical
validations.

### Backend
Responsible for:
- Business rules.
- Authorisation and authentication.
- Data validation.
- Transaction management.
- Workflow execution.
- Inventory integrity.
- Audit recording.
- API contracts.
- Integration between business modules.

### Database
Responsible for:
- Persistent data storage.
- Referential integrity.
- Constraints.
- Transactional consistency.
- Indexes.
- Migration-controlled schema evolution.

Critical business rules must not depend solely on frontend behaviour.

## 4. Backend Architecture

Organise FastAPI backend code around clear business modules.

Use appropriate separation between:

- API routes.
- Request and response schemas.
- Business services.
- Data access.
- Database models.
- Shared infrastructure.
- Authentication and authorisation.
- Configuration.

Responsibilities:

### API Layer
- Handle HTTP requests and responses.
- Validate request structures.
- Enforce authentication and permission dependencies.
- Call application services.
- Return consistent response structures.

### Service Layer
- Implement business use cases.
- Enforce business rules.
- Coordinate transactions.
- Coordinate interactions between modules.
- Avoid HTTP-specific responsibilities.

### Data Access Layer
- Encapsulate database queries where appropriate.
- Avoid leaking database implementation details into unrelated modules.
- Preserve data integrity.

Do not introduce unnecessary layers for simple functionality.

## 5. Frontend Architecture

Organise React code around business features and reusable components.

Maintain separation between:

- Pages and routes.
- Feature components.
- Shared components.
- API clients.
- State management.
- Hooks.
- Types and validation.
- Authentication and permission handling.

Keep business workflows understandable.

Prefer reusable components when they genuinely reduce duplication.

Do not create generic abstractions that make simple screens harder to understand.

## 6. Module Communication

Modules must interact through clearly defined interfaces.

Before introducing cross-module communication:

1. Identify the owning module.
2. Identify the required operation or information.
3. Define the interface.
4. Check dependency direction.
5. Avoid circular dependencies.
6. Preserve the owning module's business rules.
7. Define transaction boundaries where multiple modules participate.

Avoid direct manipulation of another module's internal data.

Do not create unnecessary network calls between modules within the same
application.

## 7. Database and Transaction Architecture

PostgreSQL 17 (16+ minimum) is the authoritative persistent data store,
approved by the project owner on 2026-12-03 and recorded in ADR-0004.

Follow these principles:

- Use explicit foreign keys and constraints.
- Use appropriate indexes.
- Use database migrations for schema changes.
- Use transactions for operations requiring atomicity.
- Use Decimal-compatible types for financial and precision-sensitive values.
- Avoid floating-point arithmetic for business calculations.
- Preserve immutable historical records where required.
- Derive inventory balances from authoritative transactions where specified.
- Prevent lost updates and concurrent allocation errors.
- Document important transaction boundaries.

Follow the approved database and manufacturing calculation decisions.

Never weaken an approved integrity rule for implementation convenience.

## 8. API Architecture

API contracts must be explicit and documented.

Define:
- Endpoint and HTTP method.
- Request schema.
- Response schema.
- Authentication requirements.
- Permission requirements.
- Validation behaviour.
- Error responses.
- Transaction effects.
- Relevant requirement and module references.

Use consistent naming and error-response conventions.

Do not expose internal database structures unnecessarily.

Do not silently break existing API contracts.

## 9. Authentication and Authorisation

Authentication establishes user identity.

Authorisation determines whether the user can perform an operation.

Enforce permissions on the backend for every protected operation.

Follow approved role and permission decisions.

Do not rely on hiding frontend buttons as an authorisation mechanism.

Record security-sensitive actions according to approved audit requirements.

## 10. Error Handling and Logging

Use consistent error handling.

Distinguish between:

- Validation errors.
- Authentication failures.
- Authorisation failures.
- Missing resources.
- Business-rule violations.
- Database conflicts.
- Unexpected internal failures.

Do not expose passwords, tokens, credentials or sensitive internal details.

Logs should provide useful diagnostic information without leaking secrets.

Avoid swallowing exceptions silently.

## 11. Configuration and Secrets

- Keep environment-specific configuration outside source code.
- Never commit credentials or secrets.
- Provide safe example configuration files where needed.
- Validate required configuration at application startup.
- Keep development and production settings separate.

Do not hardcode environment-specific URLs or credentials.

## 12. Architecture Documentation

Maintain architecture documentation under:

.ai/engineering/architecture/

Document:
- System context.
- Application components.
- Module boundaries.
- Dependency relationships.
- Data flow.
- API communication.
- Authentication and authorisation.
- Audit and logging.
- File storage.
- Deployment structure.
- Important architectural constraints.

Update existing diagrams and documents when architecture changes.

Keep architecture documentation aligned with the actual codebase.

## 13. Architectural Decision Records

Record significant architectural decisions under:

.ai/decisions/

For each decision, document:

- Decision ID.
- Context and problem.
- Considered alternatives.
- Selected approach.
- Reasoning.
- Consequences.
- Affected modules.
- Status and approval.

Do not treat recommendations as approved decisions.

Do not silently reverse accepted decisions.

If a new requirement conflicts with an approved decision, stop and report
the conflict for project-owner direction.

## 14. Architecture Change Assessment

Before a significant architectural change:

1. Identify the problem being solved.
2. Inspect the existing implementation.
3. Check relevant requirements and approved decisions.
4. Identify affected modules.
5. Evaluate alternatives.
6. Evaluate complexity and maintenance impact.
7. Evaluate security and data-integrity impact.
8. Evaluate migration and backward-compatibility impact.
9. Document the proposed decision.
10. Obtain approval when required.

Do not introduce architectural complexity without measurable benefit.

## 15. Architecture Verification

Before accepting a significant implementation:

- [ ] Module boundaries are respected.
- [ ] Dependency direction is valid.
- [ ] No unnecessary circular dependencies exist.
- [ ] Business logic is not duplicated.
- [ ] Backend security is enforced.
- [ ] Database integrity is preserved.
- [ ] API contracts are consistent.
- [ ] Errors are handled consistently.
- [ ] Configuration contains no embedded secrets.
- [ ] Relevant tests pass.
- [ ] Documentation reflects implementation.

## 16. Boundaries

This skill governs architectural design and consistency.

It does not authorise:
- Changing the approved technology stack.
- Changing business requirements.
- Overriding approved decisions.
- Introducing microservices without approval.
- Weakening database integrity.
- Bypassing security controls.
- Marking unimplemented architecture as completed.
