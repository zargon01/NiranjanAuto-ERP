---
name: engineering-documentation
description: Govern and maintain technical documentation for the Niranjan Auto ERP, ensuring engineering knowledge remains accurate, traceable and reusable.
---

# Engineering Documentation

## Purpose

Maintain accurate, useful and up-to-date engineering documentation throughout
the development lifecycle.

Documentation must help future agents understand the system, continue work,
debug problems and implement changes without reconstructing previous sessions.

Documentation is part of implementation, not an optional activity after coding.

## 1. Documentation Principles

- Inspect existing documents before creating new ones.
- Update existing documentation instead of creating duplicates.
- Keep documentation aligned with the actual implementation.
- Reference authoritative requirements and decisions.
- Distinguish planned, implemented, tested and verified functionality.
- Do not document unimplemented functionality as completed.
- Avoid unnecessary documentation and repeated information.
- Use clear language and consistent terminology.

## 2. Documentation Locations

Use the existing project structure.

| Location | Documentation |
|---|---|
| .ai/PROJECT_STATE.md | Overall project status |
| .ai/context/global/ | Global technical context |
| .ai/context/modules/ | Module-specific context |
| .ai/engineering/architecture/ | System and module architecture |
| .ai/engineering/database/ | Database design and schema |
| .ai/engineering/api-contracts/ | API contracts |
| .ai/decisions/ | Approved technical and business decisions |
| .ai/planning/milestones/ | Milestone specifications and results |
| .ai/planning/tasks/ | Task records and checklists |
| .ai/lessons/ | Engineering lessons |
| .ai/logs/ | Significant engineering activity |
| .ai/security/ | Security documentation |
| .ai/releases/ | Release notes and history |

Do not introduce another documentation directory when an existing location
already serves the purpose.

## 3. Module Documentation

Every substantial ERP module must have a module specification.

Include:

1. Module name and purpose.
2. Business capabilities.
3. Relevant requirement IDs.
4. Approved decision references.
5. Module boundaries and responsibilities.
6. Dependencies on other modules.
7. Main data entities.
8. Backend responsibilities.
9. Frontend responsibilities.
10. API interactions.
11. Permissions and security considerations.
12. Important business validations.
13. Testing requirements.
14. Current implementation status.
15. Known limitations and pending work.

Keep module documentation focused on that module.

Cross-module rules belong in architecture documentation or approved decisions.

## 4. Architecture Documentation

Document significant architecture decisions and structures.

Cover:

- Overall application architecture.
- Frontend/backend communication.
- Module boundaries.
- Shared services.
- Authentication and authorisation architecture.
- Error handling.
- Logging and audit architecture.
- File storage.
- Background processing, if required.
- External integrations, if required.
- Deployment architecture.

Record significant technical decisions with their reasoning and consequences.

Do not silently change an accepted architectural decision.

## 5. Database Documentation

Maintain database documentation under:

.ai/engineering/database/

Document:

- Entity relationships.
- Tables and their responsibilities.
- Important columns and data types.
- Primary and foreign keys.
- Unique constraints.
- Indexes.
- Data integrity rules.
- Transaction boundaries.
- Audit and history behaviour.
- Migration history.
- Relationships between modules.

Database documentation must match the actual migrations and schema.

Never document a planned schema as an implemented schema.

## 6. API Documentation

Maintain API contracts under:

.ai/engineering/api-contracts/

For relevant endpoints, document:

- HTTP method and path.
- Purpose.
- Authentication requirements.
- Required permissions.
- Request parameters and payload.
- Response structure.
- Validation rules.
- Error responses.
- Related entities.
- Related requirement IDs.
- Implementation status.

Update API contracts whenever an API changes.

Do not allow documentation to describe a different contract from the implemented API.

## 7. Documentation During Implementation

Update relevant documentation when:

- A module is introduced.
- Module responsibilities change.
- Database structures change.
- An API is added, changed or removed.
- A significant technical decision is made.
- A workflow or integration changes.
- A security boundary changes.
- A milestone changes the implementation status.
- An important defect reveals incorrect documentation.

Documentation updates should be included in the relevant implementation task.

## 8. Decision Records

Use:

.ai/decisions/

For significant decisions:

1. Identify the problem.
2. Describe the available alternatives.
3. Record the selected option.
4. Explain the reasoning.
5. Describe the consequences.
6. Reference affected modules and requirements.
7. Record the decision status.

Only decisions approved by the authorised project owner or approval process
may be recorded as accepted.

Never confuse a technical recommendation with an accepted decision.

Follow the existing ADR format when one exists.

## 9. Project State and Progress

Keep .ai/PROJECT_STATE.md accurate.

Update it when there is a meaningful change in:

- Project phase.
- Active milestone.
- Module completion.
- Important technical progress.
- Major blockers.
- Approved architectural decisions.
- Release or Git checkpoint status.

Distinguish clearly between:

- PLANNED
- IN_PROGRESS
- IMPLEMENTED
- TESTED
- VERIFIED
- COMPLETED
- BLOCKED

Do not mark a feature complete simply because its code has been generated.

## 10. Documentation Quality

Every document should:

- Have a meaningful title.
- Explain its purpose.
- Use consistent terminology.
- Reference relevant requirements and decisions.
- State its current status where applicable.
- Identify important dependencies.
- Avoid contradictions with authoritative records.
- Avoid unnecessary repetition.

Use relative file references where practical.

## 11. Before Creating a Document

Always:

1. Inspect the relevant documentation directory.
2. Search for an existing document covering the same topic.
3. Determine whether the existing document should be updated.
4. Create a new document only when a distinct document is genuinely necessary.
5. Follow existing naming and formatting conventions.

## 12. Completion Checklist

Before reporting documentation work complete, verify:

- [ ] Existing documentation was inspected.
- [ ] No unnecessary duplicate was created.
- [ ] Relevant requirements and decisions are referenced.
- [ ] Documentation matches actual implementation.
- [ ] Planned and completed functionality are distinguished.
- [ ] Related module, database and API documents are consistent.
- [ ] Project state is updated when necessary.
- [ ] No unrelated documents were modified.

## 13. Boundaries

This skill governs engineering documentation.

It does not authorise:
- Changing business requirements.
- Approving business or architectural decisions.
- Declaring untested functionality complete.
- Changing the database or API merely to match outdated documentation.
- Creating unnecessary documents for the sake of documentation volume.
