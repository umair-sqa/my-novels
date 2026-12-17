# Brief for a helper drafting Uchiha Sovereign chapters (Arc 7 onward)

You are drafting first drafts for Claude, who edits and checks them before anything is kept. Work only in this folder: `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/rewrite/book1/`.

## Read first
1. `../STYLE-GUIDE-DRAFT.md` and `../../voice.md` (the locked style).
2. `arc01-the-wars-last-night/chapter_01.md` (the style reference) and `arc06-trial-and-the-border/chapter_80.md` (the previous chapter).
3. `../ARC-PLAN-2.md` (the plan to the ending) and the arc map in `<arc folder>/plans/`.

## Write
- One file per chapter: `<arc folder>/chapter_NN.md`. Line 1: `# Chapter NN: Title`. Line 3: an italic place-and-date line, e.g. `*Tōmi harbor. 13 June, year three.*`. Sections split by a line with only `---`.
- 2,100 to 2,400 words. Close third person, past tense, one POV per section (POV in the map).
- Follow the map's beat and end on its hook. One clear turn per chapter.

## Hard rules (a chapter that breaks one is thrown away)
- No em dashes or en dashes anywhere.
- No pivot shapes: "X, not Y." / "instead of" / "No X. No Y." / "None of" / a sentence starting with "Not".
- Paragraphs of 1 to 4 sentences, never over 70 words. Dialogue on its own lines.
- At most 4 similes per chapter. Use "didn't" sparingly, "looked at" rarely, "the way" at most once.
- Characters never name their feelings. Show them on the face and body: hands, breath, jaw, eyes, posture.
- Sasuke is impulsive, proud, fierce, quick to act; never docile, never a clerk. Naruto is loud, warm, stubborn and funny. Each character speaks differently.
- Never write "Kaguya", "Ōtsutsuki" or "last Uchiha". US spelling.
- No recap openings. Open on a place, a person and a stake.
- Don't invent big new lore beyond the map. If a beat needs a small new fact, keep it small.

## Check
Run `python3 check.py <file>` from this folder. Line 2 must say PASS. Fix and rerun until it does.

## Commit
Commit only the chapter files and `<arc folder>/reports/chNN_helper.md` (three lines: what happens, anything you added, the check result).

## Lessons from Arcs 7 and 8 (read these)
- The map's hook column is a note to you, not text. Never paste it as the last line. Write the hook as a scene line in past tense, in the chapter's voice.
- End on the hook. No mood or summary paragraph after it.
- No named feelings anywhere, dialogue included: fear, afraid, frightened, angry, proud, hated, grateful. Show the face, hands, breath.
- Each chapter does its own map beat once; don't start the next chapter's beat.
- Give each POV its own way of noticing (from the Arc 8 ChatGPT review): Hinata sees chakra and anatomy, Hisame cold and hands, Akane positions and threats, Kenzō duties and boundaries, Sasuke threads and script, Naruto people's faces and food. Don't give every POV the same "jaw tightened, knuckles white" beat.
