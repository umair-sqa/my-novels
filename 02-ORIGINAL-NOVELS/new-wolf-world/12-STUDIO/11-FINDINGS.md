# Findings, Book 1

First run, 2026-12-30. The states are explained in [README.md](README.md), section 4.

**How it was done.** One Claude did every pass in turn. About fifty chapters were read again in full, and all hundred were searched. That isn't an independent review, and it says so in NWW-CLR-001. The fixes are in new second versions of 37 chapters. No first version was edited.

**How a fix is proved.** `tools/proofs.json` holds the old words and the new ones for every change. `tools/check_book.py` opens the current chapters and fails if an old line is still there or a new one is missing. It passes. The same Claude fixed these and ran the check, so "Closed" here means that the new text was opened and searched, and not that a second reviewer agreed.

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

## How to add one

ID, chapter, severity, the words from the text, why a reader would mind, and what you would do about it in one line. Never edit somebody else's finding. Add a line under it.
