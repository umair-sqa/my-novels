# REV-35 — Current-main rewrite Chapter 6 production reconciliation

**Date:** 2026-12-09  
**Branch:** main  
**Scope:** Current project authority, rewrite governance, canon references, Chapter 6 plan/check, current rewrite Chapter 6 v1 candidate, its existing beta/editorial reviews, active manuscript Chapter 6, continuity records, and applicable writing/review workflows.  
**Status:** Diagnostic and production-state reconciliation only. No candidate adoption, manuscript promotion, canon amendment, or new prose.

## 1. Current-main intake

Fetched from `main`:

- `README.md`, `01-NOVEL-BRIEF.md`
- `02-STORY-BOOK.md` (v0.8.2), `03-WORLD-AND-SETTING.md` (Rules Sheet v0.7)
- `04-CHARACTERS.md`, `05-STORY-STRUCTURE.md`, `06-FULL-OUTLINE.md` (Draft 0.3; explicitly not approved as a whole)
- `08-CONTINUITY/CONTINUITY-LEDGER.md`, `OPEN-THREADS.md`, `TIMELINE.md`, `CHANGELOG.md`
- `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md`, `CANON_RECONCILIATION.md`
- Rewrite Bible Story Book, Rules Sheet, open questions and foreshadowing ledger
- `ch06_plan.md`, `ch06_plan_check.md`
- `drafts/chapter_06_v1.md`, `reviews/chapter_06_v1_review.md`, `reviews/chapter_06_v1_editorial_review.md`
- Active manuscript `07-CHAPTERS/CHAPTER-0006-new-skin.md`
- Prior REV-34 for context only; current governing files above take precedence.

## 2. Production authority — correction to the recent Chapter 29 workfront

The binding `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md` states:

- This is a **rebrand**, not a new storyline.
- Canon and storyline must remain the same; proposals / PENDING / HOLD mysteries cannot be printed as settled facts.
- Rewrite prose belongs under `10-ARCHIVE/pipeline/rewrite/drafts/`; reviews belong under `10-ARCHIVE/pipeline/rewrite/reviews/`.
- **Next chapter to draft: rewrite Chapter 6.**
- Rewrite Chapter 6 carries old-book Chapter 6 plot load; rewrite Chapter 7 carries old-book Chapter 7 plot load, continuing sequentially.
- Old-book chapters are read-only reference material.

This is the controlling production sequence for this rewrite track. The existence of later numbered Chapter 27–29 proposals/candidates in archive material does not supersede this binding rule. No author-approved amendment to the next-chapter line was located in the current sources inspected.

**Correction:** REV-34's Chapter 29 package is a separate archived design workfront, not evidence that Chapter 29 is the next authorized rewrite production chapter. Do not continue Chapter 29 as the active next-chapter task unless Umair explicitly changes the binding rewrite sequence.

## 3. Chapter 6 source identity and gate evidence

Current rewrite candidate:
- Path: `10-ARCHIVE/pipeline/rewrite/drafts/chapter_06_v1.md`
- Git blob SHA: `073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb`
- Current whitespace-delimited count: **4,087**
- Current file size: **22,202 characters**
- Current line count: **570**

The existing beta record reports 4,087 words, a SHA-256 of `ca25e87e93133c3d0abffa1afd60e97865841d81464e096058312f92966e056a`, all twelve categories at 9, zero must-fixes, and a style-check PASS. It explicitly scopes its verdict to that exact SHA-256. The separate editorial diagnostic is also candidate-only and reports PASS with two low-priority watch items.

This run confirmed the candidate's current Git blob identity, word count, character count and line count. It **did not independently recompute the recorded SHA-256**, rerun `style_check.py`, or rerun the beta gate. Therefore the historical PASS records remain historical evidence; this report does not claim a freshly re-executed gate.

The active manuscript file `07-CHAPTERS/CHAPTER-0006-new-skin.md` is a different text (current blob `f031ed46c8592c59bb318239ea00f5c115ff0145`). The rewrite candidate's beta/editorial verdicts do not transfer to it.

## 4. Chapter 6 plan and continuity reconciliation

The current Chapter 6 plan is `10-ARCHIVE/pipeline/rewrite/bible/worldbuilding/wolfgod/ch06_plan.md`; its check is `ch06_plan_check.md`.

Plan status: World Builder PASS conditional on M-1, with M-1/S-1/S-2 applied in the plan text. The plan deliberately keeps the hum's mechanism and aura classification unknown; shows speed/hearing as bodily effects; preserves the crooked paw as a real limitation; introduces Hale through observed behavior; leaves the wrong-sweet trail unexplained; shows Burr's change without naming its cause; and makes the carcass strip a body-rejection event only, not a proven resource.

The plan check specifically says:
- No claim that young wolves are taken or that keepers exist; those remain M-2 / D-6 proposals.
- Do not explain why elders keep the carcass or claim eating it grants power (D-10 pending).
- The one thick-air sensation is Ash's subjective perception, not a demonstrated being or aura effect.
- Crags remain a place-word; the weather-snapped branch does not prove a tool-using species.
- Hale's name is flagged PENDING in the plan check.

The current candidate uses the names Ash, Burr and Hale. Ash/Burr are already present in the read-only old-book/active manuscript material; Hale is likewise present in the current active Chapter 6 manuscript. Under rewrite rules, old-book plot facts are a continuity source. These are therefore manuscript-established naming facts for the rebrand, not a license to add further backstory or settle Hale's social position. The plan's stale PENDING label should be treated as a plan-record inconsistency, not as permission to erase an already manuscript-established name.

Continuity ledger confirms:
- Moss is dead (explicitly established in active Chapter 5); keep her death intact.
- Ash's hum is a confirmed phenomenon, but its mechanism, aura classification, duration and formal progression relationship remain unknown.
- Ash's forepaw remains injured; the hum does not erase its limitation.

## 5. Candidate assessment and review workflow

The existing full beta and editorial reports identify no mandatory structural fix. Strengths to preserve include:
- The hare burst is immediately checked by the crooked paw.
- Hunger follows the exertion, so the new bodily effect is not a free upgrade.
- Moss's absence is carried through physical/social gaps rather than a recap.
- Hale is introduced through posture and attention, not an explanation of her status.
- The wrong-sweet trail remains unresolved.
- Burr's denser change is observable but unexplained.
- The elders' scrap is rejected by Ash's body; no power-resource rule is asserted.
- The ending remains in daylight and in motion.

The editorial report's watch items remain:
1. Preserve the wrong-sweet connection between the high-rock trail and the elders' carcass without explaining it prematurely.
2. Avoid wording that makes Hale's social status seem more settled than the evidence supports.

No revision is justified solely to create activity. The candidate should not be rewritten again without a concrete new defect or a changed author direction.

### Workflows applied

Writing:
- Novel Director operating contract and source/dependency reconciliation.
- Flexible structure/outline prompt for causal alignment (no outline rewrite).
- Scene-drafting requirements as a plan/candidate conformance check.
- Continuity and canon audit.
- Developmental edit diagnostic.
- Storytelling Craft Engine selection/guardrails.
- Story Bible, Rules Sheet and Chapter 6 plan used as constraints.

Review:
- Ordered review workflow: intake; character/plot; pacing/repetition; systems; prose after structural diagnosis; serial layer.
- Reviewer principles and evidence/severity format.
- Plot consistency and causal logic audit.
- Magic/power-system audit principles.
- Web Novel chapter/batch retention audit.

Retrieval limitation: the probed standalone Novel Prompt Book paths for `power-system-design.md`, `progression-arc-design.md` and `serial-chapter-planning.md` returned 404. I do not claim those exact specialist files were read in this run. A new power-system design is not required for Chapter 6 because its approved plan explicitly forbids defining the hum's mechanism or classifying it as an Aura. The serial review was applied through the retrieved Review Prompt Book chapter/batch audit and web-novel model.

## 6. Findings

### REV35-01 — Chapter 29 is not the next rewrite production chapter
- **Type:** Production authority / continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** `REWRITE_RULES.md` “Next chapter to draft” and coverage map
- **Observed:** Binding rules name rewrite Ch6 next and map subsequent rewrite numbering to old Ch7–11. Later Chapter 29 design files exist in the archive but do not amend this rule.
- **Why it matters:** Drafting Ch29 as the next installment would skip required old-book Ch6–11 coverage and violate the stated rewrite sequence.
- **Recommendation:** Resume the rewrite at Ch6. Keep Ch29 material archived/provisional unless the author explicitly changes the sequence.
- **Dependencies:** Entire rewrite numbering and coverage map.

### REV35-02 — Active Chapter 6 and rewrite Chapter 6 v1 are different source texts
- **Type:** Production / review provenance
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** Active manuscript Chapter 6 vs rewrite candidate v1
- **Observed:** Distinct paths, Git blob SHAs and text. Existing candidate reviews apply only to the rewrite candidate.
- **Why it matters:** A PASS cannot be transferred across versions or production tracks.
- **Recommendation:** Keep both texts intact. Do not promote either by inference.
- **Dependencies:** Adoption record and any later candidate-to-manuscript handoff.

### REV35-03 — Chapter 6 plan's Hale-name status is stale against manuscript evidence
- **Type:** Continuity / planning metadata
- **Severity:** Low
- **Evidence:** Confirmed
- **Location:** `ch06_plan_check.md` F6-3 vs active manuscript Chapter 6 and rewrite candidate
- **Observed:** Plan check labels Hale's printed name PENDING; the active manuscript already uses Hale, and rewrite rules require preserving old-book plot facts.
- **Why it matters:** Repeatedly treating this as an unresolved naming decision can create needless blocking or accidental deletion of established material.
- **Recommendation:** When the plan is next legitimately maintained, annotate Hale as manuscript-established for this rebrand while keeping her social history/status unresolved. No plan file was changed in this run.
- **Dependencies:** Future scenes that rely on Hale's identity; not her unexplained social position.

### REV35-04 — Candidate hash gate not freshly re-executed
- **Type:** Review provenance
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** `chapter_06_v1_review.md`
- **Observed:** Historical SHA-256 and PASS exist; this run verified Git blob SHA and metrics but did not recompute the recorded SHA-256 or rerun the style/beta scripts.
- **Why it matters:** Historical gate evidence is not a new execution.
- **Recommendation:** Before any formal promotion, independently verify the candidate bytes against the beta SHA-256 and run the required production gate against that exact file.
- **Dependencies:** Candidate adoption/promotion.

## 7. Decisions and blockers

No canon decision is required to preserve the Chapter 6 plan's current mystery boundaries. The candidate has historical favorable reviews, but its **adoption status is not established by the files inspected**. This is the immediate production blocker, not the Chapter 29 Soul Aura proposal.

Confirmed canon remains unchanged. Manuscript-established facts remain distinct from canon. Proposals and unknowns remain unapproved.

## 8. Changes and tests

- Added this audit only.
- No manuscript prose changed.
- No Story Book, Rules Sheet, outline, chapter plan, canon, character record or adoption status changed.
- No hash recomputation, style script, beta rerun, or publication/platform gate claimed.
- Existing review evidence was inspected and scope-checked; no measured retention claim made.

## 9. Next safe action

1. Treat rewrite Chapter 6 as the next production workfront under the current binding rules.
2. Establish whether v1 is the intended candidate for adoption. If it is, verify the exact SHA-256 and run the production gate; if not, record the intended candidate without overwriting either existing version.
3. After Chapter 6's adoption/gate is explicitly resolved, proceed to rewrite Chapter 7 using the binding coverage map.
4. Do not resume Chapter 29 production unless Umair explicitly authorizes a change to the rewrite sequence and the necessary outline/structural decisions.
