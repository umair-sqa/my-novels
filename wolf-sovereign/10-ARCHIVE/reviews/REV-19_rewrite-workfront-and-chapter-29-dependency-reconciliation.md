# REV-19 — Rewrite-track workfront and Chapter 29 dependency reconciliation

**Date:** 2026-12-09  
**Branch:** main  
**Status:** RECONCILIATION / DECISION PACKAGE — NO CANON OR MANUSCRIPT CHANGE  
**Scope:** Current active manuscript, authoritative project bible, legacy pipeline authorization, rewrite-track rules and drafts, latest reviewed rewrite candidate, full outline handoff, and writing/review methodology.

## Executive result

The previous production summaries were incomplete because they treated the legacy pipeline's Chapter 10–12 sequence as the furthest active workfront. The current main tree contains a substantial, separate rewrite/rebrand stream under `10-ARCHIVE/pipeline/rewrite/`, with draft and review artifacts through Chapter 28.

The actual states must remain separate:

1. **Published/active manuscript:** Chapters 1–6 in `07-CHAPTERS/`.
2. **Legacy continuation candidates:** Chapter 7–11 drafts and plans under `10-ARCHIVE/pipeline/`; these are not published chapters.
3. **Rewrite/rebrand sequence:** rewrite drafts and reviews through Chapter 28, including a Chapter 28 v2 reviewed on 2026-12-07. These are still archived drafts, not promoted active manuscript chapters.

The furthest evidenced rewrite workfront is **Chapter 28 v2**, not Chapter 12. The next outline position is Chapter 29, “Lichen”. No Chapter 29 scene plan or draft was found in the inspected tree.

## 1. Source inventory and precedence

### Current project sources inspected

- `01-NOVEL-BRIEF.md`
- `02-STORY-BOOK.md` v0.8.2
- `03-WORLD-AND-SETTING.md`
- `04-CHARACTERS.md`
- `05-STORY-STRUCTURE.md`
- `06-FULL-OUTLINE.md` (current project copy)
- `07-CHAPTERS/` inventory and README
- `08-CONTINUITY/CHANGELOG.md`
- `08-CONTINUITY/CONTINUITY-LEDGER.md`
- `08-CONTINUITY/OPEN-THREADS.md`
- `08-CONTINUITY/TIMELINE.md`

### Legacy pipeline / rewrite sources inspected

- `10-ARCHIVE/pipeline/decisions.md`
- `10-ARCHIVE/pipeline/config.json`
- `10-ARCHIVE/pipeline/plans/ch10_plan.md`
- `10-ARCHIVE/pipeline/plans/ch11_plan.md`
- `10-ARCHIVE/pipeline/reviews/gate_ledger.md`
- `10-ARCHIVE/reviews/approvals/wolfgod_approvals.md`
- `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md`
- `10-ARCHIVE/pipeline/rewrite/CANON_RECONCILIATION.md`
- Rewrite bible copies of Story Book and Rules Sheet
- Rewrite outline `bible/outlines/book1_outline_v3.md` (Draft 0.3; not approved as a whole)
- Rewrite draft `drafts/chapter_12_v2.md` and its beta review
- Rewrite draft `drafts/chapter_13_v1.md`
- Rewrite draft `drafts/chapter_28_v2.md` and `reviews/ch28_review_v2.md`
- REV-12, REV-13, REV-17, REV-18 and relevant existing review records

### Methodology prompts read and applied

Writing Prompt Book:
- `docs/USAGE.md`
- `prompts/01-foundations/design-power-system.md`
- `prompts/02-planning/design-progression-arc.md`
- `prompts/02-planning/structure-and-outline.md`
- `prompts/03-drafting/draft-scene.md`
- `prompts/03-drafting/serial-chapter-planner.md`
- `prompts/04-revision/developmental-edit.md`
- `prompts/04-revision/line-edit.md`
- `prompts/05-continuity/continuity-audit.md`
- `prompts/05-continuity/worldbuilding-consistency-audit.md`
- `prompts/08-storytelling-craft/storytelling-quality-audit.md`

Review Prompt Book:
- `guides/review-workflow.md`
- `guides/evidence-and-severity.md`
- `guides/reviewer-principles.md`
- `guides/web-novel-review-model.md`
- `prompts/01-character-and-plot/plot-consistency-audit.md`
- `prompts/03-worldbuilding-and-magic/magic-system-audit.md`
- `prompts/05-web-novel-serial-review/chapter-and-batch-retention-audit.md`

## 2. Verified production states

| Track | Highest relevant artifact | Status |
|---|---|---|
| Active manuscript | Ch1–6 | Active published files |
| Legacy pipeline | Ch11 v3 | Candidate; no verified full gate |
| Rewrite stream | Ch28 v2 | Archived candidate; reviewed 2026-12-07 |
| Next rewrite outline slot | Ch29 “Lichen” | Outline beat only; no plan/draft found |

The rewrite tree contains many earlier draft/review versions through Ch28. The Ch28 v2 review states that it read the full v2, diffed v1, checked v1 hard fails, ran `style_check.py`, and ran a four-tokenizer seven-word scan against the highest rewrite draft of Ch6–Ch27. It records 3,062 words, exact SHA-256 `06b777d6a67758a547756e83b97abce54539594e36c2d1022d83577c23f6b9a5`, no must-fixes, and 9s across its twelve listed categories. This is a candidate review, not a promotion or canon approval.

The rewrite rules say the rewrite is a rebrand of the same world/story, must not alter canon or settle pending mysteries, and must keep source/bible/old-book files read-only. Their “Next chapter to draft: rewrite Ch6” instruction is stale relative to the existing rewrite draft/review inventory through Ch28. Treat it as stale process metadata, not as evidence that Ch6 is the current workfront. Do not edit the rules automatically; record this inconsistency for controlled maintenance.

## 3. Authorization reconciliation

Legacy `pipeline/decisions.md` records AD-1/AD-2/AD-3 and SQ-09 authorization for default-based drafting and a full four-stage gate specifically for Chapters 7–9. It does not authorize Chapters 10–12 or canonization of their defaults.

The rewrite stream has its own approved rebrand rules and extensive later draft/review artifacts. However:
- the full outline remains Draft 0.3 and explicitly “Not approved as a whole”;
- pending lore remains pending under R-42;
- the existence of a later draft or a positive review does not itself promote it to the active manuscript;
- no explicit author approval was found in the inspected decision records that converts the Chapter 29 outline beats or its pending Lichen mechanics into canon.

## 4. Chapter 29 dependency package

### Outline intent (PROPOSAL, not canon)

Chapter 29 “Lichen” is designed as a ledge confrontation. Ash is L6 against three L5 opponents; Lichen shields him with Soul Aura and receives a mortal wound; her last words warn him not to spend himself on what lies above. The outline offers two outcomes for the final aura: (A) her aura passes to Ash, explicitly PENDING UMAIR, or (B) fallback: she has nothing left to give and Ash carries only her death.

### Dependencies

| Finding | Severity | Evidence | Impact |
|---|---|---|---|
| REV19-01 — Lichen’s Soul Aura and shielding mechanics are provisional | High for drafting | Confirmed source status | The outline treats Soul Aura as a capability, but the Story Book defines no Soul Aura mechanics. The scene cannot present a detailed rule or new transfer mechanism as settled fact. |
| REV19-02 — Aura transfer is explicitly pending | High for drafting if option A is used; no blocker if option B is authorized | Confirmed | Transfer changes Ash’s capabilities and later L6→L7 progression. It requires explicit approval and a continuity/cost model. |
| REV19-03 — Chapter 29’s death and confrontation are outline proposals | High for structural authorization | Confirmed | Draft 0.3 is not approved as a whole. A chapter plan can be developed as a proposal, but prose should not silently establish the proposed death, antagonist configuration, or outcome as binding story structure. |
| REV19-04 — Rewrite process metadata is stale | Medium | Confirmed | REWRITE_RULES says next draft is Ch6 despite existing drafts/reviews through Ch28. Future runs need an explicit workfront note or controlled correction. |
| REV19-05 — Chapter 28 v2 is a reviewed candidate, not a promoted chapter | Medium | Confirmed | Continuity can use it as the immediate rewrite predecessor, but must not treat it as published or canon-approved merely due to its review. |

### Aura-transfer options

**Option A — Transfer occurs.**  
Story value: gives Lichen’s sacrifice a tangible progression consequence and creates an inherited burden. Costs: introduces transfer rules, consent conditions, compatibility, retention/decay, and possible overlap with Ash’s own Aura. It can also make the death appear transactional if not carefully separated. This option has substantial downstream dependencies in Chapters 29, 33, and the L6→L7 sequence.

**Option B — No transfer (outline fallback).**  
Story value: keeps Lichen’s death relational and ethical rather than turning it into a resource payout; protects the distinction between grief and advancement; avoids inventing transfer mechanics. Cost: Ash receives no new ability from the death, so the later L6→L7 proof must come from his own demonstrated capability and choices.

**Recommendation:** Option B is the safer design. It preserves the emotional event, avoids a new system mechanic, and is consistent with the project’s principle that deaths should not become convenient progression currency. This remains a recommendation, not author approval.

### What can remain unresolved

The wider Level 4 body transition, the hum’s origin, the Level 7 choice/refusal mechanism, D-13 envoy origin, D-10 resource rules, M-1/M-5 mysteries, and the Warden’s deeper agenda do not all need to be solved to plan Chapter 29. Only the Lichen confrontation’s approved event structure and whether her Soul Aura can shield Ash need to be settled for that chapter. Do not reopen unrelated lore.

## 5. Chapter 28 → 29 handoff

The Chapter 28 v2 review’s reader-state summary establishes:
- Ash, Hale and six young bodies are moving through high terrain;
- the scout, thinner upright, denser coats and old she-wolf have distinct positions/knowledge states;
- Burr has taken two young coats and remains alive;
- the tall brace remains shut;
- the wrong brightness, quieter count, and other mysteries remain unpaid;
- HYBRID, M-5/R-32, D-23, Q1, OQ-08, D-10 and D-13 remain unresolved.

Chapter 29 must begin from the actual Chapter 28 v2 ending, not from the legacy Chapter 12 “Loose Stone” draft or the old-book Chapter 11 candidate. The exact Chapter 28 prose should be treated as the immediate candidate continuity source; its review summary is not a substitute for the full text during drafting.

## 6. Recommended next safe action

1. Treat rewrite Ch28 v2 as the current archived candidate workfront.
2. Read the full Ch28 v2 text, Ch27 v2, the relevant outline Ch29–33 beats, Lichen’s character material, and all relevant prior Lichen/Soul-Aura setup before planning.
3. Prepare a **proposal-only Chapter 29 scene plan** with the no-transfer fallback as the recommended branch, while marking Lichen’s shielding mechanic and the chapter’s structural events as pending author approval.
4. Do not draft Ch29 until the author authorizes the outline events and the minimum required Soul-Aura depiction.
5. Do not modify the Story Book, Rules Sheet, outline, canon register, active manuscript, or old-book source chapters in this reconciliation.

## 7. Changes and tests

- Added this reconciliation package only.
- No chapter prose changed.
- No canon, Story Book, Rules Sheet, outline, character record, or active manuscript changed.
- No chapter was promoted.
- No new power mechanic was established.
- Methodology modules listed above were read and applied to source precedence, progression dependencies, causal structure, evidence severity, and serial handoff.
- Mechanical checks on Chapter 28 v2 are reported from its existing review; they were not rerun in this reconciliation.

**Next safe action:** create the proposal-only Chapter 29 scene plan after a fresh full-text read of Chapters 27–28 and the relevant Lichen setup, then stop at the author-approval boundary.
