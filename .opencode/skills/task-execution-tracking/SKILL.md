---
name: task-execution-tracking
description: Maintain persistent task checklists, execution history, verification records and resumable engineering progress for the Niranjan Auto ERP.
---

# Task Execution Tracking

## Purpose

Maintain an accurate, persistent record of engineering work.

Agents must be able to determine:
- What needs to be done.
- What is currently being done.
- What has already been completed.
- What has been tested and verified.
- What failed and why.
- What remains blocked.
- What the exact next action should be.

The primary objective is to prevent repeated work, lost progress and
unsupported completion claims across sessions.

## 1. Core Principles

- Record tasks before substantial implementation begins.
- Inspect existing task records before starting work.
- Update progress as work happens, not only at the end.
- Never assume a task is incomplete merely because a new session started.
- Never assume a task is complete without evidence.
- Distinguish implementation from verification.
- Record failures and their causes.
- Keep task records concise but sufficient for another agent to continue.
- Update existing records rather than creating duplicates.

## 2. Task Record Location

Maintain task records under:

.ai/planning/tasks/

Use the existing naming and organisation conventions.

Before creating a new task record:

1. Search for an existing task covering the same work.
2. Check the active milestone.
3. Check related module records.
4. Update the existing task if it already exists.

## 3. Task Identification

Every substantial task must have a unique task ID.

A task record should contain:

- Task ID.
- Task title.
- Milestone ID.
- Module.
- Relevant requirement IDs.
- Approved decision references.
- Objective.
- Scope.
- Explicit exclusions.
- Dependencies.
- Implementation steps.
- Acceptance criteria.
- Verification method.
- Current status.
- Assigned agent or responsible role, if applicable.
- Created date.
- Last updated date.

Follow existing project ID conventions where available.

Do not invent conflicting ID formats.

## 4. Task Statuses

Use these statuses:

- NOT_STARTED
- READY
- IN_PROGRESS
- IMPLEMENTED
- TESTING
- VERIFIED
- COMPLETED
- BLOCKED
- CANCELLED

Definitions:

- NOT_STARTED: Task is recorded but not prepared for execution.
- READY: Dependencies and prerequisites are satisfied.
- IN_PROGRESS: Work has started.
- IMPLEMENTED: Required changes have been made.
- TESTING: Verification is underway.
- VERIFIED: Acceptance criteria have passed.
- COMPLETED: Required work and documentation are accepted.
- BLOCKED: Work cannot proceed; reason and dependency are recorded.
- CANCELLED: Task was explicitly discontinued with a reason.

Do not use COMPLETED as a substitute for VERIFIED.

## 5. Before Starting a Task

Perform a preflight check:

1. Read the task record.
2. Inspect the active milestone.
3. Read relevant module documentation.
4. Identify applicable requirements and approved decisions.
5. Inspect relevant source files.
6. Check Git status and recent commits.
7. Inspect existing tests.
8. Check whether previous work already satisfies part of the task.
9. Confirm dependencies are ready.
10. Identify the next unfinished implementation step.

Do not repeat work that is already implemented and verified.

If existing work is incomplete or incorrect, record the gap before modifying it.

## 6. Execution Tracking

Maintain an ordered checklist within the task record.

Example structure:

### Execution Checklist

- [ ] Inspect existing implementation.
- [ ] Confirm relevant business rules.
- [ ] Implement backend changes.
- [ ] Implement frontend changes.
- [ ] Add or update tests.
- [ ] Run required verification.
- [ ] Update documentation.
- [ ] Review final changes.

Adapt the checklist to the actual task.

For each meaningful step, record:

- What was attempted.
- What changed.
- Relevant files.
- Commands or tools used when useful.
- Outcome.
- Verification evidence.
- Remaining work.

Avoid logging every trivial command.

## 7. Execution History

Maintain a chronological execution history.

For significant work, record:

- Timestamp.
- Task ID.
- Action performed.
- Files created, modified or removed.
- Important implementation decisions.
- Tests executed.
- Test results.
- Errors encountered.
- Recovery actions.
- Current outcome.

Keep detailed history in the task record or the existing engineering log structure.

Do not duplicate the same information across multiple documents unnecessarily.

## 8. Failure and Recovery Tracking

When something fails:

1. Record the failure.
2. Capture the relevant error or test output.
3. Identify the likely root cause.
4. Investigate before applying a fix.
5. Record the corrective action.
6. Re-run the relevant verification.
7. Record whether the issue was resolved.
8. Add a reusable lesson when the failure reveals a general engineering rule.

Do not silently discard failed attempts that explain important implementation
decisions or prevent future repetition.

Do not treat a guessed root cause as confirmed.

## 9. Task Completion

Before marking a task COMPLETED:

- [ ] All required implementation steps are finished.
- [ ] Acceptance criteria are satisfied.
- [ ] Required tests have been executed.
- [ ] Test results are recorded.
- [ ] Relevant documentation is updated.
- [ ] No known blocker is hidden.
- [ ] Relevant Git changes are recorded.
- [ ] Task status is updated.
- [ ] Related milestone progress is updated.
- [ ] Project state is updated when necessary.

If code is implemented but tests have not passed, do not mark the task
COMPLETED.

## 10. Session Resumption

When starting or resuming a session:

1. Read the current project state.
2. Identify the active milestone.
3. Find the active task.
4. Read its execution checklist and history.
5. Inspect the last recorded Git checkpoint.
6. Verify the actual working tree state.
7. Compare recorded progress with the implementation.
8. Resume from the first genuinely unfinished step.

Never blindly trust a previous session's completion claim.

Use source files, Git history and test results to verify recorded progress.

## 11. Session Handover

Before ending substantial work, update the handover record under:

.ai/context/sessions/

Include:

- Session date.
- Active milestone.
- Active task ID.
- Work completed.
- Work implemented but not verified.
- Tests run and their results.
- Files changed.
- Important decisions made.
- Failures and recovery actions.
- Current blockers.
- Git branch and latest commit.
- Exact next action.

The next session should be able to continue without reconstructing the entire
conversation.

Follow the project-context-management skill for context loading and handover.

## 12. Avoiding Duplicate Work

Before implementing any task:

- Search task records.
- Inspect relevant source code.
- Inspect relevant tests.
- Review Git history when necessary.
- Check previous handovers.
- Check whether another task already delivered the functionality.

If work is already complete, verify it and update the task record rather than
reimplementing it.

If two task records overlap, reconcile them before proceeding.

## 13. Reporting

At the end of a work session, provide a concise report containing:

1. Task ID and title.
2. Status before and after.
3. Work completed.
4. Files changed.
5. Tests and verification results.
6. Outstanding issues.
7. Git checkpoint.
8. Exact next action.

Clearly distinguish verified results from assumptions or untested changes.

## 14. Boundaries

This skill governs task tracking and execution history.

It does not authorise:
- Changing business requirements.
- Approving unresolved decisions.
- Marking untested work complete.
- Reimplementing existing functionality without investigation.
- Hiding failed tests or incomplete work.
- Changing milestone scope without updating its record.
