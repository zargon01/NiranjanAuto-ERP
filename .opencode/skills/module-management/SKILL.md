---
name: module-management
description: Define, organise and govern the business modules, boundaries, dependencies and implementation structure of the Niranjan Auto ERP.
---

# Module Management

## Purpose

Divide the Niranjan Auto ERP into cohesive, manageable business and engineering
modules.

Each module must have a clear responsibility, defined boundaries, documented
dependencies and independently verifiable functionality.

The objective is to reduce complexity without creating unnecessary fragmentation.

## 1. Core Principles

- Organise modules around business capabilities.
- Give each module a clearly defined responsibility.
- Avoid overlapping ownership of business rules and data.
- Prefer modularity over unnecessary microservices.
- Keep modules independently understandable and testable.
- Reuse shared functionality rather than duplicating it.
- Define explicit contracts between modules.
- Respect approved business decisions and requirements.
- Avoid designing functionality that is outside the approved scope.
- Do not split every small feature into a separate module.

The initial application should follow the architecture approved for the project.
Do not introduce distributed services or additional infrastructure without
a justified requirement and approval.

## 2. Module Identification

Before creating a module:

1. Identify the business capability.
2. Identify the requirements it satisfies.
3. Identify the users who interact with it.
4. Identify the data it owns.
5. Identify its responsibilities.
6. Identify what is explicitly outside its scope.
7. Identify dependencies on other modules.
8. Identify its interfaces with other modules.
9. Identify its security and permission requirements.
10. Determine how its functionality can be tested independently.

A module must not exist solely because a new folder or database table is needed.

## 3. Initial ERP Domain Areas

Use the following as an initial domain map, not as a final implementation
decision. Refine boundaries using the authoritative PRD and approved decisions.

Potential business modules include:

### Foundation
- Authentication and user management.
- Roles and permissions.
- Organisation and system configuration.
- Audit and activity history.
- File and attachment management.

### Master Data
- Product management.
- Material management.
- Units of measurement.
- Machines and equipment.
- Operators and workforce.
- Suppliers, if included in approved scope.

### Manufacturing Configuration
- Manufacturing workflow management.
- Operation configuration.
- Workflow versioning.
- Material calculation configuration.
- Operator interface configuration.

### Production Management
- Customer management.
- Customer and internal orders.
- Production planning.
- Production order management.
- Resource recommendations.
- Scheduling.

### Manufacturing Operations
- Production execution.
- Material consumption.
- Machine and operator assignments.
- Production progress.
- Partial production.
- Batch management.
- Rework and supplementary production.

### Inventory
- Stock management.
- Inventory transactions.
- Reservations.
- Stock movements.
- Scrap and byproducts.
- Material traceability.

### Quality
- Quality inspections.
- Defect recording.
- Rejection handling.
- Quality-related production decisions.

### Monitoring and Reporting
- Production monitoring.
- Operational dashboards.
- Reports.
- Audit views.
- Performance and utilisation reporting.

These areas may become separate modules or remain grouped where responsibilities
are closely related. Do not force a one-to-one mapping.

## 4. Module Boundaries

For every module, define:

- What it owns.
- What it is responsible for.
- What it must not own.
- Which entities it manages.
- Which business rules it enforces.
- Which operations it exposes.
- Which modules depend on it.
- Which modules it depends on.

Avoid allowing multiple modules to independently modify the same business
entity without an explicitly defined ownership model.

A module should expose operations through defined interfaces rather than
allowing other modules to bypass its business rules.

## 5. Dependency Management

Maintain module dependencies explicitly.

For each dependency, record:

- Source module.
- Target module.
- Reason for dependency.
- Information or operation required.
- Interface or contract used.
- Whether the dependency is mandatory or optional.

Identify:

- Foundation dependencies.
- Shared master-data dependencies.
- Business-process dependencies.
- Circular dependencies.
- Potentially unnecessary coupling.

Avoid circular dependencies.

Resolve dependency problems through clear ownership and interfaces rather
than adding unnecessary shared code.

## 6. Shared Functionality

Shared functionality must have clear ownership.

Examples may include:

- Authentication.
- Authorisation.
- Audit logging.
- File handling.
- Common validation.
- Error handling.
- Notification infrastructure.
- Shared UI components.

Before creating shared functionality:

1. Check whether it already exists.
2. Identify which modules need it.
3. Define its owner.
4. Define its interface.
5. Avoid embedding module-specific business rules in generic utilities.

Do not create a shared abstraction for a single use case unless there is a
clear technical justification.

## 7. Module Documentation

Maintain module specifications under:

.ai/context/modules/

Where appropriate, maintain detailed engineering documentation under:

.ai/engineering/

Each module specification should include:

1. Module ID and name.
2. Purpose.
3. Business capabilities.
4. Relevant requirement IDs.
5. Approved decision references.
6. Scope and exclusions.
7. Owned data entities.
8. Main business rules.
9. Backend responsibilities.
10. Frontend responsibilities.
11. API interfaces.
12. Dependencies.
13. Permissions.
14. Validation rules.
15. Testing requirements.
16. Current implementation status.
17. Known limitations.
18. Related milestones and tasks.

Update the existing module document when responsibilities or implementation
change.

Do not create duplicate module specifications.

## 8. Module Implementation Readiness

Before a module enters implementation, verify:

- Its purpose is understood.
- Its scope is defined.
- Relevant requirements have been identified.
- Relevant approved decisions have been consulted.
- Dependencies are understood.
- Data ownership is clear.
- API boundaries are understood.
- Permission requirements are known.
- Acceptance criteria are sufficiently defined.

If an essential business rule is missing, follow the requirement-management
skill. Do not invent it.

A module can be partially implemented when its independent, approved
functionality is ready. Unresolved functionality must remain explicitly
outside the implementation scope.

## 9. Module Status Tracking

Track module progress using these statuses:

- NOT_STARTED
- PLANNED
- IN_PROGRESS
- IMPLEMENTED
- TESTING
- VERIFIED
- COMPLETED
- BLOCKED

Status definitions:

- IMPLEMENTED: Required code has been developed.
- TESTING: Relevant verification is in progress.
- VERIFIED: Acceptance criteria and required tests have passed.
- COMPLETED: Module deliverables are accepted and documented.
- BLOCKED: Work cannot continue because of a specific dependency or blocker.

Do not equate IMPLEMENTED with COMPLETED.

Update module status in the existing project planning and state documents.

## 10. Cross-Module Changes

When a change affects multiple modules:

1. Identify all affected modules.
2. Identify ownership of the affected business rules.
3. Check dependency contracts.
4. Analyse data and API impacts.
5. Identify permission and audit implications.
6. Identify required tests.
7. Update affected documentation.
8. Coordinate implementation through the milestone and task plans.

Do not silently change another module's responsibilities.

## 11. Module Completion Checklist

Before declaring a module complete, verify:

- [ ] Scope and responsibilities are documented.
- [ ] Relevant requirements are traceable.
- [ ] Approved decisions are respected.
- [ ] Data ownership is clear.
- [ ] Module interfaces are documented.
- [ ] Dependencies are satisfied.
- [ ] Permissions are implemented.
- [ ] Required functionality is implemented.
- [ ] Relevant tests pass.
- [ ] Integration with dependent modules is verified.
- [ ] Documentation matches implementation.
- [ ] Known limitations are recorded.
- [ ] Project state is updated.

## 12. Boundaries

This skill governs module decomposition and ownership.

It does not independently authorise:
- Changing product requirements.
- Changing approved architecture.
- Creating microservices.
- Introducing new technologies.
- Starting implementation without milestone and task planning.
- Marking modules complete without verification.
