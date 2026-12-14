# The Shadow That Cultivates: voice

Sources: worldbuilding/story-bible/story_bible/voice_notes.md (VN), story_identity.md (SI), genre_addendum.md (GA),
chapter plans Ch20–23 (PLAN n), and the chapters themselves (quotes cited as chN, from `chapters/`).

- **POV and tense:** close third person, Shen Li only, past tense. Intimate to his senses and fears; no head-hopping
  (VN). He knows only what he observes; the narration never claims more ("That was all he knew of the night, and he
  took care not to pretend he knew more", ch22).
- **Sentence rhythm:** clear, concrete, mobile-friendly; short lines under pressure; dry understatement and small
  personifications of objects, weather and his own body. Humor dry and rare, never undercutting dread (VN; SI
  §Tone boundaries). Typical:
  - "Eleven boys breathed in the dark. Shen Li could hear every one of them and see none." (ch22)
  - "A debt nobody would collect was only rice, and he had never yet seen rice improve by being stared at." (ch23)
  - "He went on. Seven, eight, nine. The floor was cold enough to have opinions." (ch22)
- **Paragraphs (Guidelines v1, Oct 31):** 1–4 sentences, rarely over ~70 words, one idea each, dialogue on its own
  line, at most two exposition paragraphs in a row, no recaps, every transition carries a change (VN). Since Ch19 no
  published paragraph exceeds 70 words.
- **How each lead talks** (VN "Dialogue: Shen Li spare; Mei precise; Zhao loud; Yun soft-precise"):
  - Shen Li: spare, true and short, formal with elders. "I did, warden." … "I was cold." (ch22); "I'm colder." (ch22)
  - The shadow: never speaks aloud; cold italic half-phrases, rare, never glossed. *Solve him.* (ch3, ch5);
    *He would have killed you later.* (ch3); *Advance.* (ch23, its only words that chapter)
  - Mei Quan: precise, clerk's cadence, offers only what she can prove. "I answer what I can prove," Mei said.
    "That's the whole of my trick. It's a poor trick for a liar." (ch12)
  - Zhao Ren: loud, public, plays to the audience, true facts bent. "Awake all night," … "Some of us sleep,
    warden." (ch21); "Some of us sleep with clean hands." (ch7)
  - Elder Yun He: soft, exact, questions that land as verdicts; since Ch19 the narration calls him "the elder".
    "I didn't ask for stories. I asked for books." (ch12); "So you stay where I can count you." (ch19);
    "Darkness keeps receipts, Shen Li. It doesn't always write the name clearly." (ch7)
  - The warden: grunts, writes everything down to cover himself (since Ch21). "Charity," the warden said.
    "Breathing?" (ch1); "Back by the midday line," (ch23)
  - The herb auntie: blunt, mutters. "Nobody's cheaper than somebody," (ch20); "And I'm to wash wounds in prayers,
    in the meantime?" (ch23)
  - Fen: few words, low, to the air rather than a face. "It stood. It stood without you." (ch1)
  - The junior (Yun He's "pen"): one sentence at a time, "in the voice of a man reading a label" (ch13). "Good
    hand," (ch12)
- **Recurring images and callbacks:** light and shadow geometry (where light makes the shadow look obedient);
  lamps, hooks and the lamp leash; ledgers, receipts, bills, debts and interest (titles "Receipts in the Dark",
  "Invoice", "Debt"); counting (knots, boards, brush strokes, drips, bowls, paces); the knot-cord on the left wrist;
  ash and the ash strip; chalk ranks; the shutter and its latch strip; gray robes; "the lean" at his heels that
  "tries the hinges"; the cold hearth where the ember was (since Ch16); "within call". Title callbacks are earned
  and spaced: "What I Can Prove" (Ch6) → "…, Again" (Ch14); "The Kindest Kill" (Ch10) → "…, Revisited" (Ch23);
  "where I can count him" (Ch12) → (Ch19). VN motifs: shutters, chalk ranks, ash, lanterns.
- **Title format:** `# Chapter 23: Kindest Kill, Revisited` (Ch10 onward: "Chapter N", colon, title). Ch1–9 used
  `# Chapter 1 — The Shadow Stood First` (em dash), now banned. Titles are short: a noun phrase or a callback.
- **Section separator:** none. "Scene breaks: No markers; transitions carry scene changes" (VN); "No scene-break
  markers" (PLAN 20–23). Ch9–19 used `---`; Ch1–8 and Ch20–23 have none. The single `---` at the end of every
  imported chapter file is an import artifact (see below), not a scene break.
- **Imported file wrapper (do not copy into drafts):** every file in `chapters/` starts with a blank line; Ch1–9
  have an HTML version comment on line 2 (`<!-- v8c · 2026-10-23 · … -->`); Ch1–22 end with
  `<!-- END SOURCE: shadow_rewrite/… -->` and `---`. These come from the export split (MANIFEST.md). Asked in config
  whether promoted chapters should match.
- **Typography:** curly quotes and apostrophes only; italics for thought, the shadow's half-phrases, and knot
  labels (*The minute.*); no em or en dashes since Ch18; no system panels or brackets.
- **Spelling:** US ("gray", "color", "toward"). Ch12–16 drifted to "grey" (30 times).
- **Length:** target 3,100–3,400 words, beats summing to 3,250 (PLAN 21–23); minimum 3,000 body words (SI §Serial
  plan; STATUS "Chapter band minimum 3,000 words (body only)"). Config: `target_words` 3100, `min_words` 3000.
  Published Ch19–23: 3,203 / 3,092 / 3,186 / 3,157 / 3,258 words (mean 3,179); all 23 chapters mean 3,350, min 3,023
  (`style_check.py` counts include the title line and import wrapper, about 15 words).

## Baseline style rates (style_check.py, setup 2026-11-09)

Last five published chapters (Ch19–23), per 1,000 words; config limit in brackets.

| Measure | Ch19 | Ch20 | Ch21 | Ch22 | Ch23 | Mean | All 23 mean | Limit |
|---|---|---|---|---|---|---|---|---|
| did not + didn't | 3.75 | 4.53 | 1.57 | 3.17 | 1.84 | 2.97 | 3.69 | 3.5 (default; over in 17 of 23 chapters) |
| looked at | 1.56 | 2.59 | 4.39 | 1.90 | 0.92 | 2.27 | 1.96 | 1.2 (default; over in 18 of 23) |
| the way | 0 | 0 | 0 | 0 | 0 | 0 | 0.03 | 0.6 default; banned since Ch11 |
| em dash | 0 | 0 | 0 | 0 | 0 | 0 | 0.36 | 1.5 default; banned since Ch18 |
| very (count) | 2 | 2 | 6 | 0 | 4 | — | — | ≤8 per chapter (Ch23 plan said 0) |
| didn't (count) | 12 | 14 | 5 | 10 | 6 | — | — | ≤15 per chapter |
| "like a/an", "as if/though" (count; simile proxy only) | 1 | 2 | 3 | 3 | 0 | — | — | similes ≤4 by reading |

Both default limits that fail are flagged for the author in `config.needs_author_confirmation` rather than relaxed.
