# ADR-0005: Acceptance-Criteria Process

**Project:** Niranjan Auto ERP
**Status:** ACCEPTED
**Decision type:** Engineering quality governance
**Decision Authority:** Project Owner
**Date:** 2026-12-03
**Related:** ADR-0001/0002/0003/0004, CLAR-086, `AGENTS.md` §6

## 1. Context

CLAR-086 asked who writes and approves acceptance criteria and in what form. The
recommended option was that the agent drafts criteria per approved requirement and the
owner approves them. No module or milestone could satisfy readiness gate G2 without an
approved process, so implementation was blocked at the process level even where business
requirements were otherwise sufficient.

On 2026-12-03 the project owner approved the proposed process with additional conditions
(A12). This ADR records that process so it applies consistently to every module and
milestone.

## 2. Decision

Acceptance criteria are drafted by the engineering agent and approved by the project
owner before implementation. The process is:

| ID | Rule |
|---|---|
| **AC1** | Draft acceptance criteria for **every module** before that module is implemented. |
| **AC2** | Draft acceptance criteria for **every milestone** before milestone implementation begins. |
| **AC3** | Every criterion must be traceable to approved PRD requirements, accepted ADRs or approved clarification records. Cite the source IDs. |
| **AC4** | Do not invent business rules and do not silently resolve an open clarification to make a criterion satisfiable. If a criterion depends on an open decision, mark it as blocked and raise only that record under ADR-0002 P6. |
| **AC5** | The project owner must explicitly approve the criteria before implementation begins. Approval of a module design or milestone roadmap does not approve its criteria. |
| **AC6** | Technical quality gates must include the applicable unit, integration, API, UI, security, permission, data-integrity and regression tests. |
| **AC7** | A milestone is complete only after the owner has inspected the running application in the live preview and explicitly accepted the result. |

## 3. Criteria Format

Each criterion states:

- the observable behaviour or quality being verified;
- the source requirement, ADR or clarification;
- the verification method (automated test, manual inspection, or both);
- preconditions and test data where relevant;
- the expected result, including error and permission behaviour.

Criteria must be testable. "Works correctly" is not a criterion. Where a requirement
contains an unresolved business rule, the criterion is recorded as blocked, not guessed.

## 4. Relation to CLAR-086

This ADR answers the question CLAR-086 asked. CLAR-086 nevertheless remains `OPEN` in
`.ai/requirements/CLARIFICATION_REGISTER.md` unless the project owner authorises a status
change, consistent with ADR-0002 P3. Engineering may rely on this approved process; it may
not rewrite the register to imply that broader requirement analysis resumed.

## 5. Relation to Readiness Gates

- EES §10.4 defines the process.
- EES §11.2 gate **G2** is satisfied at a given slice only when owner-approved criteria
  exist for that slice.
- EES §11.5 adds gate **G9**, the owner live-preview acceptance gate.
- Gates G1, G3–G8 remain in force and are not relaxed by this decision.

## 6. Explicit Non-Decisions

This ADR does not:

1. Approve any acceptance criteria, module design or milestone.
2. Resolve any open clarification, including CLAR-086's register status.
3. Change any requirement, ADR-0003 boundary or ADR-0004 technology selection.
4. Authorise implementation to begin.
5. Permit criteria to be written from assumptions or recommendations recorded in the
   clarification register.

## 7. Consequences

- No module or milestone may begin implementation until its criteria are approved.
- Criteria become part of the module or milestone record and the verification evidence.
- A failed or missing test blocks completion; results are never fabricated.
- The owner's live-preview acceptance is a mandatory completion condition for every
  milestone.

## 8. Approval Record

Approved by the Project Owner on 2026-12-03 as A12, including additions AC1–AC7.
