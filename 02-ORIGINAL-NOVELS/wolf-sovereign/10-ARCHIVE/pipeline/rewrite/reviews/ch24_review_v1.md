# Chapter 24, editorial and continuity review (rewrite v1)
File: wolf-sovereign/_pipeline/rewrite/drafts/chapter_24_v1.md · SHA-256: ae2b7ab98daf4b6f36f788c927849752d13669e836976aa9fc7c3c0681796fd9 · Words: 3249 · Reviewed: 2026-12-02
Expected SHA-256: ae2b7ab98daf4b6f36f788c927849752d13669e836976aa9fc7c3c0681796fd9 · **Actual matches.**
Draft commit reviewed: `c934a4006ffade48c3fd47beb4f716cf17f1c34b`
Artifact: `/opt/cursor/artifacts/chapter_24_v1.md` · same SHA-256 · byte-identical.

Not fully cold: this review read the story book path, REWRITE_RULES, CANON_RECONCILIATION notes in the writer file, open questions, foreshadowing, book1_outline_v3 Ch24 beats, rewrite Ch23 v3 (sha f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b, confirmed on this branch), Ch23 reviews v1–v3, Ch22 v1 and Ch21 v2 for the bridge, `chapter_24_v1_notes.md`, `style_check.py`, and an independent seven-word scan in four tokenizers against the highest rewrite draft of every chapter from Ch6 through Ch23. Full read of the v1 prose before scoring. Did not edit the draft. Did not touch canon or story book files. Did not merge or promote.

## Story so far (what the reader knew)
Ch23 v3 closes on the same hard light that followed Ch22’s first pale. Hale and six are under the count. One hollow coat and one denser spent body are cooling on the funnel floor. The refused middle is a wet mark, not a third death. The denser knot, Burr inside it, is buying the scrub’s lower seam downhill. Burr’s look-back is filed and unpaid. Near coat is usable at about one length. Far wind is blank. The tall shape is shut. The high place’s notice and the quieter count are unpaid. The wrong brightness on the high tooth stays shut. Mother and Moss stay off the shelf. Unresolved, and still not law: soft-hold, Hale’s terms, Burr’s split, the lee move, the hollow kill, the tall brace, the offering refused, the field notice. Held and unpaid: HYBRID (felt only), M-5/R-32, D-23, Q1, OQ-08, D-10, D-13. Ch23’s ten open questions stay open.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “Spent coats cooled on the funnel floor.” (L3). “Hard light still pinned the scrub’s lower seam.” (L5). The hold continues. No pocket dump. |
| 2 | Atmosphere | 9 | Hard-light steam, cooling blood, near coat at one length, blank far wind, mesh on the lip, dry wall coats, pale-tooth pads (L5–L13, L47, L57–L63, L115–L125). |
| 3 | Prose quality | **8** | `style_check.py` PASS (3249 words; did_not 0.31 / looked_at 0 / the_way 0 / em_dash 0; soft warn words < 3300). Comedy/Competence ×3 (L17, L111, L207). Reviewer, kept, and stripped seven-word scans are clean. **Hard fails:** L133 and L191 and L195 negation stacks, plus three new apostrophe-split seven-grams (L175, L225, L283). Voice is otherwise in the schemer register. The stacks and the lifts keep this under 9. |
| 4 | Suspense | 9 | Spent-count, truce, old she-wolf’s unsettle, alone-call, Hale’s line, first upward hold (L23–L51, L67–L103, L131–L147, L179–L207, L217–L235, L279–L287). |
| 5 | Mystery and foreshadowing | 9 | Wrong light shut and unexplained (L53, L139). Notice and quieter count unpaid (L9, L205, L275, L285). Call sender shut (L179–L181, L253). Meat/heart not causal (L77, L257). Nose limit uncaused (L7, L125, L255). Tall shape shut (L73, L91). M-5 still only the refusal to bow (L49, L161, L205). |
| 6 | Character introduction | 9 | Scout and tap-hook by hook and mesh. Hale by the split ear and the six. Broad coat by the rubbed weave. Old she-wolf by milk-film, clear eye, three good legs. Thinner upright by dry coat and a different rub. Burr stays in the downhill knot. Adults unnamed. |
| 7 | Emotional investment | **8** | The new costs land: “Cheap. Living through a notice you cannot put back is the price that stays.” (L147). Hale’s “We walk your count” (L217). The bow stays refused (L205, L279). Undercut by the young-coat blank lesson replayed from Ch23 v3 L281 (L39) and by a third mother/Moss shelf-close in the same end slot as Ch22 L293 and Ch23 v3 L289 (L259). |
| 8 | Worldbuilding clarity | 9 | Place words only. No Lichen, Wren, Thorn, Peak, Barrens, aura, Soul, level, keepers, tribute, Order, Crag-kin, Warden, shrine, council. “Old order” at L151 is the ridge/meat/hold phrase, not a faction name. Clock and counts hold (see below). |
| 9 | Magic or power-system clarity | 9 | Tall shape stays shut. Private sense holds nearby breaths and does not restore far smell (L19, L27). Belly weight and the missed wind are paired and left unpaid (L77, L257). Notice, quieter count, and the call stay felt and unpaid (L9, L159–L161, L205, L283). No rank step is named. |
| 10 | Action readability | 9 | Who is on the shelf stays readable through three arrivals (wall, old she-wolf, thinner upright) and two departures. The denser knot stays downhill and off the talk (L41, L233). |
| 11 | Pacing | 9 | Six movements on one hard light, each with a new price. Phone paragraphs: 0 at or over 70 words. Three sit at 45–48 (L11, L231, L275). Hard cap held. |
| 12 | Chapter ending | **8** | The new exit is real: he sets the crook one length behind the thinner upright and leaves Hale and the six on the held passes (L279–L287). The last movement still runs Ch23 v3’s exit machine (smell test, mother/Moss, “Count still holds,” quieter count on the lip, scrub’s lower seam, “this hard light’s X was enough”). See must-fix 6. |

## Must-fixes
1. **[style: No X. No Y.]** L195: "No mesh smell. No wall urine braid." Two consecutive “No” sentences. Same tic as Ch8 v1 “No stone edge. No throat closing.” Source: `_pipeline/rules.md` banned “Not X. Not Y.”; rewrite hard-fail list. **Fix:** `The thinner upright’s dry musk came into usable range and stayed thin and true. Mesh smell stayed out of it. The urine on the hooks was a different braid. He filed the difference and left the cause shut.`
2. **[style: X. Not Y.]** L133: "Flat. Checking. Not asking." Ch21 v2 L191 is only “Flat. Checking.” The added “Not asking.” is the pivot. Source: rewrite hard-fail list (‘X. Not Y.’); Ch14 v1 “A small hold. Not a clean one.” **Fix:** `Flat. Checking.`
3. **[style: Not X. Not Y. stack]** L191: "The high place has never looked this way for a leftover," she said. "Never for a mouth that kept a funnel against its own." The second sentence only restacks the negation. Charged as the “Not X. Not Y.” family (Ch8 v1 treated “No X. No Y.” as that same tic). Source: `_pipeline/rules.md`; this gate’s negation list. **Fix:** `“The high place has never looked this way for a leftover,” she said. “A mouth that kept a funnel against its own sits outside that filing. I have watched notices price coats. I have not watched a call walk down after one.”` This also drops “Soft ends there too.” (should-fix 1).
4. **[hard fail: new apostrophe-split seven-grams]** Three hits. Reviewer, kept, and stripped modes are clean. Under this gate a new split-mode seven-gram fails the way a new split hit would have failed Ch23 v3. The eight Ch23 v2 split hits were grandfathered for Ch23 only. They are not in this file and do not cover these three. Manager’s list of three: **confirmed exact set.** No extras. None missing.
   - L175 "The tap-hook’s mesh stayed low." Split seven-gram `the tap hook ' s mesh stayed` = Ch21 v2 L67 "The tap-hook’s mesh stayed down." **Fix:** `The broad coat’s hooks stayed down. Torn mesh on the tap-hook held low. Clear eye from the old she-wolf held the thinner upright the way she held unfinished middles, and left the filing unnamed.` This also clears should-fix 2 on the same line.
   - L225 "The scout’s streak found him." Split seven-gram `the scout ' s streak found him` = Ch21 v2 L189, the same sentence. **Fix:** `The scout’s streak cut to his muzzle.`
   - L283 "Denser coats already owned the scrub’s lower seam under hard light" Split seven-gram `the scrub ' s lower seam under` = Ch23 v3 L313 "bought the scrub’s lower seam under a hard light". **Fix:** use the L283 sentence in must-fix 6.
5. **[duplicated beat: young-coat blank lesson]** L39: "One young coat sniffed toward the hollow cooling and found nothing the blank would give. A noise tried to rise. Hale set her jaw over that muzzle until quiet returned. The coat learned and stayed." Ch23 v3 L281 already finished this lesson: "One young coat sniffed toward the spent hollow on the floor and found nothing smell would give Ash. Panic lifted. Hale pinned that muzzle until the noise stopped. The coat took the lesson and stayed put." Shared reviewer six-gram `one young coat sniffed toward the` (not itself a hard fail). The beat is the same sequence, replayed after Ch23 closed it. Source: this gate’s duplicated-beat rule; Ch23 v1 hard fail on the same lesson vs Ch22. **Fix:** delete L39. L31–L37 already has the six living, under the count, and quiet.
6. **[duplicated beat: Ch23 exit reprinted]** The last movement restages Ch23 v3’s closing inventory with the nouns swapped. Source: this gate’s duplicated-beat rule; Ch23 v1 ending score for the same defect against Ch22; Ch23 v3 passed only after that cadence was broken.
   - L255 "Thin. True. Close. Above the cut, the far crack gave blank. Below, scrub steam gave only color and movement. Sort still refused to arrive in the face." parallels Ch23 v3 L283.
   - L259 "Behind the living shelf sat older prices. Blood of his mother on loose stone. Moss finished under black water, sour-sweet and done. He kept both off this lip. Coats that still breathed already owned the hold. Memory could wait its turn." parallels Ch23 v3 L289 and Ch22 L293.
   - L271 "Count still holds," she said. "Young coats held. Passes held. The high place called. Past that call is another price." parallels Ch23 v3 L295 "Count still holds… Past that look is another price."
   - L275 "On the lip the quieter count stayed with him." parallels Ch23 v3 L315 "The quieter count stayed with him on the lip." Reviewer six-gram `the quieter count stayed with him`.
   - L281 "Hale held the split ear flat… Six neat pads… near coat stayed thin… scent stayed empty." parallels Ch23 v3 L311.
   - L283 seam sentence: the split seven-gram in must-fix 4, inside Ch23 v3 L313’s sentence.
   - L287 "Downhill denser buying could wait. This hard light’s truce was already enough to follow upward." parallels Ch23 v3 L317 "The denser knot’s downhill buy was a later problem. This hard light’s hold was enough to carry into the next filing."
   **Fix:** keep the new facts (alone walk starts, Hale and the six stay, call unpaid, denser knot still downhill) and replace the echoed sentences. Apply as:
   - L255: `He tested the air on the approach once. Close musk held. The cut and the downhill steam still gave him sight, and nothing else to sort.`
   - L259: `He left his mother’s blood and Moss’s finished coat off this lip. Living breath already owned the hold.`
   - L271: `“Young coats held on the passes,” she said. “The high place has called. The next price sits above this shelf.”`
   - L275: `Hard light still pinned the rise. The denser knot took its steam farther down, and Burr’s wrong-sweet thinned inside that retreat. Notice and the quieter count both stayed unpaid on him.`
   - L281: `At the shelf’s kept edge Hale held the split ear flat. Six neat pads pressed the quiet the talk had bought.` Delete the nose/cut pair here. L7 and L125 already hold the smell limit.
   - L283: `Beside that unpaid notice, the call stayed on him. Denser coats already owned the downhill stone under the same hard light that had priced this truce.`
   - L285: `On the first upward stone the quieter count came with him, still unnamed. Hard light held. The call still wanted a mouth.`
   - L287: `The downhill knot could keep its seam. He followed the truce upward.`
   Rescan all four tokenizers after this block. Do not keep a seven-token run from Ch6–Ch23.

## Seven-word scan (full v1 vs highest Ch6–Ch23)
Priors: ch06 v1, ch07 v2, ch08 v2, ch09 v1, ch10 v2, ch11 v1, ch12 v2, ch13 v1, ch14 v2, ch15 v2, ch16 v2, ch17 v2, ch18 v1, ch19 v1, ch20 v1, ch21 v2, ch22 v1, ch23 v3.
Ch23 v3 sha on this branch: `f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b` · **matches expected.**

| Tokenizer | Unique shared ≥7 | Verdict |
|---|---|---|
| reviewer (`[A-Za-z0-9']+`, case-insensitive, hyphen splits, curly apostrophe outside the class) | **0** | **PASS** |
| apostrophes kept (curly normalized to straight inside the token) | **0** | **PASS** |
| apostrophes stripped | **0** | **PASS** |
| apostrophe-split (`'` as its own token, hyphen still splits) | **3** | **FAIL** |

Maximal split-mode runs: 3, each length 7. No longer run.

### Apostrophe-split seven-grams (manager list)
| # | 7-gram | Ch24 line | Source | Manager |
|---|---|---|---|---|
| 1 | the scrub ' s lower seam under | L283 | Ch23 v3 L313 | confirmed |
| 2 | the tap hook ' s mesh stayed | L175 | Ch21 v2 L67 | confirmed |
| 3 | the scout ' s streak found him | L225 | Ch21 v2 L189 | confirmed |

Reviewer-mode shared six-grams: 29. Not a hard fail. The ones sitting under the must-fixes are `one young coat sniffed toward the` (L39, Ch23 v3), `the scout s streak found him` (L225, Ch21 v2), `the quieter count stayed with him` (L275, Ch23 v3), `lower seam and kept buying it` (L275, Ch23 v3), `the scrub s lower seam under` (L283, Ch23 v3).

## Open lore / held items
HYBRID stays felt-only. No lore labels on the page. M-5 / R-32, D-23, Q1, OQ-08, D-10, D-13 unpaid. Wrong light unexplained (L53, L139). Meat/heart never causal (L77, L257: "Filling had never returned the wind. He left that pairing unpaid"). Nose partial return uncaused (L7, L47, L125, L255). Tall shape shut, not described as a form (L73, L91).

Ch23’s ten open questions stay open. This draft does not answer them:
1. HYBRID through Ch23 (labels off) — still open. Ch24’s extension is a new default, not a ruling.
2. Title “The Pass Battle” — not reopened.
3. Clock, first pale into hard light — continued, not made law.
4. Young coats to the lee — still a default. They are behind the groove again (L11, L211).
5. Hollow kill singular — count held, still a default.
6. Tall brace — stays shut. OQ-08 unpaid as law.
7. Offering refused — smear filed “as stone work, not as law” (L109). Still a default.
8. Field notice — unpaid. Not named as Peak or Warden.
9. Ch22 / Ch21 / Ch20 questions (soft-hold, Hale’s terms, Burr’s split, felt framing, partial smell, hearing mouths, push vs tear) — unsettled.
10. M-5 / R-32, D-23, Q1, OQ-08, D-10, D-13, wrong light, meat/heart, nose — held.

### Clock / counts
- Opens on Ch23’s hard light (L5 "Hard light still pinned"). Same light through the talk and the first upward hold (L49, L57, L213, L275, L285). No yesterday, morning, or night skip.
- “Soft sat nowhere yet” (L49, L213) and “before soft” (L45, L67) match the cycle already on the page in Ch22: hard light, then a later soft. They do not reopen the soft that ended before first pale.
- Denser knot is downhill from the first line (L5, L41, L233, L275). Quieter count stays unpaid (L9, L193, L275, L285).
- Hale plus six throughout (L11, L31–L35, L211, L219, L223 "Hale plus six", L263, L281). The six are not counted as seven.
- Spent coats: "One hollow coat. One denser spent body." (L13) and "two spent coats" (L29). The refused middle is a smear (L13, L109), not a third body. Denser knot unnumbered.
- Burr stays with the knot. His earlier look stays unpaid (L41, L233). He is not on the shelf.
- Old she-wolf’s three good legs match Ch21 v2 L81 and L223. “She had crossed under the same truce shape the scout had priced once before” (L153) matches that one Ch21 crossing, not a second history.
- Broad coat’s spoken “Paths stay priced” (L85) matches Ch21 v2, where the broad coat can say a short wolf line while longer sense arrives as clicks the scout translates.

## Should-fixes (non-blocking once the must-fixes are in)
- **[soft-light phrase]** L137 "Soft ends where that look begins." and L191 "Soft ends there too." Ch23 v1 failed “Soft ends somewhere past that look” as a clock line under hard light. Ch23 v3 passed with that phrase gone. Here the narrator clock is right, and L139 already says the unfinished middle stays shut, but “Soft ends” can be read as the failed clock. Must-fix 3 clears L191. **Suggest for L137:** `“I felt it from my side of the tooth,” she said. “The mountain has forgotten coats for winters. It does not forget like that. The forgetting stops where a look like that begins.”`
- **[adjacent stack]** L175 "without soft, without a name that would pretend the filing was settled." Not charged as ‘not X, not Y’. It is the same shape with “without.” Must-fix 4’s replacement clears it. Do not put the pair back.
- **[phone paragraphs]** L11 (45), L231 (48), L275 (45). Under the 70-word cap. Split L11 after “shoulder.” Split L231 after “leftover coat.” The L275 replacement in must-fix 6 shortens that one.
- **[smell passes]** Near/far is confirmed at L7, L19, L27, L47, L125, L255, and L281. Keep L7 and the miss at L125. The must-fix 6 cuts cover L255 and L281.
- Word count 3249. Floor of 3,000 held. `style_check` warn only (`words 3249 < target 3300`).
- L109 "not as law", L167 "Dry coat. No mesh.", and L279 "not a theft remade" are single contrasts. Left unflagged.
- L159 "priced him as taste the high stone could finally take" is his filing of a cost. L205 refuses a spendable reason. Keep it unpaid. Do not let a v2 rewrite turn the taste into the notice’s mechanism.

## Hard-fail checklist
| Check | Result |
|---|---|
| Banned pivots / stacks | **FAIL** — L133 "Flat. Checking. Not asking."; L191 "Never for a mouth…"; L195 "No mesh smell. No wall urine braid." |
| Em dash (U+2014) / en dash | **PASS** — em **0**, en **0** |
| Unapproved lore as settled canon | **PASS** (defaults flagged, not printed as story book law) |
| Continuity vs Ch23 v3 / story book | **PASS** on bodies, props, and place |
| Count or time contradictions | **PASS** — hard light continues; Hale + six; one hollow and one denser; denser knot downhill; quieter count unpaid |
| Canon or story book file changed | **PASS** — `origin/main...HEAD` at review is only `chapter_24_v1.md` and `chapter_24_v1_notes.md` |
| `style_check.py` | PASS; rates did_not 0.31 · looked_at 0 · the_way 0 · em_dash 0; warns [words 3249 < target 3300] |
| Word floor ≥ 3,000 | 3249 |
| Phone-friendly paragraphs | **PASS** on the hard cap — 0 ≥70. Should-fix: 3 at 45–48. Max 48 (L231). |
| Duplicated beats | **FAIL** — L39 young-coat lesson; L255–L287 Ch23 exit inventory |
| 7+ word lifts (reviewer / kept / stripped) | **PASS** — 0 |
| 7+ word lifts (apostrophe-split, new) | **FAIL** — 3, listed above. Not grandfathered. |
| Ch23’s ten open questions | **PASS** — still open |
| Held items unpaid (HYBRID, M-5/R-32, D-23, Q1, OQ-08, D-10, D-13; wrong light; meat/heart; nose) | **PASS** |

## Beats (outline Ch24, proposal spine, felt-only)
| Beat | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| Aftermath; dead counted on both sides | Hit | L13–L29. Two spent on the floor. Farther scrub stains stay unnamed because the blank will not name them. |
| Scout brokers passes / sanctuary for the young coats | Hit | L67–L103, L227. Wording is “passes held” / “quiet hold,” not tribute or Crag-kin. Default, not law. |
| Old she-wolf unsettled that the high place looked this way | Hit | L131–L147, L191. Her witness. Not a rule. |
| A caller under truce: Ash, up, alone | Hit | L165–L207. Thinner upright, dry coat, no mesh. Sender shut. Default, not law. |
| Hale and the six choose his count | Hit | L211–L235. “We walk your count.” Wall agrees. Default, not law. |
| Transition toward the high place | Hit, and it collides with the exit problem | L249–L287. The step is the right beat. The sentences around it reprint Ch23’s close (must-fix 6). |

## New lore
| Item | Where | In story book / decisions / approved lore? | Action |
|---|---|---|---|
| Quiet-hold / passes held for Hale and the six, under Ash’s count, on the wall’s seams | L81–L97, L227–L235 | No. Outline sanctuary beat is proposal. | Flag. Not law. |
| Truce shape: name it, hooks down, walk / speak / leave, finish before the next soft | L67–L71, L121, L173 | No. Ch21 had one truce crossing. This staging is new. | Flag. Not law. |
| Thinner upright from higher stone; dry coat; no mesh; different rub; call to walk up alone; sender shut | L165–L207, L249–L253 | No. Outline shrine-keeper beat is proposal. | Flag. Not law. |
| Old she-wolf: the high place has never looked this way for a leftover; she has not watched a call walk down after a notice | L137, L191 | No. Her witness. Outline Warden beat is proposal. | Flag. Not law. Do not stack the nevers (must-fix 3). |
| “We walk your count” / whole line or no line; he starts up alone while they stay | L217–L235, L279 | No. Outline Ch25 still has him bring them. | Flag. Not law. Umair’s split for Ch25. |
| Fresh weight read as taste the high stone could take | L159 | No. Filing only. L205 refuses a reason. | Flag. Not the notice’s mechanism. |
| Title “Truce”; HYBRID extended with no labels; same hard light through the first upward hold | title, L5–L287 | No. | Flag. Not law. |

No story book file was edited. No lore-log line was added.

## style_check rerun
Verdict: PASS · fails: [] · rates per 1k: did_not 0.31 · looked_at 0 · the_way 0 · em_dash 0 · warnings reviewed: words 3249 < target 3300 (floor held; not a hard fail).

## Recurring issues checked (from Ch21–Ch23 reviews)
- Em dash: clear.
- “Not X. Not Y.” / “No X. No Y.” / “X. Not Y.”: found (must-fixes 1–3).
- “Soft ends” clock phrase: found as wording risk (should-fix 1). Narrator clock itself is clear.
- Hollow count drift: clear. Singular hollow, one denser.
- Seven-word lifts in reviewer mode: clear. Split-mode: found (must-fix 4).
- Young-coat blank lesson replay: found (must-fix 5).
- Mother/Moss and smell-test close: found (must-fix 6).
- HYBRID labels, meat as cause, nose cause, wrong-light explanation, M-5 answer: clear.
- Ch22/Ch23 defaults printed as law: clear. They are continued as practice and flagged.

## New facts for the author (defaults / page facts; not approved canon)
- Same hard light as Ch23’s close, through the count, the talk, and the first upward step. Next soft has not arrived.
- Two spent on the floor: one hollow, one denser. Refused middle remains a smear. Hale and six living, under a count. Denser knot downhill. Burr’s look unpaid.
- Scout names a truce. Hooks stay down for the length of the talk. Passes held as a quiet hold. The agreed line is Hale and the six under Ash’s count, on seams the wall holds.
- Old she-wolf returns under that truce, unsettled, and leaves toward the pale tooth. The pocket still waits.
- A thinner upright brings a call: walk up, alone. Who sent it stays shut. Ash says he hears it and does not bow.
- He takes the first upward hold behind that upright. Hale and the six stay on the shelf.
- Notice, quieter count, wrong light, tall shape, belly weight, and the missed far wind stay unpaid.
- None of the Ch22 or Ch23 defaults (soft-hold, Hale’s terms, Burr’s split, lee move, hollow kill, tall brace, offering refused, field notice) become law here. Ch23’s ten questions stay open.

## Minimal concrete fixes for a v2
Apply must-fixes 1 through 6 as written. Then:
1. Replace L137’s “Soft ends where that look begins.” with the should-fix sentence, so the failed Ch23 clock phrase does not return.
2. Rescan Ch6–Ch23 in all four tokenizers. Reviewer, kept, stripped, and split must all be 0 shared seven-grams. Do not treat Ch23’s eight grandfathered split hits as cover.
3. Re-run `style_check.py`. Keep the word count at or above 3,000, em dashes at 0, and the negation stacks out.
4. Do not add a cause for the notice, the quieter count, the wrong light, the tall shape, the meat, or the nose. Do not print a Ch24 default as law.

Those edits clear the hard fails and are what lifts prose, emotional investment, and the ending back to 9, if nothing new is introduced.

## Verdict: FAIL
Lowest: Prose quality 8 · Emotional investment 8 · Chapter ending 8 · pass_min: 9 · must-fixes: 6 · hard fails: negation stacks (L133, L191, L195); apostrophe-split seven-grams (L175, L225, L283); duplicated beats (L39, L255–L287) · em dash count: 0 · style_check: PASS

This FAIL covers SHA-256 ae2b7ab98daf4b6f36f788c927849752d13669e836976aa9fc7c3c0681796fd9 only. Any edit voids the hash. **Not a merge. Not a promotion.**
