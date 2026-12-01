---
name: erp-code-review
description: Review Niranjan Auto ERP code for correctness, architecture, security, maintainability, requirement traceability and test coverage.
---

# ERP Code Review Skill

## Purpose
Review code changes systematically before they are accepted, merged, or included in a milestone.

## 1. Review Context
Before reviewing:
- Read the task and its acceptance criteria.
- Check relevant approved requirements, decisions, and module documentation.
- Inspect the complete diff, including migrations, configuration, and tests.
- Understand the affected modules and their dependencies.
- Check whether the change introduces behaviour outside the approved scope.

Do not approve a change based only on a summary or selected code snippets.

## 2. Correctness and Business Logic
Verify:
- Implementation matches approved requirements.
- Business rules are implemented in the correct layer.
- Boundary conditions and invalid inputs are handled.
- Calculations use the required precision and rounding rules.
- Inventory and operational records preserve required integrity.
- Workflow versions and approved snapshots remain consistent.
- Overrides and approvals follow separation-of-duties rules.
- Errors are handled without silently losing data.

Never approve invented or assumed business rules.

## 3. Architecture and Module Boundaries
Check:
- Responsibilities remain in the correct modules and layers.
- Dependencies follow documented direction.
- Circular dependencies are not introduced.
- Shared functionality has a clear owner.
- APIs and contracts remain consistent.
- Existing architecture is reused unless a justified change is documented.
- No unnecessary framework, abstraction, or dependency is introduced.

## 4. Database and Transaction Integrity
Check:
- Schema changes are justified and correctly constrained.
- Foreign keys, uniqueness, nullability, and indexes are appropriate.
- Migrations are reversible where practical and safe to apply.
- Decimal values use appropriate database types.
- Immutable records are not modified or deleted through normal operations.
- Inventory balances remain consistent with ledger transactions.
- Multi-step business operations use appropriate transactions.
- Concurrency risks are addressed where relevant.

## 5. Security Review
Check:
- Backend authorization is enforced.
- Input validation is present at trust boundaries.
- Sensitive fields are not exposed to unauthorised roles.
- Secrets and credentials are not committed.
- File handling prevents unsafe paths and unauthorised access.
- Errors and logs do not expose sensitive information.
- Audit requirements are preserved.

## 6. Code Quality and Maintainability
Check:
- Names communicate intent.
- Functions and classes have clear responsibilities.
- Duplicate logic is avoided where appropriate.
- Complexity is justified.
- Types, validation, and error handling are consistent.
- Comments explain non-obvious decisions rather than restating code.
- Dead code, debug statements, and temporary workarounds are removed.
- Existing project conventions are followed.

## 7. Tests and Evidence
Check:
- Tests cover the changed behaviour and important failure paths.
- Tests assert meaningful outcomes.
- Regression risks have been considered.
- Tests are deterministic and isolated.
- Reported test results correspond to commands actually executed.
- Missing tests and unverified behaviour are clearly identified.

## 8. Review Findings
Classify findings:
- **Critical:** security breach, irreversible data corruption, or major business integrity failure.
- **High:** serious functional defect or violation of an approved requirement.
- **Medium:** meaningful defect, maintainability issue, or missing important coverage.
- **Low:** minor improvement or style concern.

For every finding, provide:
1. File and relevant location.
2. Problem and impact.
3. Why it matters.
4. Recommended correction.

Do not report speculative concerns as confirmed defects.

## 9. Review Outcome
Use one of these outcomes:
- **APPROVED:** no unresolved material findings.
- **APPROVED WITH NOTES:** no blocking findings; minor improvements documented.
- **CHANGES REQUIRED:** one or more material findings must be addressed.
- **BLOCKED:** required business clarification, dependency, or evidence is missing.

Re-review corrected findings and verify the relevant tests.

## 10. Documentation
Update existing task records with review outcome, findings, corrections, and verification evidence. Record significant recurring engineering mistakes in `.ai/lessons/`.

## 11. Boundaries
Code review does not authorise scope expansion or changes to approved business decisions. Follow the project's source-of-truth hierarchy. Do not rewrite unrelated code merely to satisfy personal style preferences.
