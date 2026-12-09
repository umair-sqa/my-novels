# REV-29 — Chapter 7 dependency decision package

**Date:** 2026-12-09  
**Branch:** main  
**Scope:** Current Story Book, Rules Sheet, full outline v3, rewrite rules, Chapter 6 plan/candidate/review/gate ledger, Chapter 7 proposal, continuity ledger/open threads, and applicable writing/review prompt modules.  
**Status:** Decision package only. No canon or outline authorization inferred.

## Executive result

The binding rewrite rules still designate rewrite Chapter 6 as the next rewrite chapter and require it to carry old-book Chapter 6 material. The archive contains `chapter_06_v1.md`, its plan, notes, review, editorial review, and a gate-ledger PASS with a recorded SHA-256. The active manuscript Chapter 6 is a distinct file and is not the rewrite candidate. The two tracks must not be conflated.

The rewrite Chapter 6 candidate's gate ledger records PASS, 12 categories at 9, zero must-fixes, and SHA-256 `ca25e87e93133c3d0abffa1afd60e97865841d81464e096058312f92966e056a`. This run did not independently recompute that digest, so this is a verified repository record, not a fresh cryptographic verification. No promotion/adoption record was found.

Chapter 7 remains blocked from prose. Its proposal changes the outline's chapter purpose and omits major beats. The outline-faithful version, meanwhile, relies on unresolved mechanics and institutional lore. The useful next step is to resolve the dependency package without promoting any proposal into canon.

## Source and authority findings

1. **Confirmed source rule:** `REWRITE_RULES.md` gives precedence to rewrite bible copies, old-book chapters for established plot facts, then adopted rewrite Chapters 1–5. It says draft prose under `rewrite/drafts/`, and explicitly names rewrite Ch6 as next.
2. **Confirmed candidate evidence:** the gate ledger has a Ch6 v1 PASS entry. The candidate file is 22,202 bytes in the current listing. Its prior PASS belongs to that archived candidate only.
3. **Unknown provenance:** active `07-CHAPTERS/CHAPTER-0006-new-skin.md` is not byte-identical to the archive candidate; no durable adoption record explains its relationship. Do not transfer reviews between them.
4. **Confirmed plan status:** `ch07_plan_proposal.md` says PROPOSAL / PENDING UMAIR / NOT CLEARED FOR PROSE.
5. **Canon freeze:** the Story Book and Rules Sheet remain authoritative. OPEN-THREADS marks D-10 unresolved; M-2 remains a proposed mystery answer; F-3/Old Brand remains held. Outline wording that uses D-10 A is not itself an author approval.

## Chapter 7 route comparison

### Route A — approve the alternate proposal

**What it does:** makes the chapter about the coming long hunt, Ash's exclusion, his decision to shadow scouts, the wrong-sweet trail, Hale's scrutiny, his mother's silence, and moving the cache.

**Strengths:** keeps Ash's immediate survival problem central; avoids explaining aura-resource mechanics prematurely; lets the wrong trail and social exclusion interact; uses his injured paw and hidden hum as constraints.

**Costs:** removes the outline's Thorn L4 frost-aura/captured-beast demonstration, core-first shares, tribute-list beat, and keeper/selection beat from Chapter 7. Those are not automatically rescheduled. It materially changes the chapter's function and progression setup.

**Verdict:** strongest immediate character chapter, but only if Umair explicitly authorizes the changed purpose and the omissions/deferrals.

### Route B — retain the outline's original purpose

**What it does:** keeps Thorn's L4 frost-aura demonstration, captured aura-elk, core-first shares, tribute/keeper material, and the value of the coming Great Hunt.

**Strengths:** preserves the existing progression ledger and the causal setup for Chapter 8's L2→L3 trial; demonstrates the local power hierarchy through action; gives the hunt a concrete economic and political value.

**Costs:** requires bounded decisions about what an aura-bearing beast/core is, what eating it can and cannot do, who controls distribution, and what the shrine-keepers actually know or do. Without those decisions, the chapter risks stating provisional mechanics as facts.

**Verdict:** preserves outline intent, but requires a decision package for D-10 and carefully limited handling of F-3/M-2 before prose.

### Recommendation

Prefer Route B for structural fidelity, but do not draft until its narrow dependencies are resolved. Route A is a viable alternative if the author prefers the more intimate exclusion story and explicitly approves the structural trade. Do not blend the two: a hybrid that quietly keeps Thorn/core/keepers while retaining the proposal's new purpose would create a third, unauthorized outline.

## Dependency design package — recommendations only

### D-10 — power resource (still PENDING UMAIR)

**Option 1: aura-bearing prey as a catalyst (recommended).** A beast may accumulate a finite, localized reserve associated with its life and aura. A prepared portion can support a climber's trial, but it does not award a level automatically. The being must still survive, adapt, and demonstrate mastery. The resource can be dangerous when the consumer's body is not ready; rejection, fever, or injury are possible consequences, not proof of a universal rule until approved. A core is a concentrated portion only if the world bible confirms that anatomy; otherwise use neutral wording such as “the elders' portion.”

- Capability: supplies a bounded aid during a genuine trial.
- Limit: cannot replace the trial, skip a level, heal every injury, or guarantee advancement.
- Cost: scarcity creates rationing, status, theft risk, and bodily risk.
- Failure modes: underprepared consumer rejects it; portion is degraded or insufficient; consumption without a meaningful trial yields no advancement.
- Edge cases: different species/levels may tolerate different amounts; no universal dosage should be stated before the system is approved.
- Plot effect: supports the outline's Ch7 value demonstration and Ch8 theft/consequence while preserving R-25 (resources speed, never replace, levelling).

**Option 2: places of power.** Resource is environmental, controlled by sites and access. This better supports travel and institutions, but it does not fit the existing Ch6 carcass/scrap seed and would require larger outline changes.

**Option 3: no external resource.** Advancement is entirely earned through experience and will. This is thematically clean but makes the existing carcass, core-first shares, and Ch8/Ch10 resource beats misleading or redundant.

**Recommendation:** Option 1 is the least disruptive fit to the current outline and existing seeds. Keep all anatomy, transfer, and precise mechanics provisional pending approval.

### F-3 / Old Brand — mark and consequence (PENDING / HOLD)

Separate three possible functions:
1. a visible social mark applied by the pack after the theft;
2. a ritual/legal mark tied to tribute authority;
3. a supernatural mark that can be sensed or tracked.

These have very different downstream consequences. The current chapter sequence only requires the consequence “marked by Old Brand” in the progression ledger. It does not require a supernatural tracking power.

**Recommendation:** if the outline needs only social consequence, make Old Brand's mark an ordinary, observable sign of punishment/claim, with no hidden tracking, aura, or binding function. This preserves the theft consequence and avoids adding an unapproved ability. If the mark must be supernatural, that is a separate system decision and should not be implied in Ch7.

### M-2 / shrine-keepers — mystery held

The Story Book's proposed answer is an old tribute compact that sends promising young wolves to the Peak, where their aura feeds its stillness. This is explicitly PROPOSAL / PENDING UMAIR, not fact.

Possible page treatments:
- **Institutional ambiguity (recommended):** show keepers collecting tribute and exercising social authority; show characters disagreeing about whether they choose, serve, or merely enforce. Do not explain the hidden compact.
- **Explicit selection mechanism:** would resolve part of M-2 and requires author approval; do not use now.
- **Purely ceremonial keepers:** reduces institutional threat and conflicts with the current mystery architecture.

**Recommendation:** Route B can show the keepers' public behavior and the pack's response, but cannot state who chooses cubs, why they are taken, or what the Peak consumes.

## Chapter 7 scene dependencies

| Beat | Required state | Safe handling |
|---|---|---|
| Thorn demonstrates L4 frost ability | OQ-05 aura meaning; Thorn's established level/ability | Do not invent frost mechanics. Use only a reviewed, already-established source. |
| Captured aura-beast | D-10 resource definition | Needs approval before it is described as a resource. |
| Core-first shares | D-10 and anatomy/portion rule | Needs approval; otherwise not outline-faithful. |
| Tribute list | institutional practice / D-6 | Can show an established collection only if old-book evidence supports it; do not add cub selection. |
| Shrine-keeper attention | M-2 held; F-3 held | Show observable conduct, not hidden motive or answer. |
| Great Hunt setup | outline event | Can be named only if the term is already established in source text; otherwise retain neutral “hunt” until verified. |

## Writing/review workflow applied

Writing modules read and applied: power-system design; progression-arc design; structure and outline; scene design; serial-chapter planning; scene drafting; developmental edit; line edit; worldbuilding consistency audit; continuity audit; storytelling quality/character-through-action principles.

Review modules/guides read and applied: ordered review workflow; reviewer principles; evidence and severity; web-novel review model; chapter/batch serial review prompt.

The workflow was applied in order: intake/source authority; plot and character dependency; pacing/function comparison; world/system constraints; no line edit because no authorized prose revision exists; serial chapter value and promise/payoff assessed as hypotheses, not measured retention.

## Findings and severity

1. **High / Confirmed:** Ch6 provenance/adoption ambiguity across active manuscript and rewrite archive. Do not promote or transfer review evidence across files.
2. **High / Confirmed:** Ch7 proposal is explicitly not cleared for prose and changes chapter purpose/omissions.
3. **High / Confirmed:** D-10 remains open while the outline's progression ledger references D-10 A as if selected. This is a source-state inconsistency, not proof of approval.
4. **Medium / Intentional-verify:** M-2 and F-3 can be held without blocking all local character work, but the outline-faithful Ch7 beats that depend on them must remain bounded.
5. **No finding:** D-4 clock mechanics and unrelated universe-scale lore do not block this local chapter.

## Exact files reviewed

- `02-STORY-BOOK.md`
- `03-WORLD-AND-SETTING.md`
- `06-FULL-OUTLINE.md`
- `08-CONTINUITY/CONTINUITY-LEDGER.md`
- `08-CONTINUITY/OPEN-THREADS.md`
- `08-CONTINUITY/TIMELINE.md`
- `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md`
- `10-ARCHIVE/pipeline/rewrite/CANON_RECONCILIATION.md`
- `10-ARCHIVE/pipeline/rewrite/bible/plans/ch06_plan.md`
- `10-ARCHIVE/pipeline/rewrite/bible/plans/ch07_plan_proposal.md`
- `10-ARCHIVE/pipeline/rewrite/drafts/chapter_06_v1.md` and notes
- `10-ARCHIVE/pipeline/rewrite/reviews/chapter_06_v1_review.md`
- `10-ARCHIVE/pipeline/rewrite/reviews/chapter_06_v1_editorial_review.md`
- `10-ARCHIVE/pipeline/rewrite/reviews/gate_ledger.md`
- `10-ARCHIVE/pipeline/rewrite/reviews/REV-28_current-main-ch06-identity-and-ch07-dependency-audit.md`

## Changes and checks

- No manuscript, Story Book, Rules Sheet, outline, plan, canon decision, or continuity fact changed.
- This report is a proposal/decision package only.
- No fresh SHA-256 digest, style script, beta gate, or full serial readiness verdict is claimed.
- No chapter prose was drafted because Ch7 has no authorized plan.

## Next safe action

1. Resolve the source/adoption status of rewrite Ch6 v1 without conflating it with active `07-CHAPTERS/CHAPTER-0006-new-skin.md`.
2. Approve Route B or Route A for Chapter 7.
3. If Route B, explicitly decide D-10 and the minimum required public behavior for F-3/M-2; keep the M-2 answer itself held.
4. Build a cleared Ch7 plan, then draft scene-by-scene and run the ordered review gates.
