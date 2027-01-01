# Findings, Book 1

Four runs, all on 2026-12-30. **The newest is at the bottom, and where two runs disagree, the newest one holds.** The states are explained in [README.md](README.md), section 4.

**This file is the history.** Where each problem stands now is in [findings.json](findings.json), which is the authority, and in [11-FINDINGS-REGISTER.md](11-FINDINGS-REGISTER.md), which is made from it. The word in a "State" column below is what was said at the time. If this file and the register name different IDs, the gate stops.

**How it was done.** One Claude did every pass in turn. About fifty chapters were read again in full, and all hundred were searched. That isn't an independent review, and it says so in NWW-CLR-001. The fixes are in new second versions of 37 chapters. No first version was edited.

**How a fix is proved.** `tools/proofs.json` holds the old words and the new ones for every change. `tools/check_book.py` opens the current chapters and fails if an old line is still there or a new one is missing. It passes. The same Claude fixed these and ran the check, so "Closed" here means that the new text was opened and searched, and not that a second reviewer agreed.

# First run

In this run "Closed" was set by the writer. From the third run on, that isn't allowed. In the fourth run a reader who hadn't fixed anything went through all 31 rows that the writer had closed here and in the second run. 27 held up. What came of the other four is at the bottom.

## Fixed and verified

| ID | Chapter | Severity | What was wrong | Fix | State |
|---|---|---|---|---|---|
| NWW-CON-001 | 5, 99 | Major | The King's messenger had sat by their fire for three years, and the boy didn't know him when he came with the soldiers | A scarf, a beard newly shaved off, and "an idea that he ought to know him". Rusk puts it together in 99 | Closed |
| NWW-CON-002 | 92 to 95, 100 | Minor | A cooper in the crowd was called Jem, like Ketta's lost brother. A reader would have thought it was him | He is Gil Aske | Closed |
| NWW-CON-003 | 96 | Minor | It was a quarter past twelve, though Pym had read out four hundred names since noon | A little after one | Closed |
| NWW-CON-004 | 81 | Minor | A crossing of 22 miles took two months | A fortnight in the hold | Closed |
| NWW-CON-005 | 84 | Minor | Brannoc's father was dying when Brannoc was ten, and Brannoc became King at 32 | His father was sure he was dying, and lived to be sixty-one | Closed |
| NWW-CHR-001 | 78, 100 | **Major** | Bettany and Rafe had a daughter, twelve years old. It says so in 4, 14 and 24. They were found again and neither of them, nor Rusk, ever mentioned her | A short scene in 78. Bettany remembers a small loom next to hers and doesn't know whose it was. Her name is Rose. In 100 Bettany asks how far it is | Closed |
| NWW-MEC-001 | 49 | Minor | An Alpha was forty times as strong as an Orange. The story book says 8 to 12 | Ten times | Closed |
| NWW-MEC-002 | 66 | Minor | Four Harrows came to one leg of the King. The plan says a King is 4 or 5 Lords | "You'd still not have the King" | Closed |
| NWW-MEC-003 | 84 | Minor | Meridian had forty people for each one in Stennet. It is 60 million to 400,000 | A hundred and fifty | Closed |
| NWW-REV-001 | 10, 81 | **Major** | A book that ends with the first World Wolf went a hundred chapters without a word about violet | A skipping rhyme that names the colours and ends on a joke about violet. The hostages skip to it as well, and so do children over the water | Closed |
| NWW-REV-002 | 84 | Major | Nobody in Book 1 said that there are three empires | Brannoc: "There's two more of them, off the edge of the table" | Closed |
| NWW-CLR-002 | 42 | Minor | Teck carries Tansy's mitten all winter, and nobody sees it before 74 | He has it on while he waits on the stile, two fingers in, and doesn't seem to know | Closed |
| NWW-STY-001 | 28 chapters | Major | 38 places where the narration named a feeling. The contract says never | Each one is a body or an act now. A few are left where a character says it, or where it is an idiom, like "a sad moustache" | Closed |

## Real, and left for now

| ID | Where | Severity | What it is | Why it is left | Look again |
|---|---|---|---|---|---|
| NWW-PAC-001 | 73 to 82 | Major | Mostly rooms and talk. Speech is 40 words in a hundred | The scenes with Wendel, Tansy and Marl are the best in the arc. Cutting two chapters would move every number after them | Before Book 1 is locked. First choice: join 74 and 75 |
| NWW-PAC-002 | 45 to 50 | Major | Six visits in a row | Each one finds somebody. The order could be better | Before Book 1 is locked. First choice: Ravenseat before the lesson with Una Birk |
| NWW-STY-002 | All, most in Arc 2 | Major | The narrator leans on "you could" and "you'd", on "it was" and "there was", and on "had got". In Arc 1 "it was" opens 5 sentences in a thousand words, and in Arc 2 nearly 10 | It is a voice as well as a habit. Taking it all out would flatten the book | From Arc 4: no more than 5 in a thousand words. Then a pass over Arc 2 |
| NWW-STY-003 | All | Major | 68 of 100 chapters end on somebody speaking | Each one works alone. Together they make a pattern | From Arc 4, by the list in [09](09-CHAPTER-MAP.md) |
| NWW-CLR-001 | All | **Major** | Nobody has read it cold | It needs a reader who hasn't seen the plan | Next |
| NWW-CON-006 | 57, 68, 97 and others | Minor | Two Nans: Nan Tully, a stray, and Nan, the strap maker's little girl | They are never in one scene, and real places have two Nans | When either one gets a bigger part |
| NWW-CON-007 | 28, 95 | Minor | A soldier's black wolf with one white sock, and Wendel's black wolf with one white foot | Far apart | Arc 4 describes no more black wolves. Soot has to be the next |
| NWW-CON-008 | 90 to 96 | Minor | Several lucky meetings on Oath Day | Most were set up: the bun, the nails, the peg | Cold read |
| NWW-MEC-004 | 14, 26 | Opportunity | The middle form is used twice in a hundred chapters | Nothing is wrong with it | Arc 4: ladders, ropes and decks |
| NWW-MEC-005 | All | Opportunity | The story book promises Alphas with a bent for strength, speed or senses. Only Una Birk and Pell come near it | | Arc 4: at least two Alphas whose bent decides a scene |
| NWW-CHR-002 | 65 to 100 | Opportunity | Una Birk hasn't changed since we met her | | Arc 4 or 7 |
| NWW-CHR-003 | 78 | Opportunity | Twenty-two of the thirty-three from the yard have no names yet | A list of names would be worse | When each of them does something |

## Looked at and rejected

| ID | The claim | Why it isn't a problem |
|---|---|---|
| NWW-CON-009 | If Ferris knew the turn (99), the soldiers can't have been lost all afternoon (5) | Both are true. The sergeant's men had the wrong map. Ferris was with the others, already at the turn, which is where Tolly saw them (48). The sergeant never knew. That is why Rusk was told a wrong thing by an honest man |
| NWW-CON-010 | The 45 and the 159 don't add up with the dead | They do. 39 alive and 6 dead make 45, and 45 and 159 make 204. The names are in [08](08-THE-204.md) |
| NWW-REV-003 | Violet eyes and sky-blue eyes contradict each other | Umair settled it: violet first, then sky blue. The exact rules are in [01](01-WORLD-MECHANICS.md), section 9 |
| NWW-REV-004 | Hessa's bargain in 99 clashes with the approved backstory, where she saves his life | It is the same act. Why it was only one son is in [03](03-RELATIONSHIPS.md) |
| NWW-CHR-004 | "Survivor" is too thin for Rusk | It was. He is a quiet observer first. See [02](02-CAST-PROFILES.md) |
| NWW-PAC-003 | Chapters 2 to 100 have no plans | They had an outline line each, and no beat sheets. Writing beat sheets now for finished chapters would be paperwork, so there is a [map](09-CHAPTER-MAP.md) of what they do, and beat sheets are required from 101 |

## Second run: Chapters 1 to 30, 2026-12-30

Umair said "Run the review". Five separate Claude readers read Chapters 1 to 30. Two of them were asked to read cold. One of those two saw some project notes in its session, so only one was truly cold. Then the writer fixed what held up, and a sixth reader, who had no part in the first five or in the fixes, read the fixed chapters and checked 22 of the problems one by one.

**They are all Claude.** Different sessions, the same kind of reader. It is a better test than the first run, and it isn't a person.

| Reader | Score |
|---|---|
| Cold reader A | 8 |
| Cold reader B | 7 |
| Development editor | 7.5 |
| Character editor | 7.5 |
| Continuity editor | No score. One blocker, nine majors, fifteen minors |
| Sixth reader, after the fixes | 7. Of 22 problems, 14 gone, 8 better but not gone, none untouched. Sixteen new notes |

The sixth reader's notes were fixed after that by the writer, who also checked them. No second person has looked at those last lines.

### Fixed

| ID | Chapter | Severity | What was wrong | Fix | State |
|---|---|---|---|---|---|
| NWW-CON-011 | 15, 24 | **Blocker** | Ketta is number 112 and the ships start at 113, so the 45 and the 159 couldn't be right | Oldroot starts at 68. He is at forty when he comes to her | Closed |
| NWW-CON-012 | 20, 21, 28 | **Blocker** | A clever captain never looked in anyone's boots | A soldier searches every pair. The page is under a wet sock, and he doesn't care for it. She sees that, and lets them go to see which road they take | Closed |
| NWW-CON-013 | 18, 19, 20 | Major | Three people had seen Teck in the house and nobody said so | Harris and the guard on the stairs tell her. She asks Teck where the other one is, and that is when Rusk walks out | Closed |
| NWW-CON-014 | 18, 28 | Major | They got away from the drain by luck | A soldier with a torch had seen rags and hadn't pulled them out. She owns it in 28. An interruption still helps | Partly |
| NWW-MEC-006 | 9, 14, 20, 29 | Major | The rule he breaks in 29, and the middle shape he needs in 14, were never mentioned before | Both are in 9. The thing underneath stirs in 20 | Closed |
| NWW-CON-015 | 1, 9 | Major | A three hour hold was news in 9, and he had held one longer in 1 | Two o'clock to the bell in 1, and he remembers the old man on the ridge | Closed |
| NWW-CON-016 | 9, 10 | Major | Four days to Tolbridge in two and a half. Tracks before the sledges that made them | Three days. The tents went up first | Closed |
| NWW-CON-017 | 23 | Major | Marl got ahead of them with news she couldn't have. Nobody said how they got back over the bridge | The bread cart and the crossroads. The guard on the arch writes down "North" | Closed |
| NWW-CON-018 | 27, 28 | Major | Teck's walk couldn't be done in the time, and it never crossed the river | Four hours, or six with Marl. A sheep bridge | Closed |
| NWW-MEC-007 | 28 | Major | The Orange soldiers ran for three hours each | Fresh pairs at every watch-house | Closed |
| NWW-CON-019 | 30 | Major | Villagers with yellow eyes. Coll agreed with a number that didn't match | Orange. "You've four places over" | Closed |
| NWW-REV-005 | 30, 34 | Major | Nobody ever learned that Rusk had carried the knife to Grayle | He nearly says it at the wall. He says it in the barn, and Coll says that he gave the spy the number | Closed |
| NWW-PAC-004 | 16, 21, 28 | Major | He refused twice with the same reasons, and froze three times in the same words | 16 cut, 21 trimmed, and in 28 the names stay and the legs go | Partly |
| NWW-CHR-005 | 22 | Major | A line of Teck's was missing, and the turn didn't say what it cost | Both added. The cost is Ivo | Closed |
| NWW-CHR-006 | 3, 24, 25 | Minor | The pea, Jem and Ketta's yes weren't clear, and her house didn't feel her shock | Set up in 3, paid in 25 | Closed |
| NWW-CLR-003 | 14, 15, 17 | Minor | The unbolted hatch, a hook that was cancelled, and Rusk never asking Pym about the harbour book | Teck does the hatch. The guard looks in and finds the cat. Rusk's jaw won't work | Closed |
| NWW-CON-020 | 6, 8, 12, 13, 16, 26, 29, 30 | Minor | Small slips: the barley money, the chair, nine days, seven days of snow, the hole in the smock, the shut eye | Corrected | Closed |
| NWW-STY-004 | 3 to 30 | Major | Stiff "that" in speech, "quite", "you could see", too many comparisons, endings on speech | About a hundred lines loosened. 9, 12, 14 and 18 end on an act now | Partly |

### Real, and left for now

| ID | Where | Severity | What it is | Why it is left | Look again |
|---|---|---|---|---|---|
| NWW-STY-005 | All | Major | One homely voice for every comparison, and thumbs feeling along things | About fifteen came out of 14, 18, 26, 28 and 29. The rest needs its own pass, or it will be patchy | Before Arc 1 is locked |
| NWW-CHR-007 | 6, 10, 11, 18, 22 | Major | Nearly everybody who does harm is mild and polite. By the sixth it is a pattern | It is the idea of the book, and Lord Harrow is meant to break it | Arc 4 needs somebody who isn't polite |
| NWW-PAC-005 | 29 | Major | He first goes up in Chapter 29, which is late for a web novel | Moving it would undo the arc. Chapter 1 has the chase and the whistle to hold a reader | Umair can say |
| NWW-MEC-008 | 29 | Major | Going up seems to cost nothing | It does cost: his eyes won't go out in 30, and from 31 he can't keep people out. A reader learns that two chapters later | If real readers complain |
| NWW-CHR-008 | 17 to 25 | Minor | Many strangers help for a moment | Three now risk something for it. The others only give food | With NWW-STY-005 |

### Looked at and rejected

| Claim | Why |
|---|---|
| Cut the second half of the planning in 13 | The pudding, and what it was bought with, is one of the best things in the chapter |
| Take the gloves out of 5, because a sharp reader guesses | They are meant to. It is paid in 99 |
| Carrow and Stennet are the same place under two names | Carrow is the land, and Stennet is one kingdom in it. See 01 |
| 7 cancels the question that ends 6 | It answers it one night later, in front of everybody |

NWW-CLR-001 (nobody has read it cold) is **partly** met for Chapters 1 to 30, and not at all for 31 to 100.

## Third run: all of Book 1, 2026-12-30

Umair sent a second review of the pull request, which asked for an independent check of the final Arc 1, for Arcs 2 and 3 to get the same treatment, and for stricter gates.

| Step | Who | Result |
|---|---|---|
| Arcs 2 and 3 read, three readers an arc: cold, continuity, development | Readers 7 to 12 | 7.5 each time. Two blockers in Arc 2 and three in Arc 3 |
| Fixes in all three arcs | The writer | New versions of most chapters. 75, 76, 78 and 90 written again |
| Every chapter read again, with the old findings tested one by one | Reader 13, Arc 1 | **7.5.** 27 pass, 3 on hold |
| | Reader 14, Arc 2 | **8.2.** 34 pass, 1 on hold |
| | Reader 15, Arc 3 | **8.** 34 pass, 1 on hold. All blockers gone in both arcs |
| Fixes, and each changed chapter read again whole | Readers 16 and 17 | 41 pass, 98 on hold |
| The same again, until nothing had changed since its last reader | Readers 18, 19 and 20 | All pass |
| The whole book against the studio files | Auditors 21 and 22 | 90 corrections to the notes, 14 small contradictions between chapters. All 204 people counted |

They are all Claude, each in a session of its own. See section 8 of [README.md](README.md) for what that is worth. The writer closed none of the rows below. The reader named in the row did.

### Old findings, ruled on by somebody else

| ID | Was | Ruling | By |
|---|---|---|---|
| NWW-CON-014, the drain by luck | Partly | **Closed.** "Rags," said the captain. It is her choice now, and she pays for it in 28 | Reader 13 |
| NWW-CHR-007, every enemy is mild | Open, major | **Closed.** The sergeant in 10, Mason in 18, 20 and 28, and the young soldier in 21 are nasty in different ways | Reader 13 |
| NWW-MEC-008, going up costs nothing | Open, major | **Closed.** Blood in both ears, and two fingers with no feeling, in 30. It is still told quickly | Reader 13 |
| NWW-CHR-008, too many people look the other way | Open, minor. Reader 13 made it a major for the arc | **Minor.** The foreman in 24 now tells the soldiers, and they wreck the forge | Reader 16 |
| NWW-PAC-004, the same refusal | Partly | **Minor.** The names are fixed. The refusal still comes round in 16, 21 and 22 | Reader 13 |
| NWW-PAC-005, the first rise is in 29 | Open, major | **Accepted, minor.** Teck's minutes go up and Rusk's hidden store is planted in 20. He gains nothing he can use before 29 | Reader 13 |
| NWW-STY-004, stiff speech and endings on speech | Partly | **Minor.** More stiff lines were loosened. 11 of the 30 chapters end on speech | Reader 13 |
| NWW-STY-005, one voice for comparisons, and thumbs | Open, major | **Minor.** Thumbs and chins are still too many | Reader 13 |
| NWW-PAC-002, six visits in a row, 45 to 50 | Open, major | **Closed.** "The old sag at 47 to 51 is gone" | Reader 14 |
| NWW-PAC-001, rooms and talk, 73 to 82 | Open, major | **Closed.** "The middle drags: gone." 74 and 75 were joined, and 76 is a new chapter | Reader 15 |
| NWW-STY-002, "you could" and "it was" | Open, major | **Minor.** Listed as a habit of the prose, and no chapter is held for it | Reader 14 |
| NWW-STY-003, chapters that end on speech | Open, major | **Minor.** 44 of 100 now, from 68. 20 of them are in Arc 3 | Counted. Nobody held a chapter for it |
| NWW-CLR-001, nobody has read it cold | Partly | **Still open for a person.** It doesn't stop a lock. It stops publishing | |

### New, fixed, and closed by a reader

| ID | Chapter | Severity | What was wrong | Fix | Closed by |
|---|---|---|---|---|---|
| NWW-CON-021 | 64 | **Blocker** | They let Lord Harrow walk away without a word about the 61 or the knives | "They've got sixty-one of ours." He says why it won't work, and they keep the knives | 14 |
| NWW-CON-022 | 59, 60, 63 | **Blocker** | He beat twelve offstage, four chapters before the scene where twelve matters | "I've never once done twelve." | 14 |
| NWW-REV-006 | 53 | Major | Nobody told Hild that Tansy was alive | He tells her. She reaches for her coat | 14 |
| NWW-CHR-009 | 62 to 65 | Major | The battle cost nobody we know | Cuddy is cut, and Abel Crook of Scarth dies | 14 |
| NWW-PAC-006 | 47, 49 | Major | Nine chapters with nobody to fear | A man with a chain, and a map with a red line | 14 |
| NWW-CON-023 | 65 | Major | Coll's promise to fetch the 61 was forgotten | "It's Monday" | 17 |
| NWW-CON-024 | 89 to 91 | **Blocker** | The ship was to sail the moment anybody was missed, and nobody loaded it | They order it loaded. Mr Bright pulls the linchpins. The guard is doubled | 15 |
| NWW-REV-007 | 75, 82 | **Blocker** | Rusk knew for nine days that the King read the book, and never told Sorrel | He tells her. She had heard it through the door | 15 |
| NWW-REV-008 | 84 | **Blocker** | The King had known the disguise for two weeks and did nothing | He works it out that night, from the darning | 15 |
| NWW-PAC-007 | 75, 76 | Major | Two chapters of plans | Joined into one. The new 76 is the count at nine, and Pol | 15 |
| NWW-CHR-010 | 86, 99 | Major | He turned down freedom for thirty-three people and never told them | "I never asked you." Miss Fennel minds | 15 |
| NWW-CHR-011 | 98 | Major | The slaver sailed off without a question | He asks. They had Ivo down as Seven | 15 |
| NWW-CHR-012 | 100 | Major | He decided to go after Ivo and didn't mention that | "They call him Seven." | 17 |
| NWW-CON-025 | 17, 20, 29 | Major | He could speak and didn't ask. Mason missed the hole he had burnt. The last line of 29 was given away | Each one in a few lines | 16 |
| NWW-CON-026 | 98 | Major | Lennart was offered a plank that had been pulled in. **The writer's fix made this one** | The plank is still down | 18 |
| NWW-MEC-009 | 3, 45, 48 | Minor | Ketta could be sworn and Alder couldn't | "It takes if you're quick" | 19 |
| NWW-CON-027 | 16, 28, 44, 47, 49, 50, 69, 77, 79, 97, 99 | Minor | Small contradictions between chapters | Corrected | 19, 20 |

### Real, and left for now

| ID | Where | Severity | What it is | Look again |
|---|---|---|---|---|
| NWW-STY-006 | Arc 3 | Minor | A kind villain with food, seven times. Fingers opened one at a time, six times | Arc 4 uses neither |
| NWW-CHR-013 | Arc 2 | Minor | The gruff older women love by scolding, in the same words | Only Una Birk says "great long" from now on |
| NWW-CHR-014 | 89, 90, 93, 96 | Minor | Lord Harrow still helps four times | Arc 4 has no enemy who helps |
| NWW-PAC-008 | 88 | Minor | The villages think that he has sold them, for about two pages | If readers say it is cheap |
| NWW-CON-028 | 14, 17 | Minor | The guard who sings has been relieved, and sings | The next time either chapter is opened |
| NWW-CON-029 | 74, 85 | Minor | The cutters sleep in the town, and are fetched in their nightshirts to a kitchen on the hill | The same |
| NWW-MEC-010 | 14 to 17 | Minor | He holds the hardest shape for almost three hours when he is already tired | The same |
| NWW-REV-009 | After 92 | Opportunity | Nobody has said if the packs swore again after the Breath | Arc 4, in its first five chapters |

The other minors are in [signoffs.json](signoffs.json), beside the chapter they belong to.

## Fourth run: a third review, a cold read and a handoff, 2026-12-30

Umair sent a review of the pull request that put Book 1 on hold. While its points were being dealt with, he posted a handoff there: mend the review system first, keep `11-REVISION/` byte for byte, and bring any change to the prose as a proposal.

| Step | Who | Result |
|---|---|---|
| Chapters 1 to 30 read cold, in the exact text that is locked | Readers 23 and 24 | **8.5 and 8.5.** Neither would have stopped. Both saw some project notes in their session, and set them aside. Six serious notes, below |
| The 31 rows that the writer had ruled on alone (28 Closed, 3 Partly) | Reader 26 | 27 hold. Three are still partly there. **One was false: NWW-STY-001** |
| Corrections to 90 chapters | The writer | Written before the handoff came. **Not in the book.** They are in [PROPOSED-REVISION](../PROPOSED-REVISION/README.md) |
| Those corrections read | Readers 25 and 27 to 32 | Each file passed in its exact words. Arc 2 whole: 8. Arc 3 whole: 8.3 |
| The scripts and the notes | Auditor 33 | Fooled the first version of the new gate in four ways, and found about twenty mistakes in the notes |
| The rebuilt scripts and the notes | Auditor 34 | Seven of the ten system and notes findings are fixed. Fooled the gate again: a report only had to exist, a wrongly typed scope stopped nothing, and a later "no" didn't count. All of that is refused now |
| Those last repairs | Auditor 35 | Found eight more ways past it, most of them odd records. The twelve corrections to the notes hold |
| The same again | Auditor 36 | Found five more. The gate now stops at any record that isn't filled in exactly as agreed, so an odd one can't be passed over. **The writer ran the auditors' own break tests again, and nobody else has looked at this last repair** |

### Where the current text stands

**Everything is held.** Three serious findings touch the whole book, two touch Arc 1, and six touch a few chapters each. The list is in [11-FINDINGS-REGISTER.md](11-FINDINGS-REGISTER.md), and it is made from [findings.json](findings.json), which is the authority.

### Rulings that were taken back

The third run closed findings or made them smaller. That takes an independent reader who says so. Five of those had nothing like that behind them, only "partly" or a count, so they are serious again.

| ID | Third run | Now | Why |
|---|---|---|---|
| NWW-STY-001 | Closed by the writer | **Major**, a fix is proposed | Reader 26 counted about 75 places |
| NWW-STY-002 | Minor, "by Reader 14" | **Major** | Reader 14 lists it as a habit and gives no severity |
| NWW-STY-003 | Minor, "counted" | **Major**, partly fixed | Nobody ruled on it |
| NWW-STY-005 | Minor, "by Reader 13" | **Major**, partly fixed | Reader 13 wrote "partly" |
| NWW-PAC-005 | Minor, "by Reader 13" | **Major**, for Umair to accept or not | The same. He approved the arc, and a late first rise isn't a fault in itself |
| NWW-PAC-002 | Closed, by Reader 14 | **Major**, partly fixed | Reader 14 says that the sag is gone, and in the table, that 45 to 50 "repeat one shape", partly. One of those had been left out |
| NWW-CHR-008 | Minor, by Reader 16 | **Major** again, a fix is proposed | Reader 23 found it cold, and the newer reader holds |
| NWW-CON-004 | Closed by the writer | Minor, accepted | Reader 26: partly. A fortnight in the hold for 22 miles of water |
| NWW-CON-014 | Closed | Holds | Reader 26 agrees with Reader 13 |

### New findings about the book

| ID | Chapter | Severity | What is wrong in the current text | State |
|---|---|---|---|---|
| NWW-CON-032 | 13 | Major | The break-in isn't needed. Pym has offered him a bed beside the books | Fix proposed |
| NWW-CON-033 | 16 | Major | The next raid happens to be on the back of the page he is tearing out | Fix proposed |
| NWW-CLR-004 | 28 | Major | Twice in the fight you can't tell who "he" is | Fix proposed |
| NWW-STY-007 | 19 to 30 | Major | "He'd got" and "had got" take over the narration | Fix proposed, about half |
| NWW-CHR-019 | All | Minor | Too many people in the hills talk alike | Accepted for now, for Arc 4 |

### Findings about the review system

| ID | Severity | What was wrong | What was done |
|---|---|---|---|
| NWW-PKG-001 | **Blocker** | The gate never read the findings | It reads the register and stops if it is missing, if an ID is in it twice, if this file and the register name different IDs, if a field or the evidence is missing, or if a serious finding is unsettled anywhere it applies. To settle one, the reader's own report has to say that it is gone, in words that the register quotes |
| NWW-PKG-002 | **Blocker** | `check_book.py --write` wrote into `11-REVISION/` | The checker only reads. `build_book.py` writes elsewhere, and compares every protected file before and after. `protected.sha256` holds their hashes |
| NWW-PKG-003 | Major | "0 problems" sounded like the whole contract | [README.md](README.md), section 3, lists what no script checks |
| NWW-PKG-004 | Major | Two names were taken for two sessions | An alias of the writer's session is refused, and the reader's report has to agree. No session IDs were kept, so the gate prints "independence unverified". None were made up |
| NWW-PKG-005 | Major | Three kinds of yes had one name | Mechanical pass, AI editorial pass, outside acceptance and author's approval are four lines with four kinds of evidence |
| NWW-PKG-006 | Major | The notes ask for four kinds of review, a read of the whole arc and a state update, and the gate asked for none of them | [arc-reviews.json](arc-reviews.json) says what there is. Arc 1 has no character review or development report that anybody can open, and it was locked all the same |

### Findings about the plan

| ID | Severity | What was wrong | State |
|---|---|---|---|
| NWW-MEC-011 | **Blocker** for Arc 6 | The One Howl has no rules | A proposal: [01](01-WORLD-MECHANICS.md), section 13 |
| NWW-MEC-012 | Major for Arc 7 | Two empires without a name | A proposal: [04B](04B-THE-OTHER-EMPIRES.md) |
| NWW-CON-030 | Minor | No weekday to count from, and no word on how long the year is | Fixed: [01B](01B-TIME-TRAVEL-MONEY.md) |
| NWW-REV-010 | Major | The clue table had SET-23 twice, letters nobody explained and empty cells | Fixed: [05](05-REVELATION-MATRIX.md), with a list of IDs that have changed |
| NWW-CON-031 | Major | 175 nameless rows of the ledger looked like people whom somebody had checked | Fixed: each row in [08B](08B-LEDGER-OF-THE-204.md) is named, seen or counted. No names were made up |
| NWW-MEC-013 | Minor | "At 81" read like a chapter. It is Pell's age (64) | Fixed: [01](01-WORLD-MECHANICS.md) |
| NWW-CHR-015 | Major for Arc 4 | Rusk's planned turning points test one thing | A proposal: [10](10-DEVELOPMENT-AND-POWER.md), section 4 |
| NWW-CHR-016 | Major for Arc 4 | Sorrel is never given power | A proposal: the same, section 6 |
| NWW-CHR-017 | Major for Arc 4 | Una Birk has nothing at stake | A proposal: the same, section 5 |
| NWW-CHR-018 | Major for Arc 4 | Odran is only somebody who is waiting to lose the argument | A proposal: [04](04-ANTAGONISTS-AND-FACTIONS.md), under Odran |

What each old editorial finding looks like in the current text, and what could be done about it, is in [15-EDITORIAL-REMEDIES.md](15-EDITORIAL-REMEDIES.md).

## Fifth run: the corrections go in, 2026-12-31

Umair said "Put them in". The 90 files went into `11-REVISION/` byte for byte, and two new readers read the book as it is now.

| Step | Who | Result |
|---|---|---|
| Chapters 1 to 30, whole and in order, with nothing but the contract beside them | Reader 37 | **8 of 10.** All 30 pass. Closest to stopping in the middle of 16 |
| 26 chapters of 31 to 100 whole, and all 100 searched for habits | Reader 38 | All 26 pass |

| ID | Was | Now | Ruling |
|---|---|---|---|
| NWW-CON-032, NWW-CON-033, NWW-CLR-004, NWW-STY-007, NWW-CHR-008 | Major | **Closed** | Reader 37: gone |
| NWW-STY-001 | Major | Minor, partly fixed | Reader 38: 28 short ones left, none in a big scene. **The contract still says never** |
| NWW-STY-002 | Major | Minor, confirmed | Reader 38: a habit, and it doesn't stop a reader |
| NWW-STY-003 | Major | Minor, partly fixed | Reader 38: 64 last paragraphs have speech in them, 18 in a row from 77. Nearly all of them turn the story. Our own count of 42 takes only chapters whose last words are spoken |
| NWW-PAC-002 | Major | Minor, partly fixed | Reader 38: 45, 46 and 50 still win people over in one way |
| NWW-STY-005 | Major | Minor, partly fixed | Reader 37: thumbs only crowd 15 now. The comparisons still come from one kitchen |
| NWW-PAC-005 | Major | **Major. For Umair** | Nobody has ruled on it. He approved the arc |

**New, and all of it minor:** NWW-CON-034 (seven slips in Arc 1), NWW-CHR-020 (four people help by not looking), NWW-CLR-005 (slips out of Rusk's head, and two unclear words) and NWW-STY-008 (the leaf is read too many times). Nothing has been done about them, because Umair's yes was for the 90.

## Sixth run: named feelings and small slips, 2026-12-31

Umair kept the first rise in Chapter 29, so **no serious finding is open in the text of Book 1.** Then 41 chapters got a new version, for the 28 named feelings and the small slips from the fifth run.

| Step | Who | Result |
|---|---|---|
| 35 chapters | Reader 39 | 33 passed. **Two mistakes of the writer's:** Ketta gave away in 3 where she had been written down, which she only tells in 7, and Ansel had boots on in 4 while he was a wolf. Both are gone |
| 16 of them mended | Reader 40 | All pass. A few more feelings found in chapters that hadn't been changed |
| 15 chapters | Reader 41 | All pass |

| ID | Now | Ruling |
|---|---|---|
| NWW-PAC-005 | **Accepted by Umair:** "Keep it in Chapter 29" | His |
| NWW-STY-001 | Minor, partly fixed | Reader 41: the plain words are gone in all 100. Five turns of phrase still name a feeling (9, 12, 18, 56, 96) |
| NWW-CON-034 | Closed | Reader 40 |
| NWW-CLR-005 | Closed | Reader 41 |
| NWW-CHR-020 | Minor, partly fixed | Reader 39: Ketta's decision is told in order. The four helpers are still alike |
| NWW-STY-008 | Minor, open | Nothing done |

## Seventh run: Umair tries to read it, 2027-01-01

Umair posted an outside review of all 100 chapters, made with Grok (C+ overall), and then wrote: "I am unable to read even 10 lines of this that's why I had it reviewed". Every score in this file came from an AI that was told to read to the end. This one came from the person the book is for.

| ID | Severity | What | Now |
|---|---|---|---|
| NWW-CLR-006 | **Blocker** | The first page doesn't tell a reader who is in danger, from what, or why it matters, and the old British voice goes on through the book | Confirmed by Umair. The fresh first page in [NEW-VOICE](../NEW-VOICE/README.md) works for Umair ("Yes, keep going"). The book still has the old voice, so this stays open |
| NWW-STY-001 | Minor | Named feelings in the narration | Accepted. Umair loosened the rule, and five turns of phrase are no longer a fault |

The full check of the Grok review is paused, because most of it is about prose that may be replaced. What was already counted in the current text, in case it is needed:

- **True:** Chapters 1 and 65 are both called "The Box". "Had got" or "'d got" comes 278 times in 89 chapters, "you could see" 90 times in 60, and "got as far as" 35 times in 32. 79 chapters end on a sentence of 8 words or fewer, and 42 end on spoken words.
- **Smaller than it looks:** 64 in 100 of all the sentences in the book are that short, so the endings mostly follow the style of the whole book.
- **Counted higher than here:** hands, fingers and fists come 1,046 times. The review says 1,240, and it doesn't say which words it counted.
- **Not checked yet:** the cuts it wants, the voices, the climax in 95, and the clues.

## How to add one

ID, chapter, severity, the words from the text, why a reader would mind, and what you would do about it in one line. Never edit somebody else's finding. Add a line under it. The register comes first: put it in [findings.json](findings.json) with every field, then tell the story here, then run `tools/build_book.py`.
