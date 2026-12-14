# Chapter 36, writer report (draft v3)
File: the-shadow-that-cultivates 2/_pipeline/drafts/chapter_36_v3.md · SHA-256: 1981c7c2d7048676b13ada0421b464844e2effd298b9a0ab70d9f153cf122023 · Words: 3,515 (style_check) · Date: 2026-11-10

Revise mode from v2 (SHA-256 da9dd349e6cdf11d324ec31d4e69e4f4754e1c6238c5de2a9d7e61f5a9f096ab). Inputs: `reviews/ch36_review_v2.md` (round 2 of 2: must-fix 1) and `reviews/ch36_beta_v2.md` (note on l.77). Both editor rounds are now used, so there is no third round. Any PASS on v2 belongs to the v2 hash and doesn't carry over.

Scope (from the caller): only these two changes. The diff against v2 touches exactly lines 77 and 249. Every other byte is identical to v2, including the ending.

## Changes
| Line | Source | Before | After |
|---|---|---|---|
| 77 | Beta v2 note (dropped word) | "Shen Li found himself a part." | "Shen Li found himself a part in it." |
| 249 | Editor round-2 must-fix 1 (caller's exact text) | "Shen Li watched it settle. It lay along the road, down it, south." | "Where it crossed the white it lay along the line of the road, south, and past the edge he could only feel it." |

## Notes
- 249: the caller's replacement covers both sentences, so "Shen Li watched it settle." is gone as well (the review's fix named only the second sentence). Line 251 ("The junior saw it too… the thin dark shape") still reads correctly, since the part inside the white is seen.
- 77: "in it" is the smallest fix that completes the phrase and avoids the stock "a part to play".

## New lore (appended to lore_log.md as proposed)
| ID | Item | Why |
|---|---|---|
| L-112 | v3 wording for L-100/L-102 (only the lit part of the turned inner is seen) and the l.77 line | Must-fix 1 asks for the new wording to be recorded beside L-100 and L-102 |

## Checks
- style_check: PASS · 0 fails, 0 warns · rates per 1k: did_not 0.28, looked_at 0.28, the_way 0.0, em_dash 0.0
- Continuity: the change at 249 limits what is seen to the lantern's band (lantern behind him, away from the road, 241–245); nothing else touched.

## Left for the author (after round 2)
- The editor's round-2 should-fixes, beta notes l.45 and l.73, and the lore rows still `proposed` (L-094 to L-102, L-112).

## Categories at risk at the gate
- Action readability: the night slit geometry is now consistent, but the beta reads it closely.
