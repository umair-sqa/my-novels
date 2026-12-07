# Chapter 27, editorial and continuity review (rewrite v2)
File: wolf-sovereign/_pipeline/rewrite/drafts/chapter_27_v2.md · SHA-256: a8f725c33b82a76dfb414fc05e3707c70007f3b61d2921c154f67bcb64079768 · Words: 3169 · Reviewed: 2026-12-05
Expected SHA-256: a8f725c33b82a76dfb414fc05e3707c70007f3b61d2921c154f67bcb64079768 · **Actual matches.**
v1 file: `chapter_27_v1.md` · SHA-256: d5c3e8dac1ef259f82a0e15cda1717d407371e13fc12b3b0cb5104eb7504780b · **unchanged.**
Draft commit reviewed: `168df78d78d2c1641f73d904e791c3455bbb39d0`

Last review of this chapter. Full 12-category gate, same bar as v1. Read v2 in full, diffed it against v1, and checked every v1 hard fail. The diff is must-fixes 1–8 from `ch27_review_v1.md`, copied whole. Should-fixes were left, as the notes say. Re-ran `style_check.py`. Ran an independent four-tokenizer seven-word scan against the highest rewrite draft of Ch6–Ch26. Did not edit the draft. Did not write a v3. Did not merge or promote. Did not touch story book or canon files.

Box pre-check (sha matches, 3169 words, 0 em dashes, 0 en dashes, 0 seven-grams in four modes, no pivot-regex hits): **confirmed.**

## v1 hard fails
| v1 item | v2 | Status |
|---|---|---|
| L19 “No fresh press. No living dry coat walking a circuit.” | L19. The last press had sealed under the dust. Living dry coats had left this circuit for higher stone. | **Cleared** |
| L47 “It had no musk. It had no steam.” | L47. Living scent was gone from the sheet. The sheet carried cold from the height. | **Cleared** |
| L69–L71 “No coat…” / “No steam…” | L69–L71. The wind crossed the shelf alone. The grooves held dust, old scratches, and the cold. | **Cleared** |
| L83 “A filing, not a welcome.” | L83. “Indifferent. Measured. The words filed themselves on the open shelf.” | **Cleared** |
| L283 “a pause, not a den.” | The lee and that sentence are gone. | **Cleared** |
| L49 belly “rode only as mass” and “left cause alone” | L49 is the shoulder-crust tug only. No belly. No cause. | **Cleared** |
| L199 same mass line, near/far scent, “left cause alone” | L199. Thin coat filed. The gap stays what sight already gave. No belly. No wind. | **Cleared** |
| L245 “rode unpaid as cause” | L245. “The heavy in his belly stayed weight on the pad.” See the judgment below. | **Cleared** |
| L197 “until the root bit” and the near/far ritual | L197. Muzzle into moving air. Thin coat on the stone. Far scrub by sight. No root, no Thin, no True, no length, no “the way.” | **Cleared** |
| L123 opening the brace would spend notice | L123. The pull stayed in the bones, and the brace stayed shut. No notice. No price. | **Cleared** |
| L201 “The never-asked changed the stop” | L201. “The stop kept its shape on the lower hold.” The loop still walks. | **Cleared** |
| L221 denser glance ceremony | L221. Denser coats keep writing the higher scrub. No pause, no glance, no look left unpaid. | **Cleared** |
| L243–L253 exit inventory | L243–L253 is the new exit. L255 (no bow, no second word) is unchanged. | **Cleared** |
| L259–L305 closing inventory, lee, “Breath shortened” | L259–L295 is the rising-face climb. No lee. No “Hold” / “Holding.” No breath shortened in the close. L297 is still “The denser knot could keep its scrub. He took the climb upward.” | **Cleared** |

No replacement adds an em dash, an en dash, a “X, not Y” / “X. Not Y.” / “Not X. It’s Y” / “No X. No Y.” / “No X. Just/Only Y” / “None of…” / “Nothing about…”, or a seven-gram in any tokenizer. No new Ch24/Ch25/Ch26 nose ritual, glance, exit inventory, or altitude close.

## L211 and L245, judged on this pass
- **L211** “Interest still sat on the fur. The hand-offer sat with it. The never-asked sat beside both and refused a cause.” The subject of “refused” is the never-asked. The other two nouns in the paragraph are interest and the hand-offer. Belly, notice, the quieter count, the wrong light, the nose, and the tall shape are not in the sentence. “Refused a cause” does not give any of those a cause. It is one clause. It is not “No X. No Y.”, “X, not Y”, “X. Not Y.”, or “Not X. It’s Y.” The v1 should-fix still fits: the word “cause” is the unpaid-filing tic, and the sentence can stay. **Not a hard fail.**
- **L245** “The heavy in his belly stayed weight on the pad. He took that weight up the exit with him.” Weight, then carried up the exit. No meat, no heart, no wind, no “bought,” no “only,” no “cause.” It is the one belly line in the file. **Clears the belly gate.**

## Story so far (what the reader knew)
Same bridge as v1. Ch26 v2 ends on hard light, soft with no seat, the line already climbing off the lower marks. Hale and six are with him. Scout on the side seam. Thinner upright leading. Denser coats higher on the parallel rise. Ask open. Stop still walking its loop. Tall brace shut, with no price. Notice and quieter count unpaid. Wrong brightness covered. Belly was weight only. Nose was not on the root-bit ritual. Ch22–Ch26 defaults are not law. HYBRID, M-5/R-32, D-23, Q1, OQ-08, D-10, D-13 stay unpaid. “Proxies” stays unpaid. Ch23’s ten questions stay open.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “Wind sheared the next shelf before the pads arrived.” (L3). Hard light still owns the rise (L5). Hale and six are in the notch, scout on the rim, thinner upright ahead (L7). |
| 2 | Atmosphere | 9 | Dust sealed in the grooves (L19). A clean sheet off the high tooth (L47). Cold with no body (L63). The rising face takes the opened pad (L259). |
| 3 | Prose quality | 9 | `style_check.py` PASS (3169 words; did_not 0.63 / looked_at 0 / the_way 0 / em_dash 0). Comedy/Competence ×3 (L11, L77, L161). v1’s pivots, nose ritual, glance, exit list, and close are gone. Four tokenizers are 0 shared seven-grams. The fragment stack at L107–L113 remains a should-fix. |
| 4 | Suspense | 9 | The cold speaks with no body (L75–L85). Interest arrives after the bow stays off (L117). The hand-offer is not taken (L137–L161). “I never asked” (L177). Denser coats stay higher (L217–L233). |
| 5 | Mystery and foreshadowing | 9 | Wrong brightness stays covered (L25, L167, L279). The brace stays shut with no price (L65, L123, L277). The nose is one thin coat and far scrub by sight (L197). The stop keeps its shape (L201). The quieter count stays unnamed (L187, L277). “Proxies” does not appear. |
| 6 | Character introduction | 9 | Scout by hook and streak. Hale by the split ear and the six. Thinner upright by dry coat and the alone-click (L27). The cold by speech with no muzzle-steam (L75). Burr stays memory (L239). No new names. |
| 7 | Emotional investment | 9 | “Young coats walk into empty caves.” (L169). “I never asked for that stop.” (L177). He gives the open face no bow and no second word (L255). “The denser knot could keep its scrub. He took the climb upward.” (L297). |
| 8 | Worldbuilding clarity | 9 | Place words only. No shrine, keeper, tribute, Warden, Thorn, Lichen, Wren, Peak, Barrens, aura. The stop keeps its shape and the loop still walks (L201). The hundred-winters line stays the cold’s saying (L85–L87). |
| 9 | Magic or power-system clarity | 9 | Bow refused, no reason (L67, L113, L255). Belly is weight on the pad (L245). The brace is shut, and opening it is not given a price (L123). Interest is a press without eyes (L117). What the cold wants stays shut. |
| 10 | Action readability | 9 | Shelf: Ash, Hale and six in the notch, scout on the rim, thinner upright at the far lip, denser coats across the cut. Exit: the row leaves; he gives the face no second word (L243–L255). Climb: the six stay with Hale on the rising face (L263–L293). |
| 11 | Pacing | 9 | Six outline beats, one hard light. The nose ritual, the glance, the exit inventory, and the altitude close are gone. The L101 hitch is the leftover echo, a should-fix. Phone cap held: 0 paragraphs over 70 words. L67 is 68. L57 and L197 are 53. |
| 12 | Chapter ending | 9 | L259–L295 climbs a rising face. One unnamed count (L277). One shut brace, no price. The unpaid offer is carried (L295). No lee. The close does not say “breath shortened.” Last line turns upward (L297). |

## Must-fixes
None.

## Seven-word scan (full v2 vs highest Ch6–Ch26)
Priors: ch06 v1, ch07 v2, ch08 v2, ch09 v1, ch10 v2, ch11 v1, ch12 v2, ch13 v1, ch14 v2, ch15 v2, ch16 v2, ch17 v2, ch18 v1, ch19 v1, ch20 v1, ch21 v2, ch22 v1, ch23 v3, ch24 v2, ch25 v2, ch26 v2.

| Tokenizer | Unique shared ≥7 | Verdict |
|---|---|---|
| reviewer (`[A-Za-z0-9']+`, case-insensitive, hyphen splits, curly apostrophe outside the class) | **0** | **PASS** |
| apostrophes kept (curly normalized to straight inside the token) | **0** | **PASS** |
| apostrophes stripped | **0** | **PASS** |
| apostrophe-split (`'` as its own token, hyphen still splits) | **0** | **PASS** |

No apostrophe-split seven. Reviewer-mode shared six-grams: **27** unique, down from 37 in v1. Six-word echoes are not a hard fail. The v1 fail signatures are gone (`mesh stayed rumor talk had finished`, `the row went up under that`, `the six took holds she had`, `he spent the next hold anyway`, `until the root bit`). What remains sits on kept lines (`dry musk from the thinner upright` at the opening, `ash left the tall brace shut` on the kept half of L123, `with them and still refused a` on the uncut L101 hitch, `private sense counted six thinner pulls` at L51).

Split-mode shared six-grams: **33**. The extras are possessive splits. No split-mode extra is a seven.

## Clock / counts
- Hard light from L5 through L279. “Soft still sat nowhere” (L25). On the pale tooth the same light runs in a thinner band (L279). The cloud still covers the wrong brightness. No yesterday, morning, or hour. No lee and no “moments.” “Every hundred winters” (L85) is the cold’s saying. L87 leaves what that interval spends shut. “Winters pressed into rock” (L55) is the age of the grooves.
- Hale plus six (L7, L23, L51, L101, L247, L263, L283, L293). L101 “The seven settled” is six plus Hale. The light coat on the inside of the face (L263) is one of those six. Scout and the thinner upright stay outside the count. Denser coats stay unnumbered and higher (L9, L217, L233, L281). The cold is not a coat on the shelf.
- “They bought this height while the cold spoke” (L233) is the parallel climb during the talk.
- Old she-wolf, mother, Moss, and the pale-shoulder coat stay off the page. Her break-want is a memory of the lower loop (L157, L183).

## Open lore / held items
HYBRID felt-only. No lore labels. M-5 is the refused bow (L67, L113, L255), with no reason. R-32 unanswered. D-23 not renamed. OQ-08 stays a shut brace, and the spend-sentence is gone (L123, L277). D-13 stays the hidden brightness, unexplained (L25, L167, L279). D-10 and Q1 held: the belly is weight once (L245). The nose is one thin coat and far scrub by sight, with no schedule and no cause (L197–L199). Notice and the quieter count are set beside each other at L99 and left unnamed at L277. “Proxies” does not appear. L161 “stand-in” is still the offer’s joke, in the same sentence as leaving the offer unpaid as law.

Ch23’s ten questions stay open. Ch22–Ch26 defaults stay practice. The rising face, the tighter order, and the free hook are staging for this pitch, flagged below, not law.

No story book file is in this branch’s diff against `origin/main`.

## Should-fixes (non-blocking)
Left from v1 on purpose. Not required for this gate. Any edit after this PASS voids it.

- **[fragment stack]** L107–L113. The bow staying off is the beat. The four one-line paragraphs can stay.
- **[hitch echo]** L101 still pins scruff and counts the seven, close to Ch26. The count is already at L23 and L51. It can stay.
- **[doubled Soft shut]** L181 “Soft shut around why. Soft shut around who.” It can stay. It is not a “No X. No Y.” stack.
- **[L211]** “refused a cause.” Judged above. Optional later cut of the word “cause.” Not required.
- **[phone paragraphs]** L67 is 68 words. L57 and L197 are 53. All under 70.
- **[S3 warn]** `style_check` warns on L263 “Hale sent the six up that face…” The hit is the verb “sent.” Hale is moving her six. The M-1 fear, Hale given or chosen or taken, is not on the page. Not promoted.
- Word count 3169. Floor of 3,000 held. `style_check` warn only (`words 3169 < target 3300`).

## Hard-fail checklist
| Check | Result |
|---|---|
| Banned pivots / stacks | **PASS** — no “X, not Y”, “X. Not Y.”, “Not X. It’s Y”, “No X. No Y.”, “No X. Just/Only Y”, “None of…”, or “Nothing about…”. L211 is one clause, judged above. |
| Em dash (U+2014) / en dash | **PASS** — em **0**, en **0** |
| Unapproved lore as settled canon | **PASS** — the stop keeps its shape. The brace has no price. Rising-face staging is a default, below. |
| Continuity vs Ch26 v2 / story book | **PASS** — same hard light, next shelf, Hale and six, denser coats still higher. |
| Count or time contradictions | **PASS** — Hale + six; no elapsed-time skip; the lee is gone. |
| Meat / belly causal, even by negation | **PASS** — L245 is weight only. L49 and L199 no longer carry a belly. |
| Notice, quieter count, wrong light, tall shape, nose given a cause | **PASS** — L123 no longer spends notice. L197 is not the ritual. |
| Canon or story book file changed | **PASS** — none in the branch diff |
| `style_check.py` | PASS; did_not 0.63 · looked_at 0 · the_way 0 · em_dash 0; warns [words 3169 < target 3300; S3 on L263, reviewed above, not promoted] |
| Word floor ≥ 3,000 | 3169 |
| Phone-friendly paragraphs | **PASS** — 0 over 70. L67 at 68, should-fix only. |
| Duplicated beats | **PASS** — nose ritual, glance, exit inventory, and closing inventory are gone. One belly line. The L101 hitch is the leftover should-fix. |
| 7+ word lifts, all four tokenizers | **PASS** — 0 / 0 / 0 / 0. No apostrophe-split hit. |
| v1 hash unchanged | **PASS** |
| Ch23’s ten open questions and the held items | **PASS** |

## Beats (outline Ch27, felt-only)
| Beat | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| Middle shelf; abandoned grooves; no living circuit | Hit | L17–L57. Dust sealed the last press. Living dry coats had left. |
| Voice without a body; climber; hundred winters; no ordinals | Hit | L63–L97. No step-count (L87). “Measured” replaced “Exact.” The interval stays the cold’s saying. |
| He does not bow | Hit | L67, L107–L113, L255. No reason. |
| Interest arrives inside the pause after the bow stays off | Hit | L117. No “first.” |
| Hand-offer: spend below, instead of the denser coats | Hit | L137–L161. Left unpaid. |
| He asks for the stop’s end; the cold says it never asked | Hit | L169–L185. L201 keeps the stop’s shape. The denial does not change it. |

## New facts for the author (defaults / page facts; not approved canon)
Same facts as v1, with the failed sentences removed. These stay defaults.

- Same hard light as Ch26. Next shelf above the lower marks. Soft still nowhere. Wrong brightness still covered.
- Abandoned grooves at upright-chest height. Living presses stayed on the lower loop. Who last priced this wall stays shut.
- The cold speaks against the torn ear with no muzzle-steam and no coat. “Another climber. One comes up every hundred winters.” No ordinal. What the interval spends stays shut.
- He does not bow. No reason. Interest arrives in the pause after that.
- Hand-offer: walk for the high place, spend below, take a walk a denser coat wants. He does not take it. Both prices stay unpaid.
- He asks for the stop that walks young coats into empty caves to be broken. The cold says it never asked. The stop below keeps its shape and still walks.
- Belly stays weight, once, on the exit pad.
- Tall brace stays shut. Opening it is not given a price.
- Denser coats stay higher. No glance ceremony.
- Rising face on the next pitch. Hale’s six in a tighter order, one light coat on the inside. One hook kept free. Staging for this pitch, not a new place and not a new law.
- Title “The Face on the Mountain.” HYBRID through Ch27, no shrine / keeper / tribute / Warden labels.
- Ch22, Ch23, Ch24, Ch25, and Ch26 defaults stay practice. Ch23’s ten questions stay open.

## style_check rerun
Verdict: PASS · fails: [] · rates per 1k: did_not 0.63 · looked_at 0 · the_way 0 · em_dash 0 · warnings reviewed: words 3169 < target 3300 (floor held; not a hard fail); S3 on L263 “Hale sent the six” (the verb is her order to the six; M-1 is not on the page; not promoted). Straight quotes: 0. Semicolons: 0. Exclamation marks: 0.

## Recurring issues checked (from the v1 review)
- Em dash / en dash: clear.
- “X, not Y” and the other negation stacks: clear. L211 judged above.
- Meat or belly as cause, including by negation: clear. L245 is weight only.
- Nose schedule: clear.
- Copied glance: clear.
- Exit inventory and closing inventory: clear.
- Breath-shortening closer: clear. L95 shortens Hale’s breath once, at the cold’s answer. The close does not.
- Tall brace cost sentence: clear.
- Never-asked changing the stop: clear.
- M-5 reason: clear.
- “Proxies”: clear. Word absent.
- Hale plus six: clear.
- Wrong light: clear.
- Seven-word lifts, including apostrophe-split: clear.
- Ch22–Ch26 defaults printed as law: clear.

## Verdict: PASS
Lowest: all categories 9 · pass_min: 9 · must-fixes: 0 · hard fails: 0 · em dash count: 0 · en dash count: 0 · style_check: PASS · four tokenizers: 0 · v1 hash unchanged

This PASS covers SHA-256 a8f725c33b82a76dfb414fc05e3707c70007f3b61d2921c154f67bcb64079768 only. Any edit voids this PASS. **Not a merge. Not a promotion.** Author promotion remains a separate human step.
