# Chapter 27, writer report (draft v2)
File: the-shadow-that-cultivates 2/_pipeline/drafts/chapter_27_v2.md · SHA-256: 1e3261f41a1bee7224e63f90e0deb0e755d94ff591f596632fb557fdf36f45e0 · Words: 3,422 by style_check · Date: 2026-11-10

Revise mode, editor round 1 of 2 answered. Base: `drafts/chapter_27_v1.md` (c92a060d…7f5a, left unchanged). Inputs: `reviews/ch27_review_v1.md` (2 must-fixes, 8 should-fixes, one a note for the beta), `reviews/ch27_beta_v1.md` (FAIL on 2 must-fixes; no category below 9), and the orchestrator's ruling on beta must-fix 1. Every edit is one the brief listed. `diff` against v1 shows nothing else changed.

## What happens
Unchanged from v1.

## Chapter architecture
Unchanged from v1. The ending line is still "Mei squared her pages once against her chest and carried them out from under the overhang, across the yard toward the gate, and the hatch clerk sat down in her place." It is still the last line, and the shape is still removal.

## Change list (line numbers: v1 → v2)
1. **201 → 205** (beta must-fix 1; orchestrator ruling). “Her lantern, the angle of it,” Mei read, in the voice she kept for oil, “throwing a long shadow.” → “A disturbance on second watch. On inspection, my lantern, the angle of it,” Mei read, “throwing a long shadow.” Mei now reads her own entry in the first person, as the bible quotes it ("my lantern, the angle"). "I wrote that my lantern did." (209) is kept. The speech tag stays inside the quote, so the record still doesn't form a seven-word repeat of ch7:93. The tag is now just "Mei read," (this also covers should-fix 7).
2. **185 → 189** (editor must-fix 2 = beta must-fix 2). “From the far row you see the corner. There wasn’t anything else to see. It was the only light.” → “From the door you see the corner. Everybody else was looking out.” "He swallowed. “I was looking at him.”" is kept. 165 (“a boy in the far row”) is unchanged, because that's his bunk.
3. **207 → 211** (editor must-fix 1). “Everything on this table is in my hand, elder, and so is this.” → “Today’s pages are in my hand, elder, and so is this.”
4. **107 → 109–113** (should-fix 1). Mei's speech now ends at “…both about one man and one night.” followed by “She set her brush down square to the table’s edge.” The elder's “And the auntie,” the elder said, “has him on a door.” follows. Then a new line: “Then they can’t all be true, elder,” Mei said. The quartermaster's “Then the rota’s the true one.” follows unchanged. I added the tag "Mei said" so the line can't be read as the elder's or the quartermaster's.
5. **219 → 223** (should-fix 2). “A slit was written.” → “Your oil line said a slit.” This anchors the slit in her ch6:195 oil log. As the brief directed, the oil log stays unstruck, so I didn't take the optional second strike.
6. **93 → 95** (should-fix 3). “Before the dusk line, same as every day. Pinned it to the board, and every man on it went up at dusk and read himself off it.” → “Before the dusk line, same as any day the board’s mine. Pinned it to the board, and every man on it read himself off it at the dusk line.” Mei writes the rota mostly (ch5:75, ch8:275).
7. **49 → 51** (should-fix 4). “two cold words had come up the line” → “a cold certainty had come up the line” (ch5:117 “It wasn’t a word”).
8. **25** (should-fix 5). “it had cost her every page in her book” → “it had cost her the day pages out of her book” (Ch24 v2:271, Ch25 v2:37).
9. **45–57 → 45–59** (should-fix 6, exposition run). I moved “Beside the pot the ladle went round once, and the junior’s brush caught up.” from 55 to follow 47 (it is now 49). I added one pot beat between the *Solve him.* memory and the weight paragraph: “The auntie tapped her ladle dry on the rim.” (57). That keeps 63's “The ladle knocked again.” in order.
10. **155 / 201** (should-fix 7). The second “the voice she kept for” is cut (see item 1). Only 155's “the voice she kept for a short measure” remains.
11. **227 → 231** (should-fix 8, POV). “…to the slip and back, looking for the place where an honest admission stopped being one.” → “…to the slip and back. Shen Li had watched him hunt once before, for the place where an honest admission stopped being one.” The motive now rests on what Shen Li saw at ch14:236, where he was present.

Not taken: the editor's note for the beta (no change asked).

## Defaults used (not yet approved)
- None new. The v1 list stands (D-11, D-16, D-19, D-14/U-6, D-12; L-020 to L-027 proposed).

## Deviations from the plan
- None new. Beat 3 now uses the plan's own wording, “can't all be true”, so v1's sharpened “can't both be true” deviation is gone.

## New lore
- No new items. I updated the wording of two of my own `proposed` entries in `lore_log.md` to match the prose, as was done for L-004, L-011 and L-014 in earlier rounds:
  - **L-025:** the quote is now "Your oil line said a slit. What was left said otherwise.", with a note that the oil-log line stays unstruck.
  - **L-022:** now says Bao's practice applies "on the days the board is his; Mei writes it mostly".

## Checks
- **style_check: PASS** (exit 0) on the final bytes, SHA-256 1e3261f4…45e0.
  - Fails: none. Warnings: none.
  - Rates per 1k: did_not 0.58, looked_at 0.00, the_way 0.00, em_dash 0.00.
  - Longest paragraph: unchanged (68 words).
- **Seven-word overlaps:** I compared v2 against Ch1–23 (`chapters/`) and every Ch24–26 draft (Ch24 v1/v2, Ch25 v1/v2, Ch26 v1/v2/v3), 30 files in all. There are 0 shared 7-grams.
  - The read-aloud splits ch7:93's run. The longest shared runs are "a disturbance on second watch" (5) and "lantern the angle of it" (5), and the tag breaks them.
  - Self-test: v2 against v1 finds 3,250 shared 7-grams, so the script works.
- **Continuity, re-read for the changed lines:**
  - Fen at the door matches ch21:10 ("crowding at the doorway") and his own 177 ("I went").
  - The quartermaster's hunt matches ch14:236, where Shen Li was in the room.
  - The day pages match Ch24 v2:271 ("Her day pages").
  - Hands, head counts and timeline are untouched.
- **Notes for the gate:**
  - Ch21:10 says the corner lamp was "the only light in the room". So v1's "It was the only light" was canon. The beta's doorway-lamp reading isn't supported by ch21 ("the bunk by the door", 52). The line is gone now, so nothing conflicts either way.
  - "That line is false." (209) now follows an entry that includes the true "A disturbance on second watch." Mei's next two sentences say which part was false: "I didn't see what threw the shadow. I wrote that my lantern did."

## Categories at risk at the gate
- **Pacing:** unchanged from v1. The papers are still read aloud in one room. The beta scored it 9.
- **Mystery and foreshadowing / worldbuilding:** the beat-3 logic now turns on three papers. The beta needs to confirm that the "can't all be true" line lands.

Not marked passed. This run wrote only inside `_pipeline/`: `drafts/chapter_27_v2.md`, this report, and the L-022 and L-025 wording in `lore_log.md`. Next: `novel-chapter-reviewer` (round 2 of 2) or `novel-beta-reader` on SHA-256 1e3261f41a1bee7224e63f90e0deb0e755d94ff591f596632fb557fdf36f45e0.
