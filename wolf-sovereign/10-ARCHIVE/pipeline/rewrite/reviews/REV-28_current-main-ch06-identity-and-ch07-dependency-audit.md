# REV-28 — Current-main Chapter 6 identity and Chapter 7 dependency audit

**Date:** 2026-12-09  
**Branch inspected:** `main`  
**Scope:** Active manuscript Ch1–6; Story Book; Rules Sheet; full outline; rewrite rules; Chapter 6 plan/candidate; Chapter 7 proposed plan; continuity ledger/open threads; rewrite manifest and hash inventory.  
**Status:** Diagnostic audit only. No canon or manuscript change.

## Executive finding

The current repository contains two materially different Chapter 6 texts:

| Artifact | Git blob SHA | Bytes | Whitespace-delimited words |
|---|---|---:|---:|
| Active manuscript `07-CHAPTERS/CHAPTER-0006-new-skin.md` | `f031ed46c8592c59bb318239ea00f5c115ff0145` | 19,782 | 3,654 |
| Archived rewrite candidate `10-ARCHIVE/pipeline/rewrite/drafts/chapter_06_v1.md` | `073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb` | 22,202 | 4,087 |

They share the same opening and much of the scene sequence, but are not byte-identical and differ in prose, including the ending. The prior REV-23/REV-27 reports' 4,087-word candidate and historical beta/editorial evidence apply to the archived file unless a separate evidence record proves otherwise. They must not be attributed automatically to the active 3,654-word manuscript file.

The active file exceeds the binding 3,000-word floor. This count is not a quality or adoption verdict.

## Source precedence and production authority

The current `REWRITE_RULES.md` says rewrite Chapter 6 is next, prose belongs in `rewrite/drafts/`, and the old-book Chapter 6 events must be carried forward. It also establishes source precedence: bible copies first, old-book chapters for established plot facts, then adopted rewrite Chapters 1–5.

The current active manuscript folder contains Chapters 1–6. The archive contains a separate Chapter 6 v1 candidate. The repository does not provide a durable promotion/adoption record in the inspected files that explains whether the active Chapter 6 is the adopted rewrite candidate, a separate production manuscript, or a manually revised derivative. This provenance must remain **Unknown**; matching openings and similar plot beats are insufficient to infer lineage.

The authoritative Story Book and Rules Sheet remain the sources for canon. The current active continuity ledger confirms Moss's death, Ash's injured forepaw, and the hum as a confirmed phenomenon with unknown mechanism. It explicitly prohibits naming the hum as an aura or level-up without approval.

## Chapter 7 dependency assessment

The archived `ch07_plan_proposal.md` is explicitly labelled **PROPOSAL / PENDING UMAIR / NOT CLEARED FOR PROSE**. It materially changes the outline's Chapter 7 purpose:

- It removes the outlined Thorn L4 frost-aura/captured-beast beat.
- It removes core-first shares and associated D-10/F-3 implications.
- It removes the tribute-list / shrine-keeper / “keepers choose” material.
- It replaces those beats with exclusion from the hunt, Ash shadowing a scouting pair, an interrupted trail investigation, his mother's silence, and moving the cache.

These are not merely scene-level rearrangements. They change what the chapter reveals and which plot promises it advances. The plan itself correctly says omitted beats are not automatically rescheduled.

**Conclusion:** Chapter 7 cannot safely be drafted from this proposal until its changed chapter purpose and omissions are explicitly authorized. Drafting from the outline as written is also blocked by unresolved dependencies: D-10 resource rules, F-3/Old Brand, M-2 keeper language/selection, OQ-05 elemental aura scope, and relevant cast/level facts. The proposal's alternate path avoids those dependencies only by changing the outline; that change is not authorized.

Unrelated open questions such as the 24-universe clock mechanic do not block this local chapter.

## Chapter 6 continuity and craft observations

- Active Chapter 6 ends with Ash following the pack and Burr while the buried scrap remains behind. This is the actual handoff for any next active-manuscript chapter.
- The archived Chapter 6 v1 adds an explicit interpretive closing sentence about the cache and winter's counting; the active text does not. Do not treat that line as active manuscript text.
- Ash's crooked forepaw remains impaired; the hum increases speed/hearing but does not erase the injury.
- The scrap is rejected by Ash's body. Its mechanism and any progression effect remain unknown under D-10/Q1.
- Burr's denser/wrong-familiar scent remains observation, not explanation.
- Hale's attention is established; the name itself remains subject to the plan's pending-name status unless separately approved in the durable decision record.
- Moss is dead. Her absence is not an open survival question.

No line edit was applied because this run's primary task was source identity and dependency control, not a fresh full editorial pass of all six active chapters.

## Methodology read and applied

From `novel-prompt-book`:
- `01-foundations/design-power-system.md`
- `02-planning/design-progression-arc.md`
- `03-drafting/serial-chapter-planner.md`
- `03-drafting/draft-scene.md`
- `04-revision/developmental-edit.md`
- `05-continuity/continuity-audit.md`

Applied the relevant constraints: no unearned ability, no invented rule, progression must carry cost and limits, scene plans must have authorized structural intent, and continuity findings must distinguish confirmed contradictions from information gaps.

The Review Prompt Book prompt-directory index was inspected. The review's evidence discipline follows the repository's ordered review model: distinguish observed text from inference, identify severity and scope, diagnose before revision, and do not claim a full beta/serial gate from word-count or superficial scans. The complete reviewer specialist prompt texts were not all fetched in this run; no claim is made that every review module was freshly executed.

## Evidence and severity

1. **High — Candidate provenance/adoption ambiguity (confirmed repository state).** Two materially different Chapter 6 texts exist; previous review evidence targets only the archived candidate. Reader-facing production risk: wrong version could be promoted or further chapters could inherit the wrong endpoint.
2. **High — Chapter 7 authorization dependency (confirmed plan label and content).** Proposed plan changes outline function and omits major beats. Drafting would silently authorize structural changes.
3. **Medium — Active Chapter 6 evidence gap.** The active 3,654-word chapter has not been shown by the inspected records to have the same beta/editorial review as the archived 4,087-word candidate.
4. **No finding — D-10/Q1 mechanics.** They remain unresolved by design; this audit does not infer answers.

## Changes made

- Added this audit only.
- Updated the project changelog with the exact source paths, measurements, findings, and next safe action.
- No manuscript, Story Book, Rules Sheet, outline, plan, canon decision, character record, or continuity fact was changed.
- No style script, SHA-256 digest comparison, beta review, or full serial gate is claimed.

## Next safe action

1. Resolve the provenance/adoption status of active Chapter 6 versus archived rewrite Chapter 6 v1. If the active file is the production text, commission/re-run the applicable checks against that exact blob; do not borrow the archived candidate's PASS.
2. Obtain explicit authorization for the Chapter 7 structural alternative **or** complete the required worldbuilding/outline decisions for the outline-faithful Chapter 7.
3. Only then produce a cleared scene plan and draft scene by scene, preserving the ≥3,000-word floor and the current Chapter 6 endpoint.
