# REV-30 — Current-main rewrite-track reconciliation and Chapter 6 gate boundary

**Date:** 2026-12-09  
**Branch:** main  
**Scope:** Current project inventory, authoritative story/rules references, rewrite-track authority, Chapter 6 candidate identity, and downstream staged-candidate status.  
**Status:** RECONCILIATION COMPLETE — NO MANUSCRIPT OR CANON CHANGE.

## 1. Sources inspected

Current main was queried directly. Inspected:
- 01-NOVEL-BRIEF.md
- 02-STORY-BOOK.md (v0.8.2)
- 03-WORLD-AND-SETTING.md (v0.7)
- 04-CHARACTERS.md
- 05-STORY-STRUCTURE.md
- 06-FULL-OUTLINE.md (Draft 0.3; explicitly not approved as a whole)
- active manuscript directory 07-CHAPTERS/ (inventory: Chapters 1–6)
- 08-CONTINUITY/CONTINUITY-LEDGER.md, OPEN-THREADS.md, TIMELINE.md
- 10-ARCHIVE/pipeline/decisions.md, plans/ch07_plan.md, plans/ch08_plan.md through ch11_plan.md, and archived pipeline structure
- 10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md, CANON_RECONCILIATION.md, rewrite draft/review inventories, rewrite/reviews/gate_ledger.md, and Chapter 6/7 candidate review records.

The rewrite Bible copy is the designated authority for the rewrite track. The project-root Story Book and Rules Sheet were also inspected as current project references. Proposal and pending lines remain non-binding.

## 2. Material authority finding

There are distinct workstreams and their permissions must not be merged:

1. The project-root active manuscript is 07-CHAPTERS/ and currently contains Chapters 1–6.
2. The legacy/archive pipeline has its own pipeline/decisions.md and pipeline/plans/. AD-1/AD-2/AD-3 authorizations there explicitly cover Chapters 7–9 and use DEFAULTs; they do not approve canon.
3. The rebrand rewrite has its own binding pipeline/rewrite/REWRITE_RULES.md, Bible copies, drafts and reviews. That file explicitly says the next chapter to draft is rewrite Chapter 6 and restricts write locations to rewrite/drafts/ and rewrite/reviews/. It also prohibits modifying source chapters, exports, shared story-book files, plans, manifests, and other paths.

Therefore the legacy pipeline's Chapter 7–9 defaults do not supersede the rewrite track's Chapter 6 sequence. Nor does the existence of later staged rewrite candidates silently authorize their promotion.

## 3. Chapter 6 candidate identity

Two non-identical files exist:

| File | Git blob | Retrieved text length | Approx. whitespace-token count |
|---|---|---:|---:|
| Active project manuscript 07-CHAPTERS/CHAPTER-0006-new-skin.md | f031ed46c8592c59bb318239ea00f5c115ff0145 | 19,782 chars | 3,647 |
| Rewrite candidate rewrite/drafts/chapter_06_v1.md | 073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb | 22,202 chars | 4,080 |

Direct text comparison: **not identical**. These are separate editorial objects; neither file's review result may be transferred to the other.

The rewrite Chapter 6 v1 beta review records SHA-256 ca25e87e93133c3d0abffa1afd60e97865841d81464e096058312f92966e056a, 4,087 reviewer-counted words, 12 category scores of 9, zero must-fixes, and PASS. The review explicitly says this PASS applies only to that exact SHA-256. The writer notes identify the candidate's old-book Chapter 6 coverage and confirm the Bible was not edited.

The independent editorial review dated 2026-12-09 assessed the same rewrite candidate and returned **editorial diagnostic PASS with watch items**, not a production authorization. It explicitly separated candidate quality from adoption, canon approval, promotion, and publication. The two watch items concern (a) the shared wrong-sweet association between carcass and high-rock trail, and (b) a potentially over-specific reader inference about Hale's position. Both are preserve/monitor items, not mandatory rewrites.

I did not recompute the candidate's SHA-256 in this run. Git blob SHA and file SHA-256 are different identifiers and are not directly comparable.

## 4. Downstream staged files

Rewrite Chapter 7 v2 also exists and has a beta review recording PASS for SHA-256 8ee1e1d1c9bb3606304396c2a89d6556e520e240fc9a8d1623a5e7fcd8114cd4, with zero must-fixes. Its review describes the exact candidate and its own limited scope. This does not override the rewrite rules' declared next-chapter sequence, and does not authorize promotion.

The legacy pipeline additionally contains Chapter 7–11 plans and candidate drafts. These are separate from the rebrand rewrite drafts. They must not be treated as one continuous manuscript without a deliberate, authorized integration decision.

## 5. Canon and continuity guardrails retained

- Moss is confirmed dead in active manuscript continuity.
- Ash's forepaw remains injured; the hum does not erase the limitation.
- The hum's mechanism and aura classification remain unknown.
- The wrong-sweet source, Burr's change, the carcass strip's significance, and Hale's social position remain unresolved or candidate-level observations.
- Do not print pending lore as fact, explain held mysteries, or convert a DEFAULT into canon.
- No change to Story Book, Rules Sheet, full outline, decision register, active manuscript, or canon was made.

## 6. Prompt-book workflow used

Read and applied the available modules:
- Novel Prompt Book README and power-system design prompt.
- Serial chapter planner and scene-drafting prompt.
- Developmental edit and worldbuilding-consistency audit prompts.
- Review Prompt Book review workflow, reviewer principles, and evidence/severity guide.

Applied the required separation of intake/scope, character/plot continuity, pacing and repetition, systems/worldbuilding, prose/line-level restraint, and serial assessment. The Chapter 6 candidate was not rewritten because the independent editorial review found no mandatory structural or prose correction. No measured retention or platform-readiness claim is made.

## 7. Decision and next safe action

**Finding:** Rewrite Chapter 6 v1 has a historical exact-candidate beta PASS and a separate editorial diagnostic PASS. It is not the active project-root Chapter 6, and neither review constitutes author adoption or promotion.

**Next safe action:** keep the rewrite candidate and its evidence intact. Do not rewrite it merely to create activity. The remaining boundary is an explicit author decision on whether/how the rebrand rewrite is to be adopted into the production manuscript. Until then, continue only non-destructive review, continuity and decision-preparation work inside the authorized rewrite paths. Do not draft a later rewrite chapter or promote staged Chapters 7+ on the basis of the separate legacy pipeline defaults.

No files outside 10-ARCHIVE/pipeline/rewrite/ were changed.
