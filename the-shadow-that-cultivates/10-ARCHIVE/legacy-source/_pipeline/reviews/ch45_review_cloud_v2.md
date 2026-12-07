# Chapter 45, independent cloud editorial and continuity review (draft v2)
File: `_pipeline/drafts/chapter_45_v2.md` · Expected SHA-256: `8d304317da550e62a027b069c43d6dac46db8f76d2c2eb2fbf64456fc6f29174` · Actual SHA-256: `8d304317da550e62a027b069c43d6dac46db8f76d2c2eb2fbf64456fc6f29174` · Words: 3310 · Reviewed: 2026-12-07
not cold: same rubric, hard-fail list, and lore limits as `ch45_review_cloud_v1.md`. Sources: promoted chapters 1–23; highest passed drafts through Ch44 (Ch41 v2, Ch42 v3, Ch43 v1, Ch44 v2); `ch45_review_cloud_v1.md`; `ch45_writer_v2.md` as claims only; `lore_log.md` L-114–L-140 proposed; D-24; bundle `s2-a3_ch43-49.md` Ch45. Draft bytes left unchanged. v1 file left untouched.

Note on path: this scored cloud gate is `ch45_review_cloud_v2.md` so v1’s review can sit beside it.

## Story so far (what the reader knew)
Same handoff as the v1 gate. Ch44 ends at dusk on the ash, robe across his back, fever still in him, full due unnamed, cord still 20, token, iron twist, three leaves. v1 of this chapter FAILED on copied seven-word runs (including split mode), duplicated beats, and a closing line that named the dusk. This read is of the v2 rewrite of those exact fails.

## Mechanical checks
| Check | Result |
|---|---|
| Expected SHA-256 | `8d304317da550e62a027b069c43d6dac46db8f76d2c2eb2fbf64456fc6f29174` |
| Actual SHA-256 | `8d304317da550e62a027b069c43d6dac46db8f76d2c2eb2fbf64456fc6f29174` (match) |
| Words | 3310 (style_check; inside the 3000–3400 band) |
| Em dash (U+2014) | **0** |
| En dash (U+2013) | **0** |
| Straight quotes | **0** |
| Phone-friendly paragraphs | 166 paragraphs; longest is L323 at 62 words; none over 70. One five-fragment block (L251, 11 words) is the kept morning shorthand. Extra blank scene breaks from v1 are gone. |
| `style_check.py` | **PASS** (fails: []; one warn, reviewed below; rates: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0) |
| Seven-word runs, four modes | **0 / 0 / 0 / 0.** Reviewer default, apostrophes kept, apostrophes stripped, apostrophe as its own token. Corpus: promoted Ch1–23 and the highest passed draft of each of Ch24–Ch44. No split-mode window. |

## v1 hard-fail verification
All 30 v1 must-fixes are in this file as the review’s replacement sentences, or as the deletion the review asked for. Old strings (`Due by tomorrow`, `shiny scar on the right palm`, `slow in, down low`, `No board named it`, `Fourth side open`, `Names outward`, `joined at the heels`, `He could choose where he stopped holding`, `kept enough of the minute`, `Called by name, once`, `no reason to believe`, and the Ch43 leaf) are absent.

| # | v1 fail | v2 | Verdict |
|---|---|---|---|
| 1 | L269 named the dusk | L327 “The tether still asked inside two days. He still had not named the dusk.” L43 also leaves it unnamed | **Fixed** |
| 2 | Scar / “Healed enough. Protected” | L13, L87 | **Fixed** |
| 3 | “I left the line off every page I have.” | L25 “That floor line is off my pages.” | **Fixed** |
| 4 | Thumb on the token’s cloth | L33 | **Fixed** |
| 5 | “the other way, south, toward the ruins” | L39 | **Fixed** |
| 6 | Tether sentence shared with Ch44 | L43 | **Fixed** |
| 7 | Junior’s longer stride falling back | L49 | **Fixed** |
| 8 | Eighteen-word track sentence | L55 | **Fixed** |
| 9 | Ruin card | L67 | **Fixed** |
| 10 | Ruin reprise | Deleted. L75 does not repeat the card | **Fixed** |
| 11 | Split-mode slant | L85 | **Fixed** |
| 12 | Chalk “slow in, down low, held, let go” | L91, L323 | **Fixed** |
| 13 | Lantern at the belt / twist against the ribs | L95 | **Fixed** |
| 14 | Daybook on his knee | L99 | **Fixed** |
| 15 | “The junior’s brush stopped.” | L103 | **Fixed** |
| 16 | Ch43 letter, both readings | L111–113 and L277–279, same new wording | **Fixed** |
| 17 | “Names outward. Bodies he could hear only when” | L119 | **Fixed** |
| 18 | Ch42 hold sentence and “finger’s width toward” | L129–131 | **Fixed** |
| 19 | Ch42 flare count and spike sentence | L137, L141 | **Fixed** |
| 20 | “The junior’s mouth went gray.” | L149 | **Fixed** |
| 21 | “The chalk breath went through him without being asked aloud.” | L165 | **Fixed** |
| 22 | Twenty-two-word Ch43 road sentence | L181 | **Fixed** |
| 23 | Ch28 choice line | L183 | **Fixed** |
| 24 | Ch28 cost and Ch44 “kept enough of the minute” | L195–197 | **Fixed** |
| 25 | “with the daybook on his knee and” | L211 | **Fixed** |
| 26 | Ch30 thirteen-word tail | L213, L221. L251 short line kept, under seven words | **Fixed** |
| 27 | “held when he asked it to. Healed enough.” | L237 | **Fixed** |
| 28 | Knot-thumb ritual shared with Ch44 | L241 | **Fixed** |
| 29 | “The left arm hung and was not asked.” | L317 | **Fixed** |
| 30 | “yard had no reason to believe in them” | L321 | **Fixed** |

Block splits (the leaf, the write-up, the voice-loss paragraph, the long walk) did not create a new pivot, a new seven-word run, or a new contradiction. Night and morning use the same leaf, so the voice can still leave.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | L3–11 robe, grit, southward heat, “While the riders are south”: Ch44’s collapse becomes a choice. |
| 2 | Atmosphere | 8→**9** | L41–53 thorn, fever tilt, noon bill still in the blood. L55 and L67 are a night track and a soot-marked stair, not Ch42’s daylight card. |
| 3 | Prose quality | 5→**9** | Copied runs are gone. Curly quotes, style_check PASS, em dash 0, no named pivot. The new sentences stay concrete (“A road, a hand long.” L175; “It left whole.” L195). |
| 4 | Suspense | 8→**9** | L159–169 the catch sticks and will not lift. L183–189 he quits the hold at the pin and the light dies. The cost is no longer Ch28’s paragraph. |
| 5 | Mystery and foreshadowing | 8→**9** | L43 and L327 leave the dusk unnamed. L199–221 the blank hour. L271 “Her voice was gone.” L313–315 the stain waits for white light. |
| 6 | Character introduction | 9 | L17–19 the junior’s case; L169 “I can’t” breaks the label voice once; L283–285 he learns her from the hand once the sound is gone. |
| 7 | Emotional investment | 8→**9** | L111–113 and L277–279 are the same words. Morning, the cadence is missing and Mei no longer sits in the mouth (L283). The loss is the voice, not a second photocopy. |
| 8 | Worldbuilding clarity | 8→**9** | Half a day, side track, refused rings (L81), prints south opposite the older cuts (L39). The tether is inside two days and the dusk is still unnamed (L43, L231, L327). |
| 9 | Magic or power-system clarity | 8→**9** | L53 noon bill remains; the ash quieted the lean and left the sun’s work. L181 sight stops at the outer rim; past it the cold is only a feeling. Light holds, then dies (L189). Cost on the page: the minute, the bite, the voice, the stain, the junior drained. |
| 10 | Action readability | 8→**9** | L93–169 seats, counts, stiff catch, and pin read in order. The count is no longer Ch42’s flare count. |
| 11 | Pacing | 6→**9** | The walk is a fresh night bridge into one test. The letter is heard, then heard again without the voice. Splits keep the blocks short. |
| 12 | Chapter ending | 8→**9** | L327 the dusk stays unnamed. L331 the two lines and the iron weigh both. No reaction line after. Shape: document. |

## Left-arm warning
style_check warns on L87: “He shifted the grip and kept the left arm out of the haul.” The sentence before it is “Cold bit the scar across his right palm.” The grip is that palm. The left arm is named only to stay out of the haul. Same false positive as v1. Confirmed: not a fail. L13, L237, and L317 keep the left arm covered, asked only to hold, or unloaded.

## L-114–L-140
All still **proposed**. Age is not on the page. Seventeen is the knot’s twin (L241), and he gives it no name. Open questions stay open: ring count refused (L81); wagon animal unnamed; sheet’s seal unnamed; which dusk unnamed (L43, L327). L-138 (hold past three, stiff catch), L-139 (cut on the pin, ash-gray under the foot), and L-140 (lost hour, bitten twin, voice gone, words kept) are staged as proposals, not preached as settled law. The iron smell at L15 is still a want beside the calm, not a new rule.

## Continuity notes
- Clock: dusk ash, dark, markers, hard night pace, middle of the night, lost scrap of a minute, gray morning. Earned. No “tomorrow’s dusk.”
- Direction: newer marks run south toward the ruins, opposite the older wagon cuts (L39). That matches Ch44’s prints without copying the sentence.
- Counts: two on the page; one ridge man, not joined; riders off the page and only estimated (L59 “or close”). Cord: twenty by lump, plus an unspoken twin. Three leaves. Right palm, left arm out of the haul.
- The two older leaves were never read aloud. “He had never owned those bodies as sound” (L289) holds.
- Literacy: he knows his charcoal name (L263). The junior reads. He learns her from the shapes while the voice stays a clerk’s (L285).
- “Word for word in the places that mattered” (L223) matches the gate’s instruction: the places stayed, the Ch30 tail did not. L251’s short line is the morning set-beside.
- No new proper names. No half-phrase. No torch, feed, meal, or inner court.

## Beats
| Beat (from bundle s2-a3 Ch45) | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| Opens on the ash in the dark | Hit | L3–11. |
| 1. One test; night walk; cellar by the middle of the night | Hit | L17–63. Walk is new wording. |
| 2. Leaf read, heard in her voice | Hit | L105–117. New sentences; same facts; Mei comes through. |
| 3. Lantern seated; past three; catch stiff | Hit | L123–169. |
| 4. Foot’s shade; cut on the pin; something whole goes | Hit | L171–197. Technique unnamed. |
| 5. Lost hour; Ch30 places; bite; he lies down | Hit | L201–227. Tail is the review’s wording. |
| 6. Morning twin; two lines; words remain, voice does not | Hit | L237–299. |
| Ending document under the iron | Hit | L331. |

## Must-fixes
None.

## Should-fixes
- **[paired nothing, same ruling as v1]** L57 “Less by a hard night pace with nothing to read and nothing to flare.” Two nothings in one phrase. It is not `Nothing about…`, not `No X. No Y.`, and not `not X, not Y`. v1 classed it as a should-fix and then wrongly said the L47 replacement removed it. The quoted replacement did not include this sentence, so leaving it was correct. It does not block a 9. Optional only: `Less by a hard night pace, unread and unflared.`

## Six-word echoes (not hard fails)
Same residuals v1 already allowed to stay: L11 “Label voice. Thin under it.” with Ch44; L13 “the left arm under the rag” with Ch43; L49 “and the bone ached, then held” with Ch44; L51 “at the back of his tongue” with Ch44; L245 “so Shen Li could see the” with Ch44. None is seven in any mode.

## New lore
| Item | Where | In story book / decisions / approved lore? | Action |
|---|---|---|---|
| Frame holds past three; catch stiff; junior drained | L145–165 | proposed only (L-138) | keep proposed |
| Cut on the pin; light dies; heavy ash-gray a white coin finds | L183–189, L313–315 | proposed only (L-139) | keep proposed |
| Lost hour; bitten twin; words stay, voice does not | L213–285 | proposed only (L-140) | keep proposed |
| Iron smell down the track | L15 | not in the log | sensory want only; not a rule |

## style_check rerun
Verdict: **PASS** · fails: [] · rates per 1k: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0 · warnings reviewed: L87 left-arm/grip is the right palm; left arm stays out of the haul. By reading: em dash 0, en dash 0, straight quotes 0, “grey” 0, process words 0, the process-name for the story book is absent. Similes 3 (`thin as a fingernail`, `as if the iron had decided`, `drained as a flare`). “as much as a cellar allowed” (L319) is a quantity, not a simile. Named pivots and stacks: **0**.

## Recurring issues checked
- Em dash / en dash: clear
- Named negation pivots: clear
- Right palm / left arm out of the haul: clear (L87 confirmed)
- Dusk unnamed: clear (v1 L269 fixed)
- Cellar counts, wagon animal, sheet seal: clear
- Age not stated: clear
- Proposed lore not preached as law: clear
- Noon-cast and shadow-road rules: clear
- Duplicated beats and seven-word runs, including split mode: clear
- Process words, torch, feed, meal, inner court, half-phrase, literacy, junior never lies: clear

## Hard-fail checks
| Check | Result |
|---|---|
| Em dash (U+2014) anywhere | PASS (0). En dash 0. |
| Canon / count / time, including which dusk | PASS. Dusk unnamed. Clock earned. Counts hold. |
| Named negation pivots and stacks | PASS (0). |
| Unapproved lore as confirmed canon (L-114–L-140; age; open questions) | PASS. Proposals stay proposals. Open questions stay open. |
| `style_check` failure | PASS |
| Duplicated beats, including Ch44 replays | PASS. v1 copies are gone. The leaf is repeated inside this chapter on purpose, in new wording. |
| Seven-word run in any of the four tokenizer modes | PASS (0 / 0 / 0 / 0). No new split-mode hit. |
| Noon-cast or shadow-road rules contradicted | PASS |

## Verdict: PASS
All twelve categories **9**. pass_min: 9. Must-fixes: **0**. Hard fails: **none**.

Independent cloud gate of these exact bytes. Do **not** merge. Do **not** edit this draft in place. Do **not** promote. Any edit voids this pass.

## New facts for the author
- L-114 through L-140 remain **proposed**.
- Still open on the page: frame, jar, and foot counts; what pulled the wagon; who sealed the sheet; which dusk takes the full due.
- v2 does not say “due by tomorrow’s dusk.”
- If you confirm the proposals: the seated frame holds past three and the catch stiffens; the cut on the pin kills the light and leaves ash-gray a white coin can find; the lost hour bites an unspoken twin of seventeen and takes Mei’s voice while the new wording of her leaf stays.
- The iron smell at L15 is still only a want.
- Cord number is still unspoken.

## Minimal concrete fixes for a v3
None required for PASS. Optional only: the paired nothing at L57, if you want that phrase gone too.
