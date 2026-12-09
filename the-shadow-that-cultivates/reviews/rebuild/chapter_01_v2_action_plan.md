# Chapter 1 v2 — Rebuild Action Plan

**Status:** V2 DRAFT COMPLETED / REVIEWED WITH OPEN VALIDATION ITEMS / NOT APPROVED FOR CANON  
**Base candidate:** `chapters/rebuild/chapter_01_v1.md`  
**Base revision:** `7ce37608a116daab6ae9e0b74cf4d748ae412acc`  
**Legacy reference:** `07-CHAPTERS/CHAPTER-0001-the-shadow-stood-first.md`  
**Related review:** `reviews/rebuild/chapter_01_v1_validation.md`  
**Branch:** `rebuild/shadow-ch1-validation-gates`

## Decision boundary

The v1 candidate remains a separate rebuild draft. The promoted/legacy Chapter 1 and all published text remain untouched. This plan authorizes revision work on a new candidate only; it does not authorize promotion, publication, or changing established canon.

The following items remain unresolved until the chronology and chapter handoff are verified against the legacy source pack and accepted in the rebuild:
- Whether the added dawn spark check is an intentional extra event before the third-night-bell incident or whether the sequence needs another adjustment.
- Which dawn Chapter 2 means when it says the warden watched Shen Li's ember die.
- Whether the prior-self warning is retained as a clue in the new continuity, and how it connects to the old clue trail.

Do not update canonical `TIMELINE.md`, `OPEN-THREADS.md`, the Story Book's canon sections, or the established mystery ledger to settle these questions. Record any proposed interpretation as PROPOSED in this rebuild track until it is explicitly accepted.

## Required v2 changes

### 1. Resolve the Chapter 1 → Chapter 2 handoff
- Read the legacy Chapter 1 and Chapter 2 in full alongside the archived timeline, shadow timeline, and chronology notes.
- Map the candidate's dawn → third night bell → pre-dawn lamp check → dawn drum → rank/spark-check sequence.
- Make the two dawns distinguishable on-page if both remain in the candidate.
- Ensure Chapter 2's “ember die at dawn” refers to an event the reader has actually seen or an explicitly established repeat.
- Do not silently move the ditch incident to a new day or rewrite Chapter 2's event facts without recording the dependency and reason.

### 2. Make progression observable without inventing an ability
- Establish a clear visual baseline for the shadow when it first stands.
- After the ditch intervention, show a concise, unambiguous comparison that demonstrates increased density/weight.
- Keep this as the existing Weight progression tell: no rank name, system panel, origin explanation, or new capability.
- Preserve the established trigger (decisive action in darkness), cost, residue/exposure consequence, and light counter.

### 3. Clarify the action path at the ditch
- Keep the runner's injury causally tied to shadow contact with the runner's arm-shadow.
- Clarify the physical route by which Zhao is knocked into the mud after the shadow moves from the entangled shadows to the runner's arm.
- No arbitrary telekinetic strike, detached reach, or new rule.

### 4. Apply the configured prose checks
Base-file audit reproduced:
- Body words: 3,615 (minimum 3,000; target 3,100).
- `did not` / `didn't` / curly-contraction family: 16; configured density threshold is 3.5 per 1,000 words. At this length, target no more than 12.
- Straight apostrophe/quote characters: 37; configured rule requires curly punctuation.
- Em dashes: 4 (under the pre-Ch18 density limit; do not add more).
- Paragraphs over 70 words: 3 (71, 74, 84); split only at natural beat changes.
- Keep US spelling.
- Do not solve the negative-construction count by mechanically replacing every instance with the same alternative. Preserve voice and vary syntax naturally.

Run the complete available style checker, not only regex approximations, on the final v2 file. Record tool/script availability, exact counts, body word count, and SHA-256. If the original script cannot be run in this environment, label the report partial rather than claiming a complete pass.

### 5. Preserve character and emotional logic
- Shen Li's choice to protect Fen and bind the injured runner must remain costly and credible.
- Mei's observation of the shortened sleeve should remain a quiet, evidence-based relationship beat; do not make her omniscient.
- Zhao's suspicion must arise from observable evidence, not author knowledge.
- Keep Shen Li's habit of using records, knots, and concealment as survival tools without making every beat another bookkeeping paragraph.
- Keep the shadow's intent ambiguous; do not state author-level truth from Shen Li's inference.

### 6. Mystery clue tracking
- Preserve the exact warning wording in the candidate: “IF IT STANDS UP, DON'T FOLLOW IT.”
- Its author/origin and the earlier activity it implies remain OPEN.
- Do not add it to CANON or call it an accepted clue until the candidate/chronology is accepted. It may be listed here as a candidate clue only.
- Do not invent the warning's writer, origin, or payoff.

## Re-review gates

The v2 review must use:
- Writing prompt book: serial chapter planner, scene drafting, progression arc design, foreshadowing/payoff planning, developmental/line edit and continuity audit.
- Review prompt book: character/plot, knowledge and relationship continuity, pacing/repetition, magic-system audit, and Web Novel chapter/batch retention audit.
- Novel protocol: all 12 chapter-quality dimensions, including hook, clarity, progression, cost, character, agency, plot movement, fair mystery, emotional effect, ending, continuity and prose.

A v2 draft can be marked **review-pass** only when:
1. The opening promise is immediate and unambiguous.
2. The shadow's action and physical contact path are legible.
3. The progression change is observable, limited and costly.
4. Memory loss has a concrete on-page effect.
5. The light counter matches established rules.
6. Shen Li makes a meaningful moral choice.
7. The Chapter 2 handoff is explicit and chronology is internally consistent.
8. Style checks are executed and the exact reviewed SHA is recorded.
9. No proposal has been silently elevated to canon.
10. The review distinguishes editorial quality from serial readiness and does not claim measured retention.

## Batch boundary

Do not draft/rewrite Chapters 2–20 until v2 Chapter 1 has passed review and the candidate's opening chronology is fixed. After that gate, revise Chapter 2 next, then review Chapters 1–5 as a connected serial unit. A larger batch up to 20 is appropriate only when each chapter's predecessor, successor, and canon dependencies are available and the batch can be fully reviewed.

## V2 completion record — 2026-12-08

**Candidate:** `chapters/rebuild/chapter_01_v2.md`  
**Git blob SHA:** `361ba156f84da1e366118248019c73e50ace7436`  
**Body word count:** 3,728  
**Status:** Internal review PASS WITH OPEN VALIDATION ITEMS; NOT author-approved, NOT canon-promoted.

### Changes applied
- Reframed the opening to establish Shen Li's chronic dawn spark failure without placing a spark check before the third-night-bell ditch incident.
- Added the failed spark check at the post-incident dawn ranks, explicitly satisfying Chapter 2's “ember die at dawn” reference.
- Added a thin-outline baseline and a comparative post-intervention density change, retaining the existing Weight tell only.
- Clarified Zhao's fall as force transmitted through the already entangled shadow line; no detached telekinesis or new ability is asserted.
- Applied configured prose-count reductions, curly punctuation, and paragraph splits.

### Config-based checks on exact v2 blob
- Body words: 3,728 (minimum 3,000; target 3,100).
- `did not` family: 3 / 3.5 per 1,000 maximum.
- `looked at`: 2 / 1.2 per 1,000 maximum.
- `the way`: 0 / 0.6 per 1,000 maximum.
- Em dash: 3 / 1.5 per 1,000 maximum.
- `didn't`: 0 / 15 maximum.
- `very`: 4 / 8 maximum.
- Straight apostrophes: 0; straight double quotes: 0.
- Paragraphs over 70 words: 0.
- Configured process/review terms: none detected.

These are direct regex/count checks against the archived `_pipeline/config.json`; they are **not** a run of the original `style_check.py`, which was not present at the configured path. No complete checker pass or SHA-256 is claimed. The Git blob SHA above is not a SHA-256 digest.

### Chronology resolution and remaining archive conflict
V2 keeps the ditch incident at the third night bell before the dawn drum, then shows the dawn lamp check and the spark check. This matches archived `worldbuilding/tracking/timeline.md` v4's Day 0 night → dawn lamp check sequence and gives Chapter 2's dawn ember line an on-page referent.

A separate archived `worldbuilding/story-bible/story_bible/timeline.md` describes a “Pre-1” shadow twitch on Day 0 night and Chapter 1 events on Day 1 pre-dawn to morning. That archive representation conflicts with the tracking timeline and the legacy Chapter 1's third-night-bell ditch event. It remains an archive/source conflict; neither file was altered. V2 does not resolve the underlying historical discrepancy by inventing an extra day or moving the ditch incident.

### Run log
- 2026-12-08: created `chapter_01_v2.md` as a separate rebuild candidate; no promoted chapter or canon file changed.
- 2026-12-08: completed structural, progression, continuity, prose and Web Novel serial-readiness review; findings are in `chapter_01_v2_review.md`.
- 2026-12-08: v2 remains draft-stage. Chapter 1–2 chronology/state handoff has now been checked: PASS WITH A LOW-SEVERITY POST-DRUM SCRAMBLE TRANSITION WATCH. Next gate is availability/execution of the original style checker and resolution of the archive timeline provenance conflict. Do not start Chapter 2 rewrite until those checks and the v2 gate are accepted.


### Candidate continuity record
- Added `reviews/rebuild/chapter_01_v2_continuity_delta.md` as a draft-only state ledger for Chapter 1 v2.
- It records Shen Li's state, injuries/costs, character knowledge, evidence, progression demonstration and unresolved chronology without mutating canon continuity files.
- This candidate ledger must not be merged into `08-CONTINUITY` or the Story Book until the author accepts the rebuild.
