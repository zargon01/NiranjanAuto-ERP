---
name: erp-testing
description: Design and execute Niranjan Auto ERP tests covering business behaviour, data integrity, security and complete user workflows.
---

# ERP Testing Skill

## Purpose
Define and execute reliable tests for the Niranjan Auto ERP. Testing must verify business behaviour, data integrity, security boundaries, and complete user workflows—not merely whether code runs.

## 1. Before Testing
- Read relevant approved requirements, decisions, module documentation, API contracts, and task records.
- Identify expected behaviour and acceptance criteria before writing tests.
- Check existing tests and fixtures before creating duplicates.
- Do not invent expected business rules. If an unresolved rule blocks testing, record the dependency and request targeted clarification.
- Use isolated test configuration and test data. Never run destructive tests against production data.

## 2. Testing Layers
Choose appropriate combinations of:
- Unit tests: isolated functions, services, validators, permissions, and calculation logic.
- Integration tests: interactions between services, repositories, PostgreSQL, and external boundaries.
- API tests: FastAPI routes, validation, response contracts, authentication, authorization, and errors.
- Frontend tests: React components, forms, state transitions, permissions, and user interactions.
- End-to-end tests: complete workflows through the UI and API.
- Regression tests: previously working behaviour affected by a change.

Do not create every test layer mechanically. Choose layers that provide meaningful coverage.

## 3. Manufacturing-Critical Tests
Prioritise tests for:
- Decimal calculations, precision, and rounding boundaries.
- Material dimensions, unit conversions, weight, yield, kerf, trim, and fit checks.
- Candidate and final calculation stages and their required inputs.
- Workflow versioning and approved-plan snapshots.
- Inventory ledger entries, reservations, reversals, and derived balances.
- Production execution, batch traceability, quality deviations, and rework.
- Override reasons, significance rules, approval separation, and prevention of self-approval.
- Role permissions and visibility of sensitive operator and wage information.
- Concurrent updates and transaction rollback where relevant.

Use approved requirements as the expected-results source. Do not encode assumptions as test expectations.

## 4. Test Data and Database Safety
- Use deterministic, minimal fixtures with clear names and known expected values.
- Keep test data separate from development and production data.
- Reset or roll back test state safely between tests.
- Test migrations against a disposable or dedicated test database.
- Never use real credentials, production records, or personal data in fixtures.
- Do not disable database constraints merely to make tests pass.

## 5. Test Quality
- Test normal cases, boundary cases, invalid inputs, and failure paths.
- Assert observable outcomes and important state changes, not private implementation details.
- Keep tests independent and repeatable.
- Avoid arbitrary sleeps; use deterministic synchronisation for asynchronous behaviour.
- Do not hide failures with broad exception handling, skipped assertions, or weakened expectations.
- Fix flaky tests at their root cause and record recurring causes when useful.
- Mock external systems only at appropriate boundaries.

## 6. Security and Permissions
Verify authentication, role and action permissions, denied access, session behaviour, upload validation, and audit behaviour whenever a change touches those areas. Test restricted API access directly, not only through hidden UI controls.

## 7. Running and Reporting Tests
- Use existing project test tools and conventions; do not add dependencies without justification.
- Run focused tests first, then relevant integration and regression suites.
- Run the broader suite before declaring a milestone verified.
- Report exact commands, pass/fail counts, skipped tests, and material warnings.
- Distinguish tests not run from tests that passed.
- Never claim a feature is tested or verified based only on code inspection.

## 8. Failure Handling
For each meaningful failure:
1. Capture the failing test and relevant error output.
2. Determine whether the cause is code, test data, environment, migration, or an incorrect expectation.
3. Fix the root cause without weakening valid requirements.
4. Re-run the failing test and relevant regression tests.
5. Record recurring or significant lessons in `.ai/lessons/` and update task history.

## 9. Documentation and Completion
Update relevant test documentation when strategy, fixtures, commands, or coverage boundaries change. Record test evidence in the task or milestone record.

A change is not test-complete until:
- Relevant acceptance criteria have corresponding verification.
- Appropriate tests have been executed successfully.
- Failures and skipped tests are disclosed.
- Relevant regression coverage has been considered.
- Test evidence is recorded in existing project tracking documents.

## 10. Boundaries
This skill governs testing practices. It does not authorise changes to business requirements, approved decisions, architecture, or security policy. Follow the project's source-of-truth hierarchy and existing documentation conventions.
