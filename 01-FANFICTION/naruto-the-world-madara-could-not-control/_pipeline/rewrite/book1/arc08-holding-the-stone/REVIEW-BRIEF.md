# Arc 8 review and fix brief (for a helper agent)

You are the arc editor for Arc 8 (chapters 95 to 110, folder arc08-holding-the-stone/). Read first: ../STYLE-GUIDE-DRAFT.md, ../../voice.md, arc08-holding-the-stone/plans/arc08_map.md, arc07-tomi/HELPER-BRIEF.md (hard rules and the "Lessons from Arcs 7 and 8" section), arc07-tomi/chapter_94.md, then all of 95 to 110 in order.

## Write the review
Save reviews/arc08_review.md: per chapter, 3 to 6 lines (what works, what fails, the fix you made). Then a short arc section: continuity, pacing, character voices, whether each chapter's hook pays off in the next.

## Fix these, editing the chapter files in place
1. Hand-offs: each chapter opens where the last one's final line left it, and does its own map beat once. Check 103 to 104 (Suzu's iced arms), 104 to 105 (the letter at the stone), 106 to 107 (the hearing set for 1 September at noon), 108 to 109 (every marked palm lit), 109 to 110 (Kenzō found on the stone at dawn).
2. Endings: every chapter ends on its hook line or one short line after it. Cut summary or mood paragraphs that trail after the hook. Check 104 and 106, whose last paragraphs run long.
3. Named feelings: characters never name a feeling, in narration or dialogue. Replace each one with what the face, hands or body do.
4. Repetition: phrases that recur across chapters (the stone held, clause nine weather, the hum went on, the ring) should not appear more than twice per chapter.
5. Keep what is good. Do not change plot facts in the map, names, or dates. Kakashi has two ordinary eyes (healed in year one). Never name Black Zetsu in this arc.

## Rules
- Every chapter you touch must still PASS: cd rewrite/book1 && python3 check.py arc08-holding-the-stone/chapter_NN.md (verdict on line 2). At least 2,000 words; fix by rewriting, never by padding after the hook.
- Never write Kaguya, Otsutsuki or last Uchiha. US spelling. No em or en dashes.
- Touch only arc08-holding-the-stone/chapter_95.md to chapter_110.md and reviews/arc08_review.md.
