# Uchiha Sovereign: review of chapters 1 to 100

## Status after fixes (Dec 24)

This report describes commit `30f0cdf`. Fixes were then made to 54 of chapters 1 to 100, plus one stray line each in 230 and 327. New canon is in `DECISIONS.md`, D-86 to D-88 (marked as proposals) and D-93 to D-97.

| Finding | Status |
|---|---|
| P-01 clause nine | Fixed. New scene at the stone in 62, a promise in 54, wording in 10, 67, 70, 72, 76, 80 |
| P-02 Madara absent | Improved. New signs of him in 36, 47, 62, 95, 99 |
| P-03 power against rules | Withdrawn. Chapters 33 and 49 already do this |
| P-04 Homura | Fixed in 99 |
| P-05 table | Fixed. The land's compass is set in D-97 |
| C-01 to C-05 | Fixed |
| S-01 swap | Fixed. New scene in 85, short exchange in 88 |
| S-02, S-03 | Fixed in 19, 50, 58, 81 |
| R-01 no leads in 95 to 110 | Fixed. 99 is now a Sasuke chapter in Tōmi, "The Good Boat". No renumbering |
| R-02 repeated discovery | Fixed. Kakashi's arrival and the fifth thread are one chapter, 100 |
| R-03 Tōmi loops | Fixed inside the chapters: new scenes in 84 and 91, the repeated lessons cut from 90. Nothing was joined, so the stretch is the same length |
| R-04 voice from 81 | Fixed for Okabe's "I note" in 95 to 98. "Column" and "arithmetic" are kept for the Stair House people, who own them |
| R-05 repeats | Fixed. "Come home" is down to seven chapters and the vow to four |
| R-06 overwriting | Fixed. 114 filler words cut from Arc 4, and more from 52. Now 5 to 10 per thousand |

**Correction:** S-01 said Kirie's deadline slides twice. The move from supper to dawn is stated on the page in 87. The real fault was the dates in 88 to 90, now fixed.

## 1. Scope, sources and limits

- **Text:** `rewrite/book1/`, chapters 1 to 100, read in full. About 241,000 words. Repo commit `30f0cdf`.
- **Skill:** novel-review-suite 2.0.0 (writing book `9ba1872`, review book `6b5e369`).
- **Audits used:** plot consistency, character and knowledge continuity, setup and payoff, pacing, repetition, power system, serial readiness.
- **Checked against:** `rewrite/DECISIONS.md`, `ARC-PLAN.md`, the README point-of-view table, the style guide, and the Arc 5 to 8 review notes.
- **Not an independent review.** Claude drafted or did the final pass on this text. Treat the praise and the scores with that in mind.
- **Arc 8 is judged only on its first six chapters.** Chapters 101 onward were not reviewed. Where I mention them, I am using the README table or the review notes.
- No reader data was supplied, so anything about readers leaving is a guess to test, not a fact.
- Nothing in the chapters or canon files was changed.

**How to read a finding.** Severity is Critical, High, Medium or Low. "Confirmed" means the lines are in the text. "Likely" means the text points that way but a reasonable reader could disagree.

## 2. Summary

**Editorial quality: Promising with revisions.** Chapters 12 to 55 are strong, with real scenes, real choices and a distinct idea. Chapters 81 to 100 are clearly weaker.

**Serial readiness: Promising with revisions.** The hooks work. The risk is the long stretch from 81 where tension depends on the heroes forgetting what they can do, followed by an arc with neither hero in it.

The five things that matter most:

1. **The book breaks its own biggest rule and nobody notices.** Sasuke may leave the land for one season a year or Madara returns. He leaves in November and comes back in April. Later the same rule becomes the ticking clock of Book 2. (P-01)
2. **From chapter 84, two of the most powerful people alive are stopped by a wooden house.** Sasuke can swap a person with an object, and did it for Natsu in chapter 29. He sees Kirie at a window in chapter 88 and it never comes up. (S-01)
3. **Neither Sasuke nor Naruto is on the page in chapters 95 to 100.** The README table shows neither has a point-of-view chapter until 111. That is 16 chapters in a row. (R-01)
4. **Four side characters change between arcs.** The swordsman is arrested and then free, Tane changes sex, Okabe leaves for good and then is back, and Kenzō goes from veteran to boy. (C-01 to C-04)
5. **Madara, the reason the story exists, almost disappears.** His name appears once between chapters 17 and 100. (P-02)

Items 1 and 4 are cheap to fix. Items 2, 3 and 5 need decisions from you.

## 3. Findings

### A. Plot and cause

### [P-01] Sasuke breaks clause nine and nothing happens
- **Type:** Causality / canon rule
- **Severity:** Critical
- **Evidence:** Confirmed
- **Location:** 9, 10, 54, 55, 67, 70, 80
- **Observed evidence:** Ch 10: he "may leave for no more than one season in any year. Longer than that, and the land counts as having left his hand." Ch 9: if it leaves his hand, "these terms end... And I return." In ch 54 he tells Natsu "More than a season. Maybe longer." He leaves in November (55) and is back at the stone in early April (67), about five months. Chapter 54 mentions only the council's regency rule. The words "clause nine" do not appear between chapters 10 and 70. Then in ch 70 Okabe scolds him for four days away, and in ch 80 says he has been away "seventeen days since March" and still has "A season, keeper, to the day".
- **Why it matters:** This is the deal that ended the war. Book 1 closes on breaking it, so the September deadline in chapters 80 to 100 has no force for a reader who remembers.
- **Recommendation:** The smallest fix is to say on the page that the count restarts at New Year. Then November to December is one absence and January to March is another, each a season or less. Okabe can point this out in ch 54 as a loophole Sasuke is using on purpose. Bring him back by the last day of March, and correct the sums in 70, 76 and 80: under a New Year count, January to March has already used that year's season, so the June trip needs its own permission or a different start to the year.
- **Dependencies:** Every September deadline line in 81, 84, 87, 94, 95, 98 and 99, and Arc 10, which is named "Clause Nine".
- **Question for author:** Do you want a loophole, or do you want Madara to notice and let it pass? The second is stronger and also helps P-02.

### [P-02] Madara's victory stops mattering
- **Type:** Setup and payoff
- **Severity:** High
- **Evidence:** Confirmed for the counts, Likely for the effect
- **Location:** 11 to 100
- **Observed evidence:** After ch 10 he is named only in 15, 16 and 33. Karin senses him at the falls in ch 13. D-13 says he lives offstage, so the absence is planned, but nobody goes near him, fears him aloud or uses his name as a threat for about 65 chapters. The blank page and the footwork he left (24, 54) are not explained by 100.
- **Why it matters:** "Madara won and walked away" is the hook that sets this story apart. It should shape how every village behaves.
- **Recommendation:** Keep him offstage. Add one short reminder per arc: an envoy who will not camp north of the wells, a child dared to walk to the falls, wood that was not there last week.
- **Dependencies:** P-01. The README table gives Madara chapter 119.
- **Question for author:** Should the villages know where he lives?

### [P-03] Power is never tried against rules
- **Type:** Character logic
- **Severity:** Medium
- **Evidence:** Likely
- **Location:** 36 to 55, 68 to 80
- **Observed evidence:** Your decision D-81 asks for scenes where the strong say plainly that they allow the rules, and places the first in ch 142. Chapter 33 already has a version of it. Through the court and summit chapters a reader will keep asking why Sasuke puts up with this.
- **Recommendation:** Move one short beat into the summit (49) or the trial (69), and leave 142 as the big one.
- **Question for author:** Is it important to you that 142 is the very first?

### [P-04] Homura is confined, then moving the council
- **Type:** Continuity
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** 70, 98
- **Observed evidence:** Ch 70: he "was confined to his house while the Hokage read" the minute. Ch 98: he has asked the council to set a date, above the Hokage's office mark. Nothing says how it ended.
- **Recommendation:** One line in 98 or 99 saying he was cleared, or that he still has a vote from his house.

### [P-05] Smaller contradictions
All Low to Medium, all Confirmed unless marked.

| Where | Problem | Smallest fix |
|---|---|---|
| 6 | Both boys are standing in Madara's section, then Naruto is "flat on his back" in the next, at the climax of the war | Pick one position |
| 8, 15 | Kakashi has "both plain dark eyes" on day three. Madara tore one out, and the socket is empty until October | "his one dark eye" |
| 23, 17 | A soldier walks home "In August" with the revived. The revival is 14 October | Change the month |
| 35, 38, 39 | Hatoji is stopped while still picking the lock. Later he was caught "with the lid up" and had read all of it | Let ch 35 find the lid open |
| 41, 43 | The four drilled the ring "every dawn since the first snow". Three of them passed Purple at the end of March | "as Yellows, then Purples" |
| 42, 68, 73, 96 | 600 people, then 400. The 400 is first the Sand walkers, then seems to be everyone | Use 600 in 73 and 96 |
| 45, 46 | "Nine days ago" was Founding Day, but Sai has already followed the handler for nine days since a later event (Likely) | "Three weeks ago" |
| 61, 99 | Asa is the Rain speaker and a Purple. Asa is also a marked seven-year-old | Rename the child |
| 23, 73 | Toma is the midwife's son and also Kirie's partner | Rename the boy |
| 70 | Hibiki, a girl, is "he". "Mio's grandson" when Mio is a child | Fix both words |
| 70, 77 | Karin reads Suzu her page days after the trial. Suzu remembers it as "the night after the trial" | "after the trial" |
| 76, 77 | Sasuke keeps the giant down and lights only its ribs. Suzu sees its spear cut in half | Match Suzu's view to 76 |
| 86 | The scene is in "gray morning light", but the Tallyman says his hands are "not steady tonight". The chapter also ends on a boat leaving with no setup | "not steady today", and cut the boat |
| 94 | They "never once said the date out loud", and the next line is "September" | Cut the sentence |
| Many | Konoha is north, south and east of the land in different chapters. The border stone moves from field to road | Draw one map and check against it |

### B. Characters

### [C-01] The swordsman is arrested in court, then free
- **Type:** Continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 26, 34 to 37, 63, 68, 74 to 80
- **Observed evidence:** In ch 37 the tall man with the canvas bundle throws Nuibari at Sasuke in front of the whole court. Chōjūrō seizes him: "I'm taking him to Lady Mei." In ch 63 "the tall man from the far spit" stands behind Funayama with the bundle on his back, and it is **Chōjūrō himself** who describes him, with no mention of having arrested him. In ch 79 he has had his blade four years.
- **Why it matters:** He is the main enemy of Arc 6, and he already attacked Sasuke in open court.
- **Recommendation:** Two routes. Make him a second man: change "from the far spit" and Chōjūrō's line in 63. Or keep one man and have Chōjūrō say he was handed over and the council lost him, which makes Funayama look guilty and helps the plot.
- **Question for author:** One man or two?

### [C-02] Kenzō goes from veteran to boy
- **Type:** Character continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 42, 47 against 75, 80, 84, 90, 95, 98, 99
- **Observed evidence:** Ch 42: Mifune dismissed "this guardsman" **eighteen years earlier**. He trains the Purples and reads the roll. In 75 he is "a head shorter" than Naruto and "trying hard to look taller". In 80 he pleads "I can carry, I can cook". In 84 his spear is "too tall for him". In 98 the toad says "You look young for a rock."
- **Why it matters:** He carries Arc 8. The regent holding the border alone should be the calm, disgraced guardsman from Book 1. That man is more interesting than an anxious teenager.
- **Recommendation:** Restore the older Kenzō in 75 to 99. His doubt can stay, but it should come from the order he once refused, not from his age. This is a line pass, not a plot change.
- **Dependencies:** Arc 8 and Arc 10 after 100.

### [C-03] Tane changes sex between arcs
- **Severity:** High. **Evidence:** Confirmed. **Location:** 14 to 54 "she", 61 to 70 "he".
- **Observed evidence:** Ch 42: "wiped flour onto **her** apron". Ch 61: "**He** heard her out." Chapter 51 is from her point of view.
- **Recommendation:** Restore "she" in 61, 62 and 67 to 70, and search later arcs.

### [C-04] Okabe's goodbye is undone without a word
- **Severity:** High. **Evidence:** Confirmed. **Location:** 53, 54, 61, 68 to 100.
- **Observed evidence:** Ch 53 gives him a full farewell, leaving "something he helped build and won't see finished". Ch 54 shows his empty stool. In 61 he is unrolling the charter at midnight.
- **Why it matters:** The farewell is one of the best small scenes in Arc 4, and this makes it worthless.
- **Recommendation:** Give him two lines of return in 61, wearing the bright scarf. Iron sent him back, or he turned round at the pass.

### [C-05] The strangers get younger
- **Severity:** Medium. **Evidence:** Confirmed. **Location:** 55, 57, 73, 79, 80.
- **Observed evidence:** Ch 55: "Neither was young." Ch 57: "we've had twenty years to chase." Then he is "twenty-five, perhaps" (73), and she is about 23 and six years on the run (79, 80). Chapter 73 half patches him ("younger than she'd thought in the dark") but not her.
- **Recommendation:** Change 55 and 57. "Neither was as young as they first looked" and "six years to chase" are enough.

### C. Power system

### [S-01] Arc 7 works only if the heroes forget their powers
- **Type:** Power logic
- **Severity:** High
- **Evidence:** Confirmed that no reason is given on the page
- **Location:** 84 to 92
- **Observed evidence:** The arc says fire would burn the wooden town, and treats that as removing Sasuke's options. In ch 29 he swapped Natsu out of danger ("You swapped me with the ice") and grew roots. In ch 1 and 3 he swaps places in combat. In ch 88 Kirie stands at a window in plain sight with both hands on the sill. Nobody suggests a swap, not even to reject it. Kirie's deadline also moves from "before supper" (86) to "dawn" (87), and she survives that too (89).
- **Why it matters:** The reader is ahead of the heroes for eight chapters. That reads as stalling rather than suspense.
- **Recommendation:** Close the door on the page. The brand is the natural reason: a swap drags the thread, and the thread is tied to other sleepers who would be hurt. Show it go wrong once in 85. That single scene turns a plot hole into a cost.
- **Dependencies:** What the brand does in Arcs 8 to 10.

### [S-02] Fast travel exists only when needed
- **Severity:** Medium. **Evidence:** Confirmed. **Location:** 48 to 50, 58, 74 and 75, 81 to 94.
- **Observed evidence:** Minato jumps to Naruto at Iron (48) and to the clinic (75). Yet Naruto runs for two days from Iron to stop a battle (49, 50), and nobody leaves a marked kunai on the road to Tōmi. In 58 clones reach five countries by noon.
- **Recommendation:** Give the jump one limit and state it early: how far, how many passengers, or how long a mark lasts.

### [S-03] Why only one day of revival?
- **Severity:** Medium. **Evidence:** Likely. **Location:** 17, 18, 85 onward.
- **Observed evidence:** Obito's revival costs his life. Whether Sasuke's eye could do the same is not raised, though he has it and people keep dying.
- **Recommendation:** One exchange in 18 or 19. He asks, and is told what it would cost.

### D. Pacing, presence and repetition

### [R-01] The leads leave the story
- **Type:** Lead presence
- **Severity:** High
- **Evidence:** Confirmed for the counts, Likely for the effect
- **Observed evidence:** Chapters where Sasuke or Naruto has at least one point-of-view section:

| Arc | Chapters | With a lead's view |
|---|---|---|
| 1 | 7 | 6 |
| 2 | 12 | 7 |
| 3 | 24 | 16 |
| 4 | 12 | 9 |
| 5 | 12 | 11 |
| 6 | 13 | 6 |
| 7 | 14 | 12 |
| 8 (95 to 100) | 6 | 0 |

- In 61, 71, 73, 95, 96 and 97 neither name appears at all. The README table shows no lead view from 95 to 110.
- **Why it matters:** `lessons-for-next-fanfic.md` already names this as a fault in the earlier version. Arc 7 ends on "Akane's mother was alive", and the reader then waits 16 chapters.
- **Recommendation:** Keep Arc 8's events. Interleave three or four short Sasuke and Naruto chapters from the walk to the Well, so each night at home is answered by a day on the ice. Moving part of Arc 9's opening forward would do it.
- **Question for author:** Would you accept braiding Arcs 8 and 9?

### [R-02] Chapters 96 to 100 repeat one discovery
- **Severity:** High. **Evidence:** Confirmed.
- **Observed evidence:** Karin finds four threads running north that she cannot cut (96). Okabe tells Kakashi the same (99), Karin tells him again (99), and Hinata sees four threads north that she cannot cut (100). Tally marks are found in 95, 97 and 99. Only the last page of 100, the fifth thread going **up**, adds something.
- **Recommendation:** Merge 99 and 100. Kakashi and Hinata arrive together, the known facts take one line, and the fifth thread comes by mid-chapter.

### [R-03] The Tōmi middle loops
- **Severity:** Medium. **Evidence:** Confirmed. **Location:** 83 to 91.
- **Observed evidence:** Watch the stair, Sasuke's eye bleeds, hold the fire, go back to Saeko. Chapter 90 tells us twice that the lesson about fire in a "Wood town" has been learned. Chapter 91 repeats the same strike-and-pull beat across three scenes.
- **Recommendation:** Cut about two chapters' worth. Join 84 with 85 and 90 with 91.

### [R-04] The prose changes voice at 81
- **Severity:** Medium. **Evidence:** Confirmed counts, Likely effect.
- **Observed evidence:** Compare 80 chapters with the next 14: "polite" 14 then 18, "arithmetic" 2 then 7, "column" 22 then 23, "north and up" 0 then 8. "Once" rises from about 1.5 per thousand words to 3.1, then 3.9 in Arc 8. In 95 to 100, "I note" appears 14 times. Saeko, the Tallyman, Kirie and Toma all speak in the same dry one-liners.
- **Recommendation:** One voice pass on 81 to 100. Let only the Stair House people talk in ledger words. Give Saeko plain harbor speech.

### [R-05] Naruto's argument and Sasuke's vow repeat
- **Severity:** Medium. **Evidence:** Confirmed.
- **Observed evidence:** Some form of "come home" is made or felt in about a dozen chapters between 8 and 50. The "all nine" or "under my roof" vow turns up in about fifteen between 20 and 54. Something cracks, dents or smokes under Sasuke's hand in at least nine (10, 12, 13, 16, 37, 38, 39, 45, 53).
- **Recommendation:** Keep the argument where it changes something: 9, 22, 32 and 50. Keep three broken objects.

### [R-06] Overwritten patches in Arc 4
- **Severity:** Medium. **Evidence:** Confirmed.
- **Observed evidence:** Words such as hard, tight, flat, straight, sharp and heavy run at 13 to 17 per thousand words in 44, 48, 50, 52, 54, against a middle value of 3.4.
- **Recommendation:** Halve them in those five chapters. These include the Book 1 climax, so it is worth doing first.

### Unused solutions a reader will ask about

| Problem | Obvious answer | Status |
|---|---|---|
| Get Kirie out (84 to 89) | Swap her with an object | Never raised |
| Stop the ridge battle (49, 50) | Minato jumps there | Never raised |
| Guard the clinic (74) | Minato's kunai | Used, too late. Good |
| Sasuke away five months | Say why Madara stays put | Never raised |
| Empty circles at night (95 to 99) | Ask Minato for sensors or guards | Two visitors come, no guard is discussed |

## 4. Scorecard

These scores are editorial opinion, not a forecast.

| Dimension | Score | Evidence | Reader impact | Confidence | Priority |
|---|---|---|---|---|---|
| Opening promise | 8 | Madara wins and walks away (6, 7) | Clear, unusual hook | High | Protect |
| First-chapter engagement | 7 | Opens inside the fight | Needs canon knowledge | Medium | Low |
| Early promise validation | 8 | Terms, signing, first law (9 to 14) | The premise pays quickly | High | Protect |
| Chapter value | 7 | Most of 12 to 78 change something; 84 to 88 and 99 do not | Sag late | High | High |
| Momentum | 6 | Strong 24 to 50, loops 83 to 91 | Uneven | High | High |
| Endings and hooks | 8 | 7, 33, 64, 94, 100 | Pulls onward | High | Protect |
| Genre reward loop | 6 | Open displays of power are rarer after Arc 1 | Fight-first readers may drift | Medium | Medium |
| Attachment and agency | 8 | Akane, Natsu, Suzu, Shinjirō | The heart of the book | High | Protect |
| Lead presence and stake | 5 | R-01 | The person they came for is gone | High | High |
| Payoff cadence | 6 | "S." (35), barge (64, 65) pay well; Madara does not | Trust slips | High | High |
| Arc satisfaction | 7 | Arcs 2, 3 and 5 land; 7 ends well after a slow middle | Good overall | Medium | Medium |
| Comprehension | 6 | Many offices, seals and names; two pairs of shared names | Readers lose track | Medium | Medium |
| Distinctiveness | 9 | A founding story where law is the weapon | Stands out | High | Protect |
| Long-form sustainability | 7 | Good engine; clock is broken (P-01) | Fixable | Medium | High |
| Prose | 7 | Clear and physical to 80, mannered in Arc 4 and after 81 | Two voices | High | Medium |
| Continuity | 4 | P-01, C-01 to C-05, P-05 | Careful readers will notice | High | First |

**Platform fit:** not assessed. No platform was named.

## 5. What to protect

Do not touch these while fixing the rest: the farmhouse and kite (5), "You can't just win and then leave!" (7), ASK FIRST (13), Obito's price and Mikoto's face (16 to 18), the void death certificate (21), the well (25), Natsu's bottle caps (29), the pebble vote (31), the letter (32), "who protects us from you" (37), the bad rule (42), the goat (44), "They are harvesting" (53), Natsu and leaving (54), Homura on the stairs (58), the flood (61), the barge (64, 65), the bite across the stone (71), Suzu's "No" (77), Tsurara (78), and Hisame scrubbing the doorframe (97).

**Strongest stretch:** 12 to 55. **Weakest stretch:** 83 to 91, then 99 and 100.

## 6. Ledgers

### Promises

| Promise | Set up | Status at 100 |
|---|---|---|
| Madara returns if the land leaves Sasuke's hand | 9, 10 | Broken in 67, unnoticed |
| Sasuke comes for one day when Naruto is Hokage | 55 | Open, good |
| Uchiha Haruka | 30 | Paid as "alive" in 94. Strong |
| Who else holds the empty circle | 55 onward | Advancing |
| Who wrote the late entry in Danzō's archive | 58 | Open |
| The gray coat who paid both sides | 47, 50 | Open since 55 |
| The woman who knew Suzu's tune | 74 | "later never came". Needs a return |
| Kirie hears the Voice | 85, 89, 92 | Advancing, good |
| The fifth thread | 100 | Open, good |

### Facts to fix in the canon list

Kenzō's age. Tane is a woman. Date of Okabe's return. Kirie is 23 and Toma about 25. Land population. Which direction Konoha is. What day the clause nine year begins. Limits of the swap and of Minato's jump.

## 7. Revision plan

1. **Canon and cause.** P-01, C-01, C-02, C-03, C-04, C-05 and the P-05 table. Mostly line edits in about 30 chapters.
2. **Power logic.** S-01 first, then S-02 and S-03. One new scene in 85 and a few lines elsewhere.
3. **Structure.** Braid Arcs 8 and 9 (R-01), merge 99 and 100 (R-02), tighten 83 to 91 (R-03).
4. **Madara.** One reminder per arc from 20 on (P-02).
5. **Prose.** Voice pass on 81 to 100 (R-04), thin 44, 48, 50, 52, 54 (R-06), cut repeats (R-05).
6. **Recheck.** After step 1, search chapters 101 onward for the same errors, because they were built on these ones.

## 8. Questions for you

1. Clause nine: a New Year loophole, or does Madara notice and let it pass?
2. Is the swordsman in Arc 6 the same man Chōjūrō arrested?
3. Can Kenzō go back to being the older guardsman from chapter 42?
4. Would you allow Sasuke and Naruto chapters between 95 and 110?
5. What stops Sasuke swapping Kirie out of the Stair House?
