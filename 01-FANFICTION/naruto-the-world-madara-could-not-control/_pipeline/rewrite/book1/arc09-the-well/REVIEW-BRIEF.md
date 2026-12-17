# Arc 9 review and fix brief (for a helper agent)

You are the arc editor for Arc 9 (chapters 111 to 126, folder arc09-the-well/). Read first: ../STYLE-GUIDE-DRAFT.md, ../../voice.md, arc09-the-well/plans/arc09_map.md, arc07-tomi/HELPER-BRIEF.md (hard rules and the lessons sections), arc08-holding-the-stone/chapter_110.md, then all of 111 to 126 in order.

## Write the review
Save reviews/arc09_review.md: per chapter, 3 to 6 lines (what works, what fails, the fix you made). Then a short arc section: continuity, pacing, character voices, whether each chapter's hook pays off in the next.

## Fix these, editing the chapter files in place
1. Hand-offs: each chapter opens where the last one's final line left it, and does its own map beat once. Check 118 to 119 (the man on the rim), 120 to 121 (Zetsu's line to Madara), 121 to 122 (the ledger gone into the rock), 122 to 123 (Kirie's hand on the sealed floor), 125 to 126 (Haruka's "we are already late").
2. Endings: every chapter ends on its hook line or one short line after it. Cut summary or mood paragraphs that trail after the hook. Endings should be scene or dialogue, never a plot summary.
3. Named feelings: characters never name a feeling, in narration or dialogue. Replace each one with what the face, hands or body do.
4. Repetition: phrases and gestures that recur across chapters (heads snapping, knuckles whitening, the hum, the brand glowing, ink-stained thumbs) should not appear more than twice per chapter, and each POV should notice the world in its own way (Sasuke: threat and distance; Naruto: people and chakra; Kirie: weather and her own body; Toma: tools and footing; Haruka: sound and touch; Madara: very little, said flatly).
5. Keep what is good. Do not change plot facts in the map, names, or dates. Sasuke has the Rinne Sharingan in both eyes and Kamui, which is new to him. Madara has the Rinnegan in both eyes and carries the husk. Kakashi has two ordinary eyes. In this arc, Sasuke, Naruto and Madara may call the black creature Zetsu.

## Rules
- Every chapter you touch must still PASS: cd rewrite/book1 && python3 check.py arc09-the-well/chapter_NN.md (verdict on line 2). At least 2,000 words; fix by rewriting, never by padding after the hook.
- Never write Kaguya, Otsutsuki or last Uchiha. US spelling. No em or en dashes.
- Touch only arc09-the-well/chapter_111.md to chapter_126.md and reviews/arc09_review.md.
