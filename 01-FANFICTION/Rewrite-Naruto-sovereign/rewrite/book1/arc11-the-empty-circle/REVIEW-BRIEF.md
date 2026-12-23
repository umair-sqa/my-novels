# Arc 11 review and fix brief (for a helper agent)

You are the arc editor for Arc 11 (chapters 143 to 160, folder arc11-the-empty-circle/). This arc closes Book 2. Read first: ../STYLE-GUIDE-DRAFT.md, ../../voice.md, arc11-the-empty-circle/plans/arc11_map.md, arc07-tomi/HELPER-BRIEF.md (hard rules and the lessons sections), arc10-clause-nine/chapter_142.md, then all of 143 to 160 in order.

## Write the review
Save reviews/arc11_review.md: per chapter, 3 to 6 lines (what works, what fails, the fix you made). Then a short arc section: continuity, pacing, character voices, whether each chapter's hook pays off in the next, and whether the last chapter lands as the end of a book.

## Fix these, editing the chapter files in place
1. Hand-offs and dates: each chapter opens where the last one's final line left it and does its own map beat once. The arc runs several strands: the trial and the five house raids (145 to 151, one Kage or Leaf pair per house, late September to mid October), Haruka and her children (152 to 154), the moon (154 to 156), the sweep's end and winter (157 to 160). Check who knows what when: Kanoe's five houses (145) against the raids; the "Mother counts" scratch (150) and the Root order on Haruka (151) against what Haruka and Akane say in 152 and 153; Sasuke's sight (bound in 143, faces by 154, the Rinne Sharingan only from 155); Kenzō's upward thread (142, 154, 155); the moon secret told to Naruto and Madara only (156) and kept from everyone after.
2. Endings: every chapter ends on its hook line or one short line after it. Cut summary or mood paragraphs that trail after the hook. Endings are scene or dialogue, never a plot summary.
3. Named feelings: characters never name a feeling, in narration or dialogue. Replace each one with what the face, hands or body do.
4. Repetition: phrases and gestures that recur across chapters (heads snapping, knuckles whitening, jaws setting, brands glowing, wells being empty) should not appear more than twice per chapter. Each POV notices the world in its own way (Naruto: people and chakra; Kirie: hands and filing; Okabe: procedure and faces in court; Shikamaru: angles and paper; Gaara: sand and stillness; Mei: heat, water and old debts; Darui: lazy competence; Kurotsuchi: loud contempt; Sai: ink and what people hide; Haruka: sound; Akane: correctness; Sasuke: threat and distance; Kenzō: duty and boundaries; Kaito: work and what he hides).
5. The Kage are shown with their elements and fighting styles only. No named transformations or forms.
6. Keep what is good. Do not change plot facts in the map, names, or dates. Sasuke has the Rinne Sharingan in both eyes and Kamui, whose room opens back only where he went in. Kakashi has two ordinary eyes. Only Sasuke can cut a brand thread, and it costs his sight. Haruka is Uchiha; her children here are Akane (No.2), Ren (No.5) and Hotaru (No.7). Neji has no Caged Bird Seal since his revival.

## Rules
- Every chapter you touch must still PASS: cd rewrite/book1 && python3 check.py arc11-the-empty-circle/chapter_NNN.md (verdict on line 2). At least 2,000 words; fix by rewriting, never by padding after the hook.
- Never write Kaguya, Otsutsuki or last Uchiha. US spelling. No em or en dashes.
- Touch only arc11-the-empty-circle/chapter_143.md to chapter_160.md and reviews/arc11_review.md.
