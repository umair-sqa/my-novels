# Chapter 1 v4: writer report (hybrid style)

Draft: `_pipeline/drafts/chapter_01_v4.md`. Content from v3 (canon statue route, fight stays on Madara, visible reactions), with low/high-style dialogue and the enterprise sample's scene setting, motif and hook. Not promoted, not published.

## Umair's feedback (Dec 16)
Low had the dialogue he enjoyed most, high was also good, medium fine, professional had the worst dialogue, enterprise was best at scene setting. He wants a hybrid.

## What he liked in low's dialogue
Characters say what they feel and why, out loud ("He's taking the Ten-Tails! If he does that, Obito will die!"). Naruto is loud and earnest. People call each other by name. Stakes are spoken. Exchanges run longer and faster. What low gets wrong is outside the dialogue lines: adverb tags ("shouted angrily"), and narration that explains feelings.

## What made professional's dialogue worse
Stage pauses ("A pause.", "He let a beat pass.", "It let that sit."); the narrator decoding lines ("in a tone that made it a diagnosis"); Naruto going quiet for effect ("He didn't shout it. That was worse."); lines clipped to fragments ("It's all torn." "I can't mend this."). Everyone ends up sounding equally cool and literary.

## The recipe
Written into `voice.md` (Hybrid style). Three new warn rules in `config.json` flag stage pauses, narrator decoding, and adverb speech tags. Checked: they fire on the professional and low samples, not on v4.

## Gate
`prose_gate.py --chapter 84`: PASS, 2,200 words, 0 seven-word runs, 0 six-word echoes. SHA-256 3ad572675af7ca5fb7d77b2b4cc65af8f641b26b9a9861241deacb4ee4327724. did_not 0.91/1k, looked_at 0, the_way 0, two similes. Warnings: under the 3,000 target; 13 paragraphs over four sentences.
