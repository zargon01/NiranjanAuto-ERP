---
name: project-context-management
description: Manage persistent engineering context, context-window usage, session continuity and handovers for the Niranjan Auto ERP project.
---

# Project Context Management

## Purpose

Ensure that engineering knowledge survives across conversations, model changes,
context compaction and interrupted development sessions.

The conversation history must never be the only place where important project
knowledge exists.

## 1. Sources of Project Context

Use existing project documents as the persistent source of truth.

| Location | Purpose |
|---|---|
| AGENTS.md | Global engineering instructions |
| .ai/PROJECT_STATE.md | Current project status and active work |
| .ai/context/global/ | Essential project-wide context |
| .ai/context/modules/ | Module-specific engineering context |
| .ai/context/sessions/ | Session handovers |
| .ai/decisions/ | Approved decisions |
| .ai/requirements/ | Requirements and clarifications |
| .ai/engineering/ | Architecture, database and API documentation |
| .ai/planning/ | Milestones, sprints and tasks |
| .ai/lessons/ | Mistakes, root causes and preventive lessons |
| .ai/logs/ | Significant engineering activity |

Do not create duplicate locations when an appropriate location already exists.

## 2. Context Loading

At the beginning of an engineering session:

1. Read AGENTS.md.
2. Read .ai/PROJECT_STATE.md.
3. Identify the active milestone and task.
4. Read the relevant task execution record.
5. Read the relevant module documentation.
6. Read only the decisions and requirements relevant to the task.
7. Read the latest relevant session handover when continuing previous work.

Do not load the entire project documentation unnecessarily.

Never treat an old session summary as more authoritative than current
approved decisions or project records.

## 3. Context-Window Management

Manage context proactively.

- Prefer focused file reads over loading entire directories.
- Avoid repeatedly reading documents that have not changed.
- Keep working notes concise and structured.
- Reference existing documents instead of copying their full contents.
- Preserve important technical discoveries before context becomes limited.
- Separate temporary reasoning from durable engineering knowledge.
- Summarise completed work before moving to unrelated tasks.
- Never sacrifice critical requirements, decisions or unfinished work merely
  to reduce context usage.

When context becomes constrained, prioritise preserving:

1. Current task and objective.
2. Approved requirements and decisions relevant to the task.
3. Current implementation state.
4. Files modified and their purpose.
5. Tests performed and their results.
6. Known defects and blockers.
7. Remaining steps.
8. Relevant commands and environment details.

## 4. Session Handover

Before ending or abandoning a substantial engineering session:

Create or update a handover under:

.ai/context/sessions/

Include:

- Date and session identifier, when available.
- Active milestone and task IDs.
- Objective of the work.
- Work completed.
- Files created or modified.
- Important implementation decisions.
- Tests executed and results.
- Errors encountered and resolutions.
- Unresolved defects and blockers.
- Remaining steps.
- Exact next action.
- Relevant Git branch and commit.

A handover must allow another agent to continue without repeating completed work.

Do not create a new handover for every minor interaction.
Update an existing handover when continuing the same work.

## 5. Module Context

Maintain module-specific context under:

.ai/context/modules/

Include only information that helps future engineering work:

- Module responsibility and boundaries.
- Dependencies on other modules.
- Relevant requirements and approved decisions.
- Important implementation details.
- Current completion status.
- Known limitations and unresolved questions.
- Links to architecture, database, API and test documentation.

Update module context when implementation materially changes.

## 6. Global Context

Maintain concise project-wide information under:

.ai/context/global/

Use it for stable information that multiple agents need, such as:

- Technology stack.
- Repository structure.
- Architectural conventions.
- Cross-module rules.
- Shared terminology.
- Important development commands.

Do not copy the entire PRD or decision register into global context.

## 7. Avoid Repeated Work

Before performing work that may already have been completed:

1. Inspect the relevant task record.
2. Inspect the current implementation.
3. Check the latest handover.
4. Check Git status and recent commits when relevant.
5. Verify whether the previous result still exists and is valid.

Never repeat a completed step merely because it is absent from conversation history.

If previous work must be repeated, document why.

## 8. Context Integrity

- Never invent completed work.
- Never mark an unverified implementation as complete.
- Never discard unresolved tasks from a handover.
- Never overwrite important historical records without justification.
- Never replace approved decisions with session notes.
- Never store secrets, credentials or access tokens in context documents.
- Prefer references to authoritative records over duplicated content.

## 9. Completion

A session is ready for handover when:

- The current project state is accurate.
- Completed and incomplete tasks are distinguished.
- Important changes are documented.
- Test results are recorded.
- Known blockers are listed.
- The next action is unambiguous.
- Another agent can continue without reconstructing the entire conversation.

## 10. Boundaries

This skill manages context and continuity only.

It does not authorise:
- Changing business requirements.
- Changing approved decisions.
- Modifying architecture without the required approval.
- Declaring milestones complete.
- Performing Git releases without following release governance.
