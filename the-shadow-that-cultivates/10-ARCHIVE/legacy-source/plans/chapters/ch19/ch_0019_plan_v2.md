
# Ch19 “Purge Tallies”: PLAN v2 (unapproved; WB fixes F-1–F-3, N-1 applied; 31 Oct 2026 ~9:55 PM PKT)
Replaces plan v1 (f4c8cac2…9a46), kept unchanged. WB check: worldbuilding/shadow/ch19_plan_check.md (FAIL, 3 must-fix). No second plan check (per brief).

## v1 → v2 changes
- **F-1:** B3 uses only the four apr ch6:104 items: how much oil went out; how many torches (named on the page only as “the third column”; torch ban); how many wagons came back; how much lighter. “Oil back” and “wagons out” (Ch9 v2b:176, draft) are cut. The oil difference (Ch9 v2b:178) is not recomputed. P-19e is not triggered.
- **F-2:** the gray-case line is now “the first time Shen Li had seen anyone but the elder hold it”. It is qualified in prose as “since it had been taken out of his own hands”, because the junior and Shen Li both held it before Ch13 v2b:247 (Ch13 v2b:119; Ch14 v2c:13).
- **F-3:** “two years” is dropped. Canon is only “years before it was mine” (apr ch6:104). Mei’s never-checked wish is PROPOSAL.
- **P-19a fallback adopted:** the elder seals the hasp with a paper seal strip (no flame, so no wax heating). The chest stays where it stands. PENDING UMAIR.
- **New ending** (the old chest-carry is dead): the elder takes the gray case back from the junior and holds it out to Shen Li, who takes it in his left hand in front of the rice line. This is an outward action, a reversal of Ch13 v2b:247 / Ch14 v2c:13. It is logged as P-19f, PENDING UMAIR.
- **P-19d / N-1:** Mei’s “He can’t read the headings” is cut.
- P-19b and P-19c are kept as defaults and logged PENDING UMAIR. The arc deviation (count vs count rather than “against the case files”) is logged with P-19b.
Source: arc_ch11-28_v2b.md:94 (Ch19 row: Mei’s purge tallies gain weight; cross-check; “requisitioned from the stores desk chest”). Follows Ch18 v2b (3ba375c3a359…f9c159d, verified against ch18/SHA256SUMS; ends v2b:263). Plan basis: Ch18 plan v2 (73697dba…8e48), Ch17 plan v2 (5f9cd910…0702), WB check ch18_plan_check.md (d5318c0c…2f12), pipeline v3 (49f1ec32…228d).
- Assumes U-14 = B and the logged P-18a/P-18b defaults. P-18c is never resolved. U-12 is held. U-2c (what the purge tallies list) uses the Ch9 DU-5 fallback: canon columns only.
- Target **3,100–3,400 words** (beats sum to 3,250). Short, phone-friendly paragraphs.
- Ending: **outward action** (the elder seals the chest in place, then hands the gray case to Shen Li). Not spoken, not reflection, not an arrival (Ch17), not a document reveal (Ch18), not a bunk object.
- Torch ban (U-11) kept: daylight and the warden’s steady lamp only. The seal lantern stays shuttered or off the page.
- This is a plan only. Nothing here is canon until Umair approves it. Nothing published, nobody contacted.

## 0. Canon and draft facts used
| # | Fact | Source (line checked) | Status |
|---|---|---|---|
| 1 | Last line: elder lifts the inkstone; the sheet comes free, headed with Shen Li’s name in the hand that struck his errand | Ch18 v2b:263 | draft (unapproved) |
| 2 | That sheet lay under the junior’s inkstone all morning | Ch18 v2b:111 | draft |
| 3 | The struck-scrap hand: “upright and patient… learned on good paper”; no quartermaster corner mark; Mei “know[s] every hand that writes on this counter” and doesn’t know this one | Ch17 v2:225, 229–231, 239 | draft |
| 4 | Literacy: only his own name is read on the page | Ch17 v2:223; Ch18 plan v2 §6 (U-2a) | U-2a PENDING |
| 5 | Token handed back: “Keep it where you keep it”; a door “left open on purpose, by a man who wanted to see which way he would walk through it” | Ch18 v2b:199, 203 | draft (P-18a default) |
| 6 | Gray case: seal broken in Ch18, lid shut, not resealed; it sits by the table leg | Ch18 v2b:205, 255 | draft |
| 7 | Gray case holds the “border-purge residue”; “The border sites. Later.”; from then on the elder carries it himself | Ch13 v2b:121, 125, 247; Ch16 v2b:35 | draft |
| 8 | Elder’s habit: two things side by side, “a clerk with two columns he hadn’t added yet”; token beside the face-down rubbing | Ch13 v2b:125; Ch18 v2b:193 | draft |
| 9 | The elder’s lamp oil is now issued from Mei’s hatch to the guardroom | Ch18 v2b:71 | draft (PROPOSAL N-1) |
| 10 | Mei’s request: “Come back by the hatch after. Whatever it is.” | Ch18 v2b:87 | draft |
| 11 | Purge tallies: returns “counted twice, once by the quartermaster and once by whoever he can make do it for him”; “the old tallies are still in the chest”; contents, the **only four items** used: “How much oil went out. How many torches. How many wagons came back, and how much lighter.” | apr ch6:104 | **CANON** |
| 12 | The chest stands against the wall at the rota desk under the storehouse overhang | apr ch6:222 | **CANON** |
| 13 | Mei sees purge records via the returned-supply tallies at her desk | world_bible.md:179, 213; CHANGELOG v1.2 #5 | **CANON** (Umair v1.2) |
| 14 | Chest: iron-bound, older than the desk; tallies are “columns of marks under a quartermaster’s seal”; Mei’s oil line “enough to burn a village”; “Somebody counted this oil twice… nobody ever asked a question with it”; she locks it | Ch9 v2b:172, 176, 178, 186, 194 | draft |
| 15 | Quartermaster countersigns every page at dusk; Mei keeps the desk; she writes down what she can’t prove | Ch14 v2c:227–233, 247, 251 | draft (U-19 default) |
| 16 | Mei won’t fabricate evidence; fears being punished for asking the wrong question; Yun He pressure point: “Her logs could be seized” | mei_quan.md:14, 16, 31 (shadow_bible/story_bible/characters) | **CANON** |
| 17 | Yun He fears another purge under his watch; already reviewing border-purge residue files; sect mandate | elder_yun_he.md:14, 21, 51 | **CANON** |
| 18 | Boundary contact sates for hours; hunger back within ~1 day; pulls south | rules_sheet.md:20 (#15) | **CANON** |
| 19 | Ch18 calm bought at midday on the ash; debt carry, denser, “every coin… lent at interest” | Ch18 v2b:229, 239–241; rules #14 | CANON / draft |
| 20 | Inner outline orients under steady lamplight; seen by Shen Li only | rules #10 (rules_sheet.md:15); apr ch8:294, 310 | CANON (watcher sight = P-18b, not used) |
| 21 | Motion in shade isn’t visible | ch17_plan_check.md answer 1 (apr ch5:42, ch4:70, ch4:98) | CANON |
| 22 | Old Bao, the warden’s day clerk, wrote the wall rota | world_bible.md:206 (T-12) | **CANON** |
| 23 | Burn on the RIGHT hand; water carried one bucket at a time in the left | Ch16 v2b:213, 253; Ch17 v2:255; Ch18 v2b:5, 169 | draft |
| 24 | Purge = “wagons, and oil, and a lot of men with very clean lists” | apr ch1:5 | **CANON** |
| 25 | Cord: brown string twice round the LEFT wrist, eighteen knots | rules #23; Ch18 v2b:169 | CANON / draft |

## 1. Settings audit
- B1 pickup: the guardroom (Ch18, PROPOSAL), continued without a break.
- Main setting: the **rota desk under the storehouse overhang**, with the chest (apr ch6:222, CANON). The hatch is heavily used (Ch9, Ch14, Ch17, Ch18). To vary it, the count happens **outside the overhang**: the chest is dragged into the strip of late sun on the flagstones. That also keeps every shadow in full light.
- B4: bunk under the warden’s lamp, short (no bunk-object ending). B5: cook-shed barrels, short (pickup only, Ch17/Ch18).
- Avoid: the ash strip (Ch17, Ch18), ditch, west wall, north-wall strip, woodpile, drying stand, the guardroom interior after B1.
- Cost sensations: **no shadow act this chapter**, so no new cost is needed. The returning hunger is the canon south pull (#15), not a new sensation. Don’t reuse the left-wrist ache (Ch18).

## 2. B1 pickup (continues Ch18 v2b:263 directly)
- **Hook for the first paragraph (target wording, PROPOSAL):**
  > The elder read it all the way to the bottom. Shen Li could read the top. His own name, and then a page of upright, patient lines that might as well have been weather.
- The elder reads the whole sheet once, without hurry. Shen Li sees only his name (U-2a). The elder’s face gives him nothing.
- The elder folds it in half, then in half again, and puts it **into his sleeve**. It doesn’t go into the gray case (keeps U-12 and U-12a clean). He writes on a fresh sheet instead. The content of the struck-scrap sheet is never read, guessed or summarized on the page (P-18c).
- One ordinary line to the junior, which sets up B3: “The lamp measure. Before dusk.” Then to Shen Li: “Go.” (Spoken lines are fine here; the ending isn’t spoken.)
- Outside, the empty step where the runner sat. The stairs, the gate. Nobody.
- Shen Li’s read (one paragraph, short): the elder’s table now holds three things he has put side by side: a token, a face-down rubbing, a sheet with a name. Every column ends at the same boy. A table only holds what someone puts on it. He needs a column that ends somewhere else.
- The calm from the ash is still in him. Canon gives him about a day (#15). The noon walk was today, so the pull comes back tomorrow around midday.

## 3. Scheme: a column that isn’t him
**Problem.** The elder is building a case out of things set side by side, and every item on his table points at Shen Li. The struck-scrap hand writes to the elder about him (P-18c, unresolved). Tomorrow the hunger is back, and the only road to the ash now runs through the elder’s attention.

**Scheme (Ch18 jar logic: “The object didn’t change. Only who told its story,” Ch18 v2b:57).** Put the purge itself on the elder’s table, using the sect’s own record, through the lawful road, with nobody “bringing” anything.
- The record: Mei’s old purge returned-supply tallies, counted twice under a quartermaster’s seal (apr ch6:104, CANON). True, dull, older than Shen Li’s arrival.
- The road: the junior comes to the hatch before dusk for the guardroom lamp measure (PROPOSAL, from Ch18 v2b:71). Mei does true work at her own desk in plain daylight: the cross-check of the two counts she has never made. Shen Li is there, token on him. The junior sees it. The elder hears it from his own pen.
- Why it works for Mei (her agency, not a prop): she isn’t asking an elder a question (her canon fear, mei_quan.md:14). She’s doing her work where it can be seen. She has never set the second count against the first (PROPOSAL; tied to Ch9 v2b:186 “nobody ever asked a question with it”, no year figure).
- Her price, stated by her: if anyone asks, she answers everything, including that he was there and why. He agrees.

**Result: SUCCEEDS, visibly.** Next morning the elder comes down to the overhang himself, asks for “the purge returns” by name, and reads both counts with the quartermaster’s countersign on Mei’s line beneath. For a few minutes the elder is looking at the purge, not the boy.

**Cost (lands in the ending).** It works too well. The elder seals the chest where it stands: the only purge record Shen Li and Mei can reach is now an elder’s exhibit, closed to her (P-19a fallback, PENDING UMAIR). Then he hands the gray case to Shen Li in public (P-19f), and what that means is unasked (U-6). Mei’s true answer puts Shen Li’s name beside the purge records too. Whether the elder means to use them or bury them stays unasked (U-6).

## 4. Beats (≈3,250)
- **B1 (500): guardroom pickup, afternoon.** As §2. He leaves. Short walk across the yard, the barrels, the calm in him, the scheme forming. Three short paragraphs of reasoning at most.
- **B2 (600): the overhang, late afternoon, daylight.**
  - He keeps the promise: back by the hatch (Ch18 v2b:87). Trust beat, “You tell me first” (Ch11 v2b:137): he tells her what happened, but not the lie, since she refused to hear it (Ch18 v2b:83). The story failed. The elder walked him to the ash and watched. His name heads a sheet on the elder’s table in the hand she doesn’t know.
  - Mei’s response is in figures. She doesn’t guess at the hand (P-18c). One line at most: a hand that writes on her desk without a mark also writes to elders.
  - He asks for the purge tallies. She refuses first: she won’t carry sect records up the stairs, and she won’t put anything on show.
  - Then her own reason: two counts sit in that chest, the quartermaster’s and the second man’s (apr ch6:104), and she has never once set one against the other (PROPOSAL; no year count; canon tenure is only “years before it was mine”, apr ch6:104). That check is true work. She’ll do it today, at her desk, as she does everything. The junior comes for the lamp measure before dusk.
  - Her price, as in §3. He agrees in one word.
- **B3 (700): the count, in the sun.**
  - They drag the chest out of the overhang’s shade into the late sun on the flagstones (all shadows in full light, so no motion question arises). Iron-bound, lid scarred (Ch9 v2b:172). She unties the purge bundle.
  - Mei names the columns aloud. **Only the four apr ch6:104 items: how much oil went out; how many wagons came back; how much lighter; and the torch count, which she touches and doesn’t name, called on the page only “the third column” (torch ban).** No “oil back”, no “wagons out”. The Ch9 v2b:178 oil difference is **not** recomputed. No place, date or destination line is read (U-12a). No new tally line (U-2c fallback).
  - **Shen Li counts the second count.** He can’t read the words (U-2a, narration only; nobody says it aloud), but tallies are “columns of marks” (Ch9 v2b:176), and marks are counting, which he does with paces and knots. Mei takes the quartermaster’s count. Fives, struck through. Neither speaks while counting.
  - Result (PROPOSAL; inside the U-2c fallback): **the two counts agree, mark for mark, in every column.** Mei’s reading, plain: so it isn’t a clerk’s error. Two men counted the same returns, got the same marks, and nobody ever asked a question with them. **“Counts don’t fit a cleansing” is said only as her framing** (a cleansing is a word in a report; this is a supply record, and it has marks, not words like that). No figures, no difference worked out.
  - The junior arrives for the lamp measure. Mei pours and logs it in full view, chest open beside her. The junior looks at the bundle for a breath too long, then at Shen Li, writes nothing in front of them, and goes. First step landed.
  - Mei writes one true line on today’s page: the second count checked against the first, agreed. (She writes what she does: Ch14 v2c:227–233.) The quartermaster countersigns it at dusk without reading it twice (Ch14 v2c:251). She locks the chest (Ch9 v2b:194).
  - **The second counter’s hand is never described, shown, or compared with the struck-scrap hand** (P-18c).
- **B4 (400): night and morning.**
  - Under the warden’s steady lamp. The calm holds through the night (#15, hours). The shadow lies heavy (the debt carry, #14), with no new image. If the warmth rises, he refuses it (U-15). The ember is gone (U-14 = B). One short paragraph, no new sensation.
  - The inner outline: don’t make it a plot point. If it’s mentioned, it’s his perception only (rules #10; P-18b).
  - Morning, the water carry within call (Ch17 v2:255). By late morning the first lean south is back at his heels (#15, within ~1 day of Ch18’s midday). He has until tomorrow, at best.
  - Optional color (≤60 words): Zhao keeps the rice line between himself and the barrels. No dialogue. No “meal” or “feed”.
- **B5 (650): the elder at the overhang, late morning.**
  - The junior comes to the barrels: the elder wants his luggage (callback Ch13 v2b:63). Shen Li sets down the bucket, left-handed.
  - The elder stands at the rota desk in the sun with the gray case in the crook of his own arm (Ch13 v2b:247; Ch16 v2b:35), shut and unsealed (Ch18 v2b:255). Mei stands behind her desk.
  - The elder: “The purge returns.” Mei unlocks the chest and lays the bundle out. He reads both counts and then her line from yesterday, with the quartermaster’s countersign (draft facts 14, 15).
  - He sets the bundle on the lid of the gray case, side by side (motif, fact 8). **The case is not opened. No rubbing, no match, no lantern craft (U-12 held).**
  - His one question, soft and exact (elder_yun_he.md:35): “Who has read these?” Mei answers truly and completely: the quartermaster, when they came in; herself; and Shen Li, yesterday, who counted the second count. **She doesn’t say he can’t read** (P-19d cut). She keeps her price.
  - The elder looks at Shen Li once. Nothing is said about the token, the ash or the sheet.
  - **Visible success:** the purge is on the elder’s table now, in the sect’s own seal, and the elder came to it himself.
- **B6 (400): the take, noon.**
  - No “Is this all of it?” exchange (it was cut to keep the take wordless).
  - The elder lays the bundle back in the chest with his own hands and closes the lid. He hands the gray case to the junior: the first time Shen Li had seen anyone but the elder hold it (qualified in prose as “since it had been taken out of his own hands”: Ch13 v2b:247, Ch14 v2c:13; the junior held it before, Ch13 v2b:119). The junior takes it in both hands (P-19c).
  - From the junior’s satchel: a paste pot and a paper seal strip. The elder lays the strip across the hasp and presses his seal on it. There’s no wax and no flame (torch ban). The chest stays against the wall where it stands, sealed (P-19a fallback). Mei watches her chest become an exhibit and says nothing.
  - At his heels the noon shadow is short and leans south a hair (canon pull; no motion seen in shade; full sun).
  - Last line (below). No line after it.
- **PROPOSED LAST LINE (PROPOSAL):** Then the elder took the gray case back from his junior, turned, and held it out to Shen Li, and in front of the whole rice line Shen Li took it in his left hand.
  - Ending shape: **an outward action** (an elder hands the purge case to the boy it was taken from, in public). It isn’t spoken, isn’t reflection, isn’t an arrival (Ch17’s cousin through the gate), and isn’t a document reveal (Ch18’s sheet). The jolt: the case that was publicly taken out of his hands (Ch14 v2c:13) is publicly put back into them, by the elder, the moment after the purge record is sealed.
  - It sets up Ch20 (arc:95) and leaves P-18c, U-6, U-12 and U-2c open.

## 5. Constraints the draft must respect
- **Burn on the RIGHT hand.** Buckets and anything carried go in the left hand. The bandaged right hand doesn’t lift the chest; Mei and his left hand drag it. The gray case at the end is taken in the LEFT hand.
- **The shadow calms only through contact on the ash strip**, never across the markers. Ch19 has **no** calming scene; the calm from Ch18 simply runs out (#15). No “nearness” calming at the overhang.
- **Motion in shade can’t be seen.** No one sees his shadow move in shade. The count is staged in full sun. The noon lean is a still posture in sun, as in Ch17 v2:267 and Ch18 v2b:7.
- **No torches.** Daylight and the warden’s steady lamp only. The word “torch” stays off the page, including for the tally column. The seal lantern is never opened.
- **Old Bao wrote the rota** (world_bible.md:206, CANON). If the wall rota is mentioned, it’s his. The struck-scrap hand is **never** called “the rota hand”, never tied to Old Bao, and never compared with the second counter’s hand.
- **Say “gray”** (never “grey”), including the gray case and gray wax.
- **No “inner-court”** or “inner court” anywhere. Don’t mention Mei’s clerk ambition. The cousin, if mentioned, is “good robes” only, with no court label (OQ-9).
- Mei fabricates nothing, stages nothing, and hears no lie. She answers the elder truly, including naming Shen Li. She is never a prop: the cross-check is her own reason.
- Only his own name is read by Shen Li (U-2a). He counts marks; he doesn’t read headings.
- Only canon tally columns are used (U-2c fallback). No place or destination line; the village is unnamed (U-12a).
- Lu Pan is off the page or silent (U-8). No death (U-13). Yun He’s motive is unasked (U-6).
- No release and no snap-back. Costs are only paid if the shadow acts, and it doesn’t.
- On-page timekeeping only: no numbered bells (R34). “Feed” and “meal” never appear near Mei or Zhao.
- Style carried over from the Ch18 v2 lint (ch_0018_v2_NOTES.md:46–51): 0 “the way”, 0 “did not”, 0 em or en dashes, 0 “clench”, 0 “sums”, 0 “in his teeth”; similes ≤4 on the Editor’s count; “didn’t” ≤15; curly quotes only.
- **Phone-friendly paragraphs:** aim for 1–3 sentences and ≤60 words; hard cap 75; none over 80. Dialogue gets its own lines.
- Words: 3,100–3,400 of chapter prose (heading and `---` excluded).

## 6. Open items: defaults used / PENDING UMAIR
- **P-18a (PENDING UMAIR): default used.** The token stays his, against his ribs (Ch18 v2b:199). The fragment stays in the dirt past the markers (apr ch4:6, 46). The elder doesn’t touch the token in Ch19.
- **P-18b (PENDING UMAIR): default used.** No watcher sees the inner outline turn. If it appears at all, it’s Shen Li’s perception under the steady lamp.
- **P-18c (PENDING UMAIR): never resolved.** The sheet goes into the elder’s sleeve unread on the page. No office, no rank, no authority, and no identity for the hand. Mei doesn’t guess. The second counter’s hand isn’t compared with it. The sealing and the hand-over are done by Yun He’s own hands, so they need no outside authority.
- **U-12 (PENDING UMAIR): held.** The gray case stays shut. The bundle sits on its lid, and nothing is matched or said.
- **U-14 = B (PENDING UMAIR): default used.** The ember is gone.
- **U-19 (PENDING UMAIR): default used.** Mei keeps the desk under countersign. Only the old chest is sealed; her current books stay open.
- **U-2c (PENDING UMAIR): fallback used.** Only the four apr ch6:104 items. No volume line and no oil difference (F-1). The agreement of the two counts is PROPOSAL (see P-19b).
- **P-19a (PENDING UMAIR): fallback used.** The elder seals the hasp with a paper seal strip, and the chest stays where it stands. It is closed to Mei, which pauses her canon access route (world_bible:179, 213; OQ-14). The arc row’s “requisitioned” (arc:94) is not used.
  - If Umair approves the full requisition: the elder carries the chest away (plan v1 B6). The new last line still works after it.
- **NEW P-19b (PENDING UMAIR): what the cross-check finds.** Default: the two counts agree mark for mark (no new content; it rules out a clerk’s error without restating Ch9’s figure). The arc row (arc:94) planned a cross-check “against the case files” whose success is “the counts don’t fit a cleansing”. This plan checks count against count, and agreement doesn’t produce that success literally. It’s a deviation, PROPOSAL; logged here (WB Q1).
  - Alternative: they disagree in one column. That would be a U-2c content reveal, so it waits for Umair.
- **P-19c (PENDING UMAIR): the junior holds the gray case** while the elder seals the hasp. Default as B6.
- **P-19d (PENDING UMAIR, resolved by cut):** Mei revealing Shen Li’s illiteracy to the elder (U-2a). The line is cut, so nothing is pending on the page.
- **P-19e:** not triggered (F-1 fixed by cutting, not labelling).
- **NEW P-19f (PENDING UMAIR): the elder hands the gray case to Shen Li in public.** This reverses Ch13 v2b:247 (“isn’t yours to carry”) and Ch14 v2c:13. It is unstated whether this restores his errand-boy duty over the struck errand. P-18c stays unresolved, and no authority comparison is shown.
  - Alternative if declined: he holds it out to the junior again and Shen Li is dismissed. The ending then falls back to the sealing (B6, third bullet).
- U-6 unasked. U-8 silent or absent. U-11 no torches. U-15 refused. U-2a own name only. U-17 no knot tied. OQ-9 cousin unnamed.

## 7. Ending check
- **Outward jolt by action:** the elder takes the gray case back and holds it out to Shen Li, who takes it in front of the rice line. Not spoken. Not reflection. Not an arrival (Ch17). Not a document reveal (Ch18). Not a bunk object.
- The scheme outcome is visible: it succeeded (B5: the elder came to the purge by the lawful road), and the success is what costs them (B6).
- Ch20 setup: the hunger is back with no road to the ash; Mei’s chest is sealed; Shen Li’s name now sits beside the purge records, and he is holding the purge case. P-18a/b/c, U-12, U-2c and U-6 stay open.

## 8. If U-14 = A
- The ember sits beside the B4 refusal, so the night is lighter. One paragraph changes; the structure holds.

## 9. Invented (PROPOSAL)
1. The elder folds the sheet into his sleeve and writes on a fresh sheet.
2. The junior collects the guardroom lamp measure at the hatch before dusk.
3. Mei’s never-checked wish to set the second count against the first, and her price (“if asked, I answer everything”).
4. The count in the sun on the flagstones; Shen Li counting marks.
5. The two counts agree (P-19b).
6. Mei’s countersigned line recording the check.
7. The elder at the overhang; the bundle on the gray case lid; “Who has read these?”
8. The gray case held by the junior (P-19c), then handed to Shen Li (P-19f).
9. The paper seal strip across the hasp; the chest sealed in place (P-19a fallback).


<!-- END SOURCE: shadow_rewrite/ch19/ch_0019_plan_v2.md -->


---

## Nymora macro-world integration — framework v1.0

**Status:** Editorial integration directive for the unapproved chapter plan; it does not make the chapter canon or change its existing beat order.

As drafted, the purge tallies are two identical counts in the four approved columns ("Mark for mark", Ch19:172; U-2c), with no provenance marks or competing formats. They can still widen the conflict from one sect's wrongdoing to the logistics of a border purge, but any Varenor–Kavren hint needs a new document on the page; avoid declaring a war, treaty violation or state command the records don't support. At the close the elder hands the gray case to Shen Li at the rice line (Ch19:314). Custody is an institutional choice, not proof of who controls the investigation.

**Continuity guardrail:** show macro rules through observable consequences, records, terrain, ecology or investigation. Do not explain the planetary membrane or the Void in exposition unless a character has a grounded reason and reliable knowledge.
