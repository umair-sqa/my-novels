# Chapter 1, writer report (draft v6)
File: `_pipeline/drafts/chapter_01_v6.md` · SHA-256: b49dc5c31dc508e4f809ec18a1bde536555553504f9f5c482f18324133fe586c · Words: 2,136 · Date: 16 Dec 2026
Continues from: nothing (first chapter of the rewrite). Base text: `chapter_01_v4.md` (SHA 3ad57267...). Plan used: `plans/ch01_rewrite_plan_proposal.md`. Style: the new guide in `voice.md` (adopted on trial after Umair said "try it"), full text in `rewrite/STYLE-GUIDE-DRAFT.md`.

## What changed from v4 (style only; same events, same order)
- **Feelings are never said or named.** Kept every spoken want and order; replaced the narrator's named feelings ("crooked and frightened", "he hated being found interesting") with faces and bodies (sweat in the collar, a grin twitching at the corners).
- **No mid-fight flash-forwards.** Cut "Naruto told him later that he moved..." and "Sasuke kept that laugh. On bad nights, years later...". The remembered frame stays only at the opening ("Sasuke remembers the hands").
- **Narrator asides cut:** "Sasuke filed that away without knowing why"; "fluency was faster than words"; the Orochimaru sword lesson.
- **Itachi backstory** cut from a paragraph to one sentence between Zetsu's taunt and Sasuke's line. Sakura's grab at his sleeve now shows he moves before anyone can stop him.
- **Faces at every turn:** Madara's brow at the stab; Naruto's open mouth at the chains and his nod before the plan; Sakura's tight mouth as the beasts go in; Kakashi's head turning once toward Obito; Naruto's shaking fists and Kakashi's still kunai during the speech; Sasuke's loose grip on Kusanagi during the "one law" pull.
- **Sasuke short but hot:** "You will." to Madara; "Then quit talking, and stand next to me."; one dry exchange with Kakashi.
- **Madara** now looks down at the four of them before he speaks.
- **Ending** lands on a person: Naruto's hand on Sasuke's shoulder, "Don't look at it!", then the crescent burning.

## What happens
1. The Sage's gift; Madara takes Obito's Rinnegan; the statue's chains go for the beasts. Naruto draws Madara's eye, Sasuke swaps in and stabs him. Madara shrugs it off, a Susanoo rib throws Sasuke, two ribs break. Naruto and Sasuke agree to stop him.
2. Sakura and Kakashi arrive. The statue swallows the nine and pours into Madara. Sakura heals Sasuke's ribs.
3. Madara becomes the host; Black Zetsu leaves for the other eye. Madara's speech (one law, then the dream). For one breath the idea of one hand pulls at Sasuke. Naruto answers. Zetsu taunts Sasuke with Itachi; arrow plus Rasenshuriken cracks Madara's Susanoo; Madara laughs. Zetsu brings the eye, the third eye opens, the moon turns red.

## Chapter architecture
Sasuke POV, close third, past tense, three sections. Turning point: Madara becomes the host. Pressure: the beasts taken, then the dream. Consequence: Sasuke's first crack in Madara's armor. Ending line: the crescent burns in his palm as the moon turns red.

## Defaults used (not yet approved)
- Opens on the field (the moon), not the canon run-up. Umair hasn't answered this yet.
- Plot carried over from v4 unchanged. Flags from earlier notes still stand: Zetsu's Itachi taunt, Madara's "I don't know your face" and the wording of his speech go beyond canon before the Tsukuyomi, and the arrow plus Rasenshuriken combo is not checked against canon. His rule is canon exactly until the Tsukuyomi, so these need his call.
- Under the 3,000-word target (2,000 per chapter is proposed, not confirmed).

## New lore
None.

## Checks
`prose_gate.py --chapter 84 _pipeline/drafts/chapter_01_v6.md` (same setting as v4):

| Check | Result |
|---|---|
| style limits and length | WARN (2,136 under target 3,000) |
| process words | PASS |
| canon rules | PASS |
| em_dash | PASS |
| en_dash | PASS |
| pivots | PASS |
| paragraphs | WARN (4 dialogue paragraphs of 5 to 6 sentences; v4 had 13) |
| n-gram overlap | PASS (0 seven-word runs, 0 six-word echoes, 101 files) |
| non-ASCII | PASS |

Verdict: PASS. Longest paragraph 59 words. SHA-256 b49dc5c31dc508e4f809ec18a1bde536555553504f9f5c482f18324133fe586c. `chapter_shape.py`: no WATCH lines.
