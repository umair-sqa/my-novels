# Uchiha Sovereign: review of chapters 301 to 400

## 1. Scope, sources and limits

- **Text:** `rewrite/book1/`, chapters 301 to 400, all 100 read in full. About 205,800 words. Commit `f72c1d1` (PR #62).
- **Arcs:** the end of 20 (301 to 304), 21 (305 to 320), 22 (321 to 336), 23 (337 to 352), 24 (353 to 368), 25 (369 to 384), 26 (385 to 400).
- **Skill:** novel-review-suite 2.0.0 (writing book `9ba1872`, review book `6b5e369`).
- **Audits used:** plot consistency, character and knowledge continuity, setup and payoff, pacing, repetition, power system, arc satisfaction, serial readiness.
- **Checked against:** `DECISIONS.md` (D-60 to D-97), `ARC-PLAN-2.md`, `WAR-BATTLE-MAP.md`, the earlier chapters each finding depends on, and the last three review reports.
- **Not an independent review.** Claude helped draft this book and wrote several of the canon rules used here.
- **Chapters 401 to 598** were searched by keyword only. I did not read them.
- The fixes for 201 to 300 are not in the text yet. Where a problem started there, I say so.
- No reader data was supplied. Anything about readers leaving is a guess to test.
- No chapter or canon file was changed. The proposed lines were tested on a scratch copy that has been thrown away.

**How to read a finding.** Severity is Critical, High, Medium or Low. "Confirmed" means the lines are in the text. "Likely" means the text points that way but a reasonable reader could disagree.

## 2. Verdict

**GOOD scenes, careless book.** Chapter by chapter this is as strong as 201 to 300. As one long story it has stopped checking itself. Two characters come back from the dead by accident, and the army the whole last act needs cannot exist on the numbers given.

- **Arc 21, the dead world (305 to 320): GOOD.** Quiet, strange and patient. The town changes its furniture between visits.
- **Arc 22, the scouts (321 to 336): GOOD as a fight, MEDIOCRE as a plan.** 38 people die to learn something Suzu had already told the whole Council.
- **Arc 23, the forms (337 to 352): MEDIOCRE.** One new power per chapter, one new cost per chapter. 341, 342, 347 and 349 rise above it.
- **Arc 24, the sky works (353 to 368): GOOD, the best arc of this hundred.** Rope, ice, rivets, a disk of ice and a lamp. It also puts another planet two miles down the road.
- **Arc 25, the converts (369 to 384): GOOD for ten chapters, then rushed.** Hatsu's kitchen, the gray rice and Kirie's fruit are first rate. The trial they lead to is one evening long.
- **Arc 26, the battalions (385 to 400): BROKEN as arithmetic, good as scenes.** Three separate sums carry this arc, and all three are wrong.

**Why it is not higher:** this arc of the story is about counting, and the counts are wrong. **Why it is not lower:** 151 small edits close most of the holes, and the emotional work is already done.

**Serial readiness: not yet.** Do not release 322 to 335 or 371 to 390 as they stand.

The five things that matter most:

1. **The Old Bull dies in 323, is buried in 335, and is chewing grass in 388.** In 454 he saves Greenreach. (P-01)
2. **Captain Nagisa burns to death in 325 and sails again in 346.** She is still alive in 465. (P-02)
3. **The doubling does not double.** By the rule in 385, one chain makes seven people. At that rate a hundred million takes about 160 years. (P-04)
4. **In January 4 kindled people in 100 will fight. Eighteen months later nearly all of them do.** Nobody says what changed. The Sand also has 200,000 people and fields battalions of a million. (P-05)
5. **Kirie never reacts to Hatsu's death.** The best chapter of Arc 25 has no second half. (P-09)

**The pattern behind them:** each arc is written with full attention and no memory. The writer knows what happened four chapters ago and has forgotten forty chapters ago. The land keeps a register so nobody gets lost. The book needs one too.

### Questions readers will post

1. "Didn't they bury that bull?"
2. "Wait, Nagisa? The one who burned?"
3. "If I light one person and they light one person, how is that doubling?"
4. "Toki told them the fisherman was coming for Naruto. Why was Naruto in bed with no plan?"
5. "They exiled a nine year old to the moon and nobody even argued?"

**The fixes are written out in `CH301-400-FIX-NOTES-FOR-CHATGPT.md`.**

## 3. Findings

### A. Plot, power and cause

### [P-01] The Old Bull comes back without being told he is alive
- **Type:** Continuity. **Severity:** Critical. **Evidence:** Confirmed.
- **Location:** 323, 335, 388, 450 to 454, 464
- **Observed evidence:** Kinshiki kills him with one stroke in 323. Six men and an ox bury him at the ford in 335. In August of year 16 he is "chewing" on the rise (388), and a farmer says he has drunk at the bend for six years. In 451 he has slept across a cellar door "for six years, every night". Chapter 454 is named after him.
- **Why it matters:** 335 is one of the most moving chapters here. 454 is a big rescue. Right now each one makes the other look like a mistake.
- **Recommendation:** Keep both. `ARC-PLAN-2.md` already says he "regrows from its own roots", and 262 shows it. Plant one green shoot on the mound in 335, and tell his return in 388 in five lines. Also let Hibiki remember why he faced the plain: she watched him hold the green tide in 288 to 290, yet 335 says "Nobody had ever known why."

### [P-02] Captain Nagisa dies and keeps sailing
- **Type:** Continuity. **Severity:** Critical. **Evidence:** Confirmed.
- **Location:** 325, 326, 346, 465 to 468
- **Observed evidence:** In 325 the deck goes in under her, "and that was the last Suzu saw of her". In 326 her name is first on the list of 61, and Mei mourns her. In 346 she rows Hisame across the bay. In 465 to 467 she is there with her girl.
- **Why it matters:** Hers is the one death at Saltglass the reader is asked to feel.
- **Recommendation:** Give the death to a new captain, Shiori. Nagisa takes over her ships. Eight short edits.

### [P-03] Daichi grows a hand
- **Type:** Continuity. **Severity:** High. **Evidence:** Confirmed.
- **Location:** 228, 229, 344, 345
- **Observed evidence:** He loses the left hand in 228. In 344 he drives posts, "pulled his fingers back" and makes a water jutsu. In 345 he stands "with his wet useless hands open".
- **Recommendation:** Four lines. He does it one-handed, and he hates being helped.

### [P-04] The doubling does not double
- **Type:** Power system / arithmetic. **Severity:** Critical. **Evidence:** Confirmed.
- **Location:** 384 to 386, 388 to 390, 398, 399
- **Observed evidence:** In 385 a lit person can light **one other**, for three nights. A lights B, B lights C. That is a line. Shikamaru doubles the total anyway. In 386 the line is capped at seven. So one chain makes seven people, and a hundred million needs about 14 million chains. Twelve Kindlers at twenty a night can start 240.
- **Also:** the trial ends on 19 June (386), but the count has already doubled "by the middle of June" (389). A traveler lit in the summer lights thirty people in September, and is still at it in December, though the spark lasts three nights (389). Greenreach seats 320 people a night (388), and the army needs about 128,000 new people a day.
- **Why it matters:** This is the hinge from 385 to the end of the book, and it is written as a sum. Readers of this genre do the sum.
- **Recommendation:** Let each person light **two**. Seven links deep, one chain is then up to 127 people, and the figures in 389 work. The traveler becomes a failed Kindler. One paragraph in 398 gives the number of Kindlers and the size of the rings.

### [P-05] Four in a hundred become everyone
- **Type:** Causality / numbers. **Severity:** Critical. **Evidence:** Confirmed.
- **Location:** 390, 398, 399
- **Observed evidence:** In 390, 43 in 1,000 kindled people agree to fight. Kurotsuchi says that means lighting two billion, "every grown man and woman in the world". The Council then makes consent **harder**. By 399 there are 99 million volunteers. Nothing between them explains it. In the same scene the Sand has "two hundred thousand people", and in 399 a Sand battalion of a million stands on a salt flat.
- **Why it matters:** Okabe wins the argument, and it is a fine argument. Then the plot quietly gives him a hundred million extra people so that he never has to be wrong.
- **Recommendation:** Two in five say yes in January. The Sand has nine million people. In 398 one line explains the rise: people won't go for the Council, they go because the one who lit them is going.

### [P-06] Where were Naruto and Sasuke?
- **Type:** Unused solution. **Severity:** High. **Evidence:** Confirmed.
- **Location:** 322 to 327
- **Observed evidence:** Alarms are built to bring help in one breath. The flare burns, and only Toki comes. The two strongest men alive are minutes away, in 323 and again in 325. "You wait" is Shikamaru's order in 327, after 61 people are dead.
- **Recommendation:** They were at Greenreach all night, beside the dead bull, because Momoshiki said he would be back "to see the rest". They guessed wrong. It costs three lines and it gives Sasuke's guilt in 326 a shape.

### [P-07] The first line dies to learn what the Council already knows
- **Type:** Motive. **Severity:** High. **Evidence:** Confirmed.
- **Location:** 327, 328
- **Observed evidence:** Suzu and Ishiki explain that he drinks whatever is thrown and gives it back larger. Kakashi works out the answer in the same meeting. Shikamaru then orders 240 people to throw everything at him, "to see what he takes". 38 die.
- **Why it matters:** Shikamaru is the clever one. Here he gets people killed for a fact that is in the minutes.
- **Recommendation:** Give him a real unknown: is there a point where he is full, and how long is he busy while he swallows? The volley answers it. He is never full, but he is busy for four breaths, and that is the gap Minato uses.

### [P-08] The third scout is a surprise to the book as well
- **Type:** Setup. **Severity:** Medium. **Evidence:** Confirmed.
- **Location:** 323 to 336, 370, 371, 380
- **Observed evidence:** 370 says a third man "had come down with the other two" and stood on the island in the rain. Nobody saw him. Suzu had the Sharingan open. The land has had sensors posted ever since. He says "three years"; it is 21 months.
- **Why it matters:** 370 is a very good chapter. It needs to feel like something the reader missed.
- **Recommendation:** One exchange in 327. Ishiki asks Suzu, "You saw two?" and is a moment too long going on. In 370, one line on how he hid from the sensors.

### [P-09] The trial skips its three hardest questions
- **Type:** Payoff. **Severity:** High. **Evidence:** Confirmed.
- **Location:** 374, 375, 381, 382, 384
- **Observed evidence:**
  - Okabe demands each person be tried "separately". In 382 more than a hundred people get one sentence in one evening.
  - Eleven are children (375). They are sent to the far side of the moon, and nobody objects. Ume is nine. Her mother speaks in 372 and is never mentioned again.
  - Hatsu knew Kirie's first name, used it as bait, and died saying it. 381 ends on the promise that somebody will tell Kirie. The text never shows it.
- **Why it matters:** The arc asks who may be cast out. It has to look at the hardest cases before it answers.
- **Recommendation:** The notes add that Okabe heard them one at a time first, that a parent may go with a child, and that *Kotone* is written in the register. The Kirie scene has to be written (W-01).

### [P-10] Three days of warning and nobody does anything
- **Type:** Logic. **Severity:** High. **Evidence:** Confirmed.
- **Location:** 378, 379, 380
- **Observed evidence:** On 12 March Toki reports the line, the target ("He's fishing for Naruto"), the route and the place. On the night of the 15th Naruto is asleep with nobody on watch, and the white tree is guarded by an empty bench.
- **Recommendation:** One paragraph in 379. The house was guarded and Sasuke slept across the road in his boots. The hook came down out of the sky. Kakashi left the tree standing on purpose, because it was the one place the man would have to sit still. That turns a mistake into a plan.

### B. Characters and continuity

### [C-01] Both worn forms are learned more than once
- **Severity:** High. **Evidence:** Confirmed.
- **Observed evidence:** Sasuke learns the worn Susanoo on the root ground in autumn (304, 41 breaths), then behind Okabe's house in the snow (331, starting at four seconds), then in a gully on the dead world in summer (350). Naruto wears the fox in 330 with Sasuke watching. In 350 he says "This is new", and Sasuke asks, "You've never done this?" In 350 Kamui's biggest day was "eleven people out of a burning ship". It was 41,207 people in 254.
- **Recommendation:** One teacher, one yard, one winter. What is new in 350 is wearing it with sage chakra.

### [C-02] The dead world is redecorated

| What | One place | Another place |
|---|---|---|
| The town | No dust, no bowls, no tables (308) | A long table with bowls and dust (314, 316, 320) |
| The husks | Big, broad, on their backs (307, 312) | Small, curled, "like children" (313, 314, 320, 321) |
| The barley | In the square (316, 317) | Along the library wall (321) |
| The posts | The count is down to 20 at the dead world (306) | Further on, it starts again at 34 (317) |
| Madara's stick | Lost (309) | The same stick, cut there "last year" (332) |

- **Severity:** Medium. **Evidence:** Confirmed.
- **Recommendation:** Make the table stone. Say the last rows were sown in a hurry, so they are small. Change the post numbers.

### [C-03] Suzu is treated as a stranger
- **Severity:** Medium. **Evidence:** Likely.
- **Observed evidence:** She grew up on the land and learned to stand from Akane (68 to 70). In 337 Kakashi calls her "one girl from Mist", Akane asks her rank, and she needs the festival shapes explained.
- **Recommendation:** Four lines. The meeting is better when they know each other.

### [C-04] Greenreach moves next door
- **Severity:** High. **Evidence:** Confirmed. **Location:** 353 to 361, 397, 438
- **Observed evidence:** Greenreach is another world, reached through a ring (258 onward, and again in 388). In Arc 24 it has a road to the Gate Hall, a hundred-year-old castle wall, an apple cellar and Masu's forge, and Sasuke can see its lamps from the hill.
- **Recommendation:** That village needs its own name. The notes use **Tōgeshita**, "below Tōge", because Tōge is the quarry hill.

### [C-05] The converts do not add up
- **Severity:** Medium. **Evidence:** Confirmed.
- **Observed evidence:** 103 eat (375). One dies and 15 are left behind (376, 377). That leaves 87. Hinata counts 98 at the tree, and then Hatsu as well (381). The hall holds 107 (382). In 371 and 372 household fourteen is the only one that kept its brand. In 373 it is one of forty. Eleven people ate a leaf (375), so 92 others need a reason.
- **Recommendation:** 86, 98 and 97. One paragraph says the other 39 asked Okabe quietly.

### [C-06] Smaller slips

| Where | What the text says | Problem |
|---|---|---|
| 337, 338 | Naruto's gray hand is the right | It is the left everywhere else |
| 399 | The gray stopped at the shoulder | It reached the collarbone in 391 |
| 359 | Okabe is 51 | He is 68 five months later (372) |
| 390, 393 | Forty years a magistrate in Iron | 26 (372) |
| 372 | First time "in sixteen years" she used his name | She had lived there far less than that |
| 389 | Kirie's palm still has the brand | It was burned out at six (374) |
| 397 | Kanta spoke "with his grandmother eight months dead" | Three weeks |
| 400 | Bays run one to twenty-six in order, but outpost 19 is in the ninth bay | One line explains it |
| 382 | A sensor died "at the boom tower" | Both were taken in the reeds (375, 384) |
| 318 | Naruto lights forty a night | His own law says twenty (303) |
| 310 | Ishiki at Council for "six months" | Seventeen |
| 312 | "Eight days ago" | Four |
| 305 | "A hundred rings" | About a dozen |
| 322 | Shun is "a big quiet man" | He is thin, and one of the nine |
| 325 | A sensor called Riku | D-96 already has a Riku |
| 331 | Gates "every day for thirteen years" | About a year and a half |
| 340, 357 | Hikaru kindled in March, or trained since nine | Pick one |
| 340, 396 | Toki is going gray, then he is 31 | Pick one |
| 343, 344, 347 | Sasuke can't hold a cup on day eleven, or was flat for three days | Two weeks |
| 346 | Kakashi cut the Glass Tide | Kinshiki did (325) |
| 352 | Toki got the mark in Cloud | In the land's cellar (336) |
| 361 | Fourteen graves on the rise | The land has buried people there for years |
| 366 | He has hidden it "since June" | April |
| 395 | 396, then 397 of 400 are out | One person is missing from the count |
| 302, 387 | "When he did, it was at the hat". A stray space | Typos |

### C. Repetition and pacing

### [R-01] "You can't stop us", five more times
- **Severity:** High. **Evidence:** Confirmed. **Location:** 343, 356, 375, 390, 399
- **Observed evidence:** Once in Arc 23, once in 24, once in 25, twice in 26. D-81 allows it once every arc or two, with the cost shown. 390 even counts them: "He had seen Sasuke do this four times now in this room."
- **Why it matters:** The land is supposed to be better than the Count. Each time, the book gives Sasuke the last word and the room gives him silence. After 375 the vote is thrown out, the night goes badly, and nobody sends him the bill.
- **Recommendation:** Keep 356, 375 and 399. In 343 let Naruto win with Hiroki, which is stronger. In 390 let Sasuke simply refuse, and let Okabe win. Then let Kurotsuchi say what 375 cost (W-03).

### [R-02] The form of the week
- **Severity:** Medium. **Evidence:** Likely. **Location:** 337 to 348
- **Observed evidence:** Suzu, Kakashi, Sasuke, Akane, Hisame. Each finds a worn form, nearly dies of it, and goes on Okabe's list. The list in 347 is good because it shows the price. By then the reader has met the same shape five times.
- **Recommendation:** Don't cut. If one has to be shortened, shorten 344.

### [R-03] Toki's pocket
- **Severity:** Medium. **Evidence:** Confirmed. **Location:** 340 to 367
- **Observed evidence:** Kakashi, Sasuke, Okabe, the Raikage and Fuyuko all notice. Everyone gives a short look and says nothing, for eight months, about a man the enemy touched.
- **Recommendation:** One direct question and one direct lie (W-04).

### [R-04] Every chapter ends the same way
- **Severity:** Medium. **Evidence:** Confirmed.
- **Observed evidence:** 92 of 100 chapters end on a single line of 14 words or fewer. Many are excellent. In a row they become a tic, and the reader sees the drum before it is hit.
- **Recommendation:** End about twenty of them one paragraph earlier, on something happening.

### [R-05] Prose habits
- **Severity:** Low. **Evidence:** Confirmed.
- **Observed evidence:** "Hands" runs at 7.1 per thousand words in Arc 26, up from 5.4 in 201 to 300. "For a long time" and its cousins run at about 1.0 to 1.45. The blood from Sasuke's eye is down by about a third from last time, which is better.

### D. Leads

### [L-01] The leads are leaving again
- **Severity:** High. **Evidence:** Confirmed.
- **Observed evidence:** Sasuke has 12 chapters and Naruto has 8. Kurama has one. That is 20 in 100, down from 32. After 350 it is 7 in 50. Between 381 and 398 neither man leads any chapter but 391.
- **Why it matters:** The book is called *Uchiha Sovereign*. In its army arc the sovereign is a man at the back of other people's scenes who says no.
- **Recommendation:** Give 388 to Naruto and 390 to Sasuke (W-06). Both chapters are about what those two men cannot fix.

## 4. Scorecard

**Editorial quality: good, with Arc 26 broken as arithmetic. Serial readiness: not yet.** Fix P-01, P-02, P-04, P-05 and P-09 before release. **Platform fit:** not assessed.

| Dimension | Score | 201 to 300 | Evidence |
|---|---|---|---|
| Chapter value | 8 | 8 | Almost every chapter changes something |
| Momentum | 7 | 8 | 321 to 335 and 370 to 381 pull hard. 337 to 348 and 385 to 398 are episodes |
| Endings and hooks | 8 | 9 | 326, 372, 380 and 400 are first rate. R-04 |
| Genre reward | 8 | 8 | The worn forms, the Storm Crown, the first stone, the pulled rod |
| Attachment and agency | 9 | 9 | Hisame, Toma, Hatsu, Kanta, Okabe, Natsu |
| Lead presence and stake | 5 | 8 | L-01 |
| Payoff | 7 | 7 | Household fourteen and Toki's mark pay. Kotone doesn't yet |
| Arc satisfaction | 7 | 8 | 24 and most of 22 end well. 25 rushes. 26 rests on bad sums |
| Distinctiveness | 9 | 9 | A register of forms with a column for the price |
| Prose | 8 | 8 | Clear and even. R-04, R-05 |
| Power system | 4 | 5 | "Worn, not thrown" is excellent. P-04, C-01 |
| Continuity | 3 | 5 | P-01, P-02, P-03, C-02, C-04, C-05, C-06 |

## 5. What to protect

- **303, 315, 316, 319 and 320.** The law, the names on the edges, barley on dead ground, and Toma's rounds.
- **325 and 326.** A held breath made into a fist, and the two of them on the floor at midnight.
- **329 and 333.** "I live here." A prisoner who wants to know what the barley was called.
- **335 and 336.** The calf takes its father's place. The mark goes into the palm.
- **341, 342, 347 and 349.** The Crown Eel, the Storm Crown, the line left empty in the register, and Kurama telling it.
- **353 to 361.** The whole build. Hikaru's bolt made small, Hisame holding the ice, and thirty-one hands going up.
- **366 to 369.** Toki on the roof, and Kakashi taking the hand.
- **371 to 374.** "She hadn't wanted freedom. She had wanted her place." The best villain's reason in the book.
- **377.** Akatsuchi in the doorway.
- **387, 393, 395, 396 and 397.** The bench, Okabe's first page, Akane in the fire, the ninth stone, and two dots in the frost.
- **398 and 399.** Hiroki's name, and Daigo singing.

**Strongest stretches:** 353 to 361, and 370 to 377. **Weakest stretch:** 385 to 390 for logic, 337 to 346 for shape.

## 6. Ledgers

### Promises

| Promise | Made | Status at 400 |
|---|---|---|
| Household fourteen, "kept by choice" | 244 | Paid, 370 to 382 |
| Toki's mark | 336 | Paid in part, 369. Keyword search finds it opening again in 480 |
| "Something breathing" under Rain's grass | 281 | It stops in 324. Still open |
| The Glass Tide | 325 | Used in 346. What became of it is not said |
| Hatsu and Kirie's name | 374 | Not paid (W-01) |
| Who sat on the bench | 384 | Paid in part, 387 |
| One of the Ten is walking | 383 | Active. The light in 397 and 400 |
| What Okabe wrote at night in the gray book | 393 | Open. I found no answer by keyword |
| Sasuke's hidden map | 400 | Active |
| Akane's new eyes | 395 | Active |
| Karin's seal and the thirteen | 391 | Active |
| The hundredth name | 398 | Active |
| The moon post and the converts | 382 | Active. Who closes 97 pairs of hands up there every day is not said |
| Outpost Nineteen | 400 | Active, 401 onward |

### Facts to fix in the canon list

The bull regrows. The village at the quarry. How many can be lit by one person. How many people live in each nation. The converts: 103, 86, 98, 97. Which hand is gray, and how far, by date. Which bay holds which outpost.

## 7. Revision plan

The order, the exact lines and the writing jobs are in `CH301-400-FIX-NOTES-FOR-CHATGPT.md`.

1. **First, the fixes for 201 to 300.** They are still waiting.
2. **Repairs, ready to paste:** 151 fixes in 68 chapters. They cover P-01 to P-10, C-01 to C-06 and R-01.
3. **Writing jobs:** Kirie and Hatsu, one real hearing, the cost of 375, one lie from Toki, and two chapters moved to the leads.
4. **Read 371 to 391 in one sitting.** Most of the changes meet there.
5. **Then keep a running fact sheet.** One page with who is dead, who has which hand, every date and every count. Check it before each new chapter. It would have caught about half of this report.

**If only one thing gets fixed, fix P-04 and P-05 together.** The last two hundred chapters stand on that army.

## 8. Questions for you

1. May the Old Bull grow back from his roots?
2. May each lit person light two others?
3. Do the children go to the moon with a parent, or stay on the land?
4. May 388 become Naruto's chapter and 390 become Sasuke's?
