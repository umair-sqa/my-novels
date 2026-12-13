# REV-25 — Chapter 10 v1 candidate diagnostic and authorization boundary

**Date:** 2026-12-09  
**Branch:** main  
**Status:** DIAGNOSTIC REVIEW COMPLETE / FULL PRODUCTION GATE NOT AUTHORIZED  
**Scope:** Current Chapter 10 v1 candidate against its DEFAULT plan, preceding Chapter 9 v2 continuity handoff, Story Book v0.8.2, Rules Sheet v0.7, Draft 0.3 outline, and current decision records.

## 1. Current-main reconciliation

Re-fetched from `main`:
- `README.md` — active manuscript inventory remains Chapters 1–6.
- `02-STORY-BOOK.md` — authoritative Story Book v0.8.2.
- `03-WORLD-AND-SETTING.md` — Rules Sheet v0.7.
- `06-FULL-OUTLINE.md` — Draft 0.3, not approved as a whole.
- `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md` — rebrand constraints and Ch6–11 coverage map.
- `10-ARCHIVE/pipeline/decisions.md` — AD-1/AD-2/AD-3 are explicitly scoped to Chapters 7–9; D-10 and Q1 remain pending.
- `10-ARCHIVE/pipeline/plans/ch10_plan.md` — Chapter 10 DEFAULT plan, which says HYBRID is extended from AD-3 and lists additional unresolved decisions.
- `10-ARCHIVE/pipeline/rewrite/drafts/chapter_10_v1.md` — current candidate.
- `10-ARCHIVE/pipeline/plans/ch11_plan.md` — downstream DEFAULT plan.
- `08-CONTINUITY/CHANGELOG.md` — prior Ch9 gate and Ch10/Ch11 authorization limitations.

The prior REV-24 report is stale as a description of the full current rewrite workfront: Chapters 7–9 v2 have since been reviewed and gated in the archived pipeline, Chapter 10 v1 now exists, and Chapter 11 v3 has a diagnostic review. This does **not** change the active manuscript inventory or authorize promotion.

## 2. Candidate measurements

- Candidate: `10-ARCHIVE/pipeline/rewrite/drafts/chapter_10_v1.md`
- Git blob SHA: `9332f689e30b25780cba96bd0e38ad62c2757581`
- Measured length: **3,495 whitespace-delimited words** (above the 3,000-word direction).
- Paragraphs: 146; none exceed 70 whitespace-delimited words.
- Mechanical scan: 0 em dashes, 0 semicolons, 0 exclamation marks.
- These are mechanical observations, not a complete style script, beta review, or production-gate PASS.

## 3. Methodology actually read and applied

Novel Prompt Book:
- `README.md` and `docs/USAGE.md`: staged design → structure → scene drafting → continuity → revision; scene goal, obstacle, stakes, information/reversal, emotional movement and change.
- `prompts/02-planning/structure-and-outline.md`: causal chapter function, POV, goal, conflict, change and ending effect.
- `prompts/04-revision/developmental-edit.md`: diagnose causality, agency, pacing, setup/payoff and structural issues before rewriting.
- `prompts/04-revision/line-edit.md`: sentence-level restraint after structural diagnosis.
- `prompts/05-continuity/continuity-audit.md`: compare injury, knowledge, resources, chronology, rules and promises against the source of truth.
- `prompts/08-storytelling-craft/storytelling-quality-audit.md`: opening, orientation, immersion, emotional movement, tension, transitions and ending.

Novel Review Prompt Book:
- `README.md`, `guides/review-workflow.md`, `guides/reviewer-principles.md`, `guides/evidence-and-severity.md`, `guides/web-novel-review-model.md`.
- `prompts/README.md` and `prompts/05-web-novel-serial-review/chapter-and-batch-retention-audit.md`.
- Applied ordered diagnosis: intake/scope; character and plot; pacing/repetition; world/system constraints; prose observations only after structure; serial value and ending effect. Actual retention remains unknown without analytics.

The candidate's task is a survival/continuity chapter, not a new power-system design. D-10 and Q1 were checked as constraints and deliberately not solved or converted into canon. No claim is made that unrelated specialist power-system/progression prompt files were needed or freshly read for this diagnostic.

## 4. Findings

### REV25-01 — Chapter 10 authorization is narrower than the plan's status wording
- **Type:** Production governance / structure
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** `decisions.md` AD-1/AD-2/AD-3; `ch10_plan.md` status and Defaults section.
- **Observed evidence:** AD-1, AD-2 and AD-3 explicitly authorize full drafting/review gates for Chapters 7–9. The Chapter 10 plan says HYBRID extends to Ch10 and describes an author request to draft Ch10, but the durable decisions table does not record an authorization amendment extending AD-1/AD-2/AD-3 to Ch10.
- **Why it matters:** A candidate may exist without being authorized for the same full gate, adoption or promotion as Chapters 7–9.
- **Recommendation:** Treat Ch10 v1 as an existing archived candidate and permit diagnostic feedback only. Do not mark writer/editor/revision/beta stages complete, promote it, or modify authoritative records until an explicit scope extension is recorded.
- **Dependencies:** Chapter 10 gate ledger, decisions, Chapter 11 handoff, active manuscript adoption.

### REV25-02 — Fever and the strip remain causally unresolved; the draft mostly preserves that boundary
- **Type:** Worldbuilding / progression / causality
- **Severity:** High if interpreted as a rule; current text: no confirmed breach
- **Evidence:** Intentional / verify
- **Location:** Ch10 v1, “Under the stone,” “Fever,” and “Wake”; D-10 and Q1 in `decisions.md`.
- **Observed evidence:** The strip is eaten in a discrete sequence; the fever begins later. On waking, the hum and second beat are reported as the same count as before. The draft does not state that the strip caused the fever, granted power, or caused a promotion.
- **Why it matters:** D-10 (resource effects) and Q1 (how a step works) remain pending. A causal statement would invent progression mechanics and could undermine the earlier rule that a step sits beside a trial and cost rather than being caused by them in narration.
- **Recommendation:** Preserve the separation. Do not add explanation, diagnosis, or system terminology. Do not use the fever as evidence that D-10 has been answered.
- **Dependencies:** Chapter 11 continuity, later L3→L4 seed and Ch12 resource setup.

### REV25-03 — Hale's “It isn't food” line may imply knowledge she has not earned
- **Type:** Character knowledge / dialogue / mystery control
- **Severity:** Medium
- **Evidence:** Possible
- **Location:** Ch10 v1, Hale's dialogue after Ash wakes.
- **Observed evidence:** Hale identifies that Ash ate from under the stone, then says “You're not ready” and “It isn't food.” Her discovery of his condition and the smell on his mouth are established; a basis for knowing what the strip is or what it does is not.
- **Why it matters:** The line can read as special knowledge about the strip, which risks narrowing the unresolved carcass/strip mystery and Hale's own knowledge boundary.
- **Recommendation:** Preserve the line as intentional ambiguity for now; do not add an explanation. If later continuity treats it as literal knowledge of the strip's nature, revisit the line. No rewrite is justified from this evidence alone.
- **Dependencies:** Hale's later knowledge, D-10, M-1/M-2 and the Ch11/12 resource thread.

### REV25-04 — The ending deliberately departs from the plan's proposed endpoint
- **Type:** Structure / serial transition
- **Severity:** Low
- **Evidence:** Confirmed
- **Location:** Ch10 plan ending vs Ch10 v1 final paragraphs.
- **Observed evidence:** The plan's draft ending returns Ash toward the rim with his head up. The candidate instead has him follow Burr and the young wolf down the slope, leaving the rim and buried scrap behind.
- **Why it matters:** This changes the closing movement from recovery/return to renewed social pursuit. It is a meaningful forward action, not an automatic defect, but Ch11 must inherit the new position and motivation.
- **Recommendation:** Keep the stronger active ending provisionally. Update only the candidate-level handoff/plan notes if Chapter 10's scope is later authorized; do not silently alter the approved outline.
- **Dependencies:** Ch11 opening geography, Ash's weakness after fever, Burr's knowledge and the buried bird scrap.

### REV25-05 — Candidate is mechanically within the length and paragraph constraints checked here
- **Type:** Prose / format
- **Severity:** Note
- **Evidence:** Confirmed
- **Location:** Whole Ch10 v1 candidate.
- **Observed evidence:** 3,495 words; 146 paragraphs; no paragraph above 70 words; no em dashes, semicolons or exclamation marks in the scan.
- **Why it matters:** The candidate clears these limited mechanical checks.
- **Recommendation:** Preserve. This is not a substitute for the repository's full style script, line edit or beta gate.
- **Dependencies:** Any later authorized revision must rerun affected checks.

## 5. Storytelling and serial assessment

**Strengths to preserve**
- The bird hunt uses patience and terrain rather than a new ability.
- The cached strip is treated as a concrete temptation and physical problem, not explained as a system resource.
- The fever sequence is embodied through temperature, thirst, paw failure, memory and disorientation.
- Hale's choice to hide Ash is shown through labor, exposure and watchfulness rather than an explanatory speech.
- The final pursuit of Burr and the young wolf gives the ending an active consequence without a forced cliffhanger.

**Reader-friction hypotheses (not measured retention)**
- The transition from eating the strip to fever may invite causal inference even though the prose avoids asserting it. The temporal separation and unchanged heartbeat are important safeguards.
- “It isn't food” may make readers suspect Hale knows more than she says. This can be productive mystery if later chapters preserve her limited demonstrated knowledge.
- The ending's move away from the rim creates a useful next-chapter question, but Ch11 must orient the reader to the changed position and Ash's weakened condition.

Editorial verdict for this limited diagnostic: **promising candidate; no mandatory prose rewrite identified in the supplied plan/candidate comparison.**  
Serial verdict: **chapter value is present (survival, Hale relationship choice, resource-thread change, renewed Burr pursuit); platform fit and actual retention are Unknown.**

## 6. Canon and continuity status

- Confirmed: Ash eats the cached strip in this candidate; experiences a fever; Hale hides him; the hum and second beat persist; the bird scrap is reburied; he follows Burr and the young wolf at the end.
- Manuscript-established from prior chapters: crooked paw, muzzle mark, rim/edge status, cached strip and the second beat.
- Likely: Hale's “It isn't food” expresses judgment based on his condition, not authoritative knowledge of a resource system.
- Provisional: Ch10's adaptation of the outline's fever/resource events, the bird scrap as a later resource seed, and the extension of HYBRID to Ch10.
- Unknown / pending: D-10 resource mechanics, Q1 step mechanics, the cause of the fever, the strip's nature, Hale's broader knowledge, and the authorization scope beyond Ch9.

No Story Book, Rules Sheet, canon, full outline, authoritative continuity ledger, active manuscript or plan was changed. No proposal was promoted.

## 7. Next safe action

1. Record an explicit scope extension for Ch10 before treating it as part of the AD-1/AD-2 full gate.
2. If scope is extended, run the prescribed Ch10 writer/editor/revision/beta stages against the exact current candidate; do not infer a beta PASS from this diagnostic.
3. Carry forward the candidate's actual ending position into Ch11 planning.
4. Keep D-10 and Q1 open. The chapter can remain causally noncommittal; do not force a lore decision merely to explain the fever.
5. Preserve the bird scrap and the unresolved high-rock, Hale, Burr and weight threads.

**No prose rewrite, canon change, outline change, or chapter promotion was made.**
