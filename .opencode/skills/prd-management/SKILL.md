---
name: prd-management
description: Procedures for governing, versioning and maintaining the Niranjan Auto ERP product requirements during engineering.
---

# PRD Management Skill

## Purpose

Ensure the team builds the business behaviour the project owner actually approved —
never the behaviour an agent assumed.

This skill governs requirements only: source of truth, classification, clarification
handling, change control and traceability. Engineering, architecture, security, testing
and Git rules come from `AGENTS.md`, which always takes precedence.

---

## 1. Source-of-Truth Hierarchy

Read sources in this order. A higher entry governs a lower one.

| Rank | Source | Location | Authority |
|---|---|---|---|
| 1 | Explicitly approved business decisions | `.ai/decisions/` (ADR status `ACCEPTED`) and `APPROVED` records in the clarification register | Binding. Governs implementation behaviour. |
| 2 | Authoritative PRD | `Project_PRD.1.1.md` | Authoritative statement of product scope and requirements. |
| 3 | Approved clarification records | `.ai/requirements/CLARIFICATION_REGISTER.md`, Status `APPROVED` | Binding refinements of the PRD. |
| 4 | `ANSWERED` clarification records | same register | Resolved by reference. Usable, but not a free-standing approved rule; never extend it beyond what the answer states. |
| 5 | Proposed changes and recommendations | `.ai/requirements/proposals/`, the register's `Recommendation` column, `PROPOSED` items | Not decisions. Never implement as approved. |
| 6 | Engineering assumptions | The task record that relies on them | Temporary and labelled. Never a business rule. |
| 7 | Unresolved or deferred requirements | `OPEN` / `DEFERRED` records, `CLARIFICATION_REQUIRED` items | Not requirements yet. Never fill the gap by invention. |
| — | `Project_PRD.1.0.md` | Repository root | Historical reference only. Never authoritative. |

### Rules that follow from the hierarchy

1. **Approved decisions beat the PRD where they conflict.** Implement the approved
   decision and record the disagreement as a change proposal. Never resolve it by
   preference, and never silently.
2. **A confirmed PRD statement confirms scope, not unspecified detail.** A requirement
   the PRD names but never defines — status values, thresholds, owners, lifecycles,
   numbering, rounding — remains `CLARIFICATION_REQUIRED` unless a `APPROVED` record
   settles it. Do not treat gap-report classification `CONFIRMED` as
   implementation-ready.
3. **A recommendation is an agent opinion.** The only evidence of a decision is the
   owner's recorded answer and the register status `APPROVED`.
4. **Never promote a status** because analysis stopped, code already behaves that way,
   a deadline is near, or the option looks obvious.
5. **A pause is not an answer.** Record statuses persist until the owner changes them.

---

## 2. Current Project Phase — Engineering, Analysis Paused

`ADR-0002` moves the project from broad requirement analysis into engineering.
Requirement analysis is **paused**. This is the default operating mode of this skill.

### Required behaviour while the pause applies

- Work from the approved baseline.
- Use the existing registers instead of re-analysing the PRD.
- Keep every unresolved record open at its recorded status.
- Continue engineering wherever approved decisions are sufficient.
- **Never invent a business rule** to unblock work.
- Never block unrelated development because an unrelated record is open.

### Prohibited behaviour while the pause applies

- Restarting broad requirement analysis.
- Opening new clarification rounds or global question batches.
- Re-reading and re-extracting the entire PRD as routine work.
- Surveying all open records for an area before starting a task.
- Promoting, parking or "tidying" record statuses.
- Creating implementation tasks that depend on unresolved business rules.

### Recorded baseline (2026-12-01)

15 main records are `APPROVED`, 1 is `ANSWERED`, 71 remain `OPEN`.

**The register is the only authority for status.** These counts are context, not a
licence to assume which records are settled. Always read the `Status` column for the
specific record.

### 2.1 The only permitted trigger for a clarification

Apply this test before starting any requirement-dependent task:

> Would proceeding correctly require choosing a value, status set, owner, threshold,
> lifecycle transition or workflow rule that **neither** the PRD **nor** an approved
> record defines?

- **No** → proceed using the approved baseline. Do not raise anything.
- **Yes** → the task is blocked. Stop **that task only** and raise one targeted
  clarification under `ADR-0002`, boundary P6.

A targeted clarification contains exactly five things:

1. The specific requirement at stake and the requirement IDs it touches.
2. The approved decisions it depends on.
3. The concrete engineering consequence of leaving it unanswered.
4. Two or three practical options.
5. A recommendation, clearly marked as a recommendation.

It must not survey related open records and must not reopen approved decisions.

If the missing rule is not needed yet, record the observation and keep building.

### 2.2 Re-opening analysis

Only the project owner can resume broad analysis or reopen a closed record. Record the
decision as an ADR under `.ai/decisions/` before acting on it.

---

## 3. Documents to Consult

| Document | Use it for |
|---|---|
| `AGENTS.md` | Governance, security, testing and planning rules. Overrides this skill. |
| `.ai/PROJECT_STATE.md` | Current phase, baseline counts, active work, constraints. |
| `Project_PRD.1.1.md` | The requirement itself, its section and intent. |
| `.ai/requirements/CLARIFICATION_REGISTER.md` | Status, options, answers and the confirmed rules for approved records. |
| `.ai/requirements/REQUIREMENT_GAP_REPORT.md` | Requirement IDs, classifications, contradictions and the dependency matrix. |
| `.ai/decisions/*.md` | Binding owner decisions and their boundaries. |
| `.ai/requirements/proposals/` | Pending change proposals. Empty until one is raised. |
| `.ai/requirements/versions/` | Retained PRD versions. |

Read only the sources relevant to the requirement in hand — not the whole corpus.

---

## 4. ERP Domain Map

Use this map to locate a requirement, its PRD section and the records that already
govern it. "Usually needs certainty" lists the decisions that are habitually missing;
it is **not** an invitation to ask about all of them.

| Area | PRD | Usually needs certainty | Governing records |
|---|---|---|---|
| Roles, permissions, access | §2, §24.9 | Permission granularity, separation of duties, field visibility | CLAR-001, CLAR-002, CLAR-005, CLAR-003 B7/R3 |
| Product management | §3 | Status values, code uniqueness, custom fields, drawing linkage | CLAR-061.1/.2; CLAR-010/011/013 open |
| Manufacturing workflows and versioning | §4 | Version lifecycle, who publishes, in-flight switching, operation ownership | CLAR-061.2–.6, CLAR-003 B2/B4/B5/R8, CLAR-024 C1–C5/C23; lifecycle CLAR-015 open |
| Production orders and planning | §5 | Order lifecycle, approval gate, revision, cancellation | CLAR-003 B5–B7, CLAR-061.10/.11, CLAR-025 I8; lifecycle CLAR-019 open |
| Material calculation and utilisation | §6 | Required inputs, calculation stages, precision, overrides, waste | CLAR-024, CLAR-025, CLAR-026, CLAR-027, CLAR-087, CLAR-012 |
| Inventory and reservations | §7 | Balance model, reservation point, locations, lots, adjustment approval | CLAR-003 B6/B10, CLAR-061.11–.14, CLAR-087 W4; CLAR-029/030/031/032/033 open |
| Byproducts, scrap and rework | §8, §15 | Taxonomy, classification, reclassification, rework cycle | CLAR-061.13/.14, CLAR-087 V7/V28/V35; CLAR-036/037/058/059 open |
| Machines and operators | §9, §10 | Machine states, capacity units, maintenance, skills, shift model | CLAR-061.15/.16/.17, CLAR-005, CLAR-007; CLAR-039/040/041/064 open |
| Resource recommendation and scheduling | §11, §17 | Advisory versus automatic, assignment authority, calendar, conflicts | CLAR-061.9/.10, CLAR-003 R2; CLAR-065/066 open |
| Production execution | §12 | Planned versus actual, deviations, partial production, supplementary batches | CLAR-061.18–.22, CLAR-003 B1 |
| Quality and defect management | §13 | Inspection results, gate configuration, rejected-unit routing | CLAR-061.24/.25; CLAR-049/050/051/052 open |
| Batch traceability | §14 | Batch statuses, merge genealogy, yield propagation, lot linkage | CLAR-061.20/.21; CLAR-053–056, CLAR-030 open |
| Audit trail | §19 | What is audited, who reads it, retention, immutability enforcement | CLAR-009, CLAR-061.23, CLAR-003 decision 6 |
| Customer and order management | §20 | Customer records, order intake, customer access | Mostly open |

When an area is only partly decided, implement the decided part and keep the undecided
part out of scope — do not average the two.

---

## 5. Approved Engineering Constraints

Consult the decision record **before** proposing or implementing anything that touches
these constraints. The records are authoritative; this table is an index, not a
restatement. Never encode a paraphrase of a rule when the record is available.

| Constraint | Authoritative source |
|---|---|
| Operational history is immutable; corrections are compensating records with a reason and approval | CLAR-003 B1, decisions 1–7, S1–S6, R5 |
| Inventory balances are derived from the transaction ledger; no manual balance edit | CLAR-003 B10, CLAR-061.12, CLAR-087 W1 |
| Workflow, material and conversion definitions are versioned; approved orders stay pinned | CLAR-003 B2–B5, CLAR-061.3, CLAR-012 T5/T9, CLAR-024 C5/C23 |
| Decimal precision and rounding are fixed per unit; no double rounding, no fractional pieces | CLAR-026 Z1–Z10, `AGENTS.md` §3 |
| Material selection is explicit; the engine estimates, never assigns or substitutes; candidate and final stages are separate | CLAR-024 C15–C23, CLAR-025 I1–I11, CLAR-087 V4/V14/V18/V24 |
| Manager overrides preserve the original, need a reason, and significant overrides need a different approver | CLAR-027 AA1–AA13, CLAR-003 B6/B7/R3, CLAR-002 E5–E7 |
| Manufacturing workflows are configurable, never hardcoded per product or process | PRD §4, `AGENTS.md` §3, CLAR-024 C1–C3 |
| Operator surfaces are simple and task-oriented for non-technical users | PRD §16, CLAR-061.17, CLAR-005 H7 |
| Roles are built-in plus custom from one permission set; business approval is never inherited from system administration | CLAR-001 D1–D8, CLAR-002 E1–E7 |
| Material master and units of measure are shared and singular | CLAR-012 T1–T11 |
| Authentication, uploads and audit access follow the approved v1 scope | CLAR-006 J1–J9/P1–P5, CLAR-008 L1–L9, CLAR-009 M1–M9/N1–N7 |

### Hard boundaries

Never propose or implement any of the following, even as a convenience:

- Silent overwrite of an execution, inventory or audit record.
- A manually editable derived balance.
- In-place editing of a definition already in use.
- Floating-point storage for quantities or money.
- Automatic stock selection, substitution or assignment.
- Self-approval, or business approval inherited from Admin privileges.
- Invented dimensions, yield, density, material properties or tolerances.
- A per-product or per-sheet-size formula table used to dodge proper configuration.

If a task appears to require one of these, the task is blocked. State the conflict and
raise the specific clarification.

---

## 6. Requirement Classification and IDs

### Classes

- `CONFIRMED` — explicitly stated by the PRD or an approved decision. Confirm scope;
  do not infer undefined behaviour.
- `PROPOSED` — a recommendation awaiting owner approval.
- `ASSUMPTION` — a temporary engineering assumption, documented and labelled.
- `CLARIFICATION_REQUIRED` — missing or ambiguous business information.
- `DEFERRED` — intentionally postponed with the owner's acknowledgement.

Only the owner moves an item to `CONFIRMED` or an approved decision.

### ID convention

| Prefix | Meaning |
|---|---|
| `REQ-FUNC-nnn` | Functional requirement |
| `REQ-SEC-nnn` | Security requirement |
| `REQ-DATA-nnn` | Data requirement |
| `REQ-PERF-nnn` | Performance requirement |
| `REQ-OPS-nnn` | Operational requirement |

The catalogue already contains 168 IDs across these families. **Search the existing
catalogue first** and reuse the ID. Mint a new one only for genuinely new scope.

Rules:

- Never renumber, reuse or re-purpose an existing ID.
- Never delete a requirement silently; mark it superseded and link the replacement.
- Keep clarification IDs stable and sequential (`CLAR-nnn`), and use sub-IDs
  (`.n`) for follow-ups rather than opening a duplicate record.

---

## 7. Procedure

### 7.1 Requirement lookup (do this before any requirement-dependent task)

1. Identify the requirement IDs and PRD sections involved.
2. Read those PRD sections only.
3. Read the register rows and detail sections for that area — check `Status`.
4. Read the approved decisions the area depends on.
5. Check `proposals/` for a pending change.
6. Proceed if the approved baseline is sufficient; otherwise apply §2.1.

### 7.2 Targeted clarification

Use the five-part form in §2.1. Present options with consequences. Recommend one and
label it as a recommendation. Do not implement anything that depends on the answer.

### 7.3 Recording an answer

When the owner answers:

1. Append the response to the register's Answer Log with the date.
2. Set the record `Status` to the truthful value — `APPROVED` only if the owner
   approved it, otherwise `ANSWERED`.
3. Record the confirmed rules and any residual gap.
4. Add a dependency and contradiction check against the records it touches.
5. Run the impact analysis in §8.
6. Update traceability entries.
7. State whether a PRD change proposal is required. Do not touch the PRD.

### 7.4 Change proposal

Use the sequence in §8. Nothing is implemented until approval is recorded.

### 7.5 Baseline analysis (gated — do not run by default)

Preserved for the two cases that justify it: the owner explicitly reopens analysis, or
a new PRD version is issued.

1. Identify the authoritative PRD version.
2. Read the complete PRD, using numbered plain-text sections rather than Markdown
   headings.
3. Extract the section structure and do not omit sections.
4. Identify functional, non-functional, security, data, operational and reporting
   requirements, plus business rules and roles.
5. Classify every requirement using §6.
6. Identify ambiguities, contradictions and missing acceptance criteria.
7. Assign or reuse IDs; record dependencies and affected modules.
8. Update the gap report and the clarification register.
9. Present unresolved decisions to the owner.

Never run this to "refresh context". Conversation history is not the source of truth;
the registers are.

---

## 8. Change Governance

### Explicit owner approval is required before

- Changing, reinterpreting or removing a business requirement.
- Modifying `Project_PRD.1.1.md`.
- Publishing a new PRD version.
- Changing an approved business decision or an `ACCEPTED` ADR that affects behaviour.
- Promoting an open clarification to `APPROVED` without a recorded owner answer.

Silence, a passing remark, or an agent's recommendation is not approval.

### Required sequence for a requirement change

1. Identify the existing requirement and its IDs.
2. Create a change proposal in `.ai/requirements/proposals/`.
3. Analyse impact (below).
4. Document risks, dependencies and alternatives.
5. Obtain explicit owner approval.
6. Update the PRD version **only after approval**.
7. Update the Engineering Execution Specification.
8. Update affected plans, tests and traceability.

### Impact analysis must cover

| Dimension | Questions to answer |
|---|---|
| Modules | Which modules, screens and services change? |
| Data | Which entities, fields, constraints and migrations? Is data loss possible? |
| APIs | Which contracts, payloads and error cases change? |
| Permissions | Which roles, actions and field-visibility rules are affected? |
| Workflows | Which workflow versions, transitions or approvals change? |
| Calculations | Does precision, rounding, yield or reservation logic change? |
| Inventory | Are balances, reservations or ledger entries affected? |
| Audit | What must be newly audited or corrected by compensating entry? |
| Migration | Is existing data or in-flight production affected? |
| Tests | Which unit, integration, API, security and regression tests are affected? |
| Traceability | Which requirement and clarification IDs must be updated? |

### PRD integrity rules

- Preserve historical versions; never overwrite `Project_PRD.1.0.md`.
- Never edit the PRD to match the code.
- Never resolve a PRD contradiction by preference — record it as a proposal.
- Never claim the PRD is finalised while unresolved records remain.

---

## 9. Outputs

Produce only what the work requires. Extend an existing record rather than creating a
parallel one.

| When | Produce | Where |
|---|---|---|
| A requirement needs classification or correction | Requirement record update | `.ai/requirements/REQUIREMENT_GAP_REPORT.md` |
| Business information is missing or ambiguous | Clarification record | `.ai/requirements/CLARIFICATION_REGISTER.md` (table row + detail section + Answer Log) |
| The owner wants a requirement changed | Change proposal with impact analysis | `.ai/requirements/proposals/` |
| A business or architecture decision is approved | ADR linked to the affected records | `.ai/decisions/` |
| An approved change lands | Traceability update | Existing catalogue rows and cross-reference tables |
| A new PRD version is approved | Retained version and updated PRD | `.ai/requirements/versions/` and root PRD |

Do not create dashboards, summaries or duplicate registers. Do not restate decision
content in a new file; link to the decision.

---

## 10. Completion Checklist

Before reporting requirement work complete, verify:

- [ ] The correct authoritative version was used.
- [ ] Every claim traces to a PRD section or an approved record.
- [ ] No `OPEN`, `ANSWERED` or `DEFERRED` record was presented as approved.
- [ ] No business rule was invented to fill a gap.
- [ ] Any conflict is recorded as a proposal, not silently resolved.
- [ ] Impact analysis covers modules, data, APIs, permissions, workflows and tests.
- [ ] Traceability IDs are stable and linked.
- [ ] The PRD is unchanged unless a change was explicitly approved.
- [ ] Unresolved items are reported honestly, including blockers.

Never claim an operation succeeded without verification.

---

## 11. Boundaries

- This skill does not implement features, design architecture or write tests.
- It does not grant authority to change business requirements, the PRD or approved
  decisions.
- It does not override `AGENTS.md` or an `ACCEPTED` ADR.
- It does not authorise creating new skills, agents or processes.
