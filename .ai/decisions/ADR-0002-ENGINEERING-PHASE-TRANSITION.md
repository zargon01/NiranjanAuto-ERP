# ADR-0002: Transition from Requirement Analysis to Engineering

**Project:** Niranjan Auto ERP
**Status:** ACCEPTED
**Decision type:** Project governance (not architecture)
**Decision Authority:** Project Owner
**Date:** 2026-12-01

## 1. Context

The project completed a structured requirement clarification phase against
`Project_PRD.1.1.md`. That phase produced:

- `.ai/requirements/REQUIREMENT_GAP_REPORT.md` — 168 requirement IDs, 12 recorded
  contradictions, a dependency matrix and phase conflicts.
- `.ai/requirements/CLARIFICATION_REGISTER.md` — 87 records, of which 15 are
  `APPROVED`, 1 is `ANSWERED` and 71 remain `OPEN`.
- `.ai/requirements/CLAR-061-SECTION26-RECONSTRUCTION.md` — the §26 evidence
  inventory.

Broad analysis has now reached the point of diminishing returns. Continuing to
resolve records that nothing currently depends on delays engineering and consumes
owner time on decisions that have no immediate consequence.

The project owner has therefore decided to move from broad requirement analysis
into engineering.

## 2. Decision

Requirement analysis is **paused**. The project enters engineering under the
boundaries below.

## 3. Boundaries

| ID | Boundary |
|---|---|
| **P1** | No new clarification rounds are initiated. Analysis does not continue speculatively. |
| **P2** | All existing `APPROVED` decisions remain authoritative and fully binding. This decision supersedes none of them. |
| **P3** | Unresolved clarification records keep their current statuses. A pause is not an answer: no record may be marked `APPROVED` or `ANSWERED` because analysis has stopped. |
| **P4** | Neither PRD is modified. `Project_PRD.1.0.md` and `Project_PRD.1.1.md` remain untouched. |
| **P5** | No implementation tasks are created as part of this pause. |
| **P6** | During engineering, when an unresolved requirement becomes necessary for the work at hand, **only that specific clarification** is raised, with its context, dependencies and recommended options. |
| **P7** | Unrelated development is not blocked by unresolved requirements. Work proceeds wherever approved decisions are sufficient. |
| **P8** | Agents never invent missing business rules and never make business decisions silently. |

## 4. What P6 permits

Raising a single targeted clarification is allowed and expected. It must include:

1. The specific requirement at stake and the requirement IDs it touches.
2. The approved decisions it depends on.
3. The concrete engineering consequence of leaving it unanswered.
4. Two or three practical options.
5. A recommendation, clearly marked as a recommendation and not a decision.

It must not become a survey of related open records, and it must not reopen
approved decisions.

## 5. What P8 prohibits

An agent must not:

- Choose a value, threshold, status set or workflow rule that the PRD and the
  approved records do not define.
- Treat an `OPEN` record's recommendation column as a decision.
- Implement an assumption and describe it as approved.
- Resolve a conflict between PRD statements by preference.
- Mark a record resolved because the code already does something.

Where the missing item is genuinely required, the agent stops, states the blocker
and raises the specific clarification under P6.

## 6. Consequences

### Positive

- Engineering starts now rather than after a complete decision set.
- Owner attention is spent only on decisions that unblock real work.
- Approved decisions become the working baseline instead of an interim state.

### Negative and accepted

- Some records will be answered later, in engineering context, possibly with less
  comparative analysis than a dedicated round would have produced.
- Certain modules will carry known gaps until their specific record is raised.
- The 71 `OPEN` records remain visible debt. They are not resolved by this pause.

### Neutral

- The register remains the single source of truth for clarification status and is
  not archived or rewritten.

## 7. Current baseline at the moment of this decision

### Approved and binding (15)

CLAR-001, CLAR-002, CLAR-003, CLAR-004, CLAR-005, CLAR-006, CLAR-007, CLAR-008,
CLAR-009, CLAR-012, CLAR-024, CLAR-025, CLAR-026, CLAR-027, CLAR-087.

### Answered but not formally approved (1)

CLAR-035 — resolved by reference to CLAR-087; automatic byproduct selection remains
out of scope.

### Unresolved (71)

All other main records. Their statuses are frozen as recorded.

### Known structural gaps carried into engineering

| Item | Why it stays open |
|---|---|
| CLAR-015 | Workflow version lifecycle |
| CLAR-019 | Production-order lifecycle and the approval transition |
| CLAR-028 | Recalculation triggers and override survival across recalculation |
| CLAR-033 | Stock-adjustment approval |
| CLAR-036 / CLAR-037 | Scrap taxonomy, disposal and reclassification |
| CLAR-070 | Mandatory reason coverage across actions |
| F-R1 | Statutory retention and erasure periods |
| G8 | Measurement tolerance |
| CLAR-061.P2/P4/P9 | Original §26 subjects unrecoverable |

## 8. How engineering proceeds

1. Work from the approved baseline.
2. When a blocked item is reached, apply P6 — one record, with context.
3. Record the owner's answer in the register, then continue.
4. Keep the PRDs unchanged until a change is explicitly approved.

## 9. Relationship to other documents

| Document | Effect of this decision |
|---|---|
| `AGENTS.md` | Unchanged. Its governance rules continue to apply in full. |
| `Project_PRD.1.1.md` | Unchanged and authoritative. |
| `CLARIFICATION_REGISTER.md` | Unchanged in content. A phase note was added to its header; no record status was altered. |
| `.ai/PROJECT_STATE.md` | Updated to reflect the engineering phase. |
| ADR-0001 | Unchanged. The technology stack remains fixed. |

## 10. Final Decision

Requirement analysis is paused. The approved decisions are the authoritative
baseline. Engineering proceeds, raising specific clarifications only when an
unresolved requirement actually blocks the work in hand.
