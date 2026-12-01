---
name: milestone-management
description: Plan, execute, verify and govern working feature milestones for the Niranjan Auto ERP.
---

# Milestone Management

## Purpose

Organise ERP development into meaningful milestones that deliver usable,
integrated and testable business capabilities.

A milestone may involve multiple modules, frontend components, backend
services, database changes and tests.

A milestone is a delivery boundary, not merely a group of coding tasks.

## 1. Core Principles

- Every milestone must deliver a meaningful working capability.
- Prefer end-to-end vertical slices over isolated technical layers.
- A milestone may span multiple modules.
- Group related functionality into coherent deliverables.
- Define measurable acceptance criteria before implementation.
- Respect approved requirements and architectural decisions.
- Identify dependencies before scheduling work.
- Keep milestones small enough to verify and recover safely.
- Do not declare a milestone complete merely because its tasks are finished.
- Obtain project-owner approval at defined decision gates.

## 2. Milestone Planning

Before creating a milestone:

1. Review the authoritative PRD and relevant approved decisions.
2. Review the module catalogue and module dependencies.
3. Identify the business capability to deliver.
4. Identify the user workflow it enables.
5. Identify participating modules.
6. Identify required backend and frontend functionality.
7. Identify database and API changes.
8. Identify security and permission requirements.
9. Identify dependencies and risks.
10. Define acceptance criteria.
11. Define testing and demonstration requirements.
12. Estimate the scope and implementation sequence.

Do not create milestones around arbitrary numbers of tasks or files.

## 3. Vertical-Slice Delivery

A milestone should deliver a complete usable workflow wherever practical.

For example, a production-order milestone might involve:

- Relevant master-data integration.
- Backend business logic.
- Database persistence.
- API endpoints.
- Frontend screens.
- Permission enforcement.
- Validation and error handling.
- Audit history.
- Automated tests.

The exact scope must come from approved requirements.

Do not treat a frontend-only screen or backend-only endpoint as a complete
business feature unless that is explicitly the milestone's intended deliverable.

## 4. Milestone Specification

Store milestone documents under:

.ai/planning/milestones/

Each milestone document must include:

1. Milestone ID and title.
2. Objective.
3. Business value.
4. Scope.
5. Explicit exclusions.
6. Relevant requirement IDs.
7. Approved decision references.
8. Participating modules.
9. Dependencies.
10. Deliverables.
11. Acceptance criteria.
12. Testing strategy.
13. Demonstration scenario.
14. Risks and assumptions.
15. Required documentation updates.
16. Git branch and checkpoint strategy.
17. Current status.
18. Completion and approval record.

Update the existing milestone document instead of creating duplicates.

## 5. Milestone Dependencies

Identify dependencies between milestones.

Record:

- Prerequisite milestones.
- Required completed modules.
- Required approved decisions.
- Required database or infrastructure foundations.
- External dependencies, if any.

Do not begin a milestone while a mandatory prerequisite is incomplete.

Independent work may continue when it does not depend on unresolved decisions
or unfinished prerequisites.

## 6. Milestone Lifecycle

Use these statuses:

- PROPOSED
- PLANNED
- APPROVED
- IN_PROGRESS
- IMPLEMENTED
- TESTING
- VERIFIED
- PENDING_ACCEPTANCE
- COMPLETED
- BLOCKED
- CANCELLED

Lifecycle:

1. PROPOSED: Candidate milestone identified.
2. PLANNED: Scope, dependencies and acceptance criteria documented.
3. APPROVED: Authorised to begin.
4. IN_PROGRESS: Implementation underway.
5. IMPLEMENTED: Planned code changes developed.
6. TESTING: Verification underway.
7. VERIFIED: Acceptance criteria and required tests passed.
8. PENDING_ACCEPTANCE: Awaiting project-owner review where required.
9. COMPLETED: Accepted and recorded.
10. BLOCKED: Cannot proceed because of a documented blocker.
11. CANCELLED: Explicitly discontinued with a recorded reason.

Never skip verification to make a milestone appear complete.

## 7. Task Breakdown

Break milestones into ordered, traceable tasks.

Tasks should identify:

- Task ID.
- Description.
- Related module.
- Relevant requirement IDs.
- Dependencies.
- Expected output.
- Acceptance criteria.
- Verification method.
- Status.

Keep task records in:

.ai/planning/tasks/

Use the task-execution-tracking skill for task-level progress and execution
history.

A task completion does not automatically complete its milestone.

## 8. Git Checkpoints and Recovery

Use Git to preserve recoverable development checkpoints.

At milestone start:

- Confirm the working tree state.
- Ensure the current baseline is committed.
- Create a dedicated milestone branch using the project's naming convention.

During implementation:

- Commit logical, reviewable changes.
- Avoid mixing unrelated work.
- Never commit secrets, tokens or local environment credentials.
- Keep migrations and schema changes traceable.

At verification:

- Run required automated tests.
- Perform relevant integration checks.
- Record test results.
- Review the final diff.
- Confirm documentation is updated.

After milestone acceptance:

- Create a meaningful completion commit if necessary.
- Push the approved milestone branch or changes to the configured GitHub remote.
- Create a versioned Git tag when appropriate.
- Record branch, commit and tag references in the milestone document.

Do not claim a remote push or tag succeeded without verifying it.

If implementation causes regression:

- Identify the last verified checkpoint.
- Determine the affected changes.
- Use Git history to recover safely.
- Preserve unrelated valid work.
- Record the incident and its prevention lesson.

Git checkpoints protect source code. Database data and migrations require
separate backup and recovery considerations.

## 9. Verification Requirements

Before marking a milestone VERIFIED:

- Verify every acceptance criterion.
- Run relevant unit tests.
- Run integration tests.
- Run end-to-end tests where applicable.
- Verify permission enforcement.
- Verify important validation and error scenarios.
- Verify database migrations and integrity.
- Check for regressions in affected functionality.
- Review relevant documentation.
- Record failures and unresolved limitations.

Do not fabricate test results or report tests as passed when they were not run.

## 10. Milestone Demonstration

Define a realistic demonstration scenario before implementation.

The scenario should explain:

- Which user performs the workflow.
- What data or setup is required.
- Which actions are performed.
- What the expected outcome is.
- How successful completion is verified.

The demonstration should exercise the actual integrated feature, not a mock
that bypasses important business logic.

## 11. Progress and Handover

Maintain milestone status in the existing planning records and:

.ai/PROJECT_STATE.md

At each significant checkpoint, record:

- Completed tasks.
- Remaining tasks.
- Verified functionality.
- Failed tests.
- Blockers.
- Decisions required.
- Current Git branch and commit.
- Exact next action.

Use the project-context-management skill for session handovers.

A new session must inspect existing progress before repeating work.

## 12. Milestone Completion Checklist

- [ ] Milestone scope is delivered.
- [ ] All acceptance criteria are verified.
- [ ] Required modules are integrated.
- [ ] Required automated tests pass.
- [ ] Relevant security and permissions are verified.
- [ ] Database changes are validated.
- [ ] Demonstration scenario succeeds.
- [ ] Documentation is updated.
- [ ] Known limitations are recorded.
- [ ] Git checkpoint is created.
- [ ] Required remote push is verified.
- [ ] Completion is reviewed and accepted.
- [ ] Project state and milestone records are updated.

## 13. Boundaries

This skill governs milestone planning and delivery.

It does not authorise:
- Changing approved requirements.
- Treating unresolved business rules as approved.
- Skipping required tests.
- Declaring unverified work complete.
- Pushing unreviewed or unapproved changes.
- Replacing the approved technology stack.
- Starting unrelated work inside a milestone without updating its scope.
