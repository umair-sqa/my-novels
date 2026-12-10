# Chapter 75, editorial and continuity review (draft v2, round 2 of 2)

File: `_pipeline/drafts/chapter_75_v2.md` · SHA-256: `f8aed6cab9fafc4e499f023458e750e03d25d1b7368710ff608a9d080442226d` · Words: 3025 · Reviewed: 2026-12-08

Config unconfirmed: rules may change

**Verdict: PASS.** Lowest score **9**. Hard fails: none.

Final review for PR #86. Draft commit reviewed: `93a3d2617ca6ff56e3593189fa922f5d8ee541bd`. This reviewer did not write the draft. The draft was not edited. No merge. No promotion. No v3. v1 was left untouched: `_pipeline/drafts/chapter_75_v1.md`, SHA-256 `6b1d7e0cbc87607078affac3cc1967536705d97d86063674ca074c4924bba87f`.

Expected sha `f8aed6cab9fafc4e499f023458e750e03d25d1b7368710ff608a9d080442226d`: **verified match**. style_check.py: **PASS** (did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0 per 1k; similes 0; fails: none; warns: none). Words 3025. Em dash (U+2014): **0**. En dash (U+2013): **0**. No other non-ASCII characters. The word "not" does not appear.

v1 review: `_pipeline/reviews/ch75_review_v1.md`. The diff against v1 is only the seven minimal sentences, the five should-fixes the revision applied, and the two paragraph splits. Every other sentence is unchanged. No approved Chapter 75 plan. `continuity.md` and `decisions.md` are still absent. Applied `_pipeline/rules.md`, `_pipeline/voice.md`, and `_pipeline/lore_log.md` (L-008 `approved (contested)`; L-009 / L-010 / L-011 `proposed`). The Charter and story book v1.4 stay out. Promoted Chapter 74 sha `02707a41a433ea1bb86bb1b87da3237f9eb05a47cedf2d27172172cca5beb0f3` still matches `chapters/current`. Writer report `_pipeline/reports/ch75_writer_v2.md` was checked as claims. The diff matches that change list.

## Scores

| # | Category | Score | Evidence (line-cited) |
|---|---|---|---|
| 1 | Opening hook | 9 | L3: a board takes weight close enough to shake dust off its edge. L5: she takes the landward pack toward that work. Unchanged from v1. |
| 2 | Atmosphere | 9 | Heat in the packed dirt (L5), night-wet rope (L9), sack-dust and chalk grit (L67, L71), hedge tips in the light (L139). Same morning. No month. |
| 3 | Prose quality | 9 | style_check PASS. Em dash 0. En dash 0. The two v1 comma pivots are gone (L75, L137). Longest paragraph **70** words. Seven-word scan: **0** in all four modes against Chapter 1 through Chapter 74 and the Chapter 70-74 drafts. New seven-word runs, including the joins: **0** against that corpus and against v1. Six-word echoes in the new runs: **0**. |
| 4 | Suspense | 9 | Whether she lets the chalk reach the spoke (L59-L67). Whether the row closes (L45, L91). Whether the earlier call gets a name (L19, L131, L141). Whether he climbs after her (L133). |
| 5 | Mystery and foreshadowing | 9 | The gap stays open (L91-L95, L159). The rise stays unentered (L49, L139). The Chapter 74 voice stays unassigned (L19, L131, L141). The wool touch is still owed (L123, L159). "Buyer" and "table" are absent. |
| 6 | Character introduction | 9 | Chalk on both palms and a stick in the belt (L19). The boy waits on her scores (L55). Karin keeps her agreement off the lines (L43, L117). The spare-rope man stays a near call (L141). No new names. |
| 7 | Emotional investment | 9 | She puts her body between the reach and the iron (L67-L73). "My yes remains outside both" (L79). "It has never become a yes" (L117). He stays because a climb would pass the chalk (L133). |
| 8 | Worldbuilding clarity | 9 | Three sacks are already down and the last sack is still on the cart (L13), which is her "Three in" and "One still riding" (L21). That remaining sack then leaves (L107). A far-row sack is a separate load (L135). The three-mark close stays her want, and Karin refuses it (L45-L47, L91). The new lines in her mouth do not become a statute. |
| 9 | Magic or power-system clarity | 9 | L121 is the owed seat: white inside the near nail, knuckle still ahead, pale still on the nail. L123 refuses a fresh reading from the boards. L149 keeps the blood that returned before this morning, which is Chapter 71 L173 and Chapter 72 L215. No ice. No seal. No new stage. The key does no work. |
| 10 | Action readability | 9 | The block is unchanged and clear (L67-L73). The unload can now be followed: three down, one still riding, that one leaves the cart, and a sack at the far row comes down after. L109 names two lacks after two "He lacked" sentences. |
| 11 | Pacing | 9 | Three movements, about 670, 1045, and 1330 words, split at the section breaks. She leaves the grass, stops the scrape, and walks toward the count. The lip, the shoe, the groove, the clinic, the well, and the stone are not restaged. L93 and L153 are split. The remaining eight-sentence block is the brim's one speech (L25), which v1 allowed to stay. |
| 12 | Chapter ending | 9 | L159: the boards keep the gap, the spoke keeps the green, and her agreement walks toward a count that can still shift. |

## v1 hard fails

| v1 item | v2 | Result |
|---|---|---|
| L75 "priced for finishing, not for truth." | L75 "priced for a row brought to a finish." | **Fixed.** The prescribed sentence, verbatim. No comma-"not." |
| L135 "The room needed a count, not a costume." | L137 "The room needed the count under the wool." | **Fixed.** The prescribed sentence, verbatim. The four sentences ahead of it stay, which is what the v1 must-fix allowed when the optional cuff trim was not taken. |
| Sack count: one down against "Three in. One still riding," then a second sack and a third | L13 three sacks down, cloth over the last sack on the cart. L21 unchanged. L107 the remaining sack leaves the cart. L135 a sack at the far row comes down. | **Fixed.** Three in, one still riding, then that one leaves. The far-row sack is not a third off this cart. |
| L107 "Three lacks" after two lacks | L109 "Two lacks, and the chalk had written two claims and a gap." | **Fixed.** He has the hearing. He lacks the plant. He lacks the witness. That is two. Her two claims are hearing and plant, and the witness is the gap. |
| L147 blood returned while she stood on the plank | L149 "The marks still held the blood that had returned before this morning." | **Fixed.** Chapter 71 L173 already had the blood back, that afternoon. Chapter 72 L215 restated it that night. This morning is Chapter 73's first color onward. The plank does not call the blood. L145 still says the bites are unchanged. |

## v1 should-fixes that were applied

| v1 item | v2 | Result |
|---|---|---|
| Delete "Two fingers found the rub and left it." | L15 | **Applied.** The third rub-touch is gone. |
| Replace the exit portrait | L133 "The palm stayed shut on a green too faint to aim." | **Applied.** Verbatim. |
| "since before this color" | L45 "I feed a gap when two marks pretend to be a finished row." | **Applied.** Verbatim. Her mouth. Not a statute. |
| "overnight" | L65 "a fourth mark leaves a row open after the scoring stops." | **Applied.** Verbatim. The morning clock does not skip. |
| "once this color" on the hedge foot | L125 ends at "then bent toward the hedge foot." | **Applied.** The next sentence still leads to the count. |
| Split L93 after "another name." | L93 and L95 | **Applied.** Words unchanged. |
| Split L151 after "Ordinary." | L153 and L155 | **Applied.** Words unchanged. |

The optional replacement of the whole cuff paragraph was not in the ordered list. It stays, minus the pivot. That residue was not a v1 hard fail. It is not a new sentence, and it does not copy a new beat. It does not fail this gate.

## Specific checks that still hold

The morning still continues from Chapter 74's warm pads. No "a day," "all day," "since yesterday," or "for days." "Before this morning" on L149 is the earned prior return, not a new span.

L121 matches Chapter 72 L197-L199 and Chapter 73 L147. Pale on the nail. Knuckle still ahead. White inside the near nail. L123 refuses a new reading from the boards.

L11: green still rides one spoke, duller, readable from the seat. The shoe is not on the page. Chapter 72 L135 remains the only pinch. The word "pinch" is absent. The shut fist is not a boot.

The key stays idle (L17, L145, L149). The box is not opened. No second lock.

L19, L131, and L141 still refuse to name Chapter 74's far voice. The spare-rope call stays a near call.

L43 "refused twice" is still the two lip refusals in Chapter 74 L101 and L105, before this plank. The third mark is the chalk's witness-mark. The counts are different things.

No clinic, well, stone, floor, cot, shoe, groove, hunt, kindness, bucket, buyer, table, Charter, or Funayama. L-008 through L-011 are not on the page. The chalk's three marks and the open gap stay this halt's labor. Karin refuses the closed row (L47, L91).

## Hard-fail checks

| Check | Result |
|---|---|
| style_check.py | **PASS** |
| Em dash (U+2014) | **PASS**. Count 0. Title uses a colon. En dash 0. |
| Length under the 2000-word floor | **No**. 3025. |
| Banned pivots | **PASS**. The two v1 sites are gone. No "not" remains. Clears, same rulings as v1: L49 "would only spend" is an adverb; L143 "damp only at the roots" is an adverb; L131 "No name attached itself..." is one absence; L131 "none of hers" is mid-sentence with Karin as the subject; L139 "neither eyes nor a word"; L147 "warm and nothing else." No "It's." No "Nothing about..." No "No X. No Y." No "No X. Just/Only Y." |
| Sack count | **PASS**. L13, L21, L107, L135. |
| "Three lacks" | **PASS**. L109 says two, and two are named. |
| Blood returned on the plank | **PASS**. L149 places the return before this morning. |
| Clinic / well / stone re-loop | **PASS**. Absent. |
| Lip, shoe, groove re-loop | **PASS**. The lip is named once, as a past silence (L65). |
| Chapter 72 L135 as the only pinch | **PASS**. |
| Green on the spoke against the shoe | **PASS**. |
| Owed wool count, pale on the nail | **PASS**. L121. |
| Far voice assigned | **PASS**. Refused. |
| Small key's lock | **PASS**. Idle. Box unopened. |
| Chapter 69 L71 and L133 as plot | **PASS**. Absent. |
| "a day" / bills / "the second plant" / "the third move" | **PASS**. Absent. |
| "Buyer" / "table" | **PASS**. Both absent. |
| L-008 / L-009 / L-010 / L-011 asserted as settled law | **PASS**. |
| Chalk woman's closed row as new law | **PASS**. L91 writes a gap. The new sentences in her mouth stay her practice. |
| New sentence introduces a pivot, a seven-word lift, a copied beat, a count or clock error, or new law | **PASS**. See the scan and the fix table. |
| Seven-word runs shared with any earlier chapter or with a Chapter 70-74 draft | **PASS**. 0 in all four modes. |
| New seven-word runs shared with v1 | **PASS**. 0. Shared runs with v1 are the unchanged sentences, which v1 already cleared. |
| Duplicated beats | **PASS**. The rub touch and the exit portrait are gone. The cuff sentences are the residue v1 left optional. |
| Process words; Rule 27 / 30 / 32; Q-12; A-7 | **PASS**. |
| Phone-friendly paragraphs | **PASS on length.** 80 blocks. Longest **70** words (L9). No block over 70. Thirty-nine blocks carry more than four sentence-enders. The two blocks v1 named are split. Not a hard fail, same ruling as v1. |

### Seven-word scan

Corpus for the full file: every file in `chapters/current` (Chapter 1 through Chapter 74), plus drafts `chapter_70_v1`, `chapter_70_v2`, `chapter_71_v1`, `chapter_71_v2`, `chapter_72_v1`, `chapter_72_v2`, `chapter_73_v1`, `chapter_73_v2`, and `chapter_74_v1`. This v2 file was not in that corpus.

Tokenizers, all lowercased, hyphen a break, Unicode letters kept:

1. Raw: apostrophe is a break.
2. Apostrophes kept inside the word.
3. Apostrophes stripped.
4. Apostrophe split as its own token.

Shared runs of 7 or more with that corpus: **raw 0, kept 0, stripped 0, apostrophe-as-token 0.**

v1 was then added. Every 7-gram that also appears in v1 sits inside a sentence the diff did not change. The 7-grams that exist in v2 and not in v1 were checked against Chapter 1 through Chapter 74 and the Chapter 70-74 drafts: **0 hits in all four modes.** Those new runs also include the joins onto the unchanged neighbors. Six-word echoes in the new runs: **0** in all four modes.

### Six-word echoes against Chapter 1 through Chapter 74 (not a hard fail)

None, in any of the four modes.

## Must-fixes

None.

## Should-fixes

None that block. The cuff sentences at L137 were left by the revision order. They are the same residue v1 marked optional. Do not treat them as a required v3. Do not treat the chalk's three marks, the open gap, the boy, or the spare-rope call as law. L-009, L-010, and L-011 remain `proposed`. L-008 stays `approved (contested)` and off this page. The pale stays the Chapter 72 seat. The pinch is Chapter 72's boot. The box stays the lock. "Buyer" and "table" stay in the Rain man's mouth only. Do not adopt "a day," "the first bill," "the second bill," "the second plant," or "the third move." Do not build on Chapter 69 L71 or L133. Do not assign Chapter 74's far voice.

## Beats

No approved Chapter 75 plan. Claims below are from the v2 writer report, verified against the page and the diff.

| Beat (writer architecture / Chapter 74 handoff) | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| Same morning after warm pads; she leaves the lip for the boards | Hit | L3-L9, L121. |
| Three sacks down, one still riding; green still on a spoke | Hit | L11, L13, L21. |
| Bare shoulder arrives on the older scuffs, without the rub touch | Hit | L15. The deletion is the v1 should-fix. |
| Chalk woman tries to match hearing, plant, and witness, including a scrape | Hit | L21, L39-L45, L59. Her practice stays a default. |
| Karin steps onto the first plank and blocks the scrape | Hit | L67-L73. |
| Agreement stays off the scored lines; a gap is written | Hit | L47, L79, L91-L95. |
| Remaining sack leaves; far-row sack is another load | Hit | L107, L135. |
| Two lacks, not three | Hit | L109. |
| Chapter 74's far call stays unassigned | Hit | L19, L131, L141. |
| Pale still on the nail; blood is the return from before this morning | Hit | L121, L149. |
| Rise stays unentered; key stays idle; hedge foot is ahead, with no "once this color" | Hit | L49, L125, L139, L149. |
| L-008 through L-011 held open; no buyer / table; no seal | Hit | absent |
| Chapter 69 hunt-payment line and stone line left alone | Hit | absent |

## New lore

New facts for the author. These stay unapproved, and they stay off the law. v2 does not add a fact v1 had not already staged, except the corrected counts.

| Item | Where | In story book / decisions / approved lore? | Action |
|---|---|---|---|
| An unnamed woman scores loads with chalk and a stick. She wants hearing, plant, and witness as three marks. She writes an open gap instead. | L19, L39-L47, L91 | No. Not L-009. | **Flag. Default. Not a statute.** |
| A thinner line, open at one end, marks the refused witness. Plant stays on the iron. | L91-L95, L135 | No. | **Flag. This halt. Do not make the open end a rule.** |
| An unnamed boy waits on her scores. A man calls for a spare rope. | L55, L75, L95, L141 | No. | **Flag. The spare-rope man is not Chapter 74's far voice.** |
| Karin blocks the scrape. Green stays on the iron. | L67-L79 | The green's place is Chapter 73. The refusal to join his story is Chapter 74. | **Flag. This chapter's event. She has not accepted "three marks" as law.** |
| This load arrives with three sacks already down and one still on the cart. That last sack then leaves. | L13, L21, L107 | No prior count of this load. | **Flag. The tally of this morning's cart. Not a road law.** |
| "A day," "the first bill," "the second bill," "the second plant," "the third move," "overnight," "since before this color," "once this color," blood returning on the plank | absent | v1 review | **Not on the page. Do not adopt.** |

## style_check rerun

Verdict: PASS · fails: none · rates per 1k: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0 · similes: 0 · warnings reviewed: none

## Continuity checklist

1. Kinship: ok. No kin terms. The name under the lock stays unprinted. Shinjirō is off the page.
2. Elapsed time: ok. Same morning after Chapter 74. The blood return is before this morning. The unstaged "before this color," "overnight," and "once this color" lines are gone. No "a day." No age.
3. Season: n/a. No month. Heat in the packed dirt. Damp at the rope ends and at the grass roots.
4. Heads: ok. Karin, the chalk woman, the brim on the horse, the bare-shouldered man, the boy, and later a man calling for spare rope. The rise pair is off the page. The room is off the page. Chapter 74's far voice is not a body present.
5. Plan arithmetic: ok. No approved plan. Three down, one riding, then that sack leaves. Two lacks. One pinch remains Chapter 72's.
6. Law and magic: ok. The cold's seat is the old one. No seal. Box not opened. No ice. The key does no work. The chalk marks are her labor. The blood's clock matches Chapter 71 and Chapter 72.
7. Geography: ok. She leaves the lip for the boards. The shoe and the groove are not restaged. The rise is not entered. The hedge foot is ahead and not entered. No new place name.
8. Source canon: ok.
9. Out-of-world words: ok.
10. Repeated devices: ok. The rub touch and the exit portrait are cut. The cuff sentences are the residue already judged.
11. Names: ok. Karin. The others stay unnamed.
12. `rules.md`: ok. style_check clear. No moon beside any lab child. No lab child on the page.

## Recurring issues checked (from Chapter 70 through Chapter 74, and from the v1 review)

- Em dash anywhere in prose: **clear** (0)
- En dash: **clear** (0)
- Banned pivots: **clear** (v1 sites fixed)
- Elapsed "a day": **clear**
- "the first bill" / "the second bill" / "the second plant" / "the third move": **clear** (absent)
- L-009 / L-010 / L-011 as settled statute: **clear**
- L-008 Mei ratification invented: **clear**
- Small key's lock rewritten: **clear**
- "Buyer" / "table" outside the Rain man's mouth: **clear** (both absent)
- Chapter 69 stone line and hunt-payment line: **clear**
- Clinic, well, stone: **clear** (absent)
- Nail count, pale seat: **clear**
- Hide against Chapter 72 L135: **clear**
- Green on the spoke against the shoe: **clear**
- Far voice assigned: **clear** (refused)
- Sack tally and the lack count: **clear** (v1 sites fixed)
- Blood clock: **clear** (v1 site fixed)
- Seven-word lifts, four modes: **clear** (0 / 0 / 0 / 0 against Chapter 1-74 and the Chapter 70-74 drafts; new runs also 0 against v1)
- Six-word echoes: **none** against Chapter 1-74
- Process words / Rule 27-32 / Q-12 / A-7: **clear**

## Summary for the writer

0 must-fixes. The v1 hard fails are fixed, and the new sentences do not add a pivot, a seven-word lift, a copied beat, a bad count, a bad clock, or a new law. Ready for beta.
