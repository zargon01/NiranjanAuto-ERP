# CLAR-061 — Reconstruction of the Section 26 Letter Answers

**Project:** Niranjan Auto ERP

**Question under investigation:** Can the 34 letter-based answers in §26 of
`Project_PRD.1.1.md` be mapped back to their original questions and option text?

**Date:** 2026-12-01

**Status:** Investigation complete. Awaiting owner verification.

**Constraints observed:** Neither PRD was modified. No business rule was inferred from
a letter. No answer was guessed.

---

## 1. Verdict

| Classification | Count |
|---|---|
| `RECOVERED` (original question + options + answer all established) | **0** |
| `PARTIALLY_RECOVERED` (answer meaning established; question/options not) | **9** |
| `UNRECOVERABLE` (letter carries no recoverable meaning) | **25** |
| **Total** | **34** |

**No answer can be fully recovered.** For all 34 rows, the original question wording
and the option list are absent from every available source. The nine partially
recovered rows are recoverable only because the answer text explains itself in prose.

---

## 2. Sources Examined

| Source | Examined | Result |
|---|---|---|
| `Project_PRD.1.1.md` | Full file, 1,853 lines | §26 is the only place letters appear. No option text anywhere. |
| `Project_PRD.1.0.md` | Full file, 1,745 lines | **Contains no answer register at all.** No question bank, no letter options. |
| Git — all commits | 2 commits | Both PRDs added in a single commit. No earlier version of 1.1 exists. |
| Git — all objects | 4 blobs, 2 trees, 2 commits | Exactly the four repository files. No orphaned or dangling objects. |
| Git — reflog / stash / worktrees / notes / refs | All checked | No stash, no second worktree, no notes, no hidden refs. |
| Git — remote | `git ls-remote` | Remote `main` = `e9d2207` (initial commit: LICENSE + README only). The PRDs were never pushed, so no remote history exists. |
| `.ai/decisions/` | 1 file | ADR-0001 covers the technology stack only. No question text. |
| `.ai/PROJECT_STATE.md` | Full file | No question text; records requirement status only. |
| `.ai/requirements/` | Register + gap report + proposals + versions | Register had zero records before this analysis; proposals and versions are empty. |
| `.opencode/` | Agent and skill files | No question bank. |
| Whole workspace | All `.md`, `.json`, `.jsonc`, `.csv`, `.txt`, `.yaml`, `.yml` | 11 files, all accounted for above. Only PRD 1.1 matches an option-bank signature. |

### 2.1 What PRD 1.0 actually contains

1.0 has 31 question marks, but they are the **open** questions of its §24
"Requirements still to be clarified" — for example *"Should operators clock in and
clock out?"*. They have **no options** and **no answers**. They are the same open
questions carried into §27 of 1.1. They are not the §26 questionnaire.

1.0 also contains **zero** letter-option blocks (`A)` / `B)` / `C)` / `D)` style).
1.1 likewise contains zero outside the answer column itself.

---

## 3. Why the Letters Cannot Be Decoded

Three independent structural findings. Each one alone is sufficient to prevent
recovery.

### Finding 1 — No option text exists anywhere

A letter is only meaningful relative to an ordered option list. No such list exists in
either PRD, in Git history, or in any project record. `A` in row 19 and `A` in row 33
refer to different questions, so there is no universal scale (for example
"A = yes") that could be applied across rows.

**Evidence:** §26 row 19 records `A` meaning *"PWA planned for the future"*; row 33
records `A` meaning *"editable by admin"*. Two unrelated meanings for the same letter
prove the letters are per-question option positions, not a shared scale.

### Finding 2 — §25 is not a key to §26

§25 contains 38 confirmed decisions; §26 contains 34 answers. If §25 were the mapped
output of §26, the numbering would align. It does not. Content-matching the rows whose
topic is known gives inconsistent offsets:

| §26 row | Known topic (from its prose) | Matching §25 row | Offset |
|---|---|---|---|
| 2 | Operator profiles | 38 | +36 |
| 4 | Resource availability | 31 | +27 |
| 11 | Operator profiles | 38 | +27 |
| 19 | PWA / initial platform | 36 | +17 |
| 22 | Gantt and monitoring | 26 or 37 | +4 or +15 |
| 24 | Rework | 32 | +8 |
| 25 | Production configuration editing | 33 or 34 | +8 or +9 |
| 33 | Admin edit rights | 34 | +1 |

Offsets range from +1 to +36. There is no positional mapping, so §25 cannot be used
to index the 34 answers. §25 is a separately compiled decision list, not a decoded
copy of §26.

### Finding 3 — The two registers are not the same questionnaire

§26 revisits topics (rows 2 and 11 both concern operator/employee profiles; rows 25
and 33 both concern edit rights), while §25 contains decisions with no §26 counterpart
(for example "ETA recalculation", "Partial production"). The 34 answers belong to an
earlier questionnaire whose text was never committed.

---

## 4. Row-by-Row Results

**Global limitation:** for every row below, *Original question* = **not recoverable**
and *Available options* = **not recoverable**. The "Inferred topic" column is derived
only from the answer's own prose and is **not** original question wording.

| # | Recorded | Classification | Inferred topic | Reconstructed meaning | Supporting source | Confidence |
|---|---|---|---|---|---|---|
| 1 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 2 | Operator profiles maintained; remaining scope deferred | PARTIALLY_RECOVERED | Employee profile scope | Operator profiles are maintained; further employee-profile categories are deferred | §26 row text; §2.4; §25 #38 | HIGH |
| 3 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 4 | Yes, provided resources are available | PARTIALLY_RECOVERED | Resource availability | Approval is conditional on resources being available; the object of "yes" is not stated | §26 row text; §5.4; §25 #31 | MEDIUM |
| 5 | B | UNRECOVERABLE | unknown | none | — | NONE |
| 6 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 7 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 8 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 9 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 10 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 11 | Only operator profiles should exist | PARTIALLY_RECOVERED | Employee profile scope | Only operator profiles should exist in the system | §26 row text; §2.4; §25 #17, #38 | HIGH |
| 12 | Admin should decide | PARTIALLY_RECOVERED | Decision authority (subject unstated) | The Admin holds the decision; what is being decided is not recorded | §26 row text | LOW |
| 13 | Yes | UNRECOVERABLE | unknown | affirms an unspecified proposition | §26 row text | NONE |
| 14 | Yes | UNRECOVERABLE | unknown | affirms an unspecified proposition | §26 row text | NONE |
| 15 | B | UNRECOVERABLE | unknown | none | — | NONE |
| 16 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 17 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 18 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 19 | A; PWA planned for the future | PARTIALLY_RECOVERED | Initial platform | Option A meant: web application now, PWA planned for a future phase | §26 row text; §22.2; §25 #35, #36 | HIGH |
| 20 | D | UNRECOVERABLE | unknown | none | — | NONE |
| 21 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 22 | Gantt chart and comprehensive production monitoring required | PARTIALLY_RECOVERED | Monitoring scope | Gantt chart and comprehensive production monitoring are required | §26 row text; §18; §25 #26, #37 | HIGH |
| 23 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 24 | Rework will have a separate cycle | PARTIALLY_RECOVERED | Rework handling | Rework is handled as a separate manufacturing cycle | §26 row text; §15; §25 #32 | HIGH |
| 25 | Modifications allowed before production starts; admin can edit at any stage | PARTIALLY_RECOVERED | Production configuration editing | Configuration may be modified before production starts; the Admin may edit at any stage | §26 row text; §5.5; §25 #33, #34 | HIGH |
| 26 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 27 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 28 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 29 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 30 | A | UNRECOVERABLE | unknown | none | — | NONE |
| 31 | C | UNRECOVERABLE | unknown | none | — | NONE |
| 32 | B | UNRECOVERABLE | unknown | none | — | NONE |
| 33 | A; editable by admin | PARTIALLY_RECOVERED | Edit rights | Option A meant the item is editable, with Admin edit rights; the object of "editable" is not stated | §26 row text; §5.5; §25 #34 | MEDIUM |
| 34 | C | UNRECOVERABLE | unknown | none | — | NONE |

### 4.1 Answer distribution (context only, not a key)

| Value | Rows | Count |
|---|---|---|
| `A` | 1, 6, 9, 18, 21, 23, 30 (bare) + 19, 33 (prose) | 9 |
| `B` | 5, 15, 32 | 3 |
| `C` | 3, 7, 8, 10, 16, 17, 26, 27, 28, 29, 31, 34 | 12 |
| `D` | 20 | 1 |
| Prose only | 2, 4, 11, 12, 13, 14, 22, 24, 25 | 9 |

The heavy `C` count is noted for completeness. **It must not be read as a pattern** —
without the option lists there is no evidence of what `C` denotes.

---

## 5. Impact on CLAR-061

1. **Nine answers are usable** after owner verification, because their own prose states
   the decision. Eight of the nine also have a corroborating §25 decision; row 12 does
   not.
2. **Twenty-five answers are not usable** and cannot be made usable from any source in
   this repository. Recovering them requires the original questionnaire, which is not
   in the project.
3. **Risk is lower than it first appeared, but not eliminated.** The eight corroborated
   topics are already captured as confirmed decisions in §25, so no work is likely to
   be re-litigated for them. The 25 unrecoverable rows remain genuinely unknown.
4. **§25 cannot substitute for §26.** The registers differ in size (38 vs 34) and order.

### 5.1 Options for the owner

| Option | Effect |
|---|---|
| A) Supply the original questionnaire (email, chat export, document) | Full recovery possible; preferred |
| B) Accept the 9 partial recoveries and treat the 25 as never decided | No re-work, but 25 topics stay unconfirmed |
| C) Re-ask all 34 questions | Certainty, at the cost of repeating settled ground |
| D) Re-ask only the 25 unrecoverable rows | Middle path; 9 settled topics preserved |

**Recommendation: A, then D.** Option A is the only route to a complete answer. If the
questionnaire cannot be produced, option D avoids re-opening the eight topics already
confirmed in §25.

---

## 6. What Was Not Done

- Neither PRD was modified.
- No letter was assigned a meaning by inference.
- No row was marked `RECOVERED` without a question and option list.
- No implementation task, requirement change or PRD change proposal was created.
- CLAR-061 remains `OPEN` in the clarification register pending owner verification.

---

**End of CLAR-061 Reconstruction Report**
