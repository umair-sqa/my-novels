# Arc 7 review and fix brief (for a helper agent)

You are the arc editor for Arc 7 (chapters 81 to 94, folder arc07-tomi/). Read first: ../STYLE-GUIDE-DRAFT.md, ../../voice.md, arc07-tomi/plans/arc07_map.md, arc07-tomi/HELPER-BRIEF.md (hard rules), arc06-trial-and-the-border/chapter_80.md, then all of 81 to 94 in order.

## Write the review
Save reviews/arc07_review.md: per chapter, 3 to 6 lines (what works, what fails, the fix you made). Then a short arc section: continuity, pacing, character voices, whether each chapter's hook pays off in the next.

## Fix these, editing the chapter files in place
1. Sequencing of 90 to 93 against the map. Ch 91 must end on its hook (Kirie on the quay, calm, raises her branded hand and the sleepwalkers stop). The Tallyman's escape belongs at the end of 92 (his boat slips out toward the ice) and the chase is 93. Right now 91 already starts the chase and 92 is already in the boat. Move or rewrite scenes so each chapter does its own map beat once, and the next chapter opens where the last hook left off.
2. Endings: every chapter ends on its hook line or one short line after it. Cut summary or mood paragraphs that trail after the hook (88, 89, 90, 92 trail now). Ch 94 ends on Akane's mother being alive, with Uchiha Haruka's name.
3. Named feelings: characters never name a feeling, in narration or dialogue. Replace each fear, frightened, afraid, proud, angry, hated, grateful and the like with what the face, hands or body do. There are about six uses of "fear" in 89 to 94.
4. Repetition: phrases that recur across chapters (ink-dry, refused, honest dock, fire banked, the one who sleeps) should not appear more than twice per chapter.
5. Keep what is good. Do not change plot facts in the map, names, or dates.

## Rules
- Every chapter you touch must still PASS: cd rewrite/book1 && python3 check.py arc07-tomi/chapter_NN.md (verdict on line 2). At least 2,000 words; fix by rewriting, never by padding after the hook.
- Never write Kaguya, Otsutsuki or last Uchiha. US spelling. No em or en dashes.
- Touch only arc07-tomi/chapter_81.md to chapter_94.md and reviews/arc07_review.md.
