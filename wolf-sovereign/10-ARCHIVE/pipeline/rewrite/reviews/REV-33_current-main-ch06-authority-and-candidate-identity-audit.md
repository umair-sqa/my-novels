# REV-33 — Current-main Chapter 6 authority and candidate identity audit

**Date:** 2026-12-09  
**Branch:** main  
**Status:** SOURCE RECONCILIATION COMPLETE / TWO CHAPTER 6 TEXTS CONFIRMED / NO ADOPTION OR CANON CHANGE  
**Scope:** Project authority, active manuscript Chapter 6, rewrite Chapter 6 v1, its plan, beta record, editorial review, rewrite rules, decision register, continuity summary, Story Book, Rules Sheet and full outline.

## 1. Current-main sources inspected

All sources below were fetched from `main` during this run:

| Source | Blob |
|---|---|
| `README.md` | `1e1ac30ce2ff951b424f94d33ef513ec3c73af67` |
| `02-STORY-BOOK.md` (v0.8.2) | `9db76d1523ae0bf7f8e7e2ca04099ea8fb3395d7` |
| `03-WORLD-AND-SETTING.md` (Rules Sheet v0.7) | `c4cbb710ee09843c7539ac827ba412fa03d3caac` |
| `06-FULL-OUTLINE.md` (Draft 0.3; not approved as a whole) | `55e55461849ac7e3c436acd397957c482422c543` |
| `05-STORY-STRUCTURE.md` | `757f25aa43903c9d6fd018c770ae05163c45c599` |
| `10-ARCHIVE/pipeline/decisions.md` | `9228a6bf2589211888d9982e1ea53dd1679396fb` |
| `10-ARCHIVE/pipeline/continuity.md` | `17d30df65cf2902bee1f0da8d9d51f7e7c378f41` |
| `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md` | `191a8ec9e086b409d801d284a954171a17de0ed6` |
| Rewrite Ch6 plan | `3a39951b1572924542a495ce785fec87657bfde6` |
| Active manuscript Ch6 | `f031ed46c8592c59bb318239ea00f5c115ff0145` |
| Rewrite Ch6 v1 candidate | `073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb` |
| Rewrite Ch6 beta record | `227a6271e108e3440ea6dd79f3198380ce5a8e67` |
| Rewrite Ch6 editorial review | `6743b886fc110781c272f5d51315091ff05b2526` |
| `10-ARCHIVE/pipeline/rewrite/CANON_RECONCILIATION.md` | `fcf6d356f5f7510d08b89d5c54a69d34ad836792` |
| Current changelog before this entry | `0507868a48a54cd4bef1e76a0f2c1bf3dbc5704c` |

The project README reports six active manuscript chapters. The continuity summary is rebuilt through Chapter 6. This audit directly read the active Chapter 6 text; it did not reread all six active chapters in full, so no whole-manuscript prose review is claimed.

## 2. Confirmed Chapter 6 identity discrepancy

Two distinct files exist:

| Text | Location | Whitespace-delimited count | Git blob |
|---|---|---:|---|
| Active manuscript | `07-CHAPTERS/CHAPTER-0006-new-skin.md` | 3654 | `f031ed46c8592c59bb318239ea00f5c115ff0145` |
| Rewrite candidate v1 | `10-ARCHIVE/pipeline/rewrite/drafts/chapter_06_v1.md` | 4087 | `073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb` |

The files are not identical. The candidate contains additional prose and different treatment in the opening section; the active manuscript begins with the same hare event but is a distinct text. Their word counts are not interchangeable.

The beta record `chapter_06_v1_review.md` explicitly binds its PASS to SHA-256:
`ca25e87e93133c3d0abffa1afd60e97865841d81464e096058312f92966e056a`
and 4,087 words. Its own record says any edit voids that PASS. The editorial review also evaluates the rewrite candidate, not the active manuscript. No PASS may be transferred to the active text.

This run did not independently recompute the beta SHA-256; the historical beta record is preserved as version-specific evidence only.

## 3. Production authority reconciled

The binding rewrite rules say the rewrite is a rebrand: same storyline, world, characters and power/rank rules; no new lore, changed motives/outcomes or answers to held mysteries. They designate rewrite Chapter 6 as the next chapter to draft and require rewrite prose/reviews to remain in their specified archive paths.

The older `decisions.md` AD-1/AD-2/AD-3 approvals are explicitly scoped to Chapters 7–9 of a separate pipeline and its DEFAULT choices. They do not supersede the rewrite rules or authorize promotion of the rewrite candidate.

Therefore:
- Rewrite Ch6 v1 exists and has historical beta PASS plus an independent editorial diagnostic PASS.
- Those are candidate-level reviews, not proof of author adoption or production promotion.
- The active Ch6 remains a separate text.
- No source reviewed establishes an explicit adoption decision for rewrite Ch6 v1.

## 4. Prompt-book workflows read and applied

Novel Prompt Book:
- `README.md`, `docs/USAGE.md`, Novel Director contract.
- `prompts/01-foundations/design-power-system.md`.
- `prompts/02-planning/structure-and-outline.md`.
- `prompts/03-drafting/draft-scene.md`.
- `prompts/04-revision/developmental-edit.md` and `line-edit.md`.
- `prompts/05-continuity/continuity-audit.md` and `worldbuilding-consistency-audit.md`.
- `prompts/08-storytelling-craft/storytelling-quality-audit.md`.

Review Prompt Book:
- `guides/review-workflow.md`, `guides/reviewer-principles.md`, `guides/evidence-and-severity.md`, `guides/web-novel-review-model.md`.
- `prompts/05-web-novel-serial-review/chapter-and-batch-retention-audit.md`.

Dedicated progression-arc and serial-chapter-planning paths were probed but did not resolve at the expected paths; they are not claimed as read. The current chapter task does not require inventing a new progression system.

## 5. Findings

### REV33-01 — Review evidence is attached to the rewrite candidate, not active Chapter 6
- **Type:** Production authority / version control
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** Active Ch6; rewrite Ch6 v1; beta review header and SHA declaration; editorial review scope.
- **Impact:** Promoting or describing active Ch6 as reviewed would misstate evidence. Candidate PASS applies only to its declared SHA-256.
- **Recommendation:** Keep both texts unchanged. Before adoption, verify the candidate bytes against the beta SHA using the exact byte convention, then make an explicit adoption decision. If the active text is intended to remain authoritative, review that exact text independently.
- **Dependencies:** Chapter 7 continuity, candidate inventory, review ledger and any publication/export manifest.

### REV33-02 — Rewrite candidate review PASS is not an adoption authorization
- **Type:** Governance
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** Rewrite rules; decisions AD-1–AD-3 scope; beta and editorial review verdicts.
- **Impact:** Editorial quality, beta verdict, canon approval and production adoption are distinct states.
- **Recommendation:** Record adoption separately; do not modify the Story Book or active manuscript as a side effect of a review PASS.

### REV33-03 — Candidate's strongest design choices should be preserved if adopted
- **Type:** Storytelling / progression / continuity
- **Severity:** Note
- **Evidence:** Confirmed in candidate and its plan
- **Location:** Ch6 v1 hare test, paw failure, hunger aftermath; Hale's observation; wrong-sweet trail and broken branch; Burr's unexplained change; failed carcass-strip bite and cache.
- **Impact:** Ability demonstration is paired with injury and hunger costs; mystery remains open; social and environmental pressure progress without explanatory lore.
- **Recommendation:** No structural rewrite is indicated by the existing editorial review. Preserve purposeful ambiguity and body-level causality. Do not explain the hum, the carcass, Hale's situation or Burr's change.

## 6. Canon and dependency safeguards

**Established canon/direction:** levels 1–3, 4–6, 7–9 bands; Aura begins at Level 4; seven Aura types are named; the Sovereign rank ladder and approved rank mappings; chapter minimum 3,000 words; canon freeze.

**Manuscript-established:** Ash's crooked forepaw, the hum after the river event, Moss's death, Ash hiding the hum and showing the limp.

**Candidate/plan-only:** hare burst, distant hearing, Hale, wrong-sweet trail, branch, Burr's denser smell, carcass strip and spruce cache. They are not added to the authoritative Story Book by this report.

**Unknown / held:** hum mechanism and type; carcass resource property; wrong-sweet source; Hale's social status; Burr's change; unresolved mountain and tribute mysteries.

No new power rules, lore, motives, outcomes, names or mystery answers are proposed as canon. No chapter drafting beyond this already existing candidate is justified until the Chapter 6 production/adoption state is explicit and its exact review evidence is reconciled.

## 7. Changes and checks

- Added this diagnostic report only.
- Updated the continuity changelog only.
- No manuscript prose, Story Book, Rules Sheet, outline, decision register, plan, candidate or canon changed.
- No style script, beta rerun, independent SHA-256 recomputation or publication gate was executed.
- No retention analytics or platform-readiness claim is made.

**Next safe action:** establish whether rewrite Chapter 6 v1 is the intended adopted text. If yes, verify its exact bytes against the beta record and record adoption without changing canon. If not, designate the active Chapter 6 as the review target and run the full ordered review against that exact file. Only then proceed to the binding rewrite Chapter 7 coverage.
