# REV-26 — Chapter 10 v2 → Chapter 11 v3 handoff regression

**Date:** 2026-12-09  
**Branch:** main  
**Status:** DIAGNOSTIC COMPLETE / HANDOFF GAP CONFIRMED / NO PRODUCTION GATE OR PROMOTION  
**Scope:** Current Chapter 10 v2 candidate, Chapter 11 v3 candidate and Chapter 11 DEFAULT plan; checked against current Story Book, Rules Sheet, outline, decisions and pipeline continuity summary.

## 1. Current-main reconciliation

Re-fetched from `main`:
- `README.md`: active manuscript inventory remains six chapters in `07-CHAPTERS/`.
- `02-STORY-BOOK.md`: authoritative Story Book v0.8.2.
- `03-WORLD-AND-SETTING.md`: Rules Sheet v0.7.
- `06-FULL-OUTLINE.md`: Draft 0.3, explicitly not approved as a whole.
- `10-ARCHIVE/pipeline/decisions.md`: AD-1/AD-2/AD-3 are scoped to Chapters 7–9; D-10 and Q1 remain pending.
- `10-ARCHIVE/pipeline/continuity.md`: last rebuilt from active Chapters 1–6; archived candidates remain separate from the active manuscript.
- `10-ARCHIVE/pipeline/plans/ch10_plan.md` and `ch11_plan.md`.
- `10-ARCHIVE/pipeline/drafts/chapter_10_v1.md`, `chapter_10_v2.md`, and `chapter_11_v3.md`.
- `10-ARCHIVE/reviews/REV-16_chapter-11-v3-diagnostic-review.md`, `REV-25`, and current changelog.

Current candidate identities:
- Ch10 v1 blob: `435444192b17cc6088a05eb6567178972b722bcf`.
- Ch10 v2 blob: `a1b57aabedd05f691bf76dc73276ac8aab231df4` (latest fetched Ch10 candidate).
- Ch11 v3 blob: `49c9b62779bd8a86092e9ca36242e44eb8f6db9c`.

Ch10 v1 and v2 are not interchangeable. REV-25 diagnosed v1; this report checks the current v2 handoff used by the Ch11 plan.

## 2. Methodology read and applied

Novel Prompt Book:
- `README.md`, `docs/USAGE.md`, and Novel Director contract.
- `prompts/01-foundations/design-power-system.md`: checked only as a constraint-selection reference; no new power-system design is warranted for this handoff.
- `prompts/02-planning/structure-and-outline.md`: checked causal chapter transition, goal/change and ending effect.
- `prompts/03-drafting/draft-scene.md`: checked POV-limited orientation, spatial/causal legibility and scene exit state.
- `prompts/04-revision/developmental-edit.md`, `line-edit.md`.
- `prompts/05-continuity/continuity-audit.md`, `worldbuilding-consistency-audit.md`.
- `prompts/08-storytelling-craft/README.md` and `storytelling-quality-audit.md`.

The guessed paths for dedicated progression-arc and serial-chapter-planning modules did not resolve in this repository checkout; their dedicated text is not claimed as freshly read. Their relevant principles were checked against the actual Ch10/11 plans and current progression constraints. No progression-system change is needed here.

Novel Review Prompt Book:
- `README.md`, `guides/review-workflow.md`, `reviewer-principles.md`, `evidence-and-severity.md`, `web-novel-review-model.md`, and `prompts/05-web-novel-serial-review/chapter-and-batch-retention-audit.md`.
- Applied intake/scope, plot and character causality, pacing/transition, world-rule constraint, prose restraint after structural diagnosis, and chapter-level serial-value assessment.

No actual reader analytics, platform, audience segment or release cadence is supplied. Retention statements remain hypotheses, not measured outcomes.

## 3. Candidate measurements

| Candidate | Words | Paragraphs | Longest paragraph | Em dash / semicolon / exclamation |
|---|---:|---:|---:|---:|
| Ch10 v2 | 3,338 | 128 | 68 words | 0 / 0 / 0 |
| Ch11 v3 | 3,255 | 107 | 67 words | 0 / 0 / 0 |

These are direct whitespace/paragraph scans of the fetched files, not a run of the repository's full style-check script or a beta review. Both clear the 3,000-word direction and the checked 70-word paragraph ceiling.

The occurrences of “taken” in Ch10 v2 and “given” / “taken” in Ch11 v3 are ordinary grammatical uses, not assertions of the prohibited selection/tribute lore.

## 4. Finding

### REV26-01 — Chapter 10 v2 exits the rim; Chapter 11 v3 opens back on it without a return bridge
- **Type:** Continuity / chronology / scene transition
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** Ch10 v2 final paragraph; Ch11 v3 opening paragraph; Ch11 plan, “POV and when”.
- **Observed evidence:** Ch10 v2 ends: “He put the crooked paw down anyway and followed them into the hard light, leaving the rim and the buried scrap behind him, one length back, and then another.” Ch11 v3 opens with Ash waking under the rim and describes Hale lying a length away. The Ch11 plan describes its starting point as days after Ch10's “return to the rim”, but that return is not in the current Ch10 v2 ending or represented in the Ch11 opening.
- **Why it matters:** The reader is moved from Ash actively following Burr and the young wolf away from the rim to waking back at the rim. The return, elapsed time and reason for the changed position are currently implicit. This is a small but concrete spatial/chronological gap at a chapter boundary.
- **Recommendation:** Preserve Ch10 v2's stronger active ending provisionally. Add a brief, concrete bridge in Ch11 establishing that Ash followed them down toward the lower runs, could not keep pace with his injured paw / post-fever weakness, and returned to the rim before the thaw sequence. Keep the bridge short and viewpoint-bound; do not add a new power, injury, conversation or revelation. Update the Ch11 plan's opening-time description to match the chosen bridge. This is a proposal, not an authorized edit.
- **Dependencies:** Ch11 opening geography; Ash's paw and recovery state; elapsed time into thaw; Hale's position; the buried bird scrap; Burr's knowledge boundary.

## 5. Options considered

| Option | Benefit | Cost / risk | Assessment |
|---|---|---|---|
| A. Add a short return bridge to Ch11 | Preserves Ch10 v2's active choice and makes the transition legible with minimal disruption | Adds a small event that must be written consistently with Ash's weakness | **Recommended** |
| B. Change Ch10 v2's ending so Ash returns to the rim | Makes the two chapter locations match directly | Weakens the current v2 ending, which turns Ash's concern into action; risks reverting to the less active v1 endpoint | Not recommended |
| C. Rebuild Ch11's opening on the lower slope and dramatize the return | Fully dramatizes the physical transition | Larger restructuring; risks crowding the thaw/pocket scene and delaying the chapter's intended purpose | Reserve if the author wants the pursuit itself to become a full beat |

Option A must not state that Ash returned for a reason beyond what the chosen scene establishes. The paw / post-fever limitation is already present in the candidates, but its exact role in the return is still a drafting proposal.

## 6. Findings carried forward from REV-16

- **REV16-01 (“the talk that had named her”):** remains a low-severity, possible ambiguity. It can sound like a formal naming or selection act even though the chapter deliberately avoids explaining the strangers' purpose. Preserve pending a focused line pass; no automatic rewrite.
- **REV16-02 (leadership shift):** preserve as intentional / verify. Do not label a formal succession or office.
- **REV16-03 (negative-observation motif):** monitor only. No broad cut is justified.

No additional structural rewrite is supported by this limited handoff check.

## 7. Canon, system and progression safeguards

- D-10 resource mechanics remain PENDING UMAIR. The strip is not explained as a power resource.
- Q1 step mechanics remain PENDING. The fever is not a promotion and is not attributed to the strip.
- The second heartbeat remains unchanged; no new ability or level is inferred.
- The high-rocks gap remains a limited physical route, not a new species, border or named institution.
- Hale's status and the strangers' purpose remain unexplained.
- Burr's silence remains ambiguous; it is not converted into loyalty or betrayal.
- The mother’s climb fragment remains unresolved.
- No proposal is promoted to canon.

## 8. Authorization boundary

The current durable `decisions.md` records AD-1, AD-2 and AD-3 for Chapters 7–9. Ch10 and Ch11 plans describe later DEFAULT extensions, but the decision register contains no matching explicit scope amendment. The existence of Ch10 v2 and Ch11 v3 candidates, or wording inside their plans, does not itself extend the full production gate.

This report is therefore a candidate-level regression diagnostic only. It is not a writer/editor/revision/beta PASS, adoption, active-manuscript promotion, canon approval, or outline approval.

## 9. Next safe action

1. Keep both candidates archived.
2. If the author later authorizes the Ch10–11 scope, revise the Ch11 opening/plan to bridge the Ch10 v2 exit from the rim.
3. Run the authorized writer → editor → revision → beta sequence against exact candidate hashes; do not treat this diagnostic as a substitute.
4. Keep D-10, Q1, M-1/M-2 and other mysteries pending unless independently approved.
5. Re-run chapter-to-chapter continuity after the bridge is implemented.

**No manuscript prose, plan, Story Book, Rules Sheet, full outline, decision register, canon, or candidate status was changed.**
