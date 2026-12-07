# Chapter 45, independent cloud editorial and continuity review (draft v1)
File: `_pipeline/drafts/chapter_45_v1.md` · Expected SHA-256: `1d07de085310f3aa0bc6c0b8c0fcce2942aa57ae203ffebb8a651950d241b5c8` · Actual SHA-256: `1d07de085310f3aa0bc6c0b8c0fcce2942aa57ae203ffebb8a651950d241b5c8` · Words: 3294 · Reviewed: 2026-12-07
not cold: cloud gate on these exact bytes. Sources: promoted chapters 1–23; highest passed drafts through Ch44 (Ch41 v2 editorial PASS, Ch42 v3 SHA `d979f8d2d4a78254899fbbd5fe3b9752fbebe000e8782fd4344cd421697433c0`, Ch43 v1 SHA `86e1b24249bab78d80e29282f4930f6cc5f78f35c3e34fba451778af32e1ad42`, Ch44 v2 SHA `8fe7aa5c182c927f9e30fa8d23dfaf9b79b8c14a9b8a4a585f4f89fce4e3a9f3`); `ch43_review_cloud_v1.md`; `ch44_review_cloud_v2.md`; gate ledger through Ch42; `config.json`; `rules.md`; `voice.md`; `continuity.md`; `decisions.md` D-24; `lore_log.md` L-114–L-140 (all proposed); bundle `s2-a3_ch43-49.md` Ch45; `ch45_writer_v1.md` and `chapter_45_v1_notes.md` as claims only. Draft bytes left unchanged.

Note on path: this scored cloud gate is `ch45_review_cloud_v1.md` so a later pipeline `ch45_review_v1.md` can sit beside it.

## Story so far (what the reader knew)
Shen Li and the junior are on the border-sites errand. Ch42 hid the binding frames under a choked stair at the waystation, half a day from the ash, and sent a hostile report south. Ch43: mid-sun ash, Mei’s third leaf read aloud in her voice, first shadow road on the guardian’s floor (felt, not seen; light breaks it; strain at half the usual reach; fresh stain). Ch44: noon-cast on the walk north, two riders catch the long tongue and ride south toward that stain, dusk ash on the pale strip, full due left unnamed, robe across his back as he goes down. Cord still 20. Token, iron twist, three leaves. Opens here in the dark on that ash.

## Mechanical checks
| Check | Result |
|---|---|
| Expected SHA-256 | `1d07de085310f3aa0bc6c0b8c0fcce2942aa57ae203ffebb8a651950d241b5c8` |
| Actual SHA-256 | `1d07de085310f3aa0bc6c0b8c0fcce2942aa57ae203ffebb8a651950d241b5c8` (match) |
| Words | 3294 (style_check; inside the 3000–3400 band) |
| Em dash (U+2014) | **0** |
| En dash (U+2013) | **0** |
| Straight quotes | **0** |
| Phone-friendly paragraphs | word cap held: 135 paragraphs, longest is L239 at 70 words, none over 70. Many blocks run 5–8 short sentences (voice asks for 1–4). Two extra blank lines (before L168 and before L197) act as scene breaks. |
| `style_check.py` | **PASS** (fails: []; warns: left-arm/grip at L69 is the right-palm grip, left arm kept out of the haul; rates: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0) |
| Seven-word runs, four modes | **FAIL.** Against promoted Ch1–23 and the highest passed draft of each of Ch24–Ch44. Reviewer default: 205 distinct shared 7-grams. Apostrophes kept: 199. Apostrophes stripped: 199. Apostrophe as its own token: 217, including split-mode windows that are not 7 words once the apostrophe is removed. Collapsed runs are the must-fixes below. |

Tokenizer note: reviewer default splits on apostrophes and drops them (`junior's` becomes `junior` + `s`). Kept mode leaves the apostrophe inside the word. Stripped mode deletes it and joins (`juniors`). Split mode keeps the apostrophe as its own token. A hit in any mode is a hard fail. Six-word echoes are listed and are not, by themselves, hard fails.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | L3–11 robe, grit, token’s southward heat, and “While the riders are south” pick up Ch44’s collapse and turn it into a choice before the walk. |
| 2 | Atmosphere | 8 | L41–51 and L63 give a real night (thorn, fever tilt, old oil). L47 and L53 then paste Ch42’s daylight track sentence and ruin card into that night. |
| 3 | Prose quality | 5 | No em dash, curly quotes, style_check PASS. The prose is still a collage: an 82-word run with Ch43’s letter reading (L89–95), an 18-word run with Ch42’s track (L47), and Ch28’s cut-cost sentences at L163. |
| 4 | Suspense | 8 | L131–139, the catch that will not lift, is new pressure. L163 spends the cost in Ch28’s words, so the turn the reader has been waiting for arrives secondhand. |
| 5 | Mystery and foreshadowing | 8 | The blank hour (L167–187) and “Her voice was gone” (L229) are the right mysteries. L91 and L235 reprint a leaf the reader already has, and L269 answers which dusk the due falls on. |
| 6 | Character introduction | 9 | L17 the junior’s case for one test; L139 “I can’t” breaks the label voice once; L229–239 Shen Li learns Mei from the shapes once the sound is gone. |
| 7 | Emotional investment | 8 | L229–247 is a real loss. It is blunted because the night reading and the morning reading are Ch43’s paragraph again, so the reader is checking a photocopy instead of losing a voice. |
| 8 | Worldbuilding clarity | 8 | Side track, half a day, choked stair, and refused cellar counts are clear (L37, L47, L53, L65). L269 then names a dusk L37, Ch43, and Ch44 all left unnamed. |
| 9 | Magic or power-system clarity | 8 | Noon-cast is not contradicted (L45: the ash quieted the lean and left the sun’s work). The road is felt, light is the counter, and the cost is on the page. L121–139 (hold past three, stiff catch) is the new craft and is clear. L149 and L151 copy the Ch43 road sentence and the Ch28 choice line, so the new act is harder to see as new. |
| 10 | Action readability | 8 | The seating, the stuck catch, and the pin (L101–157) can be followed. L111–117 is Ch42’s flare count (“One. His ribs took the pull. Two. The spike sat in behind his eye.”) laid over the frame. |
| 11 | Pacing | 6 | The new test sits between a recycled night walk (Ch42’s track and ruin, Ch44’s marker glance and chalk breath) and a recycled letter. The chapter advances once, then replays the bridges. |
| 12 | Chapter ending | 8 | L271, the two lines and the iron weighing both, is the planned document ending, with no reaction line after it. L267–269 names the dusk and restates the lost hour in the paragraph before that image. |

## L-114–L-140 (proposed lore audit)
L-114–L-137 stay **proposed**. L-138–L-140 are new in this draft and are also **proposed**. D-24 lets a Ch30–50 draft stage planned events. Staging them is not the same as calling them confirmed canon. Age 17 is not on the page. Knot seventeen is the cord, not his age.

| ID | Draft handling | Verdict |
|---|---|---|
| L-114–L-134 | sockets and rings refused a number (L65); frames put back under the choke (L261–263); three leaves kept | OK as prior proposed |
| L-135 noon-cast | L15, L45: noon bill still in the blood; ash quieted the lean and left the sun’s work | OK for draft; does not say the sun stopped pinning |
| L-136–L-137 riders | off the page; L49 is Shen Li’s estimate (“would be… or close”), hedged | OK |
| L-138 frame holds past a three-count; catch stiffens | L121–139 | OK for draft (proposed). Matches Ch28 / Ch37: a flare hold lets go at three. This page shows the seated frame not letting go. |
| L-139 Cut on the pin by the foot’s shade; light dies; heavy ash-gray under the foot | L141–157, L259 | OK for draft (proposed). Technique stays unnamed. Feel, not see, is stated, but the sentence that states it is a Ch43 lift (must-fix 22). |
| L-140 lost hour, bitten knot as seventeen’s twin, Mei’s words remain and her voice does not | L178–247, L203 | OK for draft (proposed) on the facts. The Ch30 tail and the letter are copied verbatim (must-fixes 16 and 26). Prose does not say what knot 17 took, and does not call the knot a receipt. |

Open questions that stay open on the page: how many frames, jars, and feet (L65 “He refused those rings a number”); what pulled the wagon (never named); who sealed the recovery sheet (never named). Which dusk the full due falls on does **not** stay open: L269 names it. That is must-fix 1.

## Continuity notes (clock, counts, objects)
- **Clock that holds:** Ch44 ends at dusk on the ash, robe across his back, fever still in him, calm through the sickness. Ch45 opens in the dark on that ash (L3–7). The waystation is the half-day salt-runner’s track off the markers (Ch42 L103, Ch43 L11–29). A hard night pace from full dark to the middle of the night is on the page (L33–51), with two fever stops. Lost hour, then gray morning. That elapsed time is earned.
- **Clock that fails:** Ch44 L41 and Ch45 L37 both leave the full due’s dusk unnamed, inside two days of the dusk ash. From the morning after that ash, “tomorrow’s dusk” is the outer edge of those two days, so the arithmetic can be read as the deadline. It still answers the open question, and it answers it inside a chapter that has already refused to answer it. See must-fix 1.
- **Direction:** markers sit at the ash’s edge (Ch43 L27–31). Leaving the ash for the waystation means crossing them onto the side track. Fresh prints south are the riders’ prints from Ch44 L281, still on the gravel. “The other way” is readable as opposite the wagon cuts, which matches Ch44. The sentence is a lift (must-fix 5), not a reversed map.
- **Counts:** two on the page (Shen Li, the junior). One ridge man on the path, not joined (L35). Riders off page. Cord: twenty known by lump, plus one bitten twin of seventeen, not spoken as 21 (L203). Right palm takes the grit and the grip (L13, L69). Left arm stays out of the haul (L69, L261). Three leaves; the two older ones were never read aloud (Ch40–42), so “He had never owned those bodies as sound” (L243) holds. Newest leaf was heard once, in Ch43.
- **Literacy:** he knows his own charcoal name (L223). The junior reads the leaf. “He learned her from those shapes” (L239) is the hand, while the voice is still the clerk’s. Held.
- **No new proper names. No half-phrase. No torch, feed, meal, inner court, or process word.** “Mid-court cloth” at L49 repeats Ch44’s rider memory in three words. Not a new court.

## Beats
| Beat (from bundle s2-a3 Ch45) | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| Opens on the ash in the dark, robe across his back, junior already rolling it | Hit | L3–11. |
| 1. One test tonight; night walk; cellar by the middle of the night | Hit, prose copied | L17–51. The walk replays Ch42’s track sentence and Ch44’s marker glance. |
| 2. Mei’s leaf read again, heard in her voice | Hit, prose copied | L81–95. Facts are right. The sentences are Ch43’s. |
| 3. Lantern seated; both outlines; past three the lattice tightens; catch stiff | Hit | L101–139. The count at L111–117 is Ch42’s flare count. The stiff catch is new. |
| 4. Foot’s shade touches his; Cut on the pin; light dies; something whole goes | Hit, prose copied | L141–165. The act is the plan. The choice line and the “no edges” cost are Ch28. |
| 5. Lost hour; junior’s line mirrors Ch30; then the bite; he lies down | Hit, tail copied | L167–193. Place is swapped, as the notes say. “His left wrist held to his mouth. Called by name, once. No answer.” is still 13 shared words with Ch30. |
| 6. Morning: twenty-one as seventeen’s twin; two lines side by side; words remain, voice does not; he learns her from the hand | Hit, letter copied | L197–247. The recognition is the right beat. The second full reading is the same Ch43 photocopy. |
| Ending: two lines and the letter under the iron | Hit | L271. Shape: document. |

## Must-fixes
1. **[continuity: which dusk]** L269 “Due by tomorrow’s dusk.”: Ch44 L41 leaves the full due unnamed (“He left which dusk would take a full due unnamed”), and this chapter already did the same at L37 (“He left which dusk would take the full ask unnamed”). The open question is which dusk inside the two-day tether. L269 answers it. Source: Ch43 L75 and L243, Ch44 L41, Ch45 L37, bundle flag that the dusk stays unnamed until the prose is allowed to choose. **Fix:** `The tether still asked inside two days. He still had not named the dusk.`

2. **[seven-word / Ch44 status ritual]** L13 “Healed enough. Protected. The shiny scar on the right palm found the grit and held.”: ten shared words with Ch44 L267 (“Healed enough. Protected. The shiny scar on the right palm”). L69 repeats the seven-word “the shiny scar on the right palm” (Ch44 L55). **Fix L13:** `The left arm under the rag took no part of the push. It had healed, and he kept it covered. Grit met the scar across his right palm and stayed.` **Fix L69:** `Cold bit the scar across his right palm.`

3. **[seven-word / Ch44 dialogue]** L23 “I left the line off every page I have.”: twelve shared words with Ch44 L225, counting the speech tag (`the junior said I left the line off every page I have`). The fact can stay. The sentence cannot. **Fix:** `That floor line is off my pages.`

4. **[seven-word / Ch43]** L31 “Shen Li set his thumb on the token’s cloth.”: matches Ch43 L11 in kept mode as seven words, and in default mode as eight tokens once `token's` splits. **Fix:** `Shen Li set a thumb to the cloth around the token.`

5. **[seven-word / Ch44 glance]** L35 “Fresh prints ran the other way, south, toward the ruins.”: “the other way, south, toward the ruins” is seven words with Ch44 L281, the glance they already took at late light on this same gravel. **Fix:** `Newer marks ran south, toward the ruins, opposite those older cuts.`

6. **[seven-word / Ch44 tether sentence]** L37 “Due again inside two days. He left which dusk would take the full ask unnamed”: nine shared words with Ch44 L41 (`inside two days. He left which dusk would take`). **Fix:** `The tether still had its two days. Which dusk would spend the full ask, he left unnamed, and he put the track under his boots.`

7. **[seven-word / Ch44 walk count]** L43 “He counted it by the junior’s longer stride falling back whenever the track narrowed.”: eleven shared tokens with Ch44 L95. **Fix:** `He counted it again by how far the junior’s step dropped back when the track pinched.`

8. **[seven-word / duplicated Ch42 beat]** L47 “No board named it. Shen Li kept it unnamed, as he had kept the wash and the bend on the older road.”: eighteen shared words with Ch42 L103. This is the side-track introduction replayed whole. **Fix:** `No post gave the track a name. He left it nameless, as with the wash and with that older bend.`

9. **[seven-word / duplicated Ch42 beat]** L53 “Fourth side open to the track. Char under the beam ends.” is eleven shared words with Ch42 L113. The same line’s “beam end, slab, grit over the rest” is seven shared words with Ch43 L15. **Fix:** `Walls stopped near his waist. The open side faced the track. Soot marked where the beams had ended. The stair mouth still wore its choke: a beam’s cut end, then the slab, then grit across what remained, a fall that had already held for one patrol’s boot.`

10. **[duplicated beat, internal]** L59 repeats the ruin card six lines later: “Walls to the waist. Char under the beam ends. Fourth side open to the track they had walked.” “Fourth side open to the track” is a six-word echo of Ch42 L113 and a second pass of L53. **Fix:** delete that reprise, leaving `The open square held starlight and nothing else. The yard belonged to two boys and a test the daybook had already struck once.`

11. **[split-mode / Ch42]** L67 “Same slant as the twist against his ribs. Same slant as the junior’s shuttered bars.”: “same slant as the twist against” is six words with Ch42 L133 (noted only). “same slant as the junior” plus the apostrophe token is a new split-mode seven with Ch42 L291 and Ch43 L7 (`The same slant as the junior’s lattice`). **Fix:** `The cut matched the iron twist at his ribs, and it matched the bars on the shuttered lantern.`

12. **[seven-word / chalk ritual]** L73 “slow in, down low, held, let go” is seven words shared with Ch36 L167, Ch40 L203, Ch43 L87, and Ch44 L73. With the lead-in, L73 is twelve words with Ch44 L73 (`the chalk breath once, slow in, down low, held, let go, and`). L265 repeats the seven and adds `and` to make eight with Ch44. **Fix L73:** `He drew the chalk breath once, low in the belly, and let it out slow. A little color returned.` **Fix L265:** `On the cellar step he drew one chalk breath, belly first, and let it leave him. A quieter hour sat ahead of him before any clerk asked for a clean sentence.`

13. **[seven-word / Ch42 object formulas]** L75 “the lantern at the junior’s belt” and “the twist against Shen Li’s ribs” are seven default tokens with Ch42 L9 and L133, and split-mode hits on the same apostrophes. **Fix:** `The same family as the belted lantern and the iron twist riding Shen Li’s ribs.`

14. **[seven-word / Ch43]** L79 “and opened the daybook on his knee”: seven words with Ch43 L109. **Fix:** `and spread the daybook across his knee for a heading he had not yet written.`

15. **[split-mode / Ch43]** L83 “The junior’s brush stopped.”: split-mode seven `said the junior ' s brush stopped` against Ch43 L159 (“The junior’s brush stopped.”). **Fix:** `The brush halted over the page.`

16. **[seven-word / duplicated Ch43 letter beat]** L89–95 is one 82-word run with Ch43 L47–53, then a separate nine-word run, “Her board still taking strokes behind the west barracks.” L235 prints the leaf again, 53 shared words with Ch43 L49. The plan wants the leaf heard twice. It does not want Ch43’s sentences. Night and morning must use the same new wording, or the voice-loss beat breaks. **Fix, both L91 and L235:** `Laundry tallies keep running. Hands are on the slope list again. A clerk came off the steps and asked by name. The pen he named was the elder’s. The hatch answered him out, then back. Only what I saw went onto this leaf. Your name is here so a start needs nobody else.` **Fix L89:** `He read with the label still on the voice, dry, level, and Mei came through it even so.` **Fix L93–95:** `The leaf ended there.` then `News she could stand on. Her board behind the west barracks was still taking its strokes. A clerk had asked. The hatch had answered.`

17. **[seven-word / Ch44 inventory]** L97 “Names outward. Bodies he could hear only when someone opened a mouth for her.”: eight shared words with Ch44 L57. **Fix:** `Names on the outer face. The writing under them stayed silent unless a mouth lent her the sound.`

18. **[seven-word / duplicated Ch42 hold]** L107 “Inside it, joined at the heels, the denser outline held where the white had laid it. A second edge. Turned a fraction toward the black behind the timbers, and stopped.”: twelve words, then eleven words, with Ch42 L299. Split mode also hits “a finger’s width toward the” against Ch14 L10 and Ch41 v2 L21. **Fix:** `Every honest shadow in the cellar jumped a thumb’s breadth at the iron, then lay flat again. Shen Li’s outer edge hauled toward the frame and held. Inside that haul, heel to heel with it, the denser outline stayed where the white had put it. A second rim. It turned a little toward the black past the timbers, then quit.`

19. **[seven-word / duplicated Ch42 count]** L111–117 “One. His ribs took the pull. Two. The spike sat in behind his eye.”: fourteen shared words with Ch42 L303–309. **Fix:** `One.` / `The pull took his ribs.` / `Two.` / `A spike set itself behind the eye.`

20. **[split-mode / Ch44]** L123 “The junior’s mouth went gray.”: split-mode seven `the junior ' s mouth went gray` with Ch44 L247. **Fix:** `Color dropped out of the junior’s mouth. His hand went to the catch.`

21. **[seven-word / Ch44 ritual]** L135 “The chalk breath went through him without being asked aloud.”: ten shared words, the whole sentence, with Ch44 L155. **Fix:** `Chalk moved in him on its own, nobody asking. Color stayed gone.`

22. **[seven-word / Ch43 road sentence]** L149 “He felt it. He saw only the outer edge the light still owned, and past that edge he felt the cold go”: twenty-two shared words with Ch43 L177. The rule (felt, not seen) is right. The sentence is not. **Fix:** `The denser outline leaned into that touch as it had at every crossing on a drill square. He felt the lean. Sight stopped at the outer rim the light still held. Beyond that rim the cold was only a feeling, running the foot’s shade to the pin that locked the housing.`

23. **[seven-word / Ch28 choice line]** L151 “He could choose where he stopped holding.”: seven words, the whole sentence, with Ch28 L141. **Fix:** `The choice left to him was the place he quit the hold.`

24. **[seven-word / Ch28 cost and Ch44 minute]** L163 “There were no edges to it. Nothing frayed he could put a finger on.” is eleven shared words with Ch28 L171. “A weight was there and then it wasn’t, gone over” is another eleven with the same Ch28 line. “He kept enough of the minute to know” is eight words with Ch44 L303, the previous chapter’s last conscious beat. Split mode adds extra windows on `wasn't` because the apostrophe is its own token. **Fix:** `It left whole. He could not find a torn place to set a finger on. One moment the weight sat in him, and the next it had dropped past a lip he could not see, still falling a long way off. He held one scrap of that minute, long enough to know the cellar was different under him. Then that scrap went too.`

25. **[seven-word / Ch39]** L176 “with the daybook on his knee and the lantern”: seven words with Ch39 L171. **Fix:** `The junior sat on the cellar’s top step, daybook open across his knee, lantern hooded at his ankle.`

26. **[seven-word / Ch30 line]** L178 “His left wrist held to his mouth. Called by name, once. No answer.”: thirteen shared words with Ch30 L203. L184’s memory line still shares “mouth. Called by name, once. No answer.” The plan asks for the Ch30 line word for word. This gate forbids any seven-word run, so the places stay and the tail changes. The short form at L213 (“Sitting. Faced away. Cord at the mouth. Called once. No answer.”) is under seven and can stay. **Fix L178:** `Left wrist pressed to his mouth. One call of his name. No answer came.` **Fix L184:** `Left wrist up at the mouth. One call. Silence after.`

27. **[seven-word / Ch43 arm ritual]** L199 “and held when he asked it to. Healed enough.”: nine shared words with Ch43 L93. **Fix:** `The left arm ached in the morning cold. When he asked, it held. Healed, and still his arm.`

28. **[seven-word / Ch44 knot ritual]** L203 “on it once and named nothing. Meaning kept where a pen could not lift it.”: fifteen shared words with Ch44 L55. **Fix:** `He set the pad on the new knot once and gave it no name. The meaning stayed in the cord, where a pen had no purchase.`

29. **[seven-word / Ch42]** L261 “The left arm hung and was not asked.”: eight shared words with Ch42 L201. **Fix:** `The left arm hung beside him, unloaded.`

30. **[seven-word / Ch42]** L263 “where a yard had no reason to believe in them”: eight shared words with Ch42 L215 (`yard had no reason to believe in them`). **Fix:** `Behind that choke the frames stood in a dark the yard had no cause to trust, one of them proven live craft by a dead light and a bitten knot.`

These replacement sentences were checked, in place in a scratch copy of this chapter, against promoted Ch1–23 and the highest passed drafts through Ch44, in all four tokenizer modes. That scratch copy had **0** shared seven-token runs. It also had no em dash, no en dash, no `the way`, and no `did not`. style_check still has to be run on the real v2, because the assembled file is a new text.

## Should-fixes
- **[paired nothing, not a named stack]** L47 “with nothing to read and nothing to flare”: two nothings in one phrase. It is not `Nothing about…` and not `No X. No Y.` The L47 replacement above already removes it. Do not put it back.
- **[six-word glance]** L45 “The junior stopped with him, pole clear, mouth shut”: six words with Ch44 L97 (“waited with him, pole clear, mouth shut”). Same fever-stop posture, hours later. **Suggest:** `The junior stopped with him, the pole kept wide of both shadows, mouth shut, until the track sat still again.`
- **[scene-break blanks]** A second blank line sits before L168 (“He came back sitting.”) and before L197 (“Gray found the square first.”). Voice: transitions carry the scene change. Those two sentences already do. Delete the extra blank in each place.
- **[sentence count]** L251 (7 sentences, 67 words), L261 (7, 63), L75 (7, 62), L37 (7, 55), L253 (8, 34) pack a whole beat into one paragraph. Split after the turn of the beat. L239 is 70 words, on the cap: split after “Mei no longer sat in the mouth.”
- **[similes]** Six by the voice proxy (`like a` L55, `thin as` L57, `as clean as` L95, `as if` L135, `short as` L145, `drained as` L188). Cap is 4. **Suggest:** L55 `Leave it looking stopped when we come up.` L145 `A road, a hand long.`
- **[L15 want vs calm]** L15 has the outline wanting the stained floor, the ash, and an iron smell, while L5 already has the calm in him and L37 calls the lean sated. Readable as want without hunger. If it fights the calm, cut the want down to the iron only: `The denser outline under him wanted something further down the track that smelled of iron.`

## New lore
| Item | Where | In story book / decisions / approved lore? | Action |
|---|---|---|---|
| Frame plus seated inquiry lantern holds both outlines past a three-count; catch stiffens; junior drained | L121–139 | proposed only (L-138) | keep proposed |
| Cut on the seated pin by the foot’s oval; light dies; heavy ash-gray that ordinary sight loses and a white coin finds | L141–157, L259 | proposed only (L-139) | keep proposed |
| Lost hour’s evidence; bitten knot as seventeen’s twin; Mei’s words stay and her sound does not | L178–247 | proposed only (L-140) | keep proposed; do not speak 21 or call it a receipt |
| Iron smell down the track as the outline’s want | L15 | not in the log | author: sensory only, or add a proposed row; do not make it a new rule |

## style_check rerun
Verdict: **PASS** · fails: [] · rates per 1k: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0 · warnings reviewed: L69 left-arm/grip is a false positive (the scarred right palm takes the grip; the left arm is kept out of the haul). By reading: em dash 0, en dash 0, straight quotes 0, “grey” 0, process words 0, and the process-name for the story book is absent. Similes 6, over the cap of 4 (should-fix). Banned pivot patterns of the named kinds (`not X, not Y`; `Not X. It's Y`; `X. Not Y.`; `X, not Y`; `No X. No Y.`; `No X. Just/Only Y`; `None of…`; `Nothing about…`): **0**. “took none of the push” (L13) is ordinary grammar, not a `None of…` opener; the L13 fix removes it anyway. “with nothing to read and nothing to flare” (L47) is a paired nothing, listed as a should-fix, not one of those named templates.

## Recurring issues checked (from past reviews)
- Em dash / en dash: clear
- Named negation pivots: clear
- Right-palm scar / left arm out of the haul: clear (wording is a Ch44 lift; the anatomy is right)
- Ash clock from Ch44 dusk through this night into morning: clear, except L269 names the dusk
- Cellar counts, wagon animal, sheet seal: clear (still refused)
- Age 17: not on the page
- Unapproved lore stated as confirmed canon: clear on L-138–L-140 (proposed, and the page does not preach them as law). The dusk line is the exception.
- Noon-cast and shadow-road rules (felt rather than seen, a light counter, a cost on the page): clear in substance; the sentences that carry the road and the cost are copied
- Process words, torch, feed, meal, inner court, half-phrase, literacy, junior never lies: clear
- Duplicated beats: found (must-fixes 5, 8, 9, 10, 16, 18, 19, 24, 28)
- Seven-word runs, including split mode: found (must-fixes 2–30)

## Six-word echoes (not hard fails)
- L11 “said. Label voice. Thin under it.” with Ch44 L117.
- L13 “the left arm under the rag” with Ch43 L35. The L13 fix keeps this six. Leave it unless a later pass is chasing a literal zero.
- L43 “and the bone ached, then held” with Ch44 L51. The stride fix does not touch this clause.
- L45 “with him, pole clear, mouth shut” with Ch44 L97. Should-fix above.
- L207 “so Shen Li could see the” with Ch44 L5 (“so Shen Li could see the break”). Different object. Optional: `He turned the book toward Shen Li. The shapes helped neither of them.`

## Hard-fail checks
| Check | Result |
|---|---|
| Em dash (U+2014) anywhere | PASS (0). En dash 0. |
| Canon / count / time, including unearned elapsed time | **FAIL.** L269 names the dusk. The night walk’s clock is earned. Counts (cord, leaves, two on the page, right palm, left arm) hold. |
| Named negation pivots | PASS (0). |
| Unapproved lore treated as confirmed canon (L-114–L-140; age 17; open questions) | **FAIL** on one open question: which dusk. L-138–L-140 are proposed and may stay on the page as proposals. Cellar counts, the wagon animal, and the sheet’s seal stay unresolved. |
| `style_check` failure | PASS |
| Duplicated beats, including Ch44 inventories, rituals, and glances | **FAIL.** Marker glance (L35), chalk-breath ritual (L73, L135, L265), names-outward inventory (L97), knot-thumb ritual (L203), Ch42 track and ruin card (L47, L53), Ch42 flare count (L111–117), Ch28 cut language (L151, L163). |
| Seven-word run in any of the four tokenizer modes | **FAIL.** See must-fixes 2–30. Split-mode-only windows sit on L67, L75, L83, L107, L123, and on the `wasn't` / `junior's` / `elder's` passages already listed. |
| Noon-cast and shadow-road rules contradicted | PASS in substance. Do not “fix” the power rules. Fix the copied sentences. |

## Verdict: FAIL
Lowest: prose **5**, pacing **6**. pass_min: 9. Must-fixes: **30**. Hard fails: the dusk line, the duplicated beats, and the seven-word runs (including split mode).

Independent cloud gate of these exact bytes. Do **not** merge. Do **not** edit this draft in place. Do **not** promote. Any edit voids a later pass. v2 is a new file.

## New facts for the author
- L-138, L-139, and L-140 are **proposed** only, with L-114–L-137 still proposed.
- Still open, and v2 must leave them open: frame / jar / foot counts; what pulled the wagon; who sealed the recovery sheet; which dusk takes the full due.
- v1’s L269 “Due by tomorrow’s dusk” is the line to cut. From the morning after Ch44’s dusk ash, that phrase points at the far edge of the two-day tether, so it is not a lost day. It is an answer this book has been refusing, including at L37 of this same chapter.
- On the page, if the author confirms the proposals: a seated inquiry lantern in a binding frame holds both outlines past three and the catch stiffens; the Cut on that pin, by the foot’s shade, kills the light and leaves a heavy ash-gray the white coin can find; the lost hour sits him facing south, bites a knot that is seventeen’s twin under the thumb, and takes Mei’s voice while leaving her words.
- The iron smell at L15 is not in the log. It is a want, not a new power rule, unless you want it written down as proposed.
- Riders are not shown at the house. Shen Li only estimates they are there “or close.”
- Cord number is still unspoken. The narration knows twenty plus a twin. He names nothing.

## Minimal concrete fixes for a v2
Apply the **Fix** sentences in must-fixes 1–30. Use the new leaf at both readings. Keep L213’s short line (`Sitting. Faced away. Cord at the mouth. Called once. No answer.`). Do not restore Ch28’s “He could choose where he stopped holding,” Ch43’s letter, or Ch42’s “No board named it… wash and the bend.”

After the paste: run `style_check.py` on the new file, and scan seven-word runs again in all four modes. The scratch copy of these sentences was clean. The assembled chapter is the text that has to be clean.
