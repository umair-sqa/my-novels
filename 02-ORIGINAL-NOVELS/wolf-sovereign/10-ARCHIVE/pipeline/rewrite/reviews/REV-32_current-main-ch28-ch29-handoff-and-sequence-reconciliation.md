# REV-32 — Current-main Chapter 28 to Chapter 29 handoff and sequence reconciliation

**Date:** 2026-12-09  
**Branch:** `main`  
**Reviewed head:** `549aeabb951d2da0b9ff920a4a9d7d2a89c83678`  
**Scope:** Rewrite candidate Chapters 27–28 handoff, Chapter 29 design/scene proposals, current canon and production authority.  
**Verdict:** Chapter 28 v2 has a historical PASS record; Chapter 29 is not cleared for prose. No manuscript or canon change made.

## 1. Current-main reconciliation

The prior REV-31 statement that rewrite Chapter 6 is the next production chapter is stale relative to the current rewrite inventory.

Current facts:

- Active manuscript remains Chapters 1–6 under `07-CHAPTERS/`.
- Rewrite draft inventory contains candidates through Chapter 28 v2.
- Chapter 28 v2 is `10-ARCHIVE/pipeline/rewrite/drafts/chapter_28_v2.md`, current Git blob `08981c3fd593988c415713bceb0638d9c24a9856`.
- Its existing review is `10-ARCHIVE/pipeline/rewrite/reviews/ch28_review_v2.md`; that review records 3,062 words, all 12 categories at 9, zero must-fixes, and a PASS for its recorded SHA-256.
- Chapter 29 has a provisional Soul Aura design and scene-plan proposal, but no Chapter 29 prose draft.
- `REWRITE_RULES.md` still says “Next chapter to draft: rewrite Ch6.” That status line conflicts with the later candidate inventory and review history. It is governance documentation; this audit does not rewrite it or silently change its authority.
- The full outline remains Draft 0.3 and explicitly not approved as a whole. The Story Book remains v0.8.2; Rules Sheet v0.7.

The current Chapter 28 candidate has 3,062 whitespace-delimited words and 158 non-empty paragraphs in a direct count. This matches the review's reported word count, but that alone does not prove byte identity. The review's SHA-256 PASS is treated as historical evidence; this run did not independently recompute that digest or rerun `style_check.py`.

## 2. Chapter 28 v2 — handoff evidence

**Candidate:** `chapter_28_v2.md`  
**Historical review:** `ch28_review_v2.md`  
**Review date recorded:** 2026-12-07

The reviewed exit state is clear:

- Ash returns from the failed pursuit of Burr.
- Burr has taken two young coats uphill.
- Hale holds four remaining young coats in the lee.
- The scout remains on the outer crack; the thinner upright remains at the watch position.
- The unnamed old she-wolf, physically limited to three good legs, has left alone after the two taken young coats.
- Ash continues upward with Hale's four; the old she-wolf's route remains separate.

The review reports that v2 cleared all listed v1 hard fails, passed its 12-category gate, and had no must-fixes. This is a prior review result, not a fresh beta or style-script run in REV-32.

**Continuity lock:** Chapter 29 must not silently change the count of four remaining young coats, move the scout or thinner upright, heal Ash's opened/crooked pad, or turn the old she-wolf's pursuit into a confirmed rescue. The two taken coats' exact location and fate remain unresolved at the Chapter 28 exit.

## 3. Chapter 29 dependency status

The current proposal files are:

- `reviews/ch29_soul_aura_design_v1.md`
- `reviews/ch29_scene_plan_proposal_v1.md`

They correctly distinguish canon, manuscript-established facts, likely inference, proposals and unknowns.

| Dependency | Evidence / status | Before prose? |
|---|---|---|
| Soul is one of seven named Aura types | Confirmed canon; capabilities undefined | No new capability may be asserted without approval |
| Old she-wolf is Grandmother Lichen | Likely inference from outline correspondence; not named in Ch28 | Yes, if named or treated as established identity |
| Lichen has Soul Aura | Outline proposal, not canon | Yes, if used |
| Lichen dies shielding Ash | Draft 0.3 outline proposal | Yes; structural authorization required |
| Thorn / attacker identities and ranks | Outline proposal; rewrite prose uses unnamed denser coats / pale ownership | Reconcile before naming or assigning ranks |
| Two taken young coats at the ledge | Unknown | Do not place them there by assumption |
| Aura transfer to Ash | Separately pending | Not required; recommended to remain absent |
| D-12 Level 7 refusal anchor | Later-arc dependency | Not required for Chapter 29 |

The local blockers are therefore structural authorization, identity reconciliation, attacker/terrain geography, and approval of any Soul shielding mechanic. Unrelated clock, full rank ladder, and seven-Aura taxonomy questions do not block this local design.

## 4. Soul Aura — additional force-accounting refinement

The existing design package compares a persistent barrier, one-impact interception, and Soul tether/transfer. Its recommended one-impact model is appropriately narrow, but one mechanics point remains underspecified: **where does the intercepted force go?** A shield that simply makes the force disappear would be an unbounded exploit.

### Options

**A. Disperse the force into the environment**
- Requires a defined sink and surface interaction.
- Risks turning the ledge, ground, or nearby structure into an unexplained energy absorber.
- Can create accidental terrain protection or collapse effects.
- Not recommended as the default.

**B. Redirect the committed impact onto the Soul user (recommended proposal)**
- One chosen target; immediate reach; one visible, committed, body-scale impact.
- The user must be aware, able to interpose, and deliberately accept the redirection.
- The strike's force is not erased: the user receives the physical impact instead of the protected target.
- The technique does not make the user invulnerable. A sufficiently forceful strike can injure or kill them through ordinary physical consequence.
- The Aura expenditure leaves the user unable to repeat the defense immediately; it does not itself cause death.
- This is impact redirection, **not Aura transfer**. Ash receives no Aura, healing, reserve, level, or new sense.

**C. Split or partially dissipate the force**
- Requires percentages, thresholds, and a definition of what happens to residual force.
- Harder to stage clearly and invites repeated-use loopholes.
- Reject for this scene.

### Recommended bounded rule (proposal only)

A trained Soul-Aura user may, at immediate contact range, redirect one consciously perceived, committed impact from one chosen nearby target onto their own body. It is a single interception, not a maintained barrier. It cannot protect a group, stop simultaneous vectors, stop sustained pressure, stabilize terrain, intercept an unseen/ranged strike, heal, resurrect, or transfer Aura. A feint may draw the intervention; a second strike remains dangerous. The user's body bears the redirected force, and acute depletion prevents an immediate repeat. Death occurs only if the physical impact is lethal—not because Soul Aura has a universal self-sacrifice or death cost.

**Why this is the strongest fit:** the force has an explicit destination, Lichen's choice is legible in physical staging, the attacker remains causally responsible, and the ability does not neutralize the rest of the encounter. It supports the proposed sacrifice without creating a general-purpose barrier system.

This refinement remains a proposal. It does not amend the Story Book or Rules Sheet.

## 5. Scene and progression implications

The existing scene-plan proposal's bridge option A remains the strongest provisional structure: Ash explicitly delegates the four young coats to Hale, confirms what the scout and thinner upright can cover, then follows the old she-wolf's pursuit. This tests trust and leadership rather than making Ash physically present everywhere.

Do not assume the two taken young coats are at the ledge. The scene plan must make their location and the old she-wolf's immediate objective legible from evidence Ash can perceive. If the outline does not settle their placement, keep it as a separately labeled structural proposal.

Chapter 29 should reward judgment and responsibility, not grant Ash an automatic advancement. Preserve the injured pad, the four under Hale, the unresolved fate of the two taken coats, and the high-place mysteries. Keep Aura transfer and D-12 separate.

## 6. Methodology retrieved and applied

**Novel Prompt Book**
- `design-power-system.md`
- `design-progression-arc.md`
- `structure-and-outline.md`
- `scene-design.md`
- `serial-chapter-planner.md`
- `draft-scene.md`
- `developmental-edit.md`
- `line-edit.md`
- `continuity-audit.md`
- `worldbuilding-consistency-audit.md`
- Storytelling Craft Engine guide

**Novel Review Prompt Book**
- `review-workflow.md`
- `reviewer-principles.md`
- `evidence-and-severity.md`
- `web-novel-review-model.md`
- `chapter-and-batch-retention-audit.md`

The dedicated character/plot, pacing, and worldbuilding specialist prompt paths attempted during this run returned 404; the ordered workflow, evidence rules, and serial chapter/batch prompt above were retrieved and applied. No measured retention or platform-readiness claim is made.

## 7. Files inspected

- `README.md`
- `02-STORY-BOOK.md` and rewrite bible copy
- `03-WORLD-AND-SETTING.md` and rewrite Rules Sheet copy
- `04-CHARACTERS.md`
- `06-FULL-OUTLINE.md`
- `07-CHAPTERS/CHAPTER-0006-new-skin.md`
- `08-CONTINUITY/CONTINUITY-LEDGER.md`
- `08-CONTINUITY/OPEN-THREADS.md`
- `08-CONTINUITY/TIMELINE.md`
- `08-CONTINUITY/CHANGELOG.md`
- `10-ARCHIVE/pipeline/decisions.md`
- `10-ARCHIVE/pipeline/rules.md`
- `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md`
- `10-ARCHIVE/pipeline/rewrite/CANON_RECONCILIATION.md`
- Rewrite draft and review inventories
- `chapter_28_v2.md`, `ch28_review_v2.md`
- `ch29_soul_aura_design_v1.md`, `ch29_scene_plan_proposal_v1.md`
- Relevant Chapter 27–28 handoff details in the review record

## 8. Run result

- **Chapter range:** rewrite Ch28 v2 handoff; Ch29 design dependency review.
- **Changes:** added this audit only; no manuscript prose changed.
- **Tests:** direct word/paragraph count; source inventory; review-record reconciliation; design edge-case analysis. No style script or fresh SHA-256 gate run.
- **Canon / Story Book / Rules Sheet / outline:** unchanged.
- **Unresolved:** Chapter 29 structural authorization; Lichen identity confirmation; attacker/band and ledge geography; Soul Aura force-destination model approval; fate/location of the two taken coats; stale next-chapter status line in REWRITE_RULES.
- **Next safe action:** Umair's explicit approval or revision of the Chapter 29 structural beats and the bounded Soul impact-redirection proposal. Then reconcile the two taken coats' location and attacker geography, produce a formal cleared scene plan, and draft. Do not draft the death or shielding scene before those decisions.
