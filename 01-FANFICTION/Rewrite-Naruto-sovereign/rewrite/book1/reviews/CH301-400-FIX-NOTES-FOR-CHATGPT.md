# Uchiha Sovereign, chapters 301 to 400: fix notes for ChatGPT

> **DONE, December 24, 2026. Do not apply these again.** Claude has put all of Part 1, and writing jobs W-01 to W-05 and W-07 into the chapters. W-06 (moving 388 to Naruto and 390 to Sasuke) waits for Umair. The new rules are D-98 to D-102 in `DECISIONS.md`. The list below is kept as a record; some lines were reworded after pasting.

*Written by Claude, December 24, 2026. The reasons are in `CH301-400-REVIEW-REPORT-v0.1.md`. You can do Part 1 without reading it. Read it before Part 2.*

## Start here

1. **Nothing in chapters 301 to 400 has been fixed yet.** At commit `f72c1d1`, the fixes for 201 to 300 were not in either. **Do those first** (`CH201-300-FIX-NOTES-FOR-CHATGPT.md`), then these.
2. **Work on branch `claude/uchiha-ch1-100-fixes`, PR #62.** `main` does not have the fixes to chapters 1 to 200 yet.
3. **Do Part 1 first.** It is find and replace. Then do Part 2, which needs real writing. Leave Part 3 to Umair.
4. **Keep a tag together.** F-16, F-19 and F-20 are chains of numbers. Half of one is worse than none.
5. **Name yourself in every commit**, for example `[ChatGPT] Uchiha Sovereign: fix 371 to 384`.
6. **Do not merge the PR.** That is Umair's call.

## The hundred in twelve lines

- The land is Kōgetsu. **Greenreach is another world**, reached through a ring. It is not a village near Kōgetsu.
- Dates: the dead world is December, year 13, to March, year 14. The two scouts come on 2 and 3 April, year 14, and lose on 9 April.
- Momoshiki drinks any chakra that is **thrown**. He can't take what stays on the body. That is why "worn" forms matter.
- **Naruto's gray hand is the left.** Four fingertips from year 13, the second knuckle in April of year 14, the elbow by November of year 15, the shoulder in April of year 16, the collarbone in February of year 17. Karin's seal holds it there.
- Toki's mark is in his **right** palm. He gets it in the cellar on 22 April, year 14. Sasuke cuts the thread on New Year's Day, year 16.
- Daichi lost his **left hand** in 228.
- Sasuke's stone room (Kamui) is the **right** eye.
- The shield is forty stones, finished on New Year's Eve, year 15.
- The converts: 161 people in forty kept households. 103 eat. One dies in the bay, 15 are left behind, 87 reach the white tree with Hatsu.
- The third scout is Urashiki, "the fisherman". He dies at the white tree on 16 March, year 16.
- Okabe is 68 in January, year 16. He sat 26 years on a bench in Iron. He dies on 30 March, year 17.
- The muster is 21 July, year 18: 99 full battalions of a million, and a hundredth that is half full.

## House style, or the chapter fails

- At least 2,000 words. No paragraph over 70 words.
- No em dashes and no en dashes anywhere. US spelling.
- No "rather than", "instead of", "None of", "Nothing about". No "It's not X. It's Y", no "X, not Y", no "No X. No Y." No sentence that opens with "Not".
- At most four of these in a chapter, counted together: "as if", "as though", "like a", "like an".
- "Did not" and "didn't" together: at most 3.5 per 1,000 words. "The way": at most 0.6. "Looked at": at most 1.2.
- No run of seven words that already appears in another chapter.
- Short paragraphs, plain words, close third person. Show a feeling through what a person does.
- `check.py` tests all this. It needs Claude's skill files, so it will probably not run for you. Check by hand, and list the chapters you changed so Claude can run it.
- Do not renumber chapters (D-91). Do not touch `07-CHAPTERS/` or `10-ARCHIVE/`.

## What was tested

Claude put every Part 1 fix into a scratch copy, and all 68 changed chapters passed `check.py`. That covers style, length and repeated wording. It cannot tell you whether the scene reads well. **Read each changed scene once from start to end.** If a replacement line sounds wrong in place, make it better and keep the fact.


## Part 1. Ready-made fixes, by chapter

151 fixes in 68 chapters. Each FIND text appears exactly once in its chapter at commit `f72c1d1`. Work from the top of a chapter to the bottom. If a FIND text is missing or appears twice, stop and read the scene; do not guess.

| Tag | Finding |
|---|---|
| F-01 | P-01, the bull comes back |
| F-02 | P-02, the captain who died twice |
| F-03 | P-03, Daichi's hand |
| F-04 | P-06, where the leads were |
| F-05 | P-07, what the first line is for |
| F-06 | C-01, the worn forms |
| F-07 | C-02, the dead world |
| F-08 | C-06, small slips, 301 to 325 |
| F-09 | C-06, the gray hand; C-03, Suzu |
| F-10 | C-06, small slips, 340 to 361 |
| F-11 | R-01, the power speech |
| F-12 | C-04, Greenreach is another world |
| F-13 | C-06, small slips, 352 to 367 |
| F-14 | P-08, the third scout |
| F-15 | C-05, the kept households |
| F-16 | C-05, the convert count |
| F-17 | P-09, the trial, the children, Kotone |
| F-18 | P-10, the three days of warning |
| F-19 | P-04, the doubling |
| F-20 | P-05, how many said yes |
| F-21 | C-06, small slips, 387 to 400 |

### Chapter 302

`arc20-sage-and-kindling/chapter_302.md`

**1. F-08**

FIND
```text
When he did, it was at the hat on the grass.
```
REPLACE
```text
When he did look up, it was at the hat on the grass.
```

### Chapter 305

`arc21-the-dead-world/chapter_305.md`

**2. F-08**

FIND
```text
Sasuke had made a hundred rings since the spring.
```
REPLACE
```text
Sasuke had made more than a dozen rings since the summer before.
```

### Chapter 308

`arc21-the-dead-world/chapter_308.md`

**3. F-07**

FIND
```text
There were no bowls in these houses, and no tables either. The houses stood open and empty,
```
REPLACE
```text
There were no bowls in these houses, and no wooden thing at all. The houses stood open and empty,
```

### Chapter 309

`arc21-the-dead-world/chapter_309.md`

**4. F-07**

FIND
```text
the old man's arms loose, his stick gone.
```
REPLACE
```text
the old man's arms loose, his stick pushed through the back of Sasuke's belt.
```

### Chapter 310

`arc21-the-dead-world/chapter_310.md`

**5. F-08**

FIND
```text
He had walked so at every Council sitting for six months. Kakashi had watched him for all six,
```
REPLACE
```text
He had walked so at every Council sitting for seventeen months. Kakashi had watched him for all of them,
```

**6. F-08**

FIND
```text
It was the face Kakashi had watched for six months.
```
REPLACE
```text
It was the face Kakashi had watched since the first Council.
```

### Chapter 312

`arc21-the-dead-world/chapter_312.md`

**7. F-08**

FIND
```text
He had seen him, eight days ago, pour life
```
REPLACE
```text
He had seen him, four days ago, pour life
```

### Chapter 313

`arc21-the-dead-world/chapter_313.md`

**8. F-07**

FIND
```text
Most of the hands were empty. In some of them a white shape lay curled on its side.
```
REPLACE
```text
Most of the hands were empty. In some of them a white shape lay curled on its side. They were smaller than the ones by the stump that Kirie had drawn. The field had been sown more than once, Ishiki said, and the last sowing had been in a hurry.
```

### Chapter 314

`arc21-the-dead-world/chapter_314.md`

**9. F-07**

FIND
```text
Past a long table under a roof of slates, with bowls still set out along it and a fine gray dust lying in each bowl.
```
REPLACE
```text
Past a long stone table under a roof of slates, with a row of bowls cut into the top of it, one at each place, worn smooth inside.
```

**10. F-07**

FIND
```text
"Because that's the shape that grows fastest."
```
REPLACE
```text
"The first rows, by the stump, are as big as you. These are the last ones we sowed. We were in a hurry."
```

### Chapter 316

`arc21-the-dead-world/chapter_316.md`

**11. F-07**

FIND
```text
where the long table stood under its slate roof with the bowls still on it.
```
REPLACE
```text
where the long stone table stood under its slate roof with the bowls cut into it.
```

**12. F-07**

FIND
```text
and swept it clean of dust with his sleeve.
```
REPLACE
```text
and swept it with his sleeve, though there was nothing on it.
```

### Chapter 317

`arc21-the-dead-world/chapter_317.md`

**13. F-07**

FIND
```text
Thirty-four. Thirty-three. A side road went off to the left at thirty-one,
```
REPLACE
```text
Nineteen. Eighteen. A side road went off to the left at sixteen,
```

**14. F-07**

FIND
```text
on a long flat stretch between twenty-seven and twenty-six,
```
REPLACE
```text
on a long flat stretch between thirteen and twelve,
```

**15. F-07**

FIND
```text
at the post marked twenty-four,
```
REPLACE
```text
at the post marked nine,
```

**16. F-07**

FIND
```text
Somewhere past twenty, Madara started to talk about the war.
```
REPLACE
```text
Somewhere past seven, Madara started to talk about the war.
```

### Chapter 318

`arc21-the-dead-world/chapter_318.md`

**17. F-08**

FIND
```text
Naruto could do forty in a night if he was careful and Tane stood at his elbow and stopped him.
```
REPLACE
```text
The law said twenty. For February, and only February, the bench had signed a paper that let Naruto do forty, if he was careful and Tane stood at his elbow and stopped him.
```

### Chapter 321

`arc22-scouts/chapter_321.md`

**18. F-07**

FIND
```text
The barley Naruto had planted in the sage soil stood knee high now along the library wall,
```
REPLACE
```text
The barley Naruto had planted in the sage soil stood knee high now in the square,
```

### Chapter 322

`arc22-scouts/chapter_322.md`

**19. F-08**

FIND
```text
Shun was a big quiet man from the land's first year who felt chakra
```
REPLACE
```text
Shun was a thin quiet young man, one of the nine from the lab, who felt chakra
```

**20. F-08**

FIND
```text
with a frown on his wide face.
```
REPLACE
```text
with a frown on his thin face.
```

**21. F-08**

FIND
```text
it leaves three hundred families at Greenreach
```
REPLACE
```text
it leaves three hundred and forty people at Greenreach
```

### Chapter 323

`arc22-scouts/chapter_323.md`

**22. F-01**

FIND
```text
It was the biggest living thing on Greenreach. Nothing on the plain had ever stood in front of it.
```
REPLACE
```text
It was the biggest living thing on Greenreach. Naruto had fought it once with everything he had and called it a draw. She thought, for the length of that charge, that it would be enough.
```

**23. F-01**

FIND
```text
and it didn't move again.

The calf screamed.
```
REPLACE
```text
and it didn't move again. She waited for the roots to come. They had always come. The wound stayed open and the grass stayed still.

The calf screamed.
```

### Chapter 325

`arc22-scouts/chapter_325.md`

**24. F-08**

FIND
```text
He was one of Shun's. Riku, fifteen, from the land,
```
REPLACE
```text
He was one of Shun's. Tatsuo, fifteen, from the land,
```

**25. F-02**

FIND
```text
Captain Nagisa had six ships at Saltglass that spring, and her own, the *Kawasemi*, lay at the end of the quay, nearest the two of them. Suzu saw lamps go up on its deck. She saw Nagisa herself come up the ladder
```
REPLACE
```text
Captain Shiori had six ships at Saltglass that spring, and her own, the *Kawasemi*, lay at the end of the quay, nearest the two of them. Suzu saw lamps go up on its deck. She saw Shiori herself come up the ladder
```

**26. F-02**

FIND
```text
Nagisa never waited for anything in her life,
```
REPLACE
```text
Shiori never waited for anything in her life,
```

**27. F-02**

FIND
```text
She saw Nagisa on the deck
```
REPLACE
```text
She saw Shiori on the deck
```

### Chapter 326

`arc22-scouts/chapter_326.md`

**28. F-02**

FIND
```text
was *Nagisa, captain of the Kawasemi*.
```
REPLACE
```text
was *Shiori, captain of the Kawasemi*.
```

**29. F-02**

FIND
```text
"Nagisa sailed for me in the war,"
```
REPLACE
```text
"Shiori sailed for me in the war,"
```

**30. F-02**

FIND
```text
"Nagisa took a ship through
```
REPLACE
```text
"Shiori took a ship through
```

**31. F-04**

FIND
```text
"I cut the thread," he said. "They came because I cut it.
```
REPLACE
```text
"We were at Greenreach," he said. "Naruto and I. He told Kenzō he'd be back to see the rest, so we sat up all night beside a dead bull, waiting for him. By the time the runner found us, it was over."

She waited.

"I cut the thread," he said. "They came because I cut it.
```

### Chapter 327

`arc22-scouts/chapter_327.md`

**32. F-14**

FIND
```text
Every servant who travels with one of the young ones knows it. If the fight
```
REPLACE
```text
Every servant who travels with one of the young ones knows it." He looked at Suzu. "You saw two? Sometimes there is a cousin along, to carry things and be laughed at."

"Two," said Suzu.

"Then two." But he was a moment going on. "If the fight
```

**33. F-04**

FIND
```text
He went from Greenreach to Saltglass in one." Shikamaru turned.
```
REPLACE
```text
He went from Greenreach to Saltglass in one. Naruto and Sasuke sat up all night at the wrong one. I'm done guessing." Shikamaru turned.
```

**34. F-05**

FIND
```text
Every jutsu we've got goes at him once. Once. We want to see what he takes and what he doesn't, and how fast, and from how far, and what comes back out. Minato's kunai.
```
REPLACE
```text
Every jutsu we've got goes at him once. Once, and all in the same breath. We know he drinks. I want to know if he fills. A harbor full of water dragons didn't do it. Two hundred and forty at once might, and if it doesn't, I want to see how long he's busy swallowing."

Somebody at the back began to ask what came after. "After that, nobody stands in front of his hands," said Shikamaru. "Minato's kunai.
```

### Chapter 328

`arc22-scouts/chapter_328.md`

**35. F-05**

FIND
```text
His brows drew together for a moment.

"That's a great deal," he said. "Thank you."
```
REPLACE
```text
His brows drew together for a moment. Darui counted without meaning to. Four breaths, with both hands up, before the pale eyes came back to them. He wasn't full. He had only been busy.

Up on the roof a second flag went up and down again, white. Somebody else had counted too.

"That's a great deal," said Momoshiki. "Thank you."
```

### Chapter 331

`arc22-scouts/chapter_331.md`

**36. F-06**

FIND
```text
He had learned it in the yard behind Okabe's house, all last winter, in the snow.
```
REPLACE
```text
He had found it on the root ground the autumn before, and lost it again the first time he tried it on ordinary dirt. So he had learned it over, in the yard behind Okabe's house, all last winter, in the snow.
```

**37. F-06**

FIND
```text
He had seen it every day for thirteen years.
```
REPLACE
```text
He had seen it every day since the first ring stood up.
```

### Chapter 335

`arc22-scouts/chapter_335.md`

**38. F-01**

FIND
```text
Then there had been the run, and Toki at the bench writing,
```
REPLACE
```text
Naruto and Sasuke had sat up by it the first night, with Jūgo. Toward morning Jūgo had laid his palm on the great neck and said *it isn't gone, it's gone down*, and nobody had asked him what he meant. Then a runner came from Saltglass, and they were gone too.

Then there had been the run, and Toki at the bench writing,
```

**39. F-01**

FIND
```text
It had been there before any of them. It had walked through every morning of their first year and stood at the line facing the plain, and gone back into the trees. Nobody had ever known why. Kenzō had a theory that it was guarding something. Ryō thought it liked the grass. Hibiki had never had a theory. She had only written it down.
```
REPLACE
```text
It had been there before any of them. It had walked through every morning of their first year and stood at the line facing the plain, and gone back into the trees. For months they had only guessed why. Then came the night the green tide rolled in off the plain, and she had seen it plant its feet and hold.

In the morning it had eaten grass. She had written that down too.
```

**40. F-01**

FIND
```text
*Calf still at the grave.*
```
REPLACE
```text
*Calf still at the grave.* Then, because it was true and she was the clerk: *One green shoot on the mound. Same day. Nobody planted it.*
```

### Chapter 337

`arc23-extreme-elemental-forms/chapter_337.md`

**41. F-09**

FIND
```text
and one girl from Mist, and one man from Cloud who can't tell me how he does it."
```
REPLACE
```text
and Suzu, and one man from Cloud who can't tell me how he does it."
```

**42. F-09**

FIND
```text
It hadn't melted in the walk from the ring. It hadn't melted in the month since Saltglass.
```
REPLACE
```text
It hadn't melted in the walk from the ring. It had come up in her sleep the week after the Council, she said later, and it hadn't melted since.
```

**43. F-09**

FIND
```text
"What rank are you?" she asked.
```
REPLACE
```text
She had taught this girl to stand, in this same corner, the year they were eleven and nobody owned a coat that fit. Mist had had her since. It showed in her shoulders.

"What rank did they give you?" she asked.
```

**44. F-09**

FIND
```text
"We do them in Mist too," said Suzu. "For children."
```
REPLACE
```text
"I remember what they are," said Suzu. "They're for children."
```

**45. F-09**

FIND
```text
For the first time since Saltglass, her arms were bare.
```
REPLACE
```text
It was three weeks since anyone had seen her arms bare.
```

**46. F-09**

FIND
```text
His right hand was in his pocket. It had been
```
REPLACE
```text
His left hand was in his pocket. It had been
```

**47. F-09**

FIND
```text
brushed the dust off the seat of his trousers with his left hand.
```
REPLACE
```text
brushed the dust off the seat of his trousers with his right hand.
```

### Chapter 338

`arc23-extreme-elemental-forms/chapter_338.md`

**48. F-09**

FIND
```text
with his gray right hand on his knee.
```
REPLACE
```text
with his gray left hand on his knee.
```

### Chapter 340

`arc23-extreme-elemental-forms/chapter_340.md`

**49. F-10**

FIND
```text
a tall girl who had come through her Kindling in March and turned out to throw lightning off both hands.
```
REPLACE
```text
a tall woman who had thrown lightning off both hands since she was nine.
```

**50. F-10**

FIND
```text
a lean man with gray coming in at the edges of Cloud's fair hair, and he still moved like someone half his age.
```
REPLACE
```text
a lean man a little short of thirty, all wire, and he had never learned to stand in one place.
```

### Chapter 343

`arc23-extreme-elemental-forms/chapter_343.md`

**51. F-11**

FIND
```text
And at the window end of it sat a man who could break the hall in half and had decided, today, again, to sit in a chair.
```
REPLACE
```text
And at the window end of it sat a man who could break the hall in half, and who had never once said so.
```

**52. F-11**

FIND
```text
"You've seen the gates. You know who keys them. This works because we let it work, old man. All of it. The table, the rings, the law. Don't make us stop letting it."
```
REPLACE
```text
"And I'll tell you about Hiroki, who sang on the cart. I'll tell you how long it took. Then I'll ask you which of your forty you'd like to go first."

The smile went. "I've done that one, old man. I'm not doing it again so Cloud can be early."
```

### Chapter 344

`arc23-extreme-elemental-forms/chapter_344.md`

**53. F-03**

FIND
```text
Mina and Daichi were checking straps.
```
REPLACE
```text
Mina was checking straps. Daichi was checking his own, with his right hand and his teeth, and nobody offered to help, because he hated it.
```

**54. F-10**

FIND
```text
For three days after that he had lain flat on a cot in the infirmary with his eyes shut,
```
REPLACE
```text
For two weeks after that he had lain flat on a cot in the infirmary, the first three days of it with his eyes shut,
```

**55. F-03**

FIND
```text
it was hot enough that Daichi pulled his fingers back and shook them.
```
REPLACE
```text
it was hot enough that Daichi snatched his one hand back and shook it.
```

**56. F-03**

FIND
```text
It was a small jutsu, a palm's worth, and he threw it
```
REPLACE
```text
It was a small jutsu, a palm's worth. He had spent two years learning to make it with one hand. He threw it
```

**57. F-10**

FIND
```text
Shun had seen Kaito's bones once before, years ago, in front of half the land, the day somebody had tried to kill him.
```
REPLACE
```text
Shun had seen Kaito's bones used in earnest twice before, and both times somebody had been trying to kill him.
```

### Chapter 345

`arc23-extreme-elemental-forms/chapter_345.md`

**58. F-03**

FIND
```text
Daichi stood a moment longer with his wet useless hands open in front of him,
```
REPLACE
```text
Daichi stood a moment longer with his one wet hand held out and nothing in it,
```

### Chapter 346

`arc23-extreme-elemental-forms/chapter_346.md`

**59. F-02**

FIND
```text
and two of her ice sheds, and Captain Nagisa's *Kawasemi* where she lay at her mooring.
```
REPLACE
```text
and two of her ice sheds, and the *Kawasemi* where she lay at her mooring, with Captain Shiori on her deck.
```

**60. F-10**

FIND
```text
Kakashi had cut it. Everyone had seen it fall back into the bay as plain water, and the ships had come home, and Mist had called it gone.
```
REPLACE
```text
The big man's axe had cut it. Everyone had seen it fall back into the bay as plain water, and new ships had come, and Mist had called it gone.
```

**61. F-10**

FIND
```text
"Kakashi cut it with lightning and it went to water.
```
REPLACE
```text
"That axe cut it and it went to water.
```

**62. F-02**

FIND
```text
She was a square brown woman with a voice that carried across a harbor, and she had kept silent since they left the quay.
```
REPLACE
```text
She was a square brown woman with a voice that carried across a harbor. She had taken over Shiori's ships in May, and she had kept silent since they left the quay.
```

### Chapter 347

`arc23-extreme-elemental-forms/chapter_347.md`

**63. F-10**

FIND
```text
Unable to stand for three days. Blood from the nose.*
```
REPLACE
```text
Unable to stand for two weeks. Blood from the nose.*
```

### Chapter 350

`arc23-extreme-elemental-forms/chapter_350.md`

**64. F-06**

FIND
```text
Madara had taught him to wear it this way through the summer, in a dry gully on the dead world, with a stick across the knuckles every time it swelled.
```
REPLACE
```text
Madara had taught him to wear it this way in Okabe's yard, in the snow, with a stick across the knuckles every time it swelled.
```

**65. F-06**

FIND
```text
"Huh," said Naruto. His voice came out doubled, his and a deeper one under it. "This is new."

"You've never done this?"

"We talked about it." He flexed
```
REPLACE
```text
"Huh," said Naruto. His voice came out doubled, his and a deeper one under it. "The marks are new."

"You wore it in the meadow."

"Without the sage. We talked about it." He flexed
```

**66. F-06**

FIND
```text
In the gully on the dead world he had held it for a minute and a little more, and then lain in the dust for an hour.
```
REPLACE
```text
In Okabe's yard he had held it for a minute and a little more, and then lain by the woodpile for an hour.
```

**67. F-06**

FIND
```text
once to carry eleven people out of a burning ship. He had never gone into a mouth with it.
```
REPLACE
```text
and once, for ten days, to carry forty-one thousand sleepers home. He had never gone into a mouth with it.
```

### Chapter 352

`arc23-extreme-elemental-forms/chapter_352.md`

**68. F-13**

FIND
```text
It was hotter than it had been in the cold room in Cloud, the night
```
REPLACE
```text
It was hotter than it had been in the prisoner's cellar, the night
```

### Chapter 353

`arc24-sky-works/chapter_353.md`

**69. F-12**

FIND
```text
The old quarry on Tōge hill, two miles north of Greenreach,
```
REPLACE
```text
The old quarry on Tōge hill, two miles north of Tōgeshita,
```

**70. F-12**

FIND
```text
a century ago for the old castle wall at Greenreach, then left.
```
REPLACE
```text
a century ago for the old castle wall at Tōgeshita, the village under the hill, then left. The village had kept its forge. That was where Masu poured, these days.
```

**71. F-12**

FIND
```text
and watch from the Greenreach road if it wanted to,
```
REPLACE
```text
and watch from the Tōgeshita road if it wanted to,
```

**72. F-12**

FIND
```text
Down on the Greenreach road a mile off,
```
REPLACE
```text
Down on the Tōgeshita road a mile off,
```

### Chapter 354

`arc24-sky-works/chapter_354.md`

**73. F-12**

FIND
```text
the sun was coming up over the Greenreach hills,
```
REPLACE
```text
the sun was coming up over the Tōge hills,
```

**74. F-12**

FIND
```text
old men from Greenreach who had walked two miles
```
REPLACE
```text
old men from Tōgeshita who had walked two miles
```

### Chapter 355

`arc24-sky-works/chapter_355.md`

**75. F-12**

FIND
```text
The old cold store under the north lane at Greenreach, sealed,
```
REPLACE
```text
The old cold store under the north lane at Tōgeshita, sealed,
```

**76. F-12**

FIND
```text
nine years ago for the Greenreach apples.
```
REPLACE
```text
nine years ago for the village's apples.
```

**77. F-12**

FIND
```text
three days in a cellar at Greenreach,
```
REPLACE
```text
three days in a cellar at Tōgeshita,
```

### Chapter 356

`arc24-sky-works/chapter_356.md`

**78. F-12**

FIND
```text
the report on the cellar at Greenreach, too,
```
REPLACE
```text
the report on the cellar at Tōgeshita, too,
```

**79. F-12**

FIND
```text
the rain come down on the Greenreach road below,
```
REPLACE
```text
the rain come down on the Tōgeshita road below,
```

### Chapter 357

`arc24-sky-works/chapter_357.md`

**80. F-12**

FIND
```text
with the gold dots of Greenreach to the north of it,
```
REPLACE
```text
with the gold dots of Tōgeshita to the north of it,
```

### Chapter 358

`arc24-sky-works/chapter_358.md`

**81. F-12**

FIND
```text
Masu's yard behind the forge at Greenreach by day.
```
REPLACE
```text
Masu's yard behind the forge at Tōgeshita by day.
```

**82. F-12**

FIND
```text
The crews came to the yard at Greenreach in the mornings.
```
REPLACE
```text
The crews came to the yard at Tōgeshita in the mornings.
```

**83. F-12**

FIND
```text
and the lamps of Greenreach in the valley
```
REPLACE
```text
and the lamps of Tōgeshita in the valley
```

### Chapter 359

`arc24-sky-works/chapter_359.md`

**84. F-13**

FIND
```text
Okabe was fifty-one.
```
REPLACE
```text
Okabe was sixty-seven.
```

**85. F-12**

FIND
```text
in a sand pit in Greenreach in the spring.
```
REPLACE
```text
in a sand pit at Tōgeshita in the spring.
```

### Chapter 360

`arc24-sky-works/chapter_360.md`

**86. F-12**

FIND
```text
as it had gone out of the Greenreach cold store once
```
REPLACE
```text
as it had gone out of the Tōgeshita cold store once
```

### Chapter 361

`arc24-sky-works/chapter_361.md`

**87. F-10**

FIND
```text
the last of the Yuki, who lived in an ice shed
```
REPLACE
```text
the last grown Yuki, who lived in an ice shed
```

**88. F-12**

FIND
```text
and Masu's forge smoking at Greenreach,
```
REPLACE
```text
and Masu's forge smoking at Tōgeshita,
```

**89. F-13**

FIND
```text
There were fourteen stones on the rise already,
```
REPLACE
```text
There were long rows of stones on the rise already,
```

**90. F-12**

FIND
```text
far off down in Greenreach,
```
REPLACE
```text
far off down in Tōgeshita,
```

### Chapter 366

`arc24-sky-works/chapter_366.md`

**91. F-13**

FIND
```text
He had been hiding it since June.
```
REPLACE
```text
He had been hiding it since April.
```

### Chapter 367

`arc24-sky-works/chapter_367.md`

**92. F-13**

FIND
```text
in Toki's fast, tidy hand,
```
REPLACE
```text
in Toki's tidy hand,
```

### Chapter 370

`arc25-converts/chapter_370.md`

**93. F-14**

FIND
```text
Three years he had been on this river.
```
REPLACE
```text
Two winters he had been on this river.
```

**94. F-14**

FIND
```text
and gone off across the quay to drink a fire he couldn't hold.
```
REPLACE
```text
and gone off across the quay to give a farmer's fire back to a harbor.
```

**95. F-14**

FIND
```text
So the fisherman had stayed in the reeds.
```
REPLACE
```text
So the fisherman had gone through the last seam behind them, and let it close, and stayed in the reeds. There were people on this land who sat on hills and felt for strangers. He had pulled himself in as small as a carp, and they had felt a carp.
```

### Chapter 371

`arc25-converts/chapter_371.md`

**96. F-15**

FIND
```text
and cut the brand out of every wrist on it but theirs.
```
REPLACE
```text
and cut the brand out of every wrist that was held out to him.
```

**97. F-14**

FIND
```text
"He didn't see me," said the fisherman mildly. "Three years."
```
REPLACE
```text
"He didn't see me," said the fisherman mildly. "Two winters."
```

### Chapter 372

`arc25-converts/chapter_372.md`

**98. F-15**

FIND
```text
It was the first time in sixteen years she had used his given name.
```
REPLACE
```text
She had never once used his given name before.
```

### Chapter 373

`arc25-converts/chapter_373.md`

**99. F-15**

FIND
```text
with its forty households marked *kept by choice*. Shun went down the list with chalk, and Kirie went door to door. Every sign was on a house from that list.
```
REPLACE
```text
with its forty households marked *kept by choice*. Shun went down the list with chalk, and Kirie went door to door.

Fourteen had been the first to refuse, out loud, in the street. The other thirty-nine had come to Okabe one at a time in the weeks after, by the back stair, and asked him to write it small.

Every sign was on a house from that list.
```

### Chapter 375

`arc25-converts/chapter_375.md`

**100. F-15**

FIND
```text
"Eleven. Three brought theirs
```
REPLACE
```text
"Eleven. The other ninety-two didn't need asking. They went up the lane at night and ate at fourteen's table, or he brought it to theirs. The leaf is for people he thinks will say no." She turned a page she wasn't reading. "Three brought theirs
```

**101. F-15**

FIND
```text
Five threw them in the river."
```
REPLACE
```text
Four threw them in the river."
```

### Chapter 377

`arc25-converts/chapter_377.md`

**102. F-16**

FIND
```text
Of all the north lane, she was one of fourteen who hadn't gone out past the broken boom
```
REPLACE
```text
Of all the north lane, only she and fourteen others hadn't gone out past the broken boom
```

### Chapter 379

`arc25-converts/chapter_379.md`

**103. F-18**

FIND
```text
He opened his eyes.

The bedroom was dark.
```
REPLACE
```text
He opened his eyes.

They had known somebody was coming. Since Toki got home there had been two Purples on the porch and his father's ink on every window frame, and Sasuke had slept three nights in his boots in the house across the road. Kakashi had said to leave the white tree standing. It was the one place they knew the man would have to sit still.

Nothing had crossed the fence. Nothing had needed to.

The bedroom was dark.
```

### Chapter 380

`arc25-converts/chapter_380.md`

**104. F-14**

FIND
```text
"Look at you. Three years, I've had my eye on you."
```
REPLACE
```text
"Look at you. Two winters, I've had my eye on you."
```

### Chapter 381

`arc25-converts/chapter_381.md`

**105. F-18**

FIND
```text
Sasuke stood ten feet off on the lip, sword drawn and the blade dirty to the hilt.
```
REPLACE
```text
Sasuke stood ten feet off on the lip, sword drawn and the blade dirty to the hilt. The man had run into the middle of a crowd, and there was no way to him that didn't go over somebody's back.
```

**106. F-16**

FIND
```text
She counted without meaning to. Ninety-eight.
```
REPLACE
```text
She counted without meaning to. Eighty-six.
```

**107. F-16**

FIND
```text
"Ninety-eight," he said.

"Ninety-eight."
```
REPLACE
```text
"Eighty-six," he said.

"Eighty-six."
```

**108. F-16**

FIND
```text
Fifty-odd palms were on the roots and all fifty were drinking
```
REPLACE
```text
Forty-odd people had their palms on the roots and all of them were drinking
```

**109. F-16**

FIND
```text
Ninety-eight people sat in the roots around her
```
REPLACE
```text
Eighty-six people sat in the roots around her
```

### Chapter 382

`arc25-converts/chapter_382.md`

**110. F-16**

FIND
```text
There were a hundred and seven of them.
```
REPLACE
```text
There were ninety-eight of them.
```

**111. F-16**

FIND
```text
and the fourteen from the infirmary with them.
```
REPLACE
```text
and the fourteen from the infirmary with them, and Mitsu.
```

**112. F-17**

FIND
```text
The death of a Leaf sensor at the boom tower, and of a second.
```
REPLACE
```text
The death of a Leaf sensor taken in the reed beds, and of a second.
```

**113. F-17**

FIND
```text
He sat down. "The facts are not in dispute," he said to the hall. "They have each said so."
```
REPLACE
```text
He had heard them already. One at a time, every day for three weeks, in the bench house, with a witness at each elbow and the right to answer. He had said in February that he would. Today was only for the sentence.

He sat down. "The facts are not in dispute," he said to the hall. "They have each said so."
```

**114. F-17**

FIND
```text
They write home once a month, through Kirie. Every spring this bench sits again and hears them."
```
REPLACE
```text
They write home once a month, through Kirie. Every spring this bench sits again and hears them."

There were eleven children in the rows. He made himself find each one. "Nobody goes alone who is under sixteen," he said. "Any mother or father who wants to go with them, goes. The first child whose hands the healer can close for good comes home the same day."

At the back of the hall a thin woman stood up with a rag doll in her hand. It was the mother from house nine. She was silent. She only stood, so that he could see her, and Kirie wrote her down.
```

### Chapter 384

`arc25-converts/chapter_384.md`

**115. F-17**

FIND
```text
*Hatsu, house fourteen, age not known. The white tree. 16 March.*
```
REPLACE
```text
*Hatsu, house fourteen, age not known. The white tree. 16 March.* Beside it, very small, in Kirie's hand, was one more word. *Kotone.*

It had no column. Natsu had asked her what it was. "Something she kept for me," Kirie had said, and gone out to her boat.
```

**116. F-16**

FIND
```text
Under them were a hundred and six names,
```
REPLACE
```text
Under them were ninety-seven names,
```

**117. F-17**

FIND
```text
*with Mitsu, by her asking.*
```
REPLACE
```text
*with Mitsu, by her asking. Mother too, by her own.*
```

**118. F-16**

FIND
```text
Below the hundred and six there was one more name
```
REPLACE
```text
Below the ninety-seven there was one more name
```

### Chapter 385

`arc26-battalions/chapter_385.md`

**119. F-19**

FIND
```text
Enough to light one other person." He turned round. "And that person, for three nights, has a little of it. And so on."
```
REPLACE
```text
Enough to light two other people, if they're quick." He turned round. "And each of those two, for three nights, has enough for two more. And so on."
```

**120. F-19**

FIND
```text
"One lost the feeling in both hands. One died."

Kurotsuchi swore under her breath. Chōjūrō shut his eyes.
```
REPLACE
```text
"One lost the feeling in both hands. One died."

Kurotsuchi swore under her breath. Chōjūrō shut his eyes.

"How long have you known that?" said Sakura.

"Nine days. I went and sat with the mother. I should have come to you first."

"Yes," said Sakura. "You should."
```

**121. F-19**

FIND
```text
"and every lit person can light one other. Say they do it in the first three nights. Say we wait for the week, and the soil, and the medic, so call it six weeks for a round."
```
REPLACE
```text
"and every lit person can light two others. Say half of them won't, or can't. Say we wait for the week, and the soil, and the medic. Then the whole count doubles, and call it six weeks."
```

**122. F-19**

FIND
```text
"It starts with you," Shikamaru said. "Every chain. You know that."
```
REPLACE
```text
"It starts with you," Shikamaru said. "The first chain. After that any Kindler can start one. You know that."
```

### Chapter 386

`arc26-battalions/chapter_386.md`

**123. F-19**

FIND
```text
She'd underlined *anybody* twice.
```
REPLACE
```text
She'd underlined *anybody* twice.

The first one said one light each, for the trial. Kakashi thought the spark was good for two. She would believe in two when she had seen one.
```

### Chapter 387

`arc26-battalions/chapter_387.md`

**124. F-21**

FIND
```text
" It came down the line
```
REPLACE
```text
"It came down the line
```

### Chapter 388

`arc26-battalions/chapter_388.md`

**125. F-01**

FIND
```text
and it whispered round their shins, and the old bull was a dark shape on the rise to the north, chewing, watching them go.
```
REPLACE
```text
and it whispered round their shins. On the rise to the north a great dark shape stood chewing, and watched them go.

The old bull had come up out of his own grave the autumn before. He rooted like a tree, and he had died like one, down to the ground and no further. Kenzō had set the stone on that mound with his elbows. The first evening he saw those horns against the sky, he had sat down in the road.
```

**126. F-01**

FIND
```text
"Six years he's drunk at the bend every evening. He hasn't been down since June."
```
REPLACE
```text
"Every evening since he came back, he's drunk at the bend. He hasn't been down since June."
```

### Chapter 389

`arc26-battalions/chapter_389.md`

**127. F-19**

FIND
```text
Thirty-one thousand on the last night of April. Sixty-two by the middle of June. A hundred and twenty-five by the end of July. Two hundred and fifty by September. Half a million by the end of October, near enough.
```
REPLACE
```text
Thirty-one thousand on the last night of April, and hardly more in June, while Sakura tested. Then two lights each, and seven links to a chain. Sixty-two by the end of July. A hundred and twenty-five by the end of August. Two hundred and fifty in September. Half a million by the end of October, near enough.
```

**128. F-19**

FIND
```text
There had been a man, the headman said. A traveler. He'd been lit in the Leaf's rings in the summer, a proper chain, link three; he had the paper to show it.
```
REPLACE
```text
There had been a man, the headman said. A traveler. He'd trained for a Kindler at the Leaf's rings in the summer, forty watched lights out of the hundred, and been sent home for taking money; he had the paper to show the forty.
```

**129. F-19**

FIND
```text
Her own palm had the Count's brand on it, the old raised script that had never faded.
```
REPLACE
```text
Her own palm had been burned for her when she was six, and she knew what fingers do when nobody makes them straighten.
```

### Chapter 390

`arc26-battalions/chapter_390.md`

**130. F-20**

FIND
```text
Forty-three said yes."
```
REPLACE
```text
Four hundred and thirty said yes."
```

**131. F-20**

FIND
```text
"One in twenty-three," said Kurotsuchi. "We need a hundred million in the field. That means lighting two billion people. That's every grown man and woman in the world, near enough."
```
REPLACE
```text
"Two in five," said Kurotsuchi. "We need a hundred million in the field. That means lighting a quarter of a billion people. That's every second grown man and woman in the five nations, near enough."
```

**132. F-20**

FIND
```text
"The Sand has two hundred thousand people. A quota on two hundred thousand is every herder
```
REPLACE
```text
"The Sand has nine million people. A quota on nine million is every herder
```

**133. F-20**

FIND
```text
"Two billion of them, or a hundred million, or whatever you get.
```
REPLACE
```text
"A quarter of a billion, or a hundred million, or whatever you get.
```

**134. F-11**

FIND
```text
It works because Madara went quiet in the hills and Naruto and I decided to let it work. If we want a thing done, you can't stop it. If we don't, you can't make us." He took his finger off the map. "So pick a different law."
```
REPLACE
```text
You can outvote me on roads and stones and grain. But it's our hands, and I won't put mine on somebody who's crying." He took his finger off the map. "So pick a different law."
```

**135. F-11**

FIND
```text
He had seen Sasuke do this four times now in this room, and each time it was the same: the silence afterward, and every face round the table quietly working out what was left.
```
REPLACE
```text
He had seen Sasuke win an argument this way before. It was always the same: the silence afterward, and every face round the table quietly working out what was left. He was right this time. That didn't make the silence any better.
```

**136. F-20**

FIND
```text
"One in twenty-three who asked is worth five who didn't. Count that."
```
REPLACE
```text
"One who asked is worth five who didn't. Count that."
```

### Chapter 392

`arc26-battalions/chapter_392.md`

**137. F-21**

FIND
```text
"Safer for her than for anybody," he said. "It's her own eye. It only needs reminding."
```
REPLACE
```text
"Safer for her than for anybody," he said. "It's her own eye. It only needs reminding."

"The law says twelve."

"For lighting. She was born lit." He waited. "Okabe would say you're right to ask, though. So ask her too. Twice, a day apart."
```

### Chapter 393

`arc26-battalions/chapter_393.md`

**138. F-21**

FIND
```text
"I was a magistrate forty years," he said. "In Iron. I wrote men down
```
REPLACE
```text
"I've sat on a bench forty years," he said. "Twenty-six of them in Iron. I wrote men down
```

**139. F-21**

FIND
```text
"Forty years of writing down the worst day of a man's life. That was the job."
```
REPLACE
```text
"Twenty-six years of writing down the worst day of a man's life. That was the job."
```

### Chapter 395

`arc26-battalions/chapter_395.md`

**140. F-21**

FIND
```text
"Three hundred and ninety-six!" she called down. "Ninety-seven!"
```
REPLACE
```text
"Three hundred and ninety-seven!" she called down. "Ninety-eight!"
```

### Chapter 396

`arc26-battalions/chapter_396.md`

**141. F-21**

FIND
```text
He put it away and looked up.
```
REPLACE
```text
He put it away and looked up. The right hand still had its bandage. Four hundred people had seen it by now, and four hundred people had been told it was a burn.
```

### Chapter 397

`arc26-battalions/chapter_397.md`

**142. F-21**

FIND
```text
Tokuma did it this month.
```
REPLACE
```text
Tokuma did it, most months.
```

**143. F-12**

FIND
```text
Masu's man from the steel yards at Greenreach,
```
REPLACE
```text
Masu's man from the steel yards at Tōgeshita,
```

**144. F-21**

FIND
```text
on the Gate Hall floor, with his grandmother eight months dead.
```
REPLACE
```text
on the Gate Hall floor, with his grandmother three weeks dead.
```

**145. F-21**

FIND
```text
Ryōji was in the east bay. He had been there since the first of March of last year.
```
REPLACE
```text
Ryōji was in the burial ground over the river, under a stone their father had cut. He had been there since the first week of March of last year.
```

### Chapter 398

`arc26-battalions/chapter_398.md`

**146. F-20**

FIND
```text
He put his thumb on the First. The space beside it was empty.
```
REPLACE
```text
Two in five had said yes, the winter Okabe wrote the laws. By this spring it was better than half. Natsu thought he knew why. People wouldn't go for the Council, he said. They would go because the one who had lit them was going.

There had been twelve Kindlers in those days. There were nine hundred now, and sage ground on eleven worlds, and the rings at Stillwater alone sat three hundred thousand a night.

He put his thumb on the First. The space beside it was empty.
```

### Chapter 399

`arc26-battalions/chapter_399.md`

**147. F-21**

FIND
```text
Since the spring the gray had stopped at the shoulder.
```
REPLACE
```text
Since the winter before last the gray had stopped at the collarbone.
```

### Chapter 400

`arc26-battalions/chapter_400.md`

**148. F-21**

FIND
```text
Twenty-six outposts. Twenty-six bells, every morning, from the first bay at the north end of the hall to the twenty-sixth at the south, where the Frost's ice world kept its ring in a pit of straw.
```
REPLACE
```text
Twenty-six outposts. Twenty-six bells, every morning, from the first bay at the north end of the hall to the last at the south, where the Frost's ice world kept its ring in a pit of straw.

The outposts were numbered in the order they were won, and the bays by what would fit through them. So Nineteen rang in the ninth bay, the wide one, for the timber wagons, and new clerks cried over it.
```

**149. F-21**

FIND
```text
 A birth. No name given.
```
REPLACE
```text
A birth, and a name added a year later in a different ink.
```

### Chapter 438

`arc29-eve/chapter_438.md`

**150. F-12**

FIND
```text
Eleven days at the forge at Greenreach,
```
REPLACE
```text
Eleven days at the forge at Tōgeshita,
```

### Chapter 451

`arc30-the-sky-opens/chapter_451.md`

**151. F-01**

FIND
```text
For six years, every night, the Old Bull had come down out of the forest and lain across this door.
```
REPLACE
```text
For six years, all but the season he spent in the ground, the Old Bull had come down out of the forest every night and lain across this door.
```

## Part 2. Fixes that need writing

Do these after Part 1. Each one gives the goal, the place and the limit. The words are yours.

### W-01. Kirie finds out about Hatsu
- **Where:** 382, before the hall opens, or a short scene at the start of 383 or 384. 300 to 500 words.
- **Problem:** 374 is the best chapter of the arc. Hatsu kept Kirie's real name for thirty years, used it to hook her, and died saying it. 381 ends with "Someone would have to walk up the hill road and knock". Nobody knocks. Kirie is in ten of the next chapters, and it never comes up.
- **Write:** Hinata tells her what the lips said. Kirie does not cry in front of her. Later Toma says the name out loud, flat, the way he did in the boat, and she says whether she wants it.
- **Limit:** she keeps the name Kirie. Hatsu is not forgiven, and she is not only a villain either. Part 1 already puts *Kotone* in the register (F-17), so the scene should lead to that line.

### W-02. Give the trial one real answer
- **Where:** 382.
- **Problem:** Okabe demands "each of them, separately". The chapter gives one sentence for everybody, in one evening. F-17 says he heard them one at a time first. That closes the hole, but the reader still never sees one hearing.
- **Write:** 200 to 300 words of one hearing, earlier in the three weeks. Pick somebody small: the younger wash-house sister. Okabe asks her one question she can't answer.
- **Limit:** keep Gonzō's speech and the cooper's wife as they are.

### W-03. Somebody has to lose the argument with Kurotsuchi
- **Where:** 377 or 382.
- **Problem:** in 375 the Council votes for a wall. Sasuke cancels the vote. The bell rings before he can act. That night a boy dies, 33 of the Mist's people are drained and the enemy gets away to sea. Nobody at the table ever says, "You overruled us and this is what it cost."
- **Write:** six to ten lines. Kurotsuchi says it to Sasuke, once, quietly. He does not defend himself. He may still think he was right.
- **Limit:** no speech about power in reply. This is the cost that D-81 asks for.

### W-04. Toki's secret needs one push in the middle
- **Where:** 343, 347 or 352.
- **Problem:** from June to December, Kakashi, Sasuke, Okabe, the Raikage and Fuyuko all notice his hand. Each one notes it and says nothing. The payoff in 367 to 369 is excellent. The middle is the same beat five times.
- **Write:** let one person ask him straight, and let him lie to their face. Okabe is the best choice, because Toki copies records and Okabe reads them. Then cut two of the other pocket beats.
- **Limit:** nobody learns the truth before 367.

### W-05. Kenzō and Hibiki, one line each, about the bull
- **Where:** any chapter at Greenreach between 338 and 380.
- **Problem:** F-01 makes the Old Bull grow back from his roots. 335 plants a green shoot and 388 tells it afterward. The reader should see it once.
- **Write:** 100 to 200 words. The calf has stopped standing at the moon stones, and Hibiki goes to find out why.

### W-06. More of the two leads
- **Where:** 351 to 400.
- **Problem:** Sasuke has four of these fifty chapters and Naruto has three. From 381 to 398 neither man leads a chapter except 391.
- **Do:** move the point of view of two chapters. 388 (the tired ground) works as Naruto. 390 (the war laws) works as Sasuke, sitting there while Okabe gives the better answer.
- **Limit:** ask Umair first. This is a rewrite of two good chapters.

### W-07. One pass for habits
- **Last lines:** 92 of the 100 chapters end on a single short line. Let about twenty end one paragraph earlier, on an action. Leave 305, 315, 326, 329, 372, 374, 380, 387, 392 and 400 alone.
- **Hands:** the word comes 7.1 times per 1,000 words in 385 to 400, against 5.4 in 201 to 300. Cut hands in laps, hands flat on tables and hands in sleeves.
- **"Kurotsuchi's face went red to the ears":** 382 and 390, and Natsu goes red to the ears in 398. Keep one.
- **Boots on the chair rung:** 343, 385 and 392. Keep two.

## Part 3. Leave these to Umair

Part 1 already uses the default. If he says no, undo only the tag named.

| Question | Default used | Tag |
|---|---|---|
| Does the Old Bull come back? | Yes. The plan says he regrows from his roots, and 454 needs him alive | F-01 |
| Who died on the *Kawasemi*? | A new captain, Shiori. Nagisa took over her ships and lives, because 465 to 468 use her | F-02 |
| Where were Sasuke and Naruto during Saltglass? | At Greenreach, waiting for him to come back there | F-04 |
| What is the village near the quarry called? | Tōgeshita, "below Tōge". The name is not used anywhere else | F-12 |
| How does one spark become a hundred million? | Each lit person can light **two** others, seven links deep. One chain is then up to 127 people | F-19 |
| How many people live in the five nations? | About half a billion adults. The Sand has nine million people | F-20 |
| How often may the leads say nobody can stop them? | 356, 375 and 399 stay. 343 and 390 change | F-11 |
| Do children go to the moon with the converts? | Yes, with a parent who chooses it, until the healer can close their hands | F-17 |

## Part 4. Before you say you are done

- Search 326 to 470 for `Nagisa`. She must be alive in every line, and never on the *Kawasemi*.
- Search 353 to 440 for `Greenreach`. Every line must make sense for a different world.
- Search 375 to 384 for `ninety-eight`, `hundred and seven` and `hundred and six`. The numbers are 86 at the roots, 98 in the hall and 97 on the moon list.
- Search 385 to 400 for `twenty-three`, `two billion` and `two hundred thousand`. None may be left about people or volunteers.
- Search 301 to 400 for `Daichi`. He has one hand, the right.
- Read 371 to 384 in one sitting, then 385 to 391. Most of the changes meet there.
- **Not checked by Claude:** chapters 401 to 598 were searched by keyword only. If you change a fact, search for it there too.
- Add new rules to `DECISIONS.md` only after Umair agrees. The next free number is D-98.
- Leave a comment on PR #62 with: the chapters you changed, every replacement you reworded, everything you skipped and why.
