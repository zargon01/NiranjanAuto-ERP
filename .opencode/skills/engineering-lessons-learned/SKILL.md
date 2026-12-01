---
name: engineering-lessons-learned
description: Capture reusable engineering lessons from mistakes, failures, discoveries and successful problem-solving in Niranjan Auto ERP.
---

# Engineering Lessons Learned Skill

## Purpose
Capture reusable engineering knowledge from significant mistakes, failures, discoveries, and successful problem-solving approaches.

## 1. When to Record a Lesson
Record a lesson when:
- A defect reveals a gap in engineering practices.
- The same mistake occurs more than once.
- A failed implementation causes rework or regression.
- A migration, integration, or deployment issue reveals a repeatable risk.
- A technical assumption is proven incorrect.
- A useful approach significantly improves reliability or maintainability.

Do not record every command, routine action, or trivial typo.

## 2. Before Solving a Recurring Problem
- Search `.ai/lessons/` for related lessons.
- Check whether an existing prevention rule applies.
- Reuse proven solutions where appropriate.
- If a previous lesson was ineffective, document why and improve it.

## 3. Lesson Record Structure
Store lessons in the existing `.ai/lessons/` directory.

Each lesson should include:
- Lesson ID.
- Date.
- Short title.
- Affected module or engineering area.
- Context and observed problem.
- Impact.
- Root cause.
- Corrective action.
- Prevention rule.
- Verification performed.
- Related task, milestone, decision, or commit where available.

Use the project's existing naming and documentation conventions. Update an existing lesson when it covers the same issue instead of creating duplicates.

## 4. Root-Cause Analysis
- Distinguish the immediate symptom from the underlying cause.
- Consider requirement gaps, incorrect assumptions, architecture, implementation, data, environment, and testing.
- Base conclusions on evidence.
- Mark uncertain causes as hypotheses until verified.
- Do not blame individuals or produce vague conclusions.

## 5. Prevention Rules
Prevention rules must be actionable and reusable.

Examples:
- Inspect existing migrations before creating a new migration.
- Verify inventory changes through ledger transactions rather than directly updating balances.
- Confirm the approved requirement before implementing an ambiguous calculation.
- Run focused regression tests after changing shared business logic.

These examples are guidance, not new business requirements.

## 6. Applying Lessons
When a lesson is relevant:
- Apply its prevention rule during planning and implementation.
- Add a task checklist item when the rule needs explicit verification.
- Reference the lesson in the task record when useful.
- Do not blindly apply a lesson when the current context differs; explain the difference.

## 7. Updating Engineering Practices
If a lesson reveals a recurring process gap:
- Identify the relevant skill, agent instruction, checklist, or template.
- Propose a focused update to prevent recurrence.
- Preserve existing project conventions.
- Avoid duplicating the same rule across many documents without a reason.

## 8. Review and Maintenance
- Keep lessons concise and searchable.
- Merge duplicates.
- Preserve historical context when a prevention rule changes.
- Mark obsolete lessons as superseded rather than silently deleting useful history.
- Link related lessons where appropriate.

## 9. Boundaries
Lessons provide engineering guidance; they do not override approved requirements, decisions, architecture, or security policy. Follow the project's source-of-truth hierarchy.
