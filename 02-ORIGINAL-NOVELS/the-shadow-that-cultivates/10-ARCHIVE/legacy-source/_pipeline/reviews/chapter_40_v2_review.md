# Chapter 40, beta read (v2)
File: _pipeline/drafts/chapter_40_v2.md · SHA-256: c344afbf1ac91324b81f7a70c23b6c61954ac488fe6350347071ab2a47b42f6d · Words: 3098 · Read: 2026-11-25
not cold: per author/cloud-gate instruction, read PASS drafts Ch37 v3, Ch38 v1, Ch39 v2 for continuity; also config.json, rules.md, continuity.md, lore_log.md (L-114–L-121 proposed), decisions.md (D-15, D-24, D-18), chapter_40_v1_notes.md (open questions only), and chapter_40_v1_review.md / diff vs chapter_40_v1.md to confirm the bent-nail latch fix. Did not open plans, writer reports, or editor reviews for Ch40. Never touched `-deprecated`.

## Story so far (what the reader knew)
Shen Li, seventeen, charity intake, spark gone, walks the border-sites errand with the elder’s pen under a suspended brand and a two-day ash tether. Ch38 matched token, rubbing, and lantern lattice at his village gateway. Ch39 wrote the house ground (eight sockets, clean seals, worn hollows), staged U-16 as hypothesis only, and slept street-side of the woodstore with the bent nail turned down, twelve paces apart, hunger due into the floor. Cord still 19. Ash deferred to first light; third day pressure on the page.

## Mechanical checks
| Check | Result |
|---|---|
| SHA-256 | `c344afbf1ac91324b81f7a70c23b6c61954ac488fe6350347071ab2a47b42f6d` (unchanged after read) |
| Words | 3098 (style_check; warn: under target 3100; not a fail) |
| Em dash (`—`, U+2014) | **0** |
| En dash (`–`, U+2013) | **0** |
| Diff vs v1 | single prose change at L269 only (`bent nail turned down again from outside` → `bent nail still turned up`) |
| `style_check.py` | **PASS** (fails: []; warns: [words 3098 < target 3100]; rates: did_not 0.0, looked_at 0.32, the_way 0.0, em_dash 0.0) |

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “The bent nail sat under his thumb in the dark.”: Ch39’s latch holds into due night; ash already lost. |
| 2 | Atmosphere | 9 | Full dark on fitted stone, slit white on dirt, char on wall tops, dawn through empty rafters; no season named. |
| 3 | Prose quality | 9 | Concrete, curly quotes, style_check PASS, em dash 0; latch line consistent; varied night rhythm through hold / release / record. |
| 4 | Suspense | 9 | Lean climbs the sleeping junior; “If it takes you, I flare”; all-night floor work with overdue ash ahead. |
| 5 | Mystery and foreshadowing | 9 | Want named once from hollows as whole; *All of it.* unglossed; floor-edge stop; knot *Through me.*; edge-rule travel left open. |
| 6 | Character introduction | 9 | Junior’s label-voice, three-count flare plan, felt-cold vs intake account; Shen Li’s hold-by-act terms. |
| 7 | Emotional investment | 9 | Giving the floor instead of the boy; tying *Through me.* with teeth on another man’s pattern. |
| 8 | Worldbuilding clarity | 9 | Eight-pace gateway, twelve-pace street, sockets lost to fog but kept in the daybook; terms staged by act only. |
| 9 | Magic or power-system clarity | 9 | Outer release hand’s width / one count; denser outline felt not seen in shade; stops at floor edge; warmth refused; ash still unpaid. |
| 10 | Action readability | 9 | Shed → gateway → kneel → slit on stone past heels → three edge stops → dawn dictation → knot → road. |
| 11 | Pacing | 9 | Due hour → bargain setup → trial releases → all-night hold → first-light record → departure: staged, not summarised. |
| 12 | Chapter ending | 9 | “The cord held.”: new knot on unpaid hunger; road and overdue ash pull Ch41. |

## L-114–L-121 (proposed lore audit)
L-114–L-118 remain status **`proposed`** from Ch39. L-119–L-121 are Ch40 rows, also **`proposed`** (not approved canon). Under D-24 the Ch30–50 drafts may state planned events; they become canon only on promotion. Notes park open questions rather than deciding them.

| ID | Draft handling | Verdict |
|---|---|---|
| L-114 eight sockets | Fog takes the count; number stands in junior’s book from yesterday’s ring | OK for draft (proposed; not bible-asserted) |
| L-115 hollows | Fitted into worn hollows; meaning still reserved (notes §5) | OK for draft |
| L-116 woodstore | Opens from Ch39 nail / twelve paces; L79 turns nail up; L269 still turned up | OK — latch continuity resolved |
| L-117 U-16 | Not re-proven; “another man’s pattern” / “guardian’s floor” as place register only | OK — not treated as confirmed bible fact |
| L-118 hunger into floor | Due in full; token asks for floor, not south | OK for draft |
| L-119 terms by act | Staged by act; notes leave contract-vs-practice open | OK for draft (proposed) |
| L-120 settles in hollows | Felt fit; quieter when cold held on a hollow | OK for draft (proposed) |
| L-121 knot *Through me.* | Tied; number not spoken; fog takes socket count | OK for draft (proposed; D-24 / D-18) |

## Continuity notes (Ch37–39)
- Opens on Ch39’s nail, twelve paces, slit on dirt, junior at shed: straight on.
- Ash math: Ch38 dawn contact → Ch39 “a day and more” / “due by night” → Ch40 due night / first light “third day walking” / ash overdue: holds.
- Eight paces gateway (Ch39 morning) restated blind; sockets “cups in the dirt again”; hollows shallow/deep match Ch39 observation.
- Right-palm scar, left arm under rag “Healed enough. Still his.”, Mei’s two leaves unread, cousin’s debt unwritten except in daybook, warmth refused, can’t send/steer: consistent.
- Remnant / others’ fear returns in the long dark without a new mechanism.
- Spike callback to Ch37 hollow run; “Thin wasn’t empty” callback to road breath check: consistent.
- No new proper names; half-phrases unglossed; proposed lore not promoted to confirmed canon.
- **v1 hard fail resolved:** L79 turns the bent nail **up** and leaves the woodstore shut; L269 the junior sees the nail **still turned up** (single-line fix; no off-page re-latch invented).

## Must-fixes
None.

## Hard-fail checks
| Check | Result |
|---|---|
| Em dash (U+2014) anywhere | PASS (0) |
| Canon / count / time-of-day contradictions | PASS (bent-nail up at L79 and still up at L269; ash / day chain holds) |
| Banned “not X, not Y, it was Z” / “Not X. It’s Y” / “No X. Just/Only Y” pivots | PASS (0 hits) |
| Invented or unapproved lore treated as confirmed canon | PASS (L-114–L-121 proposed; notes keep open questions open) |
| `style_check` failure | PASS |

## Verdict: PASS
Lowest: categories all **9** · pass_min: 9 · must-fixes: **0**

PASS covers these exact bytes only. Any edit voids it.
