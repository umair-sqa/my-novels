# REV-10 — Main-Branch Manuscript and Draft-Pipeline Reconciliation

**Date:** 2026-12-08  
**Branch:** main  
**Scope:** Current active manuscript, Story Book, world/rules records, full outline, continuity records, archived writing pipeline, approval decisions, and the status of Chapters 7–11. This is a repository-state and authorization audit, not a full prose review of every archived draft.

## Executive result

The repository contains two distinct bodies of work that must not be conflated:

1. **Active novel manuscript:** Chapters 1–6 under `07-CHAPTERS/`. The project manifest/configuration also reports six chapters and latest chapter 6.
2. **Archived pipeline candidates:** Chapters 7–11 in `10-ARCHIVE/pipeline/`, with plans, drafts, writer reports, and partial review evidence. These are not promoted into the active manuscript.

The November 11 author approvals AD-1 and AD-2 explicitly cover Chapters 7–9. They authorize drafting on documented defaults and the full writer → editor → revision → beta sequence. They do not extend automatically to Chapters 10–12. AD-3 delegates the Chapter 7–9 direction, not canon approval. R-42 remains binding.

The previous cycle's status reports were directionally correct that Chapter 11 v3 lacks a full gate, but they did not adequately distinguish the *archive pipeline's own candidate drafts* from the active manuscript. This report makes that boundary explicit.

## Source inventory checked

### Active project
- `01-NOVEL-BRIEF.md`
- `02-STORY-BOOK.md` (v0.8.2)
- `03-WORLD-AND-SETTING.md` (rules sheet v0.7)
- `04-CHARACTERS.md`
- `05-STORY-STRUCTURE.md`
- `06-FULL-OUTLINE.md` (Draft 0.3; explicitly not approved as a whole)
- `07-CHAPTERS/CHAPTER-0001` through `CHAPTER-0006`
- `08-CONTINUITY/CHANGELOG.md`, `CONTINUITY-LEDGER.md`, `OPEN-THREADS.md`, and `TIMELINE.md`

### Archived pipeline and decision records
- `10-ARCHIVE/pipeline/config.json`, `rules.md`, `decisions.md`, `lore_log.md`
- Chapter plans 7–11
- Drafts 7–11, including Chapter 11 v3
- Writer reports 7–11
- Reviews and beta reports 7–9, Chapter 11 v1/v2, and gate ledger
- `10-ARCHIVE/worldbuilding/wolfgod/rank_mechanics.md`, `proposals_q1-20.md`, and `REV-2_rank-mechanics-design.md`
- Earlier REV-3 through REV-9 records

### Methodology sources actually read and applied
**Novel Prompt Book**
- progression-arc design
- structure and outline
- scene design
- serial pacing and retention
- serial chapter planning
- scene drafting
- continuity audit
- worldbuilding consistency audit

**Novel Review Prompt Book**
- ordered review workflow
- evidence and severity guide
- plot consistency audit
- serial momentum audit
- magic-system audit
- chapter/batch retention audit

The audit followed the books' source-precedence, evidence-label, severity, canon-protection, and editorial-versus-serial-readiness requirements.

## Verified state

| Item | Current evidence | Status |
|---|---|---|
| Active manuscript | Six files in `07-CHAPTERS/`; config says found=6, latest=6 | Confirmed |
| Story Book | v0.8.2; R-42 explicit canon freeze | Confirmed |
| Full outline | Draft 0.3; not approved as a whole | Confirmed |
| Chapters 7–9 | Archived v2 drafts; beta reports PASS with matching hashes | PASS for those exact candidate hashes |
| Chapter 10 | v2 writer report exists; explicitly says no continuity-editor or beta-reader run in that step; no Chapter 10 gate-ledger row | Not full-gate reviewed |
| Chapter 11 v2 | Beta PASS exists, but independent review identifies one elapsed-time contradiction | Superseded candidate; not acceptable as final |
| Chapter 11 v3 | Minimal wording repair exists; no v3 editor/revision/beta report or gate-ledger row | Candidate only; full gate unknown |
| Chapter 12 | Older rewrite/archive artifacts exist in a separate historical rewrite area, not an authorized active continuation | Not authorized for promotion |

### Chapter 7–9 gate interpretation

The gate ledger records PASS for the exact v2 candidate hashes of Chapters 7, 8 and 9. Their beta reports have zero must-fixes and scores at or above the configured threshold. The writer reports document the preceding editor round and the changes made. This is meaningful pipeline evidence, but it does not itself move these files into `07-CHAPTERS/`. The active manuscript remains Chapters 1–6.

### Chapter 10

The Chapter 10 v2 writer report explicitly states that it is a revision after a beta FAIL on v1 and that no continuity-editor or beta-reader run occurred in that step. The gate ledger has no Chapter 10 entry. A writer report is not a substitute for the remaining gate stages.

### Chapter 11

The v2 beta report and independent review are different reviews of the same v2 artifact. The independent review identifies the return-to-rim timing phrase as inconsistent with Chapter 10's midday-or-later light. Chapter 11 v3 changes “the morning he had come back to the rim” to “the day he had come back to the rim.” REV-9's focused check supports only that single regression finding. It does not establish an editor, revision, or beta PASS for v3. The v2 gate results do not transfer to v3.

## Findings

### REV10-01 — Active manuscript and archived pipeline candidates are being conflated
- **Type:** Workflow / continuity governance
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** Active `07-CHAPTERS/`, `10-ARCHIVE/pipeline/config.json`, `10-ARCHIVE/pipeline/decisions.md`
- **Observed evidence:** Active directory and configuration inventory both stop at Chapter 6. Chapters 7–11 exist under the archive pipeline's draft area.
- **Why it matters:** Reporting “Chapters 1–11 completed” or treating archived PASS drafts as published manuscript state would be false. Future continuity reviews must label active manuscript, candidate draft, and archived historical rewrite separately.
- **Recommendation:** Keep archived candidates unpromoted until their exact required gate and promotion procedure are satisfied.
- **Dependencies:** Manifest, active chapter directory, pipeline config, gate ledger.

### REV10-02 — AD-1 / AD-2 scope is limited to Chapters 7–9
- **Type:** Authorization
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** `10-ARCHIVE/pipeline/decisions.md`
- **Observed evidence:** Both approval rows list chapters 7–9. AD-3 delegates direction for those chapters. Defaults remain reviewable and never become canon by use.
- **Why it matters:** The approvals cannot be extended to Chapter 10, 11, or 12 by inference.
- **Recommendation:** Treat Chapters 10–11 as archived working candidates and Chapter 12 as planning-only unless a distinct authorization is present. Continue independent audits and proposals without promoting prose.
- **Dependencies:** All future chapter plans and gate records.

### REV10-03 — Chapter 10 is not through its required gate
- **Type:** Workflow / serial quality
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** `pipeline/reports/ch10_writer_v2.md`, `pipeline/reviews/gate_ledger.md`
- **Observed evidence:** Writer report says no continuity-editor or beta-reader run in that step; gate ledger has no Chapter 10 row.
- **Why it matters:** Its narrative events and its length do not establish review completion.
- **Recommendation:** If Chapter 10 is later authorized for the full gate, run continuity/editor review against its exact v2 hash, revise only on evidence, then run a fresh beta review and record the resulting hash.
- **Dependencies:** Chapters 8–11 continuity, especially the fever, Hale's concealment, elapsed time, and return to the pack.

### REV10-04 — Chapter 11 v3 has only a focused regression check
- **Type:** Continuity / workflow
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** `pipeline/drafts/chapter_11_v3.md`, REV-9, gate ledger
- **Observed evidence:** The specific v2 elapsed-time contradiction is repaired in v3. No full v3 gate record exists.
- **Why it matters:** A local PASS must not be presented as a chapter PASS.
- **Recommendation:** Keep v3 as an unapproved candidate. If authorized for full review, start all applicable review stages against the v3 content hash.
- **Dependencies:** Chapter 10's exact chronology and Chapters 8–9 setup.

### REV10-05 — Chapter 12 must not inherit authority from old rewrite artifacts
- **Type:** Outline / authorization
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** `06-FULL-OUTLINE.md`, `pipeline/decisions.md`, historical `pipeline/rewrite/` tree
- **Observed evidence:** The active outline is explicitly Draft 0.3 and not approved as a whole. Old Chapter 12 drafts/reviews exist in a separate historical rewrite area. Current approvals AD-1/AD-2 do not cover Chapter 12.
- **Why it matters:** A historical draft is not proof of a current approved plan, canon, or active manuscript chapter.
- **Recommendation:** Reconcile Chapter 12 from current outline and current dependencies before any new prose; keep any recovered material as source material only.
- **Dependencies:** Progression/resource proposals, tribute mechanism, body/aura transition, and any chapter-specific outline authorization.

## Progression-system design implications

The existing Q1 proposal is useful but remains provisional. It separates readiness, trial, optional resource acceleration, and a cost; it also distinguishes failure through injury or poisoning from a successful step. That is a coherent *design candidate*, not canon. The current Chapter 7–9 HYBRID guardrails deliberately keep those mechanics unnamed and unexplained in prose. The Chapter 10 fever is likewise a bodily event in the manuscript, not proof that the proposed core/food mechanism is true.

Do not merge the older Q1–Q27 proposal set into the Story Book's canon section. Any further progression design should explicitly test:
- readiness versus trial (avoid making the trial itself a magical trigger);
- resource effects versus advancement causality;
- acute overconsumption versus lasting injury and recovery;
- how the same rule explains both success and failure;
- whether the mechanic is actually needed by the next authorized chapter.

## Next safe execution sequence

1. Preserve the active Chapters 1–6 and the current canon freeze.
2. Keep Chapter 7–9 candidate PASS records tied to their exact hashes; do not call them active chapters.
3. If work continues on the existing archived candidates, prioritize a diagnostic continuity/editor pass on Chapter 10 v2 and Chapter 11 v3, clearly marked as non-promotional unless the authorization scope is extended.
4. Reconcile Chapter 12 only after tracing the current outline beats and the minimum mechanics those beats require; do not reuse the historical rewrite draft as an approved plan.
5. Keep all progression and rank recommendations provisional until Umair explicitly approves them.

## Changes made in this audit

- Added this reconciliation report.
- No chapter prose changed.
- No chapter candidate promoted.
- No Story Book, canon, full outline, or chapter plan changed.
- No review status was inferred from a writer report or a different content hash.
