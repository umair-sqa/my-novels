# Chapter 39, beta read (v2)
File: _pipeline/drafts/chapter_39_v2.md · SHA-256: add59f2ba03ab468a93d63d968b3788123e51d0b9f750ea1e04e2c59656bc07a · Words: 3120 · Read: 2026-11-24
not cold: per author/cloud-gate instruction, read PASS drafts Ch36 v3, Ch37 v3, Ch38 v1 for continuity; also config.json, rules.md, continuity.md, lore_log.md (L-114–L-118), decisions.md (D-15, D-24), and chapter_39_v1_review.md / diff vs chapter_39_v1.md to confirm the L33 fix. Did not open plans, writer reports, or editor reviews for Ch39. Never touched `-deprecated`.

## Story so far (what the reader knew)
Shen Li, seventeen, charity intake, spark gone, walks the border-sites errand with the elder’s pen under a suspended brand and a two-day ash tether. At Ch38 dawn they took the ash, then reached a ruined village gateway: token matched the right-post house seal, rubbing matched the left-post seal-plus-cuts (“a binding”), lantern lattice filled the scorched grooves. Remnant at the overlay: impressions only. Night at the posts; a day ahead of due; leave at first light; tomorrow could have the house. Village name held; gateway face still gone. Hunger small. Cord still 19.

## Mechanical checks
| Check | Result |
|---|---|
| SHA-256 | `add59f2ba03ab468a93d63d968b3788123e51d0b9f750ea1e04e2c59656bc07a` (matches writer; unchanged after read) |
| Words | 3120 (style_check; matches writer) |
| Em dash (`—`, U+2014) | **0** |
| Diff vs v1 | single prose change at L33 only (`No door. Only…` → `The door was gone. A dark rectangle opened onto…`) |
| `style_check.py` | **PASS** (fails: []; warns: []; rates: did_not 0.64, looked_at 0, the_way 0, em_dash 0) |

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “The sky grayed over the gateway, and the lattice bars on the left post went soft.”: Ch38’s third match lifts; morning opens the house. |
| 2 | Atmosphere | 9 | Fitted stone under empty rafters, scorched cups in dirt, dry wind off the ridge, dusk filling the gateway first; no season named. |
| 3 | Prose quality | 9 | Concrete and varied, curly quotes, style_check PASS, em dash 0; L33 pivot removed (`The door was gone. A dark rectangle opened onto…`). |
| 4 | Suspense | 9 | Ground written before the palm; then “Due by night” / “pay the third on the road”; latch held against the lean. |
| 5 | Mystery and foreshadowing | 9 | U-16 paid once as hypothesis in the pen’s hand; hollows observed and reserved; woodstore owned by body, not named. |
| 6 | Character introduction | 9 | Junior’s “Hypothesis, in the pen’s hand…” and careful “Seen and heard by the pen.”; Shen Li’s hand toward the stool and back. |
| 7 | Emotional investment | 9 | “I hid here… I never knew whose it was.” then shutting the nail from outside: the boy’s place without a speech. |
| 8 | Worldbuilding clarity | 9 | Eight sockets, four clean indoor seals, street seals at child height, cuts kept on the gateway left post: used in place. |
| 9 | Magic or power-system clarity | 9 | Settles / isn’t quieted (same as hollow); impressions → fear / eight-sided heat / pull / cold; no memory or skill; lean turns into the floor. |
| 10 | Action readability | 9 | Palm at ring center, sick on stone, woodstore open and shut, twelve paces of street dirt, slit on ground only. |
| 11 | Pacing | 9 | Ring → seals → street → reading → woodstore → hypothesis → dusk sleep: staged, not summarised. |
| 12 | Chapter ending | 9 | “He kept the door shut. / The latch held.”: hunger wants the floor; Ch40’s bent-nail open is set. |

## L-114–L-118 (proposed lore audit)
All five rows are status **`proposed`** (not approved canon). Under D-24 the Ch30–50 drafts may state planned events; they become canon only on promotion. Bundle NEW LORE stays proposed until then.

| ID | Draft handling | Verdict |
|---|---|---|
| L-114 eight sockets | Counted on the page; Ch28 recalled by shape only (“He had never taken that number”) | OK for draft (proposed NEW LORE, not bible-asserted) |
| L-115 house/street seals | Clean seals indoors/street; no cuts over them; hollows observed, meaning off | OK for draft |
| L-116 woodstore | “I never knew whose it was.”; shut from outside; sleep street-side | OK for draft |
| L-117 U-16 / U-16a | Explicitly “Hypothesis… Mine only as what I said.”; name/face/body off; “Nothing I can use… only the thing at my heels.” | OK — D-24 authorizes; not treated as confirmed bible fact |
| L-118 hunger into floor | Experienced; “Due by night”; ash at first light; cord run, no knot tied, no half-phrase | OK for draft; third-day pressure deferred to Ch40 if they miss night |

No invented or merely proposed lore is treated as confirmed canon beyond D-24 draft allowance.

## Continuity notes (Ch36–38)
- Morning after Ch38’s lattice night → house day → dusk sleep at shed: time-of-day chain holds.
- Ash math: Ch38 dawn contact → Ch39 past-midday “a day and more” → “due by night” matches Ch38’s “a day ahead of due.” Ch38’s “We leave at first light” is deferred for the house (also seeded by “Tomorrow could have the house”); pressure is on the page, not skipped.
- Remnant protocol, right-hand scar, left arm under rag, cord left as-was (no new knot), village name held, gateway face still gone, Mei’s two leaves unread by him, brand still suspended: consistent.
- No new proper names; “householder” / “Shade Path” are role labels inside the hypothesis (D-04 / D-24).
- L33 banned pivot from v1 is resolved; no other prose change.

## Must-fixes
None.

## Hard-fail checks
| Check | Result |
|---|---|
| Em dash (U+2014) anywhere | PASS (0) |
| Canon / count / time-of-day contradictions | PASS (no hard contradiction found) |
| Banned “not X, not Y, it was Z” / “Not X. It’s Y” / “No X. Just Y” pivots | PASS (L33 fixed; no remaining hits) |
| Invented or unapproved lore treated as confirmed canon | PASS (U-16 framed as hypothesis; L-114–118 proposed under D-24) |
| `style_check` failure | PASS |

## Verdict: PASS
Lowest: all categories **9** · pass_min: 9 · must-fixes: **0**

PASS covers these exact bytes only. Any edit voids it.
