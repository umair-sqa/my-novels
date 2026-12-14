# Chapter 32, editorial and continuity review (draft v2, round 2 of 2)
File: the-shadow-that-cultivates 2/_pipeline/drafts/chapter_32_v2.md · SHA-256: 2ff8b2b834290b0bfb4b8efca9a4bc3f27ab9ee6a6e077bfc461fdffc766f5ac · Words: 3,127 · Reviewed: 2026-11-10

Method: full `diff` of v1 (3d391576…3e03) against v2, so the 15 changed lines are known exactly (15, 25, 41, 47, 49, 51, 53, 81, 97, 169, 175, 191, 199, 209, 223), then a full reread of v2. Every changed line was checked against the round 1 sources: Ch28 v2:143–145, Ch29 v3:197–201, Ch31 v2:279 and the end of Ch31 v2, plus `rules.md`, the Ch33 v1 joins (its lines 5, 9, 11, 15, 17, 33) and `lore_log.md` rows L-059 to L-072. Writer report `ch32_writer_v2.md`: each claim in it was checked and holds.

## Must-fixes
None.

Round 1 must-fix 1 (the heated iron, 97) is resolved. v2 reads "and the brand would be set that day, by the elder’s own hand." That matches the written terms in Ch29 v3:197 ("the brand is set that day." … "By my hand.") and line 51 ("set the iron himself"). There is no fire or heating on the page, and what the brand does stays unsaid (L-029, the 11:06 rule).

## Should-fixes
- **[clarity: a repeat that came from the round 1 wording]** "They took him as he stepped onto the turn. The broad one took Shen Li’s right arm above the elbow." (81): "took" now appears in two sentences running. My round 1 suggestion caused this. **Suggest:** "The broad one had Shen Li’s right arm above the elbow." This keeps v1's verb and still fixes the pronoun.
- **[clarity: antecedent, optional]** "…and closed the fingers on it with his own. It weighed almost nothing now." (223): the nearest "it" is the bail, but the sentence means the can. **Suggest:** "The can weighed almost nothing now." Whether "The post lamp would go on waiting for its oil." sharpens or softens the beat before "You dropped it" is for the beta, as the writer flags. It is a fact, not a gloss, and breaks no rule.

Both are optional. If either is applied, the result is v3 with a new SHA-256, and the beta must read that hash.

## Round 1 should-fixes: disposition
| Round 1 item | v2 | Verdict |
|---|---|---|
| Hedge at 15 | "By his pace, he meant to be asleep before whoever had kept him talking all night could start again." | Accepted. The writer's wording avoids the seven-word overlap that mine hit. The inference now comes from something seen |
| Hedge at 199 | "His head was turned to Zhao’s hand, not to Shen Li." | Accepted. Lu Pan is against the sky, so his head is readable from below. "X, not Y" isn't a banned pattern (rules.md bans "not X, not Y" and "not X, it was Y") |
| Hedge at 209 | "He couldn’t have run for the warden. No feet had come up the yard. He must have stood…" | Accepted. It echoes 93 and 123 and doesn't clash with 203 ("Feet came up the first flight"). The optional extra line was declined with a reason, which is fine |
| Exposition run 45–51 | 49 merged into 47, and "Fen was setting a round on the block." moved up to 49 as a beat | Accepted as an alternative. Runs now: 39–41 (two), 45–47 (two), 51 (one). None goes past two, and the sentence was already in v1 |
| Staging at 169 | "Zhao was bent over him, with one palm flat on the wall above his head…" | Accepted. It fits 161 and 173 |
| Head count at 175 | "nobody lying at the foot." | Accepted. It fits 207–209 |
| Clarity at 25 and 81 | "the wrong color"; "took Shen Li’s right arm" | 25 is accepted. For 81, see the new should-fix above |
| Bench at 41 | "Zhao’s own stretch of it" | Accepted (Ch31 v2:279) |
| The oil and the errand | Added at 223, not 207 | Accepted. The weight is felt in Shen Li's own hand. Ch33 v1 has "the dented can on his fingers", "Neither of them said a word about the can" and the warden "waiting for his can". Ch33 v1 never says the post lamp was lit, so it doesn't contradict v2 |
| Near-gloss at 191 | Third sentence cut | Accepted. Shade over all of them is still set up at 143 |
| Lore-log ID clash | Ch32 rows renumbered L-066 to L-072 and moved to the end | Accepted. No duplicate IDs remain (`uniq -d` is empty). There are 66 rows; L-053 to L-058 are now unused, a gap and not a clash. Every Ch32 row is `proposed` and carries a "was" note. Ch31's L-052 is untouched |

## Beats
Unchanged from round 1. All are hit, and the changes are the ones the writer flagged: Fen is stopped at the cook shed, the can is dropped on purpose, and the Cut happens in shade. In v2 the consequence beat also says the oil is gone and the post lamp stays unlit (223, L-066 v2 note). The ending (225–227, shape: sound) is byte-identical to v1.

## New lore
| Item | Where | In bible / decisions / approved lore? | Action |
|---|---|---|---|
| The can comes back nearly empty and the post lamp stays unlit | 223 | L-066 (v2 note), proposed; covered by D-24 | Flag for the author. Keep it |
| Brand terms on the stair | 97 | Ch29 v3:197; L-070 (v2 note) | OK. Round 1's unapproved heated iron is gone |
| Everything else | — | As in round 1 (L-066 to L-072, all proposed, D-24) | No change |

No new names, places, techniques or numbers in v2.

## style_check rerun
Verdict: PASS (exit 0) · fails: none · rates per 1k: did_not 1.6, looked_at 0.0, the_way 0.0, em_dash 0.0 · warnings: none. By reading:
- "didn’t" appears 5 times and "very" 0 times.
- There are 2 similes (73, 167).
- No paragraph is over 70 words.
- There are no process words, no torch, brazier or fire, and no numbered bell.
- Seven-word overlaps, checking the 15 changed lines against Ch1–23 and every other draft (Ch24–31 and Ch33 v1, 42 files): 0 hits.

## Recurring issues checked (from past reviews)
- Inference stated as fact (Ch28, Ch31, Ch32 r1): clear. 15, 199 and 209 are now hedged.
- More than two exposition paragraphs in a row: clear (see above).
- Head counts and exits: clear. 175 fits 207–209.
- Which hand does what: clear. 81 and 223 use the right arm and fingers, and the splint stays on the left.
- The cord and knots: clear. No knot is tied, and the knot after *Names go first* is Fen's (217).
- The 11:06 items: clear. Nothing is said about what the brand does, no fire, *Choose him.* is less glossed after the cut at 191, nothing is said about what Lu Pan saw in Ch1, and there is no "inner court".
- Fen unnamed after the cost: clear. The last use is 125, and v2 adds none.
- Echoes and tics: there is one new repeat ("took … took", 81; should-fix 1).

## Summary for the writer
0 must-fixes and 2 optional should-fixes. This was round 2 of 2. Ready for beta on SHA-256 2ff8b2b834290b0bfb4b8efca9a4bc3f27ab9ee6a6e077bfc461fdffc766f5ac. If the should-fixes are applied first, the beta must read the v3 hash instead.
