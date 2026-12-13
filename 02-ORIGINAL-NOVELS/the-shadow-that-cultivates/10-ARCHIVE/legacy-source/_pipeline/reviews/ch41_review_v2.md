# Chapter 41, editorial and continuity review (draft v2, round 2 of 2)
File: _pipeline/drafts/chapter_41_v2.md · SHA-256: be84f9c21e0306d5bf8e26ebb0b1341dce10ab10a79a0519a2146880eff63f19 · Words: 3159 · Reviewed: 2026-11-27
not cold: per author/cloud-gate instruction, read PASS draft Ch40 v2 for continuity (latch, knot *Through me.*, ash overdue, token floor-ask); also config.json, rules.md, continuity.md, lore_log.md (L-114–L-126 proposed), decisions.md (D-04, D-15, D-18, D-24), chapter_41_v1_notes.md (open questions only), ch41_review_v1.md, and prior Ch39–40 gate reviews for recurring pivot / latch fails. Bundle s2-a2 Ch41 beats checked for hit/miss only. Did not treat writer report claims as fact. Never touched `-deprecated`. Draft bytes left unchanged.

## Story so far (what the reader knew)
Shen Li, seventeen, charity intake, spark gone, walks the border-sites errand with the elder’s pen under a suspended brand and a two-day ash tether. Ch38 matched token / rubbing / lattice at his village gateway and took dawn ash. Ch39 wrote the house ground and slept street-side of the woodstore with the bent nail turned down. Ch40 paid the due night on the guardian’s floor (edge-stops; warmth refused), turned the nail up and left it up, tied knot *Through me.* at first light, and started down the ruts with hunger unpaid and the token asking for the floor. Cord 20. Ash overdue into day three.

## v1 → v2 diff audit
| Check | Result |
|---|---|
| Expected SHA-256 | `be84f9c21e0306d5bf8e26ebb0b1341dce10ab10a79a0519a2146880eff63f19` |
| Actual SHA-256 | `be84f9c21e0306d5bf8e26ebb0b1341dce10ab10a79a0519a2146880eff63f19` (match) |
| Line count | 249 = 249 (unchanged) |
| Diff vs v1 | **L57 and L163 only** (all other lines byte-identical) |
| L57 old → new | `No name reached us. No face. Only that the light came for him first, and the wagons after.` → `The story that reached us was that the light came for him first, and the wagons after.` |
| L163 old → new | `No camp. No count. That is a kind of true.` → `Leave the camp off the page, and the count with it. That is a kind of true.` |

## Mechanical checks
| Check | Result |
|---|---|
| SHA-256 | `be84f9c21e0306d5bf8e26ebb0b1341dce10ab10a79a0519a2146880eff63f19` (matches expected; unchanged after read) |
| Words | 3159 (style_check; within band) |
| Em dash (`—`, U+2014) | **0** |
| En dash (`–`, U+2013) | **0** |
| Phone-friendly paragraphs | mostly 1–4 sentences; five densest blocks 61–69 words (L9, L69, L171, L193, L211); none over ~70 (style warn threshold clear) |
| `style_check.py` | **PASS** (fails: []; warns: []; rates: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0) |

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | L3 “The new knot pulled tight under his thumb.”: Ch40’s *Through me.* into dawn figures and a strung bow on sect iron. |
| 2 | Atmosphere | 9 | Dawn gray on gateway stones; salt crust and snare quiet; thorn track; cold pot with no flame; dusk ash and slack talismans; no season named. |
| 3 | Prose quality | 9 | Concrete, curly quotes, style_check PASS, em dash 0; v1 hard-fail pivots at L57 and L163 rewritten as plain statements; no remaining `No X. No Y.` / `No X. Only Y` stacks. |
| 4 | Suspense | 9 | Bow on the lantern; overdue shake in full light; leash math at the hollow; dusk run while the lean still takes. |
| 5 | Mystery and foreshadowing | 9 | T-13 as talk only (L129); road-keeper without name or face; iron kin to lattice/gateway; junior’s daybook gap set for Ch42. |
| 6 | Character introduction | 9 | Salt-runner (bow, salt, unused-talk voice) vs hunter (snare, knife, eyes on heels); woman closes on the robe; patrol by pole and pass. |
| 7 | Emotional investment | 9 | Woodstore truth given unasked; hold charged for leaving the hollow alone; “People on the road” shared twice. |
| 8 | Worldbuilding clarity | 9 | Track as feet not wheels; markers / ash / ridge patrol staged; NAME/REGION defaults held (role labels; hamlets “further down”). |
| 9 | Magic or power-system clarity | 9 | No act, no half-phrase; Steady/Weight as observation; ash calm late on third day; token cools to older south; leash ~20 paces noted at the hollow (L167). |
| 10 | Action readability | 9 | Ground lantern → trade → track → camp glimpse → scrub edge → pass → flat on ash → iron hand-off. |
| 11 | Pacing | 9 | Dawn standoff → mid-track rumor/camp → afternoon lean → dusk pay → marker hand-off: staged, not summarised. |
| 12 | Chapter ending | 9 | L249 “People on the road,” he said.: iron in the fist; junior shuts the book on more than he will write. |

## L-114–L-126 (proposed lore audit)
L-114–L-121 remain status **`proposed`** from Ch39–40. L-122–L-126 are Ch41 rows, also **`proposed`** (not approved canon). Under D-24 the Ch30–50 drafts may state planned events; they become canon only on promotion. Notes park open questions rather than deciding them. T-13 stays rumor-only (L-126).

| ID | Draft handling | Verdict |
|---|---|---|
| L-114 eight sockets | Not re-counted; house left behind | OK (prior proposed; not bible-asserted) |
| L-115 hollows | “The house floor kept its hollows” as place memory only | OK for draft |
| L-116 woodstore | Bent nail still pointed up; woodstore truth given; boy’s place | OK — latch matches Ch40 v2 L79/L269 |
| L-117 U-16 | Road-keeper as survivors’ talk (story of light/wagons; no name spoken); not re-proven as bible fact | OK — hypothesis/corroboration register only |
| L-118–L-120 floor hunger / terms / hollows | Overdue lean from floor night; ash still the pay; edge-travel not asserted off-floor (notes §1) | OK for draft |
| L-121 knot *Through me.* | Opens already tied under the thumb; number not spoken | OK for draft (proposed; D-24 / D-18) |
| L-122 survivors | Role labels; “Road child”; no recognition; no river/region names | OK for draft (proposed; D-04) |
| L-123 track | Foot-packed path cutting the bend to scrub’s edge | OK for draft (proposed) |
| L-124 camp | Pot, children, woman, brush shelter; no flame (U-11); daybook silent on count | OK for draft (proposed) |
| L-125 lantern iron | Twist with straight lines at one slant; burned-ground claim; hand-off across marker line | OK for draft (proposed; provenance open in notes §5) |
| L-126 T-13 rumor | “Nobody from our hamlets claims a sighting they would swear to”; no on-page sighting | OK — rumor only |

## Continuity notes (Ch40 and object states)
- Opens on Ch40’s new knot, junior at gateway with shuttered lantern and satchel, unpaid lean, token wanting the stone behind: straight on (no-recap).
- **Bent nail:** Ch40 L79 up, L269 still up → Ch41 L111 “still pointed up”: holds.
- Ash math: Ch38 dawn contact → Ch40 “third day walking” / overdue → Ch41 dusk “Late” / “Third day paid”: holds. Calm written late, not “a day late” (PRE-DRAFT CHECK). “Dawn calm two days back” / “markers two mornings back” align with Ch38 morning from Ch41’s day-three clock.
- Right-palm scar (thorn scrape), left arm under rag “Healed enough… Still his.”, Mei’s two leaves unread, cousin’s debt unwritten except in daybook, warmth not taken, can’t send/steer, Steady unglossed (not italic speech): consistent.
- Head counts: gateway standoff = Shen Li, junior, salt-runner, hunter; camp = woman + two children; patrol = two; survivors wait at scrub edge after: holds.
- No new proper names; half-phrases none; proposed lore not promoted to confirmed canon.

## Beats
| Beat (from bundle s2-a2 Ch41) | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| 1 Bow on lantern; ground it; woodstore truth; bow lowers | Hit | L5–43 |
| 2 Survivors further down; knew of house/road-keeper; no name/face | Hit | L49–59 (v2 L57 clears the banned pivot; content of talk kept) |
| 3 Overdue shake; salt/water; shadow sits wrong; ash by dusk | Hit | L65–93 |
| 4 Track; T-13 rumor; asks nothing more | Hit | L97–135 |
| 5 Camp glimpse; robe closes faces; more lanterns / move | Hit | L143–169 (one child glance: writer deviation, still no recognition) |
| 6 Dusk scrub edge; pass; flat on ash; calm late | Hit | L183–215 (late / third day, not “a day late”; PRE-DRAFT CHECK) |
| 7 Walk back; iron hand-off | Hit | L223–249 |

## Must-fixes
None.

## Should-fixes
- **[phone-friendly densest blocks]** L9 (69w), L69 (64w), L171 (61w), L193 (65w), L211 (65w): split each into two short paragraphs (one idea per block) for phone reading. Not a hard fail (all ≤69; style warn is ~70). Optional; deferred from v1 and not required for 9+.
- **[principle: similes]** four on count (L53 `as if answering`; L119 `as if a closed book`; L141 `as if the road itself`; L165 `like a second lean`); at the ≤4 budget. No change required.
- **[soft: Only/Only parallel]** L179 `Only the hour. Only the bearing.`: not a hard-fail class (`No X. Only Y` / `Not X. Not Y.`); leave unless a later gate tightens Only-stacks.

## New lore
| Item | Where | In bible / decisions / approved lore? | Action |
|---|---|---|---|
| L-122 survivors / salt-runner / hunter | L17–57 | proposed only (D-04 / D-24) | keep proposed; author confirm |
| L-123 foot-track | L97–113 | proposed only | keep proposed |
| L-124 camp hollow | L147–157 | proposed only; U-11 no flame held | keep proposed |
| L-125 lantern-iron twist | L231–235 | proposed only; provenance open (notes §5) | keep proposed |
| L-126 T-13 rumor | L129 | proposed; T-13 rumor-only held | keep proposed |

## style_check rerun
Verdict: **PASS** · fails: [] · rates per 1k: did_not 0.0, looked_at 0.0, the_way 0.0, em_dash 0.0 · warnings reviewed: none (phone densest blocks noted above by eye)

## Recurring issues checked (from past reviews)
- Em dash: clear
- `No X. Only Y` / negation pivots: **clear** (v1 L57 / L163 fixed; no other hard-fail stacks found)
- Bent-nail / object-state continuity from Ch40: clear (still up)
- Ash / third-day timing: clear (late, not “a day late”)
- Unapproved lore treated as confirmed canon: clear (L-114–L-126 proposed; T-13 rumor-only)
- Process words / torch / feed / meal / inner court: clear
- Diff scope: clear (L57 and L163 only)

## Hard-fail checks
| Check | Result |
|---|---|
| Em dash (U+2014) anywhere | PASS (0) |
| Canon / count / time-of-day / object-state contradictions | PASS (nail still up; ash/day chain holds; head counts hold) |
| Banned “not X, not Y” stacks / “Not X. It’s Y” / “X. Not Y.” / “No X. No Y.” / “No X. Just/Only Y” pivots | PASS (v1 L57 and L163 cleared; no remaining hits) |
| Invented or unapproved lore treated as confirmed canon | PASS (L-114–L-126 proposed; T-13 rumor-only; notes keep questions open) |
| `style_check` failure | PASS |
| v1→v2 touches only L57 and L163 | PASS |

## Verdict: PASS
Lowest: all categories **9** · pass_min: 9 · must-fixes: **0** · hard fails: **none**

Ready for beta on these exact bytes. Round 2 of 2 complete. Do **not** merge. Do **not** edit the draft in this gate run. PASS would cover exact bytes only; any edit voids it.
