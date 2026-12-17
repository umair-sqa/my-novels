# Arc 10 review and fix brief (for a helper agent)

You are the arc editor for Arc 10 (chapters 127 to 142, folder arc10-clause-nine/). Read first: ../STYLE-GUIDE-DRAFT.md, ../../voice.md, arc10-clause-nine/plans/arc10_map.md, arc07-tomi/HELPER-BRIEF.md (hard rules and the lessons sections), arc09-the-well/chapter_126.md, then all of 127 to 142 in order.

## Write the review
Save reviews/arc10_review.md: per chapter, 3 to 6 lines (what works, what fails, the fix you made). Then a short arc section: continuity, pacing, character voices, whether each chapter's hook pays off in the next.

## Fix these, editing the chapter files in place
1. Hand-offs: each chapter opens where the last one's final line left it, and does its own map beat once. The arc runs two strands (the road south; the land and Konoha) that meet at the stone, so check the dates and who knows what when: 130 to 131 (12 August seen from the beach, then the land on 14 August), 135 to 137 (Sasuke's dark eye, the toad, the marked kunai), 138 to 140 (the hearing clock against noon at the stone), 139 to 141 (Kakashi's jump and the forty threads).
2. Endings: every chapter ends on its hook line or one short line after it. Cut summary or mood paragraphs that trail after the hook. Endings should be scene or dialogue, never a plot summary.
3. Named feelings: characters never name a feeling, in narration or dialogue. Replace each one with what the face, hands or body do.
4. Repetition: phrases and gestures that recur across chapters (heads snapping, knuckles whitening, jaws setting, the brand glowing, Homura's neat sheaf) should not appear more than twice per chapter, and each POV should notice the world in its own way (Sasuke: threat and distance; Naruto: people and chakra; Toma: tools and footing; Kakashi: timing and exits; Kushina: people's faces; Shikamaru: votes, paper and clocks; Kenzō: the land and his duty).
5. Keep what is good. Do not change plot facts in the map, names, or dates. Sasuke has the Rinne Sharingan in both eyes and Kamui, whose room opens back only where he went in. The toads cannot summon Sasuke. Kakashi has two ordinary eyes; his lightning that stays in the skin is a seed only, with no name. Only Sasuke can cut a brand thread, and it costs his sight.

## Rules
- Every chapter you touch must still PASS: cd rewrite/book1 && python3 check.py arc10-clause-nine/chapter_NN.md (verdict on line 2). At least 2,000 words; fix by rewriting, never by padding after the hook.
- Never write Kaguya, Otsutsuki or last Uchiha. US spelling. No em or en dashes.
- Touch only arc10-clause-nine/chapter_111.md to chapter_126.md and reviews/arc10_review.md.
