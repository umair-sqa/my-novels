# Uchiha Sovereign, chapters 201 to 300: fix notes for ChatGPT

> **DONE, December 24, 2026. Do not apply these again.** Claude has put all of Part 1, and writing jobs W-01 to W-06 into the chapters. W-07 (Homura meets Hotaru) waits for Umair. The new rules are D-98 to D-102 in `DECISIONS.md`. The list below is kept as a record; some lines were reworded after pasting.

*Written by Claude, December 24, 2026. The reasons are in `CH201-300-REVIEW-REPORT-v0.1.md`. You can do Part 1 without reading it. Read it before Part 2.*

## Start here

1. **Nothing in chapters 201 to 300 has been fixed yet.** The review and these notes are the only new files.
2. **Work on branch `claude/uchiha-ch1-100-fixes`, PR #62.** `main` does not have the fixes to chapters 1 to 200 yet, so a branch from `main` would be out of date.
3. **Do Part 1 first.** It is find and replace. Then do Part 2, which needs real writing. Leave Part 3 to Umair.
4. **Name yourself in every commit**, for example `[ChatGPT] Uchiha Sovereign: fix 226 to 229`. Umair wants to see who changed what. One commit per group of chapters is easiest to check.
5. **Do not merge the PR.** That is Umair's call.

## The book in ten lines

- The land is Kōgetsu. Sasuke and Naruto keep it. The Dawn Council meets there from July, year twelve.
- The Count branded people and wrote them in ledgers. Okabe and Kirie beat him with a register of their own.
- Haruka is mother to Akane, Ren and Hotaru. She is blind. She was held **eleven years** at the Count's Well and came to the land on **2 September, year three**.
- "The will" is Black Zetsu. It wants a hand of Kaguya's blood on the lock stone at the exact breath.
- Kaito and Daichi are both of that blood. Daichi's mother was Sayo.
- Haruka went down the long-house well on **30 March, year twelve**. She died on **26 June**.
- Kaguya's war is 3 to 7 July, year twelve. **41,207 came back. 312 did not.** Chapter 574 uses those 312, so never change that number.
- Sasuke has **no long jump and no gates** before Arc 18 (D-89). He can swap with something in sight, and he can step into Kamui and out again at the same place.
- Taking a brand off at the hand makes you forget someone you love (D-93). Sasuke cuts the thread in the middle, so nobody is lost.
- Kenzō is a grown man, a guardsman dismissed from Iron (D-88). He was never a boy in this book.

## House style, or the chapter fails

- At least 2,000 words. No paragraph over 70 words.
- No em dashes and no en dashes anywhere. US spelling.
- No "rather than", "instead of", "None of", "Nothing about". No "It's not X. It's Y", no "X, not Y", no "No X. No Y."
- At most four of these in a chapter, counted together: "as if", "as though", "like a", "like an".
- "Did not" and "didn't" together: at most 3.5 per 1,000 words. "The way": at most 0.6. "Looked at": at most 1.2.
- No run of seven words that already appears in another chapter.
- Short paragraphs, plain words, close third person. Show a feeling through what a person does.
- `check.py` tests all this. It needs Claude's skill files, so it will probably not run for you. Check by hand, and list the chapters you changed so Claude can run it.
- Do not renumber chapters (D-91). Do not touch `07-CHAPTERS/` or `10-ARCHIVE/`.

## What was tested

Claude put every Part 1 fix into a scratch copy, and all 48 changed chapters passed `check.py`. That test covers style, length and repeated wording. It cannot tell you whether the scene reads well. **Read each changed scene once from start to end.** If a replacement line sounds wrong in place, make it better and keep the fact.


## Part 1. Ready-made fixes, by chapter

128 fixes in 48 chapters. Each FIND text appears exactly once in its chapter at commit `638875b`. Work from the top of a chapter to the bottom. If a FIND text is missing or appears twice, stop and read the scene; do not guess.

| Tag | Finding |
|---|---|
| F-01 | P-01, the false count |
| F-02 | P-02, no gate, they walk |
| F-03 | P-03, Daichi is known |
| F-04 | P-04, the wrong lid |
| F-05 | P-05, why no Susanoo |
| F-06 | P-06, Kakashi's own mark |
| F-07 | P-07, the numbers |
| F-08 | P-08, Minato and Nanami |
| F-09 | P-09, Haruka's days |
| F-10 | B-01, the brand rule |
| F-11 | C-01, Haruka's life |
| F-12 | C-02, Kenzō is a man |
| F-13 | C-03, people |
| F-14 | C-05, four gray fingertips |
| F-15 | C-06, small slips |
| F-16 | typos |
| F-17 | R-01, the number 312 |
| F-18 | R-02, the power speech |

### Chapter 101

`arc08-holding-the-stone/chapter_101.md`

**1. F-10**

FIND
```text
The rest is a smell I still get when iron heats in the jar rooms of my sleep."
```
REPLACE
```text
The rest is a smell I still get when iron heats in the jar rooms of my sleep. There is somebody in there with me, holding the door. I have never once seen who."
```

### Chapter 124

`arc09-the-well/chapter_124.md`

**2. F-10**

FIND
```text
"Your face is loud," she said, and for a breath she sounded like the girl from the crab boats again.
```
REPLACE
```text
"Your face is loud," she said, and for a breath she sounded like the girl from the crab boats again.

Then she frowned at the snow. "Somebody taught me to gut crab. Before you. I can see the knife." She turned the ruined hand over. "I can see two hands. I've lost who was on the end of them."

Toma started to answer. He thought better of it, and pulled the blanket up round her.
```

### Chapter 212

`arc15-the-bone-clan/chapter_212.md`

**3. F-12**

FIND
```text
and they had been that way since before Kenzō was born, and they gave nothing back.
```
REPLACE
```text
and they gave nothing back.
```

### Chapter 213

`arc15-the-bone-clan/chapter_213.md`

**4. F-15**

FIND
```text
"After that he gave up the husk, and he walked away, and he went quiet.
```
REPLACE
```text
"After that he carried what was left of it up a mountain, and sat down on it, and went quiet.
```

### Chapter 215

`arc15-the-bone-clan/chapter_215.md`

**5. F-13**

FIND
```text
One, a thin boy called Shun who had come to the Reds that winter, had frozen
```
REPLACE
```text
One was Shun. She had tied his boots for him the first winter, when he was small enough to sleep on her feet, and now he had frozen
```

**6. F-13**

FIND
```text
against the cold iron and wouldn't move for a long time.
```
REPLACE
```text
against the cold iron and wouldn't move.
```

### Chapter 219

`arc15-the-bone-clan/chapter_219.md`

**7. F-02**

FIND
```text
lightning and armor and gates between worlds, and none
```
REPLACE
```text
lightning and armor, and none
```

### Chapter 220

`arc15-the-bone-clan/chapter_220.md`

**8. F-11**

FIND
```text
Twenty years in the deep shaft of the Count's Well. Freed year one.
```
REPLACE
```text
Eleven years in the deep shaft of the Count's Well. Freed year three.
```

### Chapter 221

`arc16-the-moon-breaks/chapter_221.md`

**9. F-12**

FIND
```text
though his voice cracked a little on the first word, and he did not clear his throat.
```
REPLACE
```text
in the voice he had once used to call the watch at this same gate.
```

### Chapter 222

`arc16-the-moon-breaks/chapter_222.md`

**10. F-02**

FIND
```text
Kurotsuchi had come back with them through the gate last night, she and her eight, and they sat
```
REPLACE
```text
Minato had brought everyone down from Iron in the night, two at a time, to the mark he kept on the granary beam, and he was asleep under it now with his hat over his face.

Kurotsuchi had come in the first trips, she and her eight, and they sat
```

**11. F-02**

FIND
```text
Kurogane had brought twenty of his forty through first and was drilling them
```
REPLACE
```text
Kurogane had twenty of his forty here, all that Minato could carry before he fell over, and was drilling them
```

**12. F-03**

FIND
```text
"He's usually right."

Nobody answered that.
```
REPLACE
```text
"He's usually right."

"Then it's Daichi," said Akane.

She had not turned round from her lines.

"His mother was Sayo," she said. "Same as the word my mother said at you. I said it out loud in the clinic this winter, and Sakura has known it for years, and nobody has put the two together because nobody wanted to."

Kakashi was quiet for a breath.

"Two doors," he said. "I can count to two."
```

### Chapter 223

`arc16-the-moon-breaks/chapter_223.md`

**13. F-02**

FIND
```text
the column gone north since morning;
```
REPLACE
```text
the column a day gone up the north road;
```

**14. F-02**

FIND
```text
The column's lamps were half a day north by now, deep under road nine in the dark, and the moon
```
REPLACE
```text
The column would be at the shaft by now, asleep in the pines, a day and a half up the north road, and the moon
```

**15. F-02**

FIND
```text
"The column went yesterday."
```
REPLACE
```text
"The column left two days ago."
```

**16. F-02**

FIND
```text
I can run road nine in two days if I don't sleep."
```
REPLACE
```text
I can be at the shaft in a day and a night, without sleeping."
```

**17. F-03**

FIND
```text
"Somebody else can."

Kakashi let the silence sit for a while. Down the lane, a shutter creaked in the small wind. The long-house doors were dark and shut.
```
REPLACE
```text
"Somebody else can."

"There are two of you," said Kakashi. "You and Kaito. You know that. Akane said it at the gate."

"I know it." Daichi's voice had dropped. "I sleep one wall away from Yuzu. If it comes up out of the floor for me, it comes up beside her."

Kakashi let the silence sit for a while. Down the lane, a shutter creaked in the small wind. The long-house doors were dark and shut.
```

**18. F-03**

FIND
```text
and turned, and went down the step and away up the north lane toward his family's house with his pack still on his back.

Kakashi stood on the step until the lane was empty and the last sound of his feet had gone.

Then he closed the door, and sat down by the window again, and watched the long-house.
```
REPLACE
```text
and turned, and went down the step.

Kakashi walked him home. He saw the door shut and the lamp go out, and he woke two of Masu's forge boys and put them on the front step with cuffs on both wrists. It was what he had. Every good hand he could have asked for was at Kōzan.

Then he went back and sat down by the window again, and watched the long-house.
```

**19. F-03**

FIND
```text
"His bed," she said.
```
REPLACE
```text
"The back window," she said. "His bed,"
```

### Chapter 224

`arc16-the-moon-breaks/chapter_224.md`

**20. F-02**

FIND
```text
*22 to 24 June, year twelve.
```
REPLACE
```text
*21 to 25 June, year twelve.
```

**21. F-02**

FIND
```text
The gate opened on the morning of the twenty-second in a stand of pines above the Kōzan workings, and the whole column walked out of the land and into mountain air in fifteen steps.

Naruto went through last, after the mules. He liked going last through Sasuke's gates. You got to see everybody's face on the other side.

Kurotsuchi's tunnelers came out grinning and stamping, the way Stone people always did when they smelled rock.

The Rain's three came out quiet and blinked at the sky. Kurogane's twenty came out in step. The Reds came out in their two lines, and the youngest of them, a skinny girl called Nanami, turned round on the far side to stare at the hole in the air closing behind her with her mouth open, until Akane said her name.

Sasuke came out ahead of Naruto, with one hand on the edge of the gate, and stood very still for a breath when it closed.

"Good?" Naruto said.

"Good."

Naruto could feel the chakra draining out of him in a steady pull. It came back. It always came back. He didn't say anything about it.
```
REPLACE
```text
It was a day and a half to Kōzan, and they walked it.

Naruto went last, after the mules. He liked going last. You got to see everybody's backs, and a back told you early who was going to need carrying.

Kurotsuchi's tunnelers went grinning and stamping, louder with every mile, the way Stone people always did when they smelled rock.

The Rain's three walked quiet and watched the sky. Kurogane's twenty walked in step. The Reds kept their two lines, and at the last bend in the valley the youngest of them turned round to stare at the smoke of the land, very small and flat behind them, until Akane said her name.

Kurama complained about the dust for eleven miles and then slept for nine, which was the best part of the walk.

They slept in a stand of pines above the workings on the night of the twenty-second. At first light Sasuke was already up, one hand on a mule's strap. He had walked the whole road holding it.

"Good?" Naruto said.

"Good."

Naruto didn't say anything about the strap.
```

**22. F-02**

FIND
```text
By evening on the twenty-third they were past it,
```
REPLACE
```text
By evening on the twenty-fourth they were past it,
```

**23. F-02**

FIND
```text
Early on the twenty-fourth, a runner caught them.
```
REPLACE
```text
Early on the twenty-fifth, a runner caught them.
```

**24. F-02**

FIND
```text
"Sent me yesterday at dawn... ran the north road...
```
REPLACE
```text
"Sent me two days back, at dawn... ran the north road...
```

**25. F-03**

FIND
```text
"Daichi," said Akane. She had come up behind them. "From the first drill line?"

"He wanted to come," said Naruto. "Kakashi said no."
```
REPLACE
```text
"Daichi," said Akane. She had come up behind them. "The other one."

"He wanted to come," said Naruto. "Kakashi said no."
```

**26. F-02**

FIND
```text
he'd have reached the shaft last night."
```
REPLACE
```text
he'd have reached the shaft the night before last."
```

### Chapter 225

`arc16-the-moon-breaks/chapter_225.md`

**27. F-03**

FIND
```text
Nobody had said that. Haruka hadn't, or Okabe. Masu, fitting the test cuff on him in January, had held his wrist in her rough fingers for a long time without speaking, and then said nothing either.

After March, everyone watched Kaito, and put guards on Kaito's door. Daichi stood his watch at the north gate every night, spear on his shoulder, and waited for someone to turn round and say *and you*.

Nobody turned round.
```
REPLACE
```text
Haruka had never said that part. She had gone down the well with it. Masu, fitting the test cuff on him in January, had held his wrist in her rough fingers for a long time without speaking, and then said nothing either.

After March, everyone watched Kaito, and put guards on Kaito's door. Daichi stood his watch at the north gate every night, spear on his shoulder, and waited for someone to turn round and say *and you*.

Akane had said it, in the end, at the gate, with her back to them.
```

**28. F-03**

FIND
```text
If it was true, then he was the one nobody was watching. The gap in the fence. The door with no lock. And the safest place for a door with no lock was right next to
```
REPLACE
```text
If it was true, then he was a door, and the door was one thin wall away from his sister. Two forge boys on the step would not hold it. The safest place for a door like that was right next to
```

**29. F-15**

FIND
```text
come up out of the well water and the rain barrels and the drains, white and wet and grasping, and he had held
```
REPLACE
```text
come up out of the well water and the rain barrels and the drains, black and wet and grasping, and he had held
```

**30. F-15**

FIND
```text
and then to the elbow, white and smooth and boneless-looking, and grabbed
```
REPLACE
```text
and then to the elbow, smooth and boneless-looking. The ones in March had been black. This one was white, and faster.

It grabbed
```

### Chapter 226

`arc16-the-moon-breaks/chapter_226.md`

**31. F-02**

FIND
```text
though nobody had seen the sky in three days;
```
REPLACE
```text
though nobody had seen the sky in two days;
```

**32. F-04**

FIND
```text
Her mother had drawn that pattern on the long-house wall in charcoal, in March, a week before she went down, with her blind eyes closed and her fingers walking over the plaster, so that the Reds would know it when they saw it.

*Eleven plates,* Haruka had said.
```
REPLACE
```text
Her mother had drawn that pattern on the long-house wall in charcoal, in March, with her blind eyes closed and her fingers walking over the plaster. It was the lid of the deep shaft at the Count's Well, where they had kept her. She had never heard of this one.

*He had one mason and one idea,* Haruka had said. *If you ever meet a lid of his, it will be this. Eleven plates.*
```

**33. F-02**

FIND
```text
had caught them up at the second fall, two days back, and
```
REPLACE
```text
had caught them up at the second fall, the day before, and
```

**34. F-04**

FIND
```text
There's water at the bottom, Mother said, and something
```
REPLACE
```text
There's water at the bottom, Hotaru says, and something
```

**35. F-04**

FIND
```text
*Because the shaft was built for threes.
```
REPLACE
```text
*Because his shafts were built for threes.
```

**36. F-04**

FIND
```text
The breath would come at the deepest part of the night, Haruka had said in March, when
```
REPLACE
```text
The breath would come at the deepest part of the night, the monk had said at Iron, when
```

### Chapter 227

`arc16-the-moon-breaks/chapter_227.md`

**37. F-09**

FIND
```text
She had learned that in the Count's deep shaft, twenty years ago, without knowing she was learning anything. She had learned it again down here, properly, in the eighty-one days since she came down road nine with the will's hand on her shoulder.
```
REPLACE
```text
She had learned that in the Count's deep shaft, across eleven years, without knowing she was learning anything. She had learned it again down here, properly, in the month since the will had brought her off the ladder.
```

**38. F-09**

FIND
```text
It had not done that in eighty-one days.
```
REPLACE
```text
It had not done that in eighty-seven days.
```

**39. F-09**

FIND
```text
"In the Count's Well. Twelve years ago, a little before the land took it.
```
REPLACE
```text
"In the Count's Well. Twelve years ago, the last winter before the land.
```

**40. F-03**

FIND
```text
"They put all their guards round the branch. They forgot the root was walking about on its own."

"They forgot nothing," said Haruka. "Nobody told them."

"You could have."

"Yes."
```
REPLACE
```text
"They had guards for the branch. The root climbed out of a window."

"To keep you off his sister," said Haruka.

"You knew what he was. In March. You let them watch the wrong boy."

"Yes."
```

**41. F-03**

FIND
```text
"Why didn't you?"

"Because the boy has a sister," said Haruka, "and I wanted
```
REPLACE
```text
"Why?"

"Because the boy has a sister," said Haruka, "and I wanted
```

**42. F-09**

FIND
```text
I was one for twenty years."
```
REPLACE
```text
I was one for eleven years."
```

**43. F-09**

FIND
```text
You've counted it for twenty years.
```
REPLACE
```text
You've counted it for eleven years.
```

**44. F-09**

FIND
```text
The monk had said it, on the land, in May, and Hotaru had sent it down the thread to her, bead by bead. A hundred years shut,
```
REPLACE
```text
The stone had told her that itself. Every time the will had laid some poor drowned hand on it to try, the clicks had drawn a little further apart. A hundred years shut,
```

**45. F-09**

FIND
```text
on her first night, with her fingers, and spent eighty-one days working out what it was.
```
REPLACE
```text
on her first night in this room, with her fingers, and spent a month working out what it was.
```

**46. F-09**

FIND
```text
As it had waited, every night, for eighty-one nights. As the Count had waited, before it, for twenty years.
```
REPLACE
```text
As it had waited, every night, for eighty-seven nights. As the Count had waited, before it, for eleven years.
```

**47. F-01**

FIND
```text
"Count with me," she said to him, very low.

Then she lifted her face,
```
REPLACE
```text
"Count with me," she said to him, very low.

Seventy-seven clicks left. She had it as plainly as her own pulse. A hand laid down three counts late would find a dead stone, and the thing beside her would have nothing for a month but a lock that liked it less.

Then she lifted her face,
```

**48. F-01**

FIND
```text
And she said the number aloud, clearly, upward into the dark, where her daughter was.
```
REPLACE
```text
And she said a number aloud, clearly, upward into the dark, where her daughter was, and where the will could hear it.
```

### Chapter 228

`arc16-the-moon-breaks/chapter_228.md`

**49. F-01**

FIND
```text
"Three."

Daichi's palm touched the stone.
```
REPLACE
```text
"Three."

The will gave up waiting. It was coming off the boy a finger at a time, and it would not have him in three counts, and it knew it. It slammed his hand down.

Daichi's palm touched the stone.
```

**50. F-01**

FIND
```text
"Two."

Sasuke cut.
```
REPLACE
```text
Haruka did not say two.

Sasuke cut.
```

**51. F-01**

FIND
```text
The hand stayed on the stone.

"One."

For a moment, nothing. The room was very quiet. The stone glowed white with the hand on it. Haruka had stopped counting.
```
REPLACE
```text
The hand stayed on the stone.

For a moment, nothing. The room was very quiet. The stone glowed white with the hand on it. Haruka's mouth was open, and no number came out of it. She had the face of a clerk who has added a column right and found the money gone.
```

### Chapter 229

`arc16-the-moon-breaks/chapter_229.md`

**52. F-09**

FIND
```text
"Eighty-one." Haruka's hand stayed on the rail. "I have counted this stone for twenty years.
```
REPLACE
```text
"Eighty-seven." Haruka's hand stayed on the rail. "I counted for the Count for eleven years.
```

**53. F-01**

FIND
```text
"Your hands are cold," Haruka said.
```
REPLACE
```text
"I gave it the wrong number," Haruka said, too low for anyone else. "Three too many. It would have put him on a dead stone and lost its month."

Akane thought about it. She thought about who had shouted for Naruto.

"We pulled it off him," she said. "It went early."

"Yes. And he has the rest of his arm." Her mother's thumb moved once across her knuckles. "I'd not trade back."

The stone breathed under them.

"Your hands are cold," Haruka said.
```

### Chapter 230

`arc16-the-moon-breaks/chapter_230.md`

**54. F-17**

FIND
```text
There were three hundred and twelve people on
```
REPLACE
```text
There were two hundred and seventy people on
```

**55. F-10**

FIND
```text
They had come out of the Well and the shafts and the Count's work camps in year one, and the land had given them houses and a lane, and Masu
```
REPLACE
```text
They had come out of the Well and the shafts and the Count's work camps in year three, and the land had given them houses and a lane. Sasuke had offered every one of them the cut. They had seen what forty in one morning did to his eyes, and they had said next year, and gone on saying it.

So Masu
```

**56. F-10**

FIND
```text
had made cuffs for every one of them she could.
```
REPLACE
```text
had made them cuffs, as many as she could.
```

**57. F-17**

FIND
```text
She could not make three hundred and twelve cuffs
```
REPLACE
```text
She could not make two hundred and seventy cuffs
```

### Chapter 231

`arc16-the-moon-breaks/chapter_231.md`

**58. F-02**

FIND
```text
The sound reached Okabe first. A crack in the air over the drill yard, like a sheet pulled tight and torn, and then voices, a great many of them at once, and someone shouting for Sakura.
```
REPLACE
```text
The sound reached Okabe first. Feet on the north road, hundreds of them, all coming down together, and then voices, and someone shouting for Sakura.
```

**59. F-02**

FIND
```text
Sasuke's gate stood open in the center of the drill yard, a ragged dark oval with the pines of Kōzan behind it and pale slag gravel on the ground there. People were coming through it in a slow line.
```
REPLACE
```text
They came in at a run. Naruto had made a hundred of himself at Kōzan, and the clones had carried the column down the north road on their backs, through a night and a day without stopping. They were thin gold at the edges now. They came into the drill yard in a long line and set people down on their feet.
```

**60. F-02**

FIND
```text
They came through in a tight knot with Akane at the front, and between them they carried a litter
```
REPLACE
```text
No clone was carrying them. They had run it themselves, in a tight knot with Akane at the front, and between them they carried a litter
```

**61. F-02**

FIND
```text
Naruto came through after the Reds with Daichi in his arms.
```
REPLACE
```text
Naruto came after the Reds with Daichi in his arms.
```

**62. F-13**

FIND
```text
with Yuzu on his hip, and he got
```
REPLACE
```text
with Yuzu running at his elbow, and he got
```

**63. F-13**

FIND
```text
Yuzu slid down out of his arms. She stood in the dust
```
REPLACE
```text
Yuzu stopped with him. She stood in the dust
```

**64. F-02**

FIND
```text
He stepped through and let the gate close behind him with a sound like a door shutting in another room. Sakura
```
REPLACE
```text
He walked in off the road on his own feet, and behind him the last of the clones went out, one after another, lamps down a lane. Sakura
```

**65. F-17**

FIND
```text
Three hundred and twelve of ours at the fence."
```
REPLACE
```text
Two hundred and seventy of ours at the fence."
```

### Chapter 232

`arc16-the-moon-breaks/chapter_232.md`

**66. F-15**

FIND
```text
He was a narrow man in a black coat
```
REPLACE
```text
He was a square man in a black coat
```

**67. F-01**

FIND
```text
"On the twenty-sixth she said eighty," Madara went on, "and then the lock broke, and then I heard her counting rungs.
```
REPLACE
```text
"On the twenty-sixth she said eighty," Madara went on, "and the lock had seventy-seven left in it. I heard both. She had never been wrong before. Then the lock broke, and then I heard her counting rungs.
```

### Chapter 236

`arc16-the-moon-breaks/chapter_236.md`

**68. F-11**

FIND
```text
"Haruka. Came to the land in the first year, in the autumn, out of the north, on foot, with three children. Blind. Gave her family name as none. Gave her trade as..." He stopped, because he remembered now what she had said, standing at his desk that first autumn with her hand on Ren's shoulder.
```
REPLACE
```text
"Haruka. Came to the land on the second of September, year three, out of the north, on the front board of a cart. Blind. Held eleven years at the Count's Well. Gave her family name as none. Gave her trade as..." He stopped, because he remembered now what she had said, standing at his desk that first evening with the road still on her coat.
```

**69. F-11**

FIND
```text
"Children," Okabe read. "Akane. Ren. Hotaru." He turned the page.
```
REPLACE
```text
"Children," Okabe read. "Akane. Ren. Hotaru. All three here before her." He turned the page.
```

**70. F-11**

FIND
```text
Year two, taught the north lane children to find the well in the dark. Year four, mended
```
REPLACE
```text
Year four, taught the north lane children to find the well in the dark. Year five, mended
```

**71. F-11**

FIND
```text
"Year six, sat with
```
REPLACE
```text
"Year seven, sat with
```

**72. F-11**

FIND
```text
"Fifth of April," Okabe read.
```
REPLACE
```text
"Thirtieth of March," Okabe read.
```

**73. F-11**

FIND
```text
He thought about that first autumn. The bench-house had been half a barn then, with a table made from a door. She had come in out of the rain with her children behind her and her hand on Ren's shoulder, and had stood at the table, and when he asked her trade
```
REPLACE
```text
He thought about that first evening. The children had been on the land three years by then, and had stopped asking.

She had come in with Akane four paces behind her, and Akane had stayed by the door with her fork in her hand and studied her own mother as she studied any stranger who came up the road. Haruka had known exactly how far four paces was.

She had stood at the table, and when he asked her trade
```

### Chapter 237

`arc16-the-moon-breaks/chapter_237.md`

**74. F-15**

FIND
```text
behind the seal your Uchiha set eight years ago, and the seal holds.
```
REPLACE
```text
behind the door your Uchiha stood in front of eight years ago, and the door holds.
```

### Chapter 240

`arc17-the-count-of-the-living/chapter_240.md`

**75. F-15**

FIND
```text
a head that had been working without help for most of a year. They had been a slow year, and a good one.
```
REPLACE
```text
a head that had been working without help for twelve years. The first had been the slow one, and he had been grateful for it since.
```

### Chapter 241

`arc17-the-count-of-the-living/chapter_241.md`

**76. F-10**

FIND
```text
the old one, from the night in the spring when the Count's brand had woken the first time and she had pressed her hand flat against the iron to stop it.
```
REPLACE
```text
the old one, from the morning at the Well when she had asked Sasuke to burn the Count's brand out of her.
```

**77. F-10**

FIND
```text
It always did. The thread goes from her to the name."
```
REPLACE
```text
It always did. The thread goes from her to the name."

Okabe had put his thumb on the hook. "There are two strokes here," he said. "Two names. The one she holds, and..."

"And the one she holds them by," said Kirie. "A brother. A mother. That's the one you lose if you tear it off." Her voice cracked. "So nobody tears it. We read."
```

### Chapter 243

`arc17-the-count-of-the-living/chapter_243.md`

**78. F-05**

FIND
```text
She was waiting for him to tire.

Once he tried
```
REPLACE
```text
She was waiting for him to tire.

He had raised the armor in the first minute. The ribs had come up round him, violet, and the arm, and the blade in the arm, and she had held out one open hand and it had all gone to her, in a single long pull. It had left him on his knees.

The black fire went the same way. Anything he made out of chakra was hers before he had finished making it. So he used steel.

Once he tried
```

### Chapter 248

`arc17-the-count-of-the-living/chapter_248.md`

**79. F-07**

FIND
```text
Sasuke had done it once, in the spring, on a sack of grain.
```
REPLACE
```text
Sasuke had gone in and out of it himself. He had put something else in it once, in the spring, and that was a sack of grain.
```

**80. F-07**

FIND
```text
But it was the only time he had done it, and it was all he had.
```
REPLACE
```text
But it was the only thing he had ever sent in without going along to mind it, and it was all he had.
```

### Chapter 249

`arc17-the-count-of-the-living/chapter_249.md`

**81. F-11**

FIND
```text
as her mother had said it on the drill yard for twenty years,
```
REPLACE
```text
as her mother had said it on the drill yard for nine years,
```

**82. F-11**

FIND
```text
It had been her mother's for thirty years.
```
REPLACE
```text
It had been her mother's for nine years.
```

### Chapter 250

`arc17-the-count-of-the-living/chapter_250.md`

**83. F-08**

FIND
```text
was a broad steady woman with a burn scar on her jaw who had held
```
REPLACE
```text
was a small steady woman who had held
```

**84. F-08**

FIND
```text
He could carry one.

Only one. He knew it in his chest,
```
REPLACE
```text
He could carry himself.

Only himself. He knew it in his chest,
```

**85. F-08**

FIND
```text
He was alone. He had carried nobody. The mark had taken him and nothing else, and he knelt there in the sun gasping, blood in his mouth, and could not at first understand why.

Then he did. He had given away his anchor.
```
REPLACE
```text
He was alone. He had carried nobody. He knelt there in the sun gasping, blood in his mouth, and reached at once for the way back, the small bright tug of a mark that had his own hand in it somewhere.

There was none. He had given away his anchor.
```

### Chapter 251

`arc17-the-count-of-the-living/chapter_251.md`

**86. F-15**

FIND
```text
Behind the seal your people set."
```
REPLACE
```text
Behind the door Hamura shut."
```

### Chapter 254

`arc17-the-count-of-the-living/chapter_254.md`

**87. F-07**

FIND
```text
A hundred at a time, five or six times a day, as much as Sakura would allow. The door would open and people
```
REPLACE
```text
A thousand at a time, four times a day, as much as Sakura would allow. The rice carts went in first. Then people
```

**88. F-07**

FIND
```text
would come out of it, and Kirie
```
REPLACE
```text
would come out, and Kirie
```

**89. F-07**

FIND
```text
He wrote every one himself. He let nobody else hold the pen.
```
REPLACE
```text
Six clerks wrote the returned, and he read every page before it was blotted. The other column he wrote himself. He let nobody else hold that pen.
```

**90. F-07**

FIND
```text
Each line took less than a breath. Each one he blotted and checked before he wrote the next.
```
REPLACE
```text
Each line took less than a breath to read. He read each one twice.
```

### Chapter 255

`arc17-the-count-of-the-living/chapter_255.md`

**91. F-13**

FIND
```text
facing out, and the Purples outside them in a second ring, eight.
```
REPLACE
```text
facing out, and the Purples outside them in a second ring, seven, with a gap on the east side for Sugi.
```

**92. F-15**

FIND
```text
had asked to see the grave by the plum tree before
```
REPLACE
```text
had asked to see the grave on the rise before
```

**93. F-18**

FIND
```text
"There's a table here," he said, "because a man who could have ended every village on this continent sat down in a field and went to sleep. There are villages because Naruto and I let them stand. I don't mind. I like the villages. I like your grandfather."
```
REPLACE
```text
"I was in that field," he said. "I know what her bones cost. I carried some of it home. And I'd have gone down the wrong hole looking for her if he hadn't walked up to my stone in his bare feet and told me which one."
```

### Chapter 258

`arc18-the-open-road/chapter_258.md`

**94. F-15**

FIND
```text
In the hole under Iron he climbed it
```
REPLACE
```text
In the hole under Kōzan he climbed it
```

**95. F-18**

FIND
```text
"There are villages," Sasuke said, more quietly, "because Naruto and I let them be villages. I said it at that table, in front of all of them, and none of them argued. You don't have to like it. I'm telling you what happens first."
```
REPLACE
```text
"I kept the moon from them for eight years," Sasuke said, more quietly. "This is one day. You don't have to like it. I'm telling you what happens first, and I'm telling you before it happens. That's new, for me."
```

### Chapter 264

`arc18-the-open-road/chapter_264.md`

**96. F-15**

FIND
```text
It suited them both, because Kirie could not add and he could not spell.
```
REPLACE
```text
It suited them both. Kirie hated sums, and he hated other people's sentences.
```

**97. F-15**

FIND
```text
"has lain in a bed for three years because his back is broken in four places and no medic in Iwa can close it.
```
REPLACE
```text
"has lain in a bed since June. He went out to hold up a bridge for the walkers, at his age, and it came down on him. His back is broken in four places and no medic in Iwa can close it.
```

**98. F-16**

FIND
```text
lying down."

"You know what Stone is
```
REPLACE
```text
lying down.

"You know what Stone is
```

### Chapter 265

`arc18-the-open-road/chapter_265.md`

**99. F-15**

FIND
```text
"That long ladder, down under Iron.
```
REPLACE
```text
"That long ladder, down under Kōzan.
```

### Chapter 266

`arc18-the-open-road/chapter_266.md`

**100. F-14**

FIND
```text
Naruto's fingertips had gone pink again on the last day of August. He'd shown Sakura, finger by finger, and she'd pressed each one with her thumbnail and nodded and gone back to her mortar without a word, and he'd taken that as the best news he'd had all month.
```
REPLACE
```text
The gray had gone back out of Naruto's hands by the last day of August, all but four fingertips. He'd shown Sakura, finger by finger, and she'd pressed each one with her thumbnail, and on four of them she'd pressed again. Then she'd nodded and gone back to her mortar without a word, and he'd decided to take that as good news.
```

**101. F-14**

FIND
```text
He held them up. They were pink. They were fine.
```
REPLACE
```text
He held them up. Six pink, four gray. No worse than that morning.
```

### Chapter 267

`arc18-the-open-road/chapter_267.md`

**102. F-06**

FIND
```text
For thirty years he had never had to learn a thing like this. He had watched it, once, with the eye,
```
REPLACE
```text
He had jumped before, nine years ago, badly, to blades Minato had marked for him. That was walking through another man's door. Nobody had ever asked him to build one.

Everything else he had, he had got by watching. He had watched it, once, with the eye,
```

**103. F-06**

FIND
```text
There was no warning and no movement in it, nothing like running or jumping.
```
REPLACE
```text
It was nothing like the borrowed blades. Those had hauled him in by the collar. This one waited for him to find it.
```

**104. F-06**

FIND
```text
"It passes. It took me a month before I could do it without being sick."
```
REPLACE
```text
"It passes. It's worse with your own. It took me a month before I could do it without being sick."
```

**105. F-16**

FIND
```text
"The fortieth," he said. "The last one." "It's past the bend.
```
REPLACE
```text
"The fortieth," he said. "The last one. It's past the bend.
```

### Chapter 269

`arc18-the-open-road/chapter_269.md`

**106. F-12**

FIND
```text
He'd been fourteen when the land was founded, and he'd stood in the crowd by that stone the day Sasuke put his hand on it, and he hadn't understood then what a stone was for. He thought it was to keep people out.
```
REPLACE
```text
He'd come to it with Iron's boots still on his feet, a grown man with nowhere to stand guard, and he hadn't understood then what a stone was for. He thought it was to keep people out.
```

### Chapter 273

`arc19-outposts/chapter_273.md`

**107. F-16**

FIND
```text
You come to a world with people on it.
```
REPLACE
```text
"You come to a world with people on it.
```

### Chapter 275

`arc19-outposts/chapter_275.md`

**108. F-16**

FIND
```text
It was the fourteenth, a bright cold morning
```
REPLACE
```text
It was a bright cold morning
```

**109. F-16**

FIND
```text
That was the nineteenth. By then they had learned
```
REPLACE
```text
By then they had learned
```

### Chapter 276

`arc19-outposts/chapter_276.md`

**110. F-17**

FIND
```text
They did not say anything to each other. He shifted
```
REPLACE
```text
They said nothing to each other. He shifted
```

**111. F-13**

FIND
```text
He had been born here, in the first winter, in the long-house, and he had never been anywhere else.
```
REPLACE
```text
He had been carried in on somebody's back in the first winter, three years old, and he remembered nowhere else.
```

**112. F-17**

FIND
```text
on a scrap of paper, in tally marks.
```
REPLACE
```text
on a scrap of paper, in tally marks. He studied the marks for a while. He had written that number once before, in July, at the foot of the other column.
```

### Chapter 277

`arc19-outposts/chapter_277.md`

**113. F-15**

FIND
```text
a sack of the silver sap in stoppered jars
```
REPLACE
```text
a sack of the gold sap in stoppered jars
```

### Chapter 279

`arc19-outposts/chapter_279.md`

**114. F-15**

FIND
```text
A boy of sixteen had come through that wall once,
```
REPLACE
```text
A boy of sixteen had broken up out of this floor once and gone out through that wall,
```

**115. F-15**

FIND
```text
three paces from where the boy had come through.
```
REPLACE
```text
three paces off.
```

**116. F-15**

FIND
```text
In four months, at that table, nobody's asked it once."
```
REPLACE
```text
In eight months, at any table, nobody's asked it once."
```

### Chapter 280

`arc19-outposts/chapter_280.md`

**117. F-15**

FIND
```text
A name, at last, after four months.
```
REPLACE
```text
A name, at last, after eight months.
```

### Chapter 283

`arc19-outposts/chapter_283.md`

**118. F-10**

FIND
```text
the winter the Count had branded her and she had held a burning iron to her own shoulder to take the mark off.
```
REPLACE
```text
the winter the Count had branded her and she had laid her own palm on a stove iron to take the mark off.
```

**119. F-16**

FIND
```text
The green parted down the middle. The green parted down the middle and drew
```
REPLACE
```text
The green parted down the middle and drew
```

### Chapter 287

`arc19-outposts/chapter_287.md`

**120. F-16**

FIND
```text
at the shoulder It still
```
REPLACE
```text
at the shoulder. It still
```

### Chapter 290

`arc20-sage-and-kindling/chapter_290.md`

**121. F-15**

FIND
```text
*29 June, year thirteen, from the small hours
```
REPLACE
```text
*28 June, year thirteen, from the small hours
```

### Chapter 291

`arc20-sage-and-kindling/chapter_291.md`

**122. F-15**

FIND
```text
at sunrise on the twenty-ninth with her sleeves
```
REPLACE
```text
at sunrise on the twenty-eighth with her sleeves
```

### Chapter 294

`arc20-sage-and-kindling/chapter_294.md`

**123. F-11**

FIND
```text
Haruka's people had planted the first year,
```
REPLACE
```text
the first camp had planted the second spring,
```

**124. F-15**

FIND
```text
as it had stood for twelve years, stood the white tree.
```
REPLACE
```text
as it had stood for a year, stood the white tree.
```

**125. F-15**

FIND
```text
"Sasuke said the husk drank this whole country for twelve years. Every bit of nature it could reach.
```
REPLACE
```text
"Sasuke said the husk drank from forty thousand people and every field they walked through. Every bit of nature it could reach.
```

### Chapter 300

`arc20-sage-and-kindling/chapter_300.md`

**126. F-15**

FIND
```text
"I wrote to you in the spring," he said.
```
REPLACE
```text
"I wrote to you in August," he said.
```

**127. F-18**

FIND
```text
"Your table stands because the old man in the bench-house put his eyes away, and because the two of us allow it to stand. What we decide to do here gets done."
```
REPLACE
```text
"I sat on a thing like this once, for eight years, because I didn't trust a table with it. Forty thousand people walked into a field. I'm not keeping another one quiet."
```

**128. F-15**

FIND
```text
"Kirie found these in the Count's papers in the spring," he said.
```
REPLACE
```text
"Kirie found these in the Count's papers last June," he said.
```

## Part 2. Fixes that need writing

Do these after Part 1. Each one gives the goal, the place and the limit. The words are yours.

### W-01. Suzu has to be in the war
- **Where:** 203 (the night of the hands) and 249 (the last night).
- **Problem:** the land's ice user leads Arc 13, then vanishes until 282. Water attacks the yard in 203 and nobody calls for her.
- **Write:** three to six lines in each. In 203 she freezes the trough or the rain barrels, so the hands have fewer ways in. In 249 she keeps the ground hard under one post until her own hands go white.
- **Limit:** she must not win either night. She buys time.

### W-02. Daichi needs a life after the hand
- **Where:** one scene of 300 to 500 words in Arc 18 or 19. Chapter 276, the sign-up line, is a good place.
- **Problem:** he loses a hand in 228, throws earth on a grave in 236, and is not named again until 344.
- **Write:** Masu has made him something for the wrist. He finds out what it is for by using it on an ordinary job. Yuzu is there. Nobody makes a speech.
- **Check first:** 344 and 345, so the wrist matches what those chapters say.

### W-03. Sasuke's eye goes and comes back once
- **Where:** 219, 222, 228, 234, 243, 247 to 249, 253, 254.
- **Problem:** he goes blind, sees shapes, goes dark, sees again, goes dim and clears. An eye bleeds in about fifteen chapters from 203 to 253. The reader stops caring.
- **Write:** keep the loss in 219, the gray shapes in 222, the full dark in 228 and the return in 234. After 234 the eye **hurts and dims** and never goes fully blind. Cut the blood from about half of the chapters, and keep it in 219, 234 and 243.

### W-04. Cut the status reports
- **Where:** 245 and 248.
- **Problem:** both stop to repeat the state of the fight.
- **Write:** trim what the reader already knows. Keep Naruto's "Breakfast", Kakashi's "Then don't be where her foot is", and the whole talk between Sasuke and Okabe about the room.
- **Limit:** both chapters must stay above 2,000 words. Give the space to Suzu or to one named sleeper.

### W-05. Rename the people who share a name
- **Purple captain Goro in 284 and 285:** call him **Banri**. The name is not used anywhere in the book. Goro the big Red (226 to 249) keeps his. Do not touch the Goro in 504, 506 and 594.
- **Purples in 284:** eight go to Ironfall, but clause seven allows only eight, and Sugi died in July. Add one line: the Council struck out clause seven, and the land has trained more since. This is Claude's proposal, not settled canon.
- **Rename only these small parts:** Emi, the schoolchild in 201. Fumiko, the widow in 220. Fuyu, the old woman in 236. Mina, the bitten child in 288. Daigo, the dead miner in 285. The other people with those names appear in several chapters, so leave them alone. Search the whole book for a new name before you use it.

### W-06. One pass for tired phrases
- **Arc 18 (257 to 272):** cut about half of "for a long time", "for a while" and "for a moment". Put a small action there, or nothing.
- **Arc 15 (205 to 220):** Ishiki's "patched gray robe" and "beads" come nearly every time he appears. Keep the first of each and the ones that do a job.

### W-07. Optional: Homura meets Hotaru
- **Problem:** Homura's whole reason is that Uchiha Kagami died and nobody answered for it (D-95). Hotaru is Kagami's daughter (D-90). They never meet, and he disappears after 214.
- **Write:** half a page in 254 or 256. He asks to see one line in the register. Do this only if Umair says yes.

## Part 3. Leave these to Umair

Part 1 already uses the default. If he says no, undo only the tag named.

| Question | Default used | Tag |
|---|---|---|
| Does Haruka lie about the number? | Yes. She calls three too many, and the rescue forces the hand down early | F-01 |
| Does anyone find out? | Akane is told in 229. Madara tells Okabe in 232 | F-01 |
| How did the column travel? | On foot, a day and a half. Minato carried people home from Iron. No gates | F-02 |
| Who did Kirie forget in 124? | Whoever taught her to gut crab. Toma knows and does not say | F-10 |
| Who did Hisame forget? | Somebody holding a door. Never named | F-10 |
| Why are 270 people still branded? | They were offered the cut and kept saying next year | F-10, F-17 |
| How often may Sasuke say nobody can stop him? | Only in 213 and 278 in this range. It also returns in 343 and 390 | F-18 |

## Part 4. Before you say you are done

- Search 201 to 256 for `gate`. No line may have Sasuke opening one.
- Search 201 to 300 for `twenty years`, `eighty-one` and `first autumn`. No line about Haruka may keep them.
- Search 201 to 300 for `Three hundred and twelve`. It should mean only the lost (249 to 254) and the settlers (276 to 288).
- Read 222 to 231 in one sitting. This is where most of the changes meet: the walk, Daichi, the count and the run home.
- Check who is on the land from 27 June to 6 July. Anyone who was at Iron or Kōzan needs time to walk back.
- Add new rules to `DECISIONS.md` only after Umair agrees. The next free number is D-98.
- Leave a comment on PR #62 with: the chapters you changed, every replacement you reworded, everything you skipped and why.
