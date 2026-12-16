# Chapter 1, writer report (draft v7)
File: `_pipeline/drafts/chapter_01_v7.md` · SHA-256: 9b4c941d0d9eb9dc814e055eb83ab237036426c13615feb066b2ea2fab9d3a2b · Words: 2,016 · Date: 16 Dec 2026
Continues from: nothing (first chapter of the rewrite). Plan used: `rewrite/ARC-PLAN.md` and `rewrite/DECISIONS.md` on branch rewrite/naruto-arc-plan-decisions (commit 03a32a2), Arc 1 chapter 1 beats, D-10, D-17, D-29. Style: the trial style guide in `voice.md`.

## What changed from v6
Umair's rule (Dec 16): "keep the canon until Madara releases the infinite tsukuyomi". v6 kept v4's events, which ran ahead of canon. v7 rebuilds the events to canon's last minutes, per the arc plan's chapter 1 row ("Madara returns with both Rinnegan and names what he would build. He casts. Sasuke's Susanoo shields Team 7 and Obito"):
- Madara is already the Ten-Tails' host when the chapter opens (the statue sealing happened before, as in canon). Cut the on-page statue and the beasts being reeled in after Hagoromo's gift.
- Cut Black Zetsu's Itachi and massacre taunt, Madara's "I don't know your face" and "Whose son are you?", and the Susanoo arrow with the Rasenshuriken (D-17).
- Added the canon beats D-10 lists: Naruto and Sasuke push Madara back; Madara takes Kakashi's Sharingan; Black Zetsu takes the second Rinnegan from Obito and brings it; Madara casts; Sasuke's Susanoo covers Team 7 and Obito.
- Madara's speech keeps canon's meaning (light and shadow, winners and losers, love breeding hate, the dream as the answer) in new words. No translated lines copied.
- Kept as inner thought (changes no events): Sasuke's one breath of seeing a world held by one strong hand.
- Ends on the arc plan's ending: everyone else on the field is asleep. Last beat: Madara's three eyes find the Susanoo and one brow goes up.

## What happens
1. Frame line. Hagoromo's gift remembered in a sentence. Madara as host under the moon. Naruto and Sasuke hit him together (swap, Kusanagi, Naruto's staff) and push him back. He vanishes.
2. Madara takes Kakashi's Sharingan; Sakura heals the socket. Black Zetsu peels off Obito with his Rinnegan and brings it to Madara, who puts it in.
3. Madara speaks, then casts. Sasuke's Susanoo covers the five of them. The moon turns red. Outside, every shinobi stands asleep and the Tree's roots crawl toward them.

## Chapter architecture
Sasuke POV, close third, past tense, three sections. Turning point: Madara gets both eyes. Pressure: the eyes, then the casting. Consequence: the world asleep, five awake. Ending line: Madara's brow goes up at the violet armor. Hook into chapter 2, the rematch.

## Defaults used (not yet approved)
- Opens on the field at the moon, with the run-up (statue, Gai, Hagoromo) only touched in passing. O-8 is still Umair's call.
- Staging details not checked against canon: the order in which Kakashi's eye and the second Rinnegan are taken, Lee kneeling over Gai, the Tree's roots reaching the sleepers right away, and the exact positions of Ino, Shikamaru and Hinata. Each is told lightly; correct them against the manga before promotion.
- Madara's backstory lines (brothers, Izuna, the village) are canon facts he states elsewhere in the series; placing them in this speech is a choice.
- Short of the 3,000-word target (2,000 per chapter is proposed, D-50).

## New lore
None.

## Checks
`prose_gate.py --chapter 84 _pipeline/drafts/chapter_01_v7.md`:

| Check | Result |
|---|---|
| style limits and length | WARN (2,016 under target 3,000) |
| process words | PASS |
| canon rules | PASS |
| em_dash | PASS |
| en_dash | PASS |
| pivots | PASS |
| paragraphs | WARN (1 dialogue paragraph of 5 sentences) |
| n-gram overlap | PASS |
| non-ASCII | PASS |

Verdict: PASS. Longest paragraph 59 words. `chapter_shape.py`: no WATCH lines.
