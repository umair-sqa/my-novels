# Uchiha Sovereign: review of chapters 101 to 200

## Status after fixes (Dec 24)

The findings below describe the text before these fixes. New canon is in `DECISIONS.md`, D-89 to D-97.

**Correction to C-06.** I wrote that Akane's father is unknown. That was wrong. Chapters 29, 30 and 35 already name Shinjirō as the father of Akane and Ren. The real fault was chapter 152, where Akane asks a question she had answered in year one. The open question was Hotaru's father, "K." on her sheet in chapter 30.

**Correction to C-07.** The daughter is unnamed on purpose. The project rules reserve her canon name for the sequel.

| Finding | Status |
|---|---|
| P-01 travel, P-05 day count | Fixed in 155, 173, 179, 188 |
| P-02 lost warning | Fixed in 108, 126 |
| P-03 faster options | Fixed. Minato's reason is in 131, and Naruto's clone is killed at a border post in 130 |
| P-04 Madara and clause nine | Fixed in 126, 156 |
| P-06 Well found twice | Fixed in 94 |
| P-07 Kaito's name | Fixed in 174 |
| P-08 moon secret | Fixed in 162, 188, 199 |
| C-01, C-02 Haruka | Fixed in 117, 196 to 200, 202, 204, 208, 212, 214, 216 |
| C-03, C-04, C-05, C-06 | Fixed in 195; 163, 165, 169, 171, 200; 185; 152, 171 |
| C-07 marriages | Improved in 143, 154, 162 |
| C-08 small slips | Fixed. Kakashi runs through two nights in 107. The agent is questioned in 144 |
| H-01 cliffhangers | Fixed in 183, 185, 186, 192 |
| H-02 hawks twice | Fixed in 188, 189 |
| H-03 "Mother counts" and the missing child | Fixed in 149, 150, 157, 194. The child is Riku: named in 148, found in 189 |
| R-01 raids | Fixed. 149 and 150 are new chapters, 148 now has Riku |
| R-02, R-03 council and refusal repeats | Fixed. New 107 (The Loan), 133, 138 and a new scene in 134 |
| L-01 leads | Improved. 162 is Sasuke's and 172 is Naruto's. Book 3 still belongs to the children on purpose (D-92) |
| R-04 prose habits | Fixed in 127 to 174: "filed", "sanded", Kakashi's eyes, one-word labels |
| R-05 return to Kiri | Fixed in 183 |

## 1. Scope, sources and limits

- **Text:** `rewrite/book1/`, chapters 101 to 200, all 100 read in full. About 214,800 words. Branch `claude/uchiha-ch1-100-fixes` (main `6e715b8` plus the uncommitted fixes to 1 to 100).
- **Skill:** novel-review-suite 2.0.0 (writing book `9ba1872`, review book `6b5e369`).
- **Audits used:** plot consistency, character and knowledge continuity, setup and payoff, pacing, repetition, power system, serial readiness.
- **Checked against:** `DECISIONS.md`, `ARC-PLAN-2.md`, the style guide, and the review notes for arcs 9, 10, 11 and 13.
- **Not an independent review.** Claude, Cursor and Gemini drafted this text, and Claude did the final pass. Treat the praise and the scores with that in mind.
- **Arc 14 is not finished at 200.** I judge only its first twelve chapters. For some threads I searched later chapters by keyword. I did not read them, and I say so where it matters.
- No reader data was supplied. Anything about readers leaving is a guess to test.
- No chapter or canon file was changed for this review.

**How to read a finding.** Severity is Critical, High, Medium or Low. "Confirmed" means the lines are in the text. "Likely" means the text points that way but a reasonable reader could disagree.

## 2. Summary

**Editorial quality: Promising with revisions.** Arc 9 and Arcs 13 to 14 are the best writing so far. Chapters 175 to 179 and 197 to 200 are the standard to hold the rest to. Chapters 101 to 110 and 144 to 151 are the weak stretches.

**Serial readiness: Promising with revisions.** Most chapter endings work. The risk is that several cliffhangers are skipped in the next chapter, and that both leads nearly vanish in Book 3.

The five things that matter most:

1. **Travel has no fixed rules, and three plots depend on it.** Sasuke is stopped by a hundred miles of road in chapter 130, climbs to the moon and back in one evening in 155, is kept home because Mist is nine days away in 179, and offers to reach Mist in "one jump" in 188. (P-01)
2. **Two big cliffhangers are never answered on the page, and one is undercut.** Black water touches Tsurara's ice at the end of 186, and 187 opens on her funeral. Something under the aqueduct is about to reach the land at the end of 191, and 192 is a quiet chapter weeks later. (H-01)
3. **Four chapters in a row tell the same raid.** Chapters 147 to 150 share the same clerk, the same branded cooks, the same well and the same last clue. (R-01)
4. **Haruka was a prisoner for eleven years, then twenty.** The new version starts in 198, and the ending of Arc 14 rests on it. (C-01)
5. **From 160 to 200, Sasuke has three chapters and Naruto has one.** The time jump also skips their marriages and children, so the two men readers followed for 160 chapters come back as different people. (L-01)

Items 2 and 4 are cheap. Item 1 needs one decision from you. Items 3 and 5 need chapters joined or added.

## 3. Findings

### A. Plot, power and cause

### [P-01] Travel has no fixed rules
- **Type:** Power system / causality
- **Severity:** Critical
- **Evidence:** Confirmed
- **Location:** 130, 135, 137, 155, 173, 179, 188
- **Observed evidence:**
  - 130: Sasuke stands on the beach "with the land a hundred miles of road away" and can only watch the threads light up. The group then walks for almost three weeks.
  - 155: he "stepped onto air", climbs through the clouds, walks on the moon and is home the same night.
  - 173: he stands on the land's stone at noon and walks into Iron's hall in the late afternoon.
  - 179: Kenzō stops him going with Suzu because "Mist is nine days each way on fast feet."
  - 188: "Give me three minutes at each one. One jump to Mist, then Stone, then Leaf."
- **Why it matters:** Chapter 179 is one of the best scenes in the book because the rule costs him something. Nine chapters later he could have made the trip in a minute. A reader who remembers will feel cheated twice.
- **Recommendation:** Write one travel rule in `DECISIONS.md` and apply it. The cheapest version: he has no long jump. In 188 he wants to *run* to the nearest well, and Naruto stops him because five wells are filling and he can reach one. For 155, make the thread carry him, and say so: he can climb that thread and nothing else. For 173, let him arrive at night or the next day.
- **Dependencies:** later chapters that use fast travel (I have not read them for this).
- **Question:** Can Sasuke jump long distances in Book 3, yes or no?

### [P-02] The warning is sent and never arrives
- **Type:** Causality / dropped thread
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 107 to 109, 124, 125
- **Observed evidence:** In 124 Naruto copies the circled night onto the toad scrap and says "Home gets what we know". In 125: "We told the toad." The night is 12 August. In chapters 107 to 109 (10 to 12 August) nobody on the land mentions a letter or knows the night. No later chapter explains it.
- **Why it matters:** The heroes do the right thing, and the story forgets it. The sleepwalk then reads as an accident of plotting.
- **Recommendation:** One short passage. Either the toad reaches Kenzō at sunset on the 12th, too late to move anyone but in time to double the guard, or the toad comes back unread in 126 and Naruto knows it.
- **Dependencies:** 108, 109, 126, 131.

### [P-03] Nobody uses the faster options in August
- **Type:** Unused solution
- **Severity:** High
- **Evidence:** Likely
- **Location:** 130 to 137
- **Observed evidence:** The whole group moves at Haruka's pace from 13 to 27 August while the land is under attack and a deadline is running. Naruto can send clones to five countries (58) and never sends one home. Minato teaches Kakashi the marked-blade jump, and Kakashi lands it "one in six". Nobody asks why Minato, who does it perfectly, does not go to the last blade himself.
- **Why it matters:** The race to the stone is the spine of Arc 10. It should be tight because they tried everything.
- **Recommendation:** Three lines. Naruto sends a clone and it bursts at a guarded border. Minato says a Hokage who carries the keeper to the stone hands Homura his case. Haruka tells Sasuke to run ahead, and he says what he is afraid of if he does.
- **Dependencies:** D-87.

### [P-04] The real price of clause nine disappears
- **Type:** Stakes
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 106 to 164
- **Observed evidence:** In Book 1 the rule existed because Madara would come back. In Arcs 9 and 10 it is only about Homura calling the land "vacant". Sasuke, Naruto and Madara spend chapters 119 to 126 together, with the deadline weeks away, and none of them mentions the rule. In 156 Madara walks into the land and nobody asks whether the terms allow it.
- **Why it matters:** The man who enforces the rule is standing next to the man bound by it. That is the best scene Arc 9 could have had.
- **Recommendation:** A short exchange in 126. Madara asks what day it is. Sasuke tells him. Madara says he is still counting. In 156, one line from Okabe about which clause covers a visit.
- **Dependencies:** D-86, and the Madara signs added to 36, 47, 62, 95 and 99.

### [P-05] The day count in 179 and 188 does not fit a season
- **Type:** Rule consistency
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** 179, 188, 193
- **Observed evidence:** Book 1's rule is one season away at a time. In mid October (179) Kenzō says "The season allows you thirteen" days and two are left. In December (188) Ren still says "Two days left on your season count". In early January (193) Sasuke rides to Iron and nobody mentions the count, though Homura's rider is there to police it.
- **Recommendation:** If the terms were rewritten in the eight years, say so once in 179: thirteen days a season, counted by the calendar. Then 188 needs a fresh number, and 193 needs one line from Kenzō.
- **Question:** Do you want the thirteen-day version? It gives better scenes than the old one.

### [P-06] The Well is found twice
- **Type:** Continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 94, 111, 114
- **Observed evidence:** Chapter 94 ends in early July with the group looking at it: "something pale stood open to the sky. A ring. A mouth. A Well." Chapter 111 starts at the floe edge on 9 July with the walk still ahead. In 114, on 15 July, "Sasuke saw the Well for the first time".
- **Recommendation:** Change the last page of 94. They see the first tracks or a lamp on the ice, not the Well. That leaves 114 whole, and it is the better reveal.

### [P-07] Hotaru sees Kaito's name in September and nobody hears it until December
- **Type:** Knowledge continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 174, 190, 191
- **Observed evidence:** In 174 she reads the ledger page: "Kaito's name had weight even in a room that had never heard his ice blocks land." She reports only "Names. Dates. A page that still waits." In 190 Okabe works out Kaito's name as a shock discovery. Kaito's name does not come up in that connection in between.
- **Why it matters:** Either she hid a threat to one of her own nine for three months, or the book forgot. The first is a great scene. The second makes her look careless.
- **Recommendation:** Smallest fix: in 174 she cannot make the name out, only that one name waits alone. Better fix: she tells Akane in 179 on the roof, Akane keeps it to herself, and 191 becomes the moment that silence is exposed.

### [P-08] The moon secret is not weighed when it matters
- **Type:** Character logic
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** 188, 193, 199
- **Observed evidence:** Your plan keeps the secret for eight years, and that is fine. But in 188 Sasuke looks into a well that will not reflect the moon, in his own point of view, and has no thought about the sleeper. In 199, also his point of view, he does not think of it while Haruka risks her life on the same enemy.
- **Recommendation:** One hard thought in 188 and one in 199, about what he has not told her. The confession in Arc 15 then has a debt behind it.

### B. Characters

### [C-01] Haruka's eleven years become twenty
- **Type:** Continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** eleven in 115, 117, 142, 151, 152, 165; twenty in 198, 199, 200
- **Observed evidence:** 151 dates her sale "eleven years ago almost to the month". 165 says she "had practiced quiet for eleven years in a well". In 198 Natsu reads "Ring watch at the full moon. Twenty years." 199 ends on "For the first time in twenty years, the thread hummed." `ARC-PLAN-2.md` has the same split. Chapters 212 and 216 also say twenty.
- **Why it matters:** Hotaru is twenty in year eleven, and Akane is older. Twenty years in the Well by year three would mean Haruka was already chained to the shaft when all three were born.
- **Recommendation:** Make it eleven in 196, 198, 199, 200, 212 and 216. For the hum in 199, "for the first time since she left the Well" is stronger anyway.
- **Dependencies:** The "nine winters" death date in 125 and 151 is fine. It is the date Root wrote her dead.

### [C-02] Haruka's job at the bottom of the shaft arrives late
- **Type:** Setup
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** 117, 198
- **Observed evidence:** In 117 she counts stairs, bells and boots from a cell. Nothing says she had a post, stood by the water at every full moon, or spoke to the Count each month. All of it comes in 198. Chapter 117 does have "in the black water at the shaft's true bottom, a drone that put a tick in her jaw".
- **Recommendation:** Add two sentences in 117. Once a month they walk her down and ask what the water said. She does not tell the rescuers. That turns 198 from new information into a payoff.

### [C-03] Kaito's secret was never a secret
- **Type:** Contradiction
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 160, 167, 195
- **Observed evidence:** 160 and 167 are built on hiding: he will not show a clinic, and Natsu crosses out the line in the register. 195 then says "The whole land had seen his spurs before, sliding out of a cuff when he was startled, and had stopped looking twice."
- **Why it matters:** That one sentence cancels two good chapters and weakens the reveal in 195.
- **Recommendation:** Replace it. The nine knew. Sakura knew. Everyone else had seen a man who never rolled up his sleeves.

### [C-04] Natsu changes sex between chapters, and once inside a sentence
- **Type:** Continuity
- **Severity:** Medium
- **Evidence:** Confirmed
- **Location:** 163, 165, 169, 171
- **Observed evidence:** Natsu is "she" in 163 and 165. 169 has "Natsu finished her census". 171 has "a slate hugged to her chest. He bit his lip". Elsewhere Natsu is a boy or young man. Chapter 200 still calls him "the boy", when he should be close to twenty.
- **Recommendation:** Search and fix the four chapters. Change "the boy" in 200.

### [C-05] Suzu and Shinjirō have the same talk twice
- **Type:** Repetition / knowledge
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 178, 185
- **Observed evidence:** In 178 she asks "Did you know?" and "What do you remember?" He answers with stairs, lamps, salt, cold and four notes. In 185 she says "You knew. Before the register," and gets stairs, lamps, salt and four notes again. She was in the room when he first said it.
- **Why it matters:** 178 is the emotional high point of the arc. Repeating it makes it smaller.
- **Recommendation:** Cut the repeat in 185. Start from "Did you want me?" That question is new, and it is the best line in the chapter.

### [C-06] "Who was my father?" is asked and dropped
- **Type:** Promise not kept
- **Severity:** High
- **Evidence:** Confirmed for 153 to 200; Likely after that
- **Location:** 152, 153
- **Observed evidence:** 152 ends on the question and "Ask me in spring." 153 repeats the promise. The next chapter after winter is eight years later. A keyword search through chapter 420 finds no answer.
- **Why it matters:** Chapter 152 makes it the hook. Readers will wait for it.
- **Recommendation:** Answer it in one paragraph. Best place: 191 or 198, where Akane and Haruka finally sit together. Akane can say she asked every spring.
- **Question:** Who is he? The plan and decisions do not say.

### [C-07] The book jumps over both marriages
- **Type:** Attachment
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 160 to 166
- **Observed evidence:** Sakura is a clinic doctor who scolds Sasuke in 143. In 164 she is his wife and they have a daughter of four. Naruto and Hinata have a son in 166. No chapter from 101 to 160 shows either pair becoming a couple.
- **Why it matters:** The marriages are your decision (D-60, D-73). The gap is that the reader is told, not shown.
- **Recommendation:** Two small seeds before 160, one for each pair. Then one memory in 164: how he asked, badly. The daughter is still unnamed at 200.

### [C-08] Smaller character slips

| Where | What the text says | Fix |
|---|---|---|
| 180, 181, 183 | Gōda has dry, bony, clicking knuckles, then is "broad through the shoulders, with a thick neck" | Pick one. 180 gives the wide shoulders to Hata |
| 104 | Kenzō would "stay Yellow until autumn", and a grin could "make him look twelve" | He is a former guardsman and a trainer. Rewrite both lines (D-88) |
| 118, 119 | Haruka reaches the top on her feet, held up by both men, in 118, then is "over his shoulder" in 119 | Choose one |
| 106, 107 | Kakashi needs four days to reach Konoha, then is back two days later | Move the council, or his return |
| 141 | The Count's soft-spoken agent is cut free and never questioned about who sent her | One line in 142 or 144 |

### C. Hooks and promises

### [H-01] Cliffhangers that the next chapter skips
- **Type:** Setup and payoff
- **Severity:** Critical
- **Evidence:** Confirmed
- **Location:** 182, 185, 186, 191
- **Observed evidence:**
  - **186 to 187.** 186 ends: "The black water rose under the shelf, found the edge of the ice, and touched it." 187 opens beside the coffin, "three days after they had brought her up out of that shaft." How they got out is never told.
  - **191 to 192.** 191 ends: "something was coming toward Kōgetsu that Shun could not feel at all." 192 opens weeks later with a smith arriving on a sledge. Nobody mentions it.
  - **182.** "Inside the circle, the salt was still wet." Someone was in the cellar that day. No one says who, or brings it up again through 200.
  - **185.** The prisoner knocks out "Far spit. Shaft. Ice." In 183 Kanoe already told Chōjūrō the same thing. Nobody asks how a Count man knows a Police code.
- **Why it matters:** This breaks trust in the endings. For a serial it is the most expensive kind of mistake, because the ending is what brings the reader back.
- **Recommendation:**
  - 187: a page of the climb. The water takes the rope, Suzu freezes a step, and Akane loses the lamp.
  - 192: two lines. The thing stopped at the outer hills and lay there three nights, then was gone.
  - 183: Kanoe gives the shaft but not where it is. The prisoner's knock then supplies it.
  - 185 or 186: he was one of the men in the cells whom Shinjirō taught.

### [H-02] The five hawks land twice
- **Type:** Continuity
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 188, 189
- **Observed evidence:** In 188, "All five hit the roost together!" and Sasuke, Ren and Natsu read all five letters. In 189 the same five villages send the same news again through the day, and Natsu logs them as "Five first village reports". Also, 188 has three sealed wells and Sasuke strips the seal from the first one. 189 has six, and at the first well "The sealing pins held."
- **Recommendation:** Let 189 handle follow-ups: depths, injured men, small towns. Cut the repeated first reports. Fix the well count.

### [H-03] The missing child and "Mother counts"
- **Type:** Promise not kept
- **Severity:** Medium
- **Evidence:** Confirmed to 200; Likely after that
- **Location:** 148, 150, 157
- **Observed evidence:** 148 ends on a page "listing a child from the land who was never found." 150 ends on "*Mother counts.*" 157 names both and files them "to carry into next year's inquiry". They do not come back by 200. A keyword search to 420 finds nothing clear.
- **Recommendation:** Give the child a name and tie it to Kaito's or Hiro's thread in 194. Or cut the child page and end 148 on something you will use.

### D. Pacing, presence and repetition

### [R-01] Chapters 147 to 151 tell one raid five times
- **Type:** Repetition
- **Severity:** Critical
- **Evidence:** Confirmed
- **Location:** 147, 148, 149, 150, 151
- **Observed evidence:** Chapters 149 and 150 share more four-word phrases than any other pair I compared in this hundred, apart from 147 and 150, which share the most. The table shows the same beats.

| Beat | 147 Sand | 148 Mist | 149 Cloud | 150 Stone | 151 Leaf |
|---|---|---|---|---|---|
| "Empty-circle hitch", threads north | yes | yes | yes | yes | yes |
| Someone tries to swallow a paper or ink | yes | no | yes | yes | no |
| Kitchen workers with brands under the flour | yes | no | yes | yes | no |
| "Pulse climbed. He knows." | yes | no | yes | yes | no |
| Gray-coated woman and two tar-handed men | yes | yes | yes | yes | yes |
| Empty well, tar prints going down only | yes | yes | yes | yes | yes |
| New information | the pattern | the child page | none | "Mother counts" | Haruka's sale order |

- **Why it matters:** By 149 the reader knows every step. Four rulers with very different voices do the same job in the same order.
- **Recommendation:** Keep 147 and 151. Join 148, 149 and 150 into one chapter, about 2,500 words, with one sharp scene each. One of the three should go wrong: a house that fights, or a well that is not empty.
- **Dependencies:** renumbering, or two new chapters in the freed places. L-01 has a use for them.

### [R-02] The council hears the clause four times
- **Type:** Repetition
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 106, 134, 138, 140
- **Observed evidence:** Each has Homura saying "vacancy" and Shikamaru saying body, stone, noon. 134 has "Body present. Proxy barred. Letter barred." 140 has the same three sentences.
- **Recommendation:** Keep 106 and 140. Cut 138 to one page inside 139. In 134 keep Kushina in the corridor, which is the best part, and cut the rest.

### [R-03] The Count's offer is refused four times
- **Type:** Repetition / arc start
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 105, 107, 108, 109, 133
- **Observed evidence:** The agent's offer is turned down in 105, argued in 107 and turned down again in 108. The night walk in 109 is repeated in 133. 109 and 133 share more wording than any other pair outside the raids.
- **Recommendation:** Join 107 and 108. Make 133 different: one walker they know gets past them.

### [L-01] The leads thin out in Book 3
- **Type:** Lead presence
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** 160 to 200
- **Observed evidence:** Point-of-view chapters across the hundred: Sasuke 14, Naruto 10, and 29 other people share 76. From 160 to 200 it is Sasuke 3 (164, 188, 199) and Naruto 1 (166). There are 21 chapters in a row, 167 to 187, with neither. Earlier, 101 to 110 and 144 to 153 have neither.
- **Why it matters:** Suzu, Kaito and Haruka earn their space. But this is sold as Sasuke's story, and he has no arc of his own from 160 to 187.
- **Recommendation:** Two or three new Sasuke or Naruto chapters. The best gaps are right after 165 (Sasuke, the marriage and the bleeding eye), around 172 (Naruto and the hat), and after 187 (Sasuke waiting inside the line for two weeks).
- **Question:** Is Book 3 meant to belong to the children? If so, say it early, and give Sasuke one clear problem to carry through it.

### [R-04] Prose habits
- **Type:** Prose
- **Severity:** Medium
- **Evidence:** Confirmed
- **Observed evidence:** Arc 11 is the heaviest: people "file" things 0.75 times per thousand words, against 0.04 in Arc 14. Other habits there are "both ordinary eyes" and "plain eyes" for Kakashi, "sanded", "weather" for any threat, and one-word labels such as "Correctness" and "Boundaries". Kakashi's eyes are pointed out in almost every scene he is in.
- **Recommendation:** Do not touch Arcs 13 and 14. Do one pass on 127 to 174 for those words. Mention Kakashi's eyes once per arc.

### [R-05] The party returns to Kiri without a reason
- **Type:** Clarity
- **Severity:** Low
- **Evidence:** Likely
- **Location:** 181 to 184
- **Observed evidence:** They leave Kiri in early November for the north coast, and are at Shiohama in late November. In 184 they are waking up in a Kiri lodging house. I found no line saying why they came back.
- **Recommendation:** One sentence in 183: the circle in the cellar sent them to Chōjūrō. That also gives H-01's wet salt a use.

### Unused solutions a reader will ask about

| Chapter | The reader's question | Cheapest answer |
|---|---|---|
| 130 | Why not send a clone home? | It bursts at the first guarded border |
| 137 | Why not Minato? | A Hokage carrying the keeper hands Homura his case |
| 179 | Why not send Naruto with Suzu? | He is needed in Leaf that month. One line |
| 191 | Why not move Kaito off the land? | He refuses. Already on the page, and good |
| 199 | Why not cut the thread and plant a false one? | Kirie says it would not sing |

## 4. Scorecard

**Editorial quality: Promising with revisions.** Good scenes, a clear middle dip, and a real rise from 175.
**Serial readiness: Promising with revisions.** Fix H-01 and R-01 before release.
**Platform fit:** Not assessed.

| Dimension | Score | Evidence | What the reader feels | Confidence | Priority |
|---|---|---|---|---|---|
| Opening promise | 7 | 161 resets the world cleanly through Toki's counting | Understands the new Kōgetsu fast | High | Low |
| First-chapter engagement | N/A | Not in this range | | | |
| Early promise validation | N/A | Not in this range | | | |
| Chapter value | 6 | 148 to 150 and 138 add little; most others change something | Some chapters feel skippable | High | High |
| Momentum | 6 | Strong 111 to 126 and 188 to 200; slack 101 to 108 and 144 to 151 | Two places to stop reading | Medium | High |
| Endings and hooks | 6 | Endings are strong; two big ones are skipped (H-01) | Excited, then let down | High | Critical |
| Genre reward loop | 6 | 118, 141, 142, 169 and 195 deliver; few wins for Sasuke after 142 | Wants more from the lead | Medium | High |
| Attachment and agency | 8 | 123, 126, 152 to 154, 178, 199 | Cares about the side cast | High | Protect |
| Lead presence and stake | 5 | 4 of 41 chapters from 160 | Misses Sasuke and Naruto | High | High |
| Payoff cadence | 6 | Tsurara, Kanoe's houses and Hotaru's eyes pay; father, child and wet salt do not | Trust slips a little | High | High |
| Arc satisfaction | 7 | Arcs 9, 10 and 13 end well; 11 ends on a strong name; 14 unfinished | Good closure | Medium | Medium |
| Comprehension | 7 | Dates and places at every head; many names | Followable, busy | Medium | Low |
| Distinctiveness | 9 | A ledger as the villain's weapon, a clerk as its answer | Not like other fanfiction | High | Protect |
| Long-form sustainability | 7 | The page order gives Arc 14 a clock | Wants the next name | Medium | Medium |
| Prose | 7 | 5 to 6 in 101 to 151, 8 to 9 from 175 | Two different books | High | Medium |
| Continuity | 5 | P-01, P-06, P-07, C-01, C-03, H-02 | Careful readers will notice | High | High |

## 5. What to protect

- **111 to 126.** Kirie asking to be burned (123), Haruka's questions in the cell (117), Madara choosing not to fight (119), Toma sitting on the Matron (122), and "Then we're already late" (125).
- **139 to 142.** Forty cuts that cost him his sight, then a mother and daughter who are strangers with the same hands.
- **152 to 154.** Haruka learning her children by sound. The best quiet run in Book 2.
- **167 and 168.** Natsu crossing out a line to protect Kaito, then finding twelve scars and one gate.
- **175 to 179.** The sack of millet hitting the ground, the three checks, the four notes, the frozen room, the boot over the line.
- **190, 197 to 200.** A page order as a threat, and a ring "small enough to swallow". Haruka saying no to Sasuke, and Sasuke letting her.

**Strongest stretch:** 175 to 179. **Weakest stretch:** 147 to 150.

## 6. Ledgers

### Promises

| Promise | Made | Status at 200 |
|---|---|---|
| The night of 12 August | 124 | Paid in 109, but the warning is lost (P-02) |
| Back at the stone by noon | 80 | Paid, 139 |
| Kenzō's thread that points up | 109, 141 | Paid in part, 155 and 174 |
| The matching mark on five missing pages | 157 | Open |
| Kaito's name on the ledger | 160 | Active, 190 to 200 |
| Who is Akane's father? | 152 | Dropped (C-06) |
| The missing land child, "Mother counts" | 148, 150 | Dropped (H-03) |
| Madara comes back "when it pulls" | 159 | Open. Not seen through 200, though the wells fill |
| Homura and the moon | 166 | Open. How does he know to ask? |
| Hotaru's eyes | 164 | Paid, 170 |
| Tsurara | 175 | Paid, 187 |
| The clerk with the cut brand in Mist | 180 | Open. He burns the page in 183 and is never caught |
| Who cut twelve brands off with a knife | 163 | Open. The twelve are still living on the land |
| The Count agent behind the fresh circle | 182 | Dropped (H-01) |
| Toma | 158 | Not seen from 161 to 200. Kirie is back in 190 |

### Facts to fix in the canon list

Haruka held eleven years. Natsu is male. Seven households taken by late December, ten by March. One travel rule. How many days the keeper may be away. How many wells the land has (three or six).

## 7. Revision plan

1. **Decide:** the travel rule (P-01), the day count (P-05), and Akane's father (C-06).
2. **Small fixes, one sitting:** C-01, C-03, C-04, C-08, P-06, P-07, H-02, and the two lines in 192.
3. **New or rewritten pages:** the climb out in 187, the cut in 185, the lost warning, Madara and the clause in 126, and the seeds for both marriages.
4. **Join chapters:** 148 to 150, 107 with 108, 138 into 139.
5. **Use the freed places** for two or three Sasuke or Naruto chapters.
6. **Last:** a word pass on 127 to 174.

After steps 2 to 4, run `check.py` on each changed chapter and reread the chapters on either side.

## 8. Questions for you

1. Can Sasuke travel long distances in one jump in Book 3?
2. Is the thirteen-day rule the new version of clause nine?
3. Who is the father of Akane, Ren and Hotaru?
4. Should Book 3 belong to the children, or should Sasuke and Naruto get more chapters?
5. May chapters be joined and renumbered, or are the numbers already live somewhere?
