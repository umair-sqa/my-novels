# Wolf Sovereign: decisions

Rebuilt 2026-11-11 by novel-setup (rerun with `--force` on the synced sources). The previous version was built from Ch1–5
only, before the 2026-11-09 sync. **Canon is frozen** (rules_sheet R-42, and its addenda): only Umair's explicit approval
makes anything canon. A `DEFAULT` below is a drafting choice so that the pipeline can run. It is never canon and stays open
for the author.

Status words:
- **APPROVED**: Umair approved it (source cited).
- **ANSWERED**: the synced files settle a setup question of fact (source cited).
- **DEFAULT**: open, with a drafting default (author authorized drafting on defaults 2026-11-11; open for author review).
- **PENDING UMAIR**: open lore. Prose keeps it off the page.

## Source order (what is current)
1. Bible: `story-book/story_book.md` (v0.8.2) and `story-book/rules_sheet.md` (v0.7 + R-41/R-42). Both are identical to the
   `worldbuilding/wolfgod/` copies. Only lines tagged CANON or DIRECTION bind. PROPOSAL lines are never printed as fact.
   Supporting: `worldbuilding/wolfgod/open_questions.md`, `rank_mechanics.md`, `rank_capability_table.md`, `foreshadowing.md`,
   `CHANGELOG.md`.
2. Decisions: this file, which carries the Grok-era IDs unchanged.
3. Plans: `_pipeline/plans/ch07–09_plan.md` (DEFAULT, 2026-11-11), then `plans/ch07_plan_proposal.md`, then
   `outlines/book1_outline_v3.md` (Draft 0.3: "Not approved as a whole", header line 2).
4. Chapters: `chapters/` Ch1–6. Their hashes match `reviews/approvals/wolfgod_approvals.md` and `MANIFEST.md`, and all six are
   live per the 7 Nov progress export. **Published prose governs continuity** (ch03_plan_check F-6).
5. `_pipeline/continuity.md` summarises 1–4.

## Author decisions, 2026-11-11 (this session, via a question in Claude Code)
| ID | Question | Decision | Date | Chapters affected |
|---|---|---|---|---|
| AD-1 | The setup is stale and unconfirmed, and the writer refuses to draft. How should this be handled? | **APPROVED: "Refresh and draft".** Rerun setup on the synced sources, write the Ch7–9 plans and draft on defaults. Every default is listed, and nothing is promoted. | 2026-11-11 | 7–9 |
| AD-2 | How far does each chapter go through the gate? | **APPROVED: "Full gate".** Writer, then editor, then revision, then beta reader (at most two editor rounds). | 2026-11-11 | 7–9 |
| AD-3 | Direction for Ch7–9 (Outline v3's aura-elk, cores, frost aura, tribute list, keepers and named adults are all PENDING UMAIR). | Author: "you decide". **Claude chose HYBRID** (see HY-1 to HY-4). The author may overrule this. | 2026-11-11 | 7–9 |

### The HYBRID direction (AD-3), all DEFAULT
| ID | Default | Why | Chapters |
|---|---|---|---|
| HY-1 | Ch7 follows `plans/ch07_plan_proposal.md`: a "long hunt" is announced and Ash is put with the stayers. Outline Ch7 beats 2–6 are dropped, as the proposal's DIR-1 to DIR-4 say. | The proposal was built to hold every M-1/S-1/S-2 limit. Its residual choices A–D: **A** = approve the changed purpose; **B** = frost stays excluded; **C** = "the long hunt", never "Great Hunt"; **D** = not taken. | 7 |
| HY-2 | Ch8–9 keep Outline v3's plot events (Ash at the edge of the hunt; an elk breaks into a marsh; Ash holds its hind leg and goes for the tendon; he is thrown; Burr takes the kill; Ash eats before his turn and is caught and marked; life as the marked one; the mountain's weight and Ash not bowing; Burr defends him and then turns). These are translated into Ch5–6's treatment: everything felt in the body, nothing named. | Keeps the book's spine and the L2→L3 ledger step (outline level-up ledger) without committing new lore. | 8, 9 |
| HY-3 | On the page, never: core, aura, tribute, keepers/shrine-keepers, Great Hunt, levels, ordinals, Sovereign, Warden, Peak. Adults stay unnamed (no Thorn, Old Brand, Sedge); the mother is "his mother". Ash, Burr, Moss (memory only) and Hale may appear. | 11:06 rule (writing_guidelines_v1.md:49, logged in CHANGELOG v0.8.2 23:18): prose asserts no unresolved lore. ch05_plan_check F5-1. | 7–9 |
| HY-4 | M-1, S-1 and S-2 (ch06_plan_check), Ch5's M-1 (no death or injury pays for a change), and the F6 rulings all stay in force. | Same guardrails as the last passed chapter. | 7–9 |

## Setup questions (SQ-NN, IDs kept stable from the 2026-11-09 setup)
| ID | Question | Decision | Date | Chapters affected |
|---|---|---|---|---|
| SQ-00 | Rerun setup with `--force` now that the 2026-11-09 sync has landed? | **APPROVED** (AD-1). Done 2026-11-11; the old config is kept as `config.prev.json`. | 2026-11-11 | all |
| SQ-01 | Use `bible_skeleton.md` as the stand-in bible? | **ANSWERED**: no longer needed. The story book and rules sheet are in `story-book/`. `bible_skeleton.md` is retired (kept only for its Ch1–5 quotes) and is no longer in `config.paths.bible`. | 2026-11-11 | all |
| SQ-02 | Add Ch6 "New Skin" to `chapters/`? | **ANSWERED**: `chapters/ch_0006_chapter-6-new-skin.md`, sha256 `fcdddf02…4635f`, live 5 Nov (MANIFEST.md). | 2026-11-11 | 6, 7+ |
| SQ-03 | Export Outline v3? | **ANSWERED**: `outlines/book1_outline_v3.md` (Draft 0.3, not approved as a whole). | 2026-11-11 | 7+ |
| SQ-04 | Is the Ch7 plan proposal approved? | It is a PROPOSAL, PENDING UMAIR (`notes/status-from-grok-bot.md`). **DEFAULT**: adopted as the basis of `_pipeline/plans/ch07_plan.md` (HY-1). | 2026-11-11 | 7 |
| SQ-05 | The Ch7 hold's lore questions: answered? | **ANSWERED** (they are the proposal's residual choices A–D). **DEFAULT** answers in HY-1. | 2026-11-11 | 7 |
| SQ-06 | Do remote approval IDs carry over? | **ANSWERED**: yes. `reviews/approvals/wolfgod_approvals.md` and every plan check are now here. IDs are kept as they are (D-#, OQ-#, R-#, M-#, S-#, F-#, F5-#, F6-#, C4-#, NF-#, N-4, DIR-#, RQ-#, DEF-#). | 2026-11-11 | all |
| SQ-07 | Import the progress report? | **ANSWERED**: it is in `exports/` (read-only). Not needed for drafting. | 2026-11-11 | — |
| SQ-08 | Are `chapters/` Ch1–6 exactly the published texts? | **ANSWERED**: their hashes match the approvals ledger and MANIFEST.md. Inkstone's word counts differ slightly (Ch5: 3,298 vs 3,314 in the file) because of how it counts words; the publisher paste check was OK. | 2026-11-11 | 1–6 |
| SQ-09 | The writer proposes a plan and stops for approval? | **APPROVED** variant (AD-1): plans are written as DEFAULT in `_pipeline/plans/` and drafting goes ahead without a separate approval. | 2026-11-11 | 7–9 |
| SQ-10 | Length? | **ANSWERED**: rules_sheet R-17 [DIRECTION] says chapters are at least 3,000 words. min_words 3,000, target 3,300 (the Grok-era plan target). | 2026-11-11 | 7+ |
| SQ-11 | "the way" limit? | **DEFAULT**: 1.0 per 1k. Ch4–6 run 0.90, 0.60 and 0.27, and the Grok-era target was "few". | 2026-11-11 | 7+ |
| SQ-12 | "looked at" limit? | **DEFAULT**: 2.5 per 1k. Ch4–6 run 2.39, 1.81 and 2.47, and no Grok review ever flagged it. Treat it as a ceiling, not a target. | 2026-11-11 | 7+ |
| SQ-13 | No em dashes? | **ANSWERED**: 0 (style targets in ch05_plan and ch06_plan: "No em dashes"). | 2026-11-11 | 7+ |
| SQ-14 | Curly quotes only; no semicolons or exclamation marks? | Curly quotes **ANSWERED** (ch06_plan style targets). No semicolons or exclamation marks: **DEFAULT** warn (Ch1–6 have none). | 2026-11-11 | 7+ |
| SQ-15 | Refrain caps? | **DEFAULT**: keep them ("for a long time" 3, "no word/name for" 3, "could not read/tell" 2 per chapter). | 2026-11-11 | 7+ |
| SQ-16 | Adults unnamed? Did Ch6 name anyone? | **ANSWERED**: adults are unnamed (ch05_plan_check F5-1; ch06_plan guardrails). Ch6 printed one new name, **Hale**, a young she-wolf near Ash's age (PROPOSAL name, PENDING UMAIR; F6-3). | 2026-11-11 | 6+ |
| SQ-17 | Pronouns? | **ANSWERED** as the F-4 style rule (ch03_plan_check): a wolf known only by voice or scent is "it"; a wolf he has seen is he/she from its first seen appearance; never switch within a scene. The rough voice and the thin voice are still "it" in Ch6. | 2026-11-11 | all |
| SQ-18 | Human units ("every inch", "a week old", "an hour before")? | **DEFAULT**: slips. Don't repeat them; C5 warns. | 2026-11-11 | 7+ |
| SQ-19 | Do humans exist? | **DEFAULT**: no humans on the page in book 1. D-1 A (wolf born in-world) and D-8 B (one rival sapient species, the Crag-kin placeholder) are both PENDING, and the crags stay a place-word only (F6-2). | 2026-11-11 | all |
| SQ-20 | Who leads? | F-3 is PENDING UMAIR. **DEFAULT** (ch03_plan_check F-3 recommendation A, for planning only): the rough voice acts with authority and is never labelled. The young wolf's rise is shown, never named (N-4/NF-6 PENDING). If F-3 A is picked, the wolf who marks Ash in Ch8 is the rough voice (ch04_notes item 5). | 2026-11-11 | 3–9 |
| SQ-21 | Was the young wolf away during the giving? | **DEFAULT** yes, away on patrol (ch03_plan_check F-3: "fits Thorn being away on patrol"). | 2026-11-11 | 2, 3 |
| SQ-22 | Had the first snow fallen by the end of Ch5? | **ANSWERED** by Ch6: snow lies on the winter grounds ("the night's new snow"), so the "before the snow" deadlines have passed. | 2026-11-11 | 5–9 |
| SQ-23 | The mountain's weight and the young wolf's: the same force? | **ANSWERED**: keep them an unexplained pair (ch03_plan_check F-5; M-5 PENDING; R-32). | 2026-11-11 | 2, 3, 9 |
| SQ-24 | Is Burr's change, and Ash's heat, the "new skin"? | **ANSWERED** for the ledger: Burr L2 Ch4, Ash L2 Ch5, Burr L3 seed Ch6 (outline level-up ledger, PROPOSAL). **On the page it is never named** (ch05_plan F5-2). | 2026-11-11 | 1, 4–9 |
| SQ-25 | Does "the god" stay unexplained? | **ANSWERED**: yes. D-23 is PENDING, and R-32 holds back every mystery. "God" appears only in elders' speech (Ch1). | 2026-11-11 | 1, 7+ |
| SQ-26 | Sides of the torn ear, the bad forepaw and the young wolf's wound? | **DEFAULT**: never name a side (no source fixes one). | 2026-11-11 | all |
| SQ-27 | Is Ash's paw injury permanent? | **ANSWERED**: yes. Outline ledger: "front paw heals crooked (permanent limp in the cold)"; Ch5: "always ache like that, in the cold". | 2026-11-11 | 5+ |
| SQ-28 | Is any adult kin to the cubs? | **DEFAULT**: the father is never mentioned, and no adult other than his mother is kin. | 2026-11-11 | all |
| SQ-29 | The Ch1 carry order: intended or a slip? | **DEFAULT**: intended (newborn confusion). Ch1 v2 passed editor and beta; no action. | 2026-11-11 | 1 |
| SQ-30 | Pack size? Is the young nervous one still there? | **DEFAULT**: unnumbered. Named markers in Ch5–6: the rough voice, the thin voice, the young wolf, the white-patched male, the gray-muzzled she-wolf, his mother, "the others", and "the young ones" (Hale among them). The young nervous one is off-page since Ch3; keep it there unless a beat needs it. | 2026-11-11 | 2–9 |

## Approved Grok-era decisions (Umair; cite the story book and rules sheet)
| ID | Question | Decision | Date | Chapters affected |
|---|---|---|---|---|
| D-15 to D-20 | Rank ladder | **APPROVED** ("Approve all", idea_log.md:65): ranks replace the god tiers above L9; L1–9 sit below Planetary; the Void/Void Walker split; the Author is the only Omegaverse class; "god" becomes **Sovereign** in the files. Off the page in book 1. | 2026-10-31 | off-page |
| D-21 | The Warden | **APPROVED A**: a true Planetary that nobody recognises (idea_log.md:73). Off the page. | 2026-10-31 | off-page |
| D-22 | Ash's birth pack | **APPROVED A**: a small tribute-paying pack (idea_log.md:73). The word "tribute" stays off the page; the giving of meat is on the page (Ch2). | 2026-10-31 | all |
| Moon-Walker | Myth name for Planetary | **APPROVED** (idea_log.md:72). Not yet on the page (outline open item 16). | 2026-10-31 | later |
| R-17 | Chapter length | **DIRECTION**: at least 3,000 words. | 2026-10-23 | all |
| R-23, R-24 | Clock halves; 24-hour clock | **CANON** (Umair chat, CHANGELOG v0.2/v0.3). Kept off the page (D-4 D). | 2026-10 | off-page |
| R-33 to R-36 | Guidelines v1 | **DIRECTION** (approved 2026-10-31): every promotion is seeded earlier and costs something; opposition has its own agenda off-page; original work only; paragraph and combat rules. | 2026-10-31 | all |
| R-42 | Canon freeze | **CANON**: nothing becomes canon without Umair's explicit approval, "not by repetition, inclusion, or accident". | 2026-10-31 | all |
| 11:06 rule | Prose and lore | **DIRECTION** (Umair 11:06 PM, confirmed 11:14 PM; writing_guidelines_v1.md:49, CHANGELOG v0.8.2 23:18): prose asserts no unresolved lore. | 2026-10-31 | all |
| Moss | Sister's name | Approvals ledger 2026-11-05: "Moss name CONFIRMED CANON (Umair via Manager)". The World Builder logs it as RELAYED-UNVERIFIED (no idea_log entry; ch06_plan_check). Treat it as printed and fixed; the rename risk is low. | 2026-11-05 | 4–6 |
| DEF-1 | "A pack elder's pocket notes" | **DEFERRED** (open_questions.md). Don't draft it. | 2026-10-31 | — |

## Still pending (PENDING UMAIR; prose keeps each one off the page)
| ID | Question | Placeholder (outline / story book) | Chapters affected |
|---|---|---|---|
| D-1 to D-14 | Origin, start, clock, power resource (D-10), species (D-8), the Sovereign's stance (D-6), felt levels (D-7), ordinals (D-14)… | The placeholders in outline v3 §Placeholder decisions. On the page: felt only (D-7 A), no ordinals (D-14 B), the crags as a place-word (D-8), no resource rule (D-10). | all |
| D-23 | Folk word "the god" | Kept in elders' speech only. | all |
| OQ-04, OQ-05, OQ-08, D-12, D-13 | L7 choice, aura meanings, humanoid form, refusal mechanism, envoys | Not before Arc 2–3. | later |
| M-1 to M-5 | Mysteries | Held back (R-32). M-2 (the tribute takes promising young) and M-5 (Ash doesn't bow) are seeds only. | 7–9 |
| F-3 | Is the rough voice the leader ("Old Brand")? | Recommendation A for planning (SQ-20). | 3–12 |
| N-4 / NF-6 | The rough voice vs the young wolf | Shown, not labelled. | 3–9 |
| Names | Burr, Ash and Hale are PROPOSAL names (a find-and-replace if renamed); Moss, see above. | — | 4+ |
| F5-10 | Ash hides the hum and lets the limp show | A continuing PROPOSAL character choice. | 5+ |
| F6-7 to F6-10 | Hale's split ear and matching pace; Burr's "like cold water"; the wrong-sweet trail ↔ carcass link; covering the fork | PROPOSAL (ch06_notes). | 6+ |
| RQ-1 to RQ-32 | Rank mechanics | HOLD; off the page. | off-page |
| Q1 | How a step works | PENDING; a step sits beside a trial and a cost and is never caused by them in narration (ch05_plan_check M-1). | 5, 8 |

## Plan defaults for Ch7–9
Each plan lists its own defaults under "Defaults (not yet approved)". They are DEFAULT in the sense above, and their new-lore
items are logged in `lore_log.md` (L-001 onward).
