# Chapter 37, writer report (draft v2)
File: the-shadow-that-cultivates 2/_pipeline/drafts/chapter_37_v2.md · SHA-256: 794ec0bb8540aae34ae206be4cf1012cb4357efb97942cc256c8e1b3d9fc9f1e · Words: 3,178 (style_check) · Date: 2026-11-10

Revise mode from v1 (SHA-256 7a3c3f69b5b86ce4e445799c1fa91797580b779e578dad0f82fdd69368a638e6, unchanged on disk). Inputs: `reviews/ch37_review_v1.md` (round 1 of 2: 2 must-fixes, 8 should-fixes) and `reviews/ch37_beta_v1.md` (FAIL, Prose quality 8). Editor round 1 is now used, so one round remains.

Scope (from the caller): both must-fixes, the beta's prose fixes (including the optional one at 131), and the editor's other six should-fixes. Keep the ending and the last line, and change nothing else. The diff against v1 touches exactly 12 lines: 5, 19, 29, 47, 49, 99, 115, 125, 131, 147, 161 and 229. Every other byte is identical to v1, including lines 230–235 and the final newline. The line count is unchanged at 235.

## Changes
| Line | Source | Before | After |
|---|---|---|---|
| 5 | Editor SF 1 (two grays) | "Some time before the gray, the hunger’s lean…" | "Some time before the sky grayed, the hunger’s lean…" |
| 19 | Editor SF 6 | "The last bush before the gray stood leafless… its bark split and gone silver." | "The last bushes before the gray stood leafless… their bark split and gone silver." |
| 29 | Editor must-fix 1 (see note) | "Shen Li had seen what he left behind him twice, under a lantern: ruled straight across the drill square, two fingers wide, and a patch a hand wide on the turn of a stair. Nobody had ruled this. It looked thrown." | "Shen Li had seen what he left behind him under a lantern before: smeared across a spear rack and over the lip of the ditch, ruled straight across the drill square, two fingers wide, and a patch a hand wide on the turn of a stair. Nobody had smeared or ruled this. It looked thrown." |
| 47 | Beta prose fix (also covers editor SF 7) | "…every part of it laid down at once, as it went out over the ash." | "…every part of it laid down at once, as it always went out over the ash." |
| 49 | Beta prose fix | "On the ash this was where the quiet came up into his legs." | "On the ash, this was when the quiet came up into his legs." |
| 99 | Editor SF 5 (turn geometry) | "had turned already, away from the far rim, toward the south end where the road went on." | "had turned already from the far rim toward the south end where the road went on." |
| 115 | Editor SF 2 | "had opened that iron at every stone of yesterday’s road." | "had opened that iron at every reading of yesterday’s road." |
| 125 | Editor SF 3 (which hand; see note) | "…as his thumb went along the cord." | "…as his thumb would go looking for a knot, by feel." |
| 131 | Beta, optional | "…into the white, slow and sullen, under the bars." | "…into the white, slow and heavy, under the bars." |
| 147 | Editor SF 4 (record geometry) | "a thin dark shape going out of his light toward the road and coming back into it" | "a thin dark shape going out of his light toward the south end and coming back into it" |
| 161 | Editor SF 8 | "The junior turned back two leaves…" | "The junior turned back a good many leaves…" |
| 229 | Editor must-fix 2 (exact text) | "The herb detail had gone up. The last of them were small on the trail above," | "The herb detail was going up. The first of them were small on the trail above," |

## Notes on how each fix was applied
- **Must-fix 1 (29): one word differs from the review's exact text.** The review's "smeared across the racks" fails `style_check`, because the config bans `\bracks\b` from Ch20 (rules.md, banned words: "racks", PLAN 20 §5). I used "smeared across a spear rack", which is singular and allowed (canon uses "rack" at ch4:140 and ch7:67, and Ch33 v2 has "a rack of long-dry brushes"). It also matches canon: the elder's lantern was "level with the third rack" and the stain spread "across two posts and the ground between them… a smear of gray bleeding over the lip of the ditch" (ch7:67–71). Everything else is word for word as the review gave it, including "Nobody had smeared or ruled this."
- **Must-fix 2 (229):** the caller's exact text. Line 231 ("It went up the hill with whoever came last, and nobody had come for it yet.") now agrees with L-087, because the last of the detail haven't left. Ch38 still decides who fetches the basket.
- **SF 3 (125):** the review's suggested wording ("as his thumb would go looking for a knot.") made a new seven-word overlap with canon ch16:184 ("his thumb finding a knot: here, this one, mine. He"), through the run "a knot here this one mine he". Adding ", by feel" breaks the run, and it also fits the beat: in the shade he can only feel the shadow. Both hands now stay on the gray (123, 137), and the cord is only a comparison, as at ch16:184. I left the beta's alternative fix at 123 ("onto the gray below him") alone, because one fix is enough and the caller listed only 125.
- **SF 2 (115):** the editor's wording, "every reading of yesterday’s road". This fits Ch36's "every four hundred… and wherever there's cause" and "a dozen stones since sunup".
- **Line 131 (optional):** applied. "Heavy" is echoed by "heavier than it had gone" four lines later (135). I've kept the echo because the return is the point of that line.
- **Lines 47 and 49:** the beta's exact wording. The editor's SF 7 for 47 ("as it did on the ash") isn't needed once 47 reads "as it always went out over the ash".

## Not changed
- The ending and last line are byte-identical: "Under the leaves lay a letter, folded twice, and on the outside of it, small and level in charcoal, in Mei’s hand, was his name."
- **Beta non-gating nits that weren't in the brief:**
  - "the road side" at 69 and 99 is ambiguous when the road runs through both ends of the hollow. The SF 4 and SF 5 changes make the inner's direction explicit ("toward the south end"), but the phrase "the road side" itself stays.
  - The junior ponders twice in ten lines (171, 181).
- The editor's note "for the author" about the ash not taking others' fear (227; L-109) is still open for the author.

## Defaults used (not yet approved)
These are unchanged from `ch37_writer_v1.md`, with two updates:
- **The residue comparison now names all three stains he has seen under a lantern:** the Ch7 rack and ditch, the drill-square line (Ch28) and the stair-turn patch (Ch33).
- **The herb detail is still leaving at dusk** when he reaches the stand. In v1 it was already gone. The basket rule (L-087) holds.

Everything else stands as in v1: involuntary reading and run, recall by his own blood drops, lantern geometry, the higher far rim, 26 paces, the shuttered lantern between readings, "Impressions", the uncounted shelf, "The ash shuts at dark", and the ash not taking others' fear.

## Deviations from the plan
None new. The v1 deviations stand: beat 5 is split, beat 3 is involuntary, the "not quieted" record comes in beat 2, and the drops are blood. So do the v1 conflicts for the author: the stale MASTER CONFLICT flag, and Ch38 deciding the basket fetch.

## New lore (appended to lore_log.md as proposed)
| ID | Item | Why |
|---|---|---|
| L-113 | The v2 wording changes to L-103, L-104, L-105, L-107, L-108 and L-111. L-103 to L-111 stay as the v1 record | It keeps the log in step with the revised text, following L-102 and L-112 |

## Checks
- **style_check:** PASS (exit 0). No fails and no warnings.
  - Rates per 1k: did_not 0.31, looked_at 0.00, the_way 0.00, em_dash 0.00.
  - The first run of v2 (with the review's "racks" already swapped out, before the line-125 change) also passed. "racks" was replaced before the first check, so it never ran with that word.
- **Seven-word overlaps:** 0, against 52 files: Ch1–23 in `chapters/` and every Ch24–36 draft version, including Ch36 v3. I used a stdlib script in the session scratchpad.
  - The first pass of v2 had 1 overlap: line 125 against ch16:184, fixed as described above.
  - v1 against the same 52 files also had 0.
- **Diff against v1:** exactly the 12 lines listed. The final newline and lines 230–235 are unchanged.
- **Continuity, by reading the changed passages:**
  - **Residue:** ch7:67–71 and ch13:80–82 are now covered (29). The "racks" ban holds.
  - **Lantern geometry:** the lantern is on the road side, the outer lies toward the far rim, and the inner turns a quarter turn toward the south end (99). The record matches (147).
  - **Hands:** both are on the gray from 123 to 137, and the cord is only a comparison (125).
  - **Daybook:** "a good many leaves" (161) fits the noon, wreck, dusk, slit, morning and site entries.
  - **Basket:** the detail is leaving and the basket waits for the last of them (229–231; L-087).
  - **Seen and felt:** he sees the inner only in the white (99, 131) and feels it in the shade (125).
  - No process words, no "north", no torch, no numbered bell, no knot tied, no new names. Nothing is new in the head counts (two people, with the detail at a distance).

## Categories at risk at the gate
- **Prose quality:** the beta's smallest-change fixes are applied as given. 125 and 131 also changed, so it needs a fresh read. The PASS/FAIL on v1 doesn't carry over to this hash.
- **Action readability:** the set-piece wording at 99, 125, 131 and 147 changed, so read the geometry again. "The road side" (69, 99) is still the beta's open nit.
- **Mystery and foreshadowing:** line 29 now lists three stains before "It looked thrown." The paragraph is longer, 55 words, but still under the 70-word line.

Not marked passed. Written this run, all inside `_pipeline/`: `drafts/chapter_37_v2.md`, this report, and L-113 in `lore_log.md`. Next: `novel-chapter-reviewer` (round 2 of 2) and/or `novel-beta-reader` on SHA-256 794ec0bb8540aae34ae206be4cf1012cb4357efb97942cc256c8e1b3d9fc9f1e.
