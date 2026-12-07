# Chapter 8, beta read (rewrite v1)
File: wolf-sovereign/_pipeline/rewrite/drafts/chapter_08_v1.md · SHA-256: fffaadfc3ce751ac28d6c16dfd5a1c15e42406e64e938e29eb06684c0e6c0ddc · Words: 3665 · Read: 2026-11-17
Not fully cold: task required continuity against rewrite bible / REWRITE_RULES / CANON_RECONCILIATION (incl. approved Ch1 stranger-glance amend), old-book Ch8 plot facts (`_pipeline/drafts/chapter_08_v2.md`), rewrite Ch5 (`samples/opening_rework_v1/` + bible `chapters/ch05_v2.md`), rewrite Ch6 (`rewrite/drafts/chapter_06_v1.md`), rewrite Ch7 v2 (`rewrite/drafts/chapter_07_v2.md`), style rules, and the writer notes file. Did not open writer reports, chapter plans, or editor reviews of this draft beyond prior rewrite review format for output shape.

## Story so far (what the reader knew)
Ash moved the refused strip from the spruce root to the split stone, scrubbed by his mother after she smelled it, and walked the hard line at last light while runners would take the elk at dawn. He shows the limp, keeps the hum unnamed, and stays among the stayers. Burr is denser; Hale watches without pity; wrong-sweet still crosses the flats toward the high rocks. Unresolved: why the mountain missed him, what Burr’s change is, the strip’s refusal, Hale’s silence, and winter’s hard math without Moss.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “The crust rang under the runners’ feet before there was any light to see them by.” (L3). Concrete hunt image; no Ch7 recap dump. |
| 2 | Atmosphere | 9 | Pre-dawn hollow, downhill cold air flattening fur, seep steam leaning over reeds, bog mud freezing on coats, sun past highest on the haul (L3–9, L37–51, L181–187, L339–357). Early-winter texture holds. |
| 3 | Prose quality | 8 | `style_check.py` PASS (3665 words; did_not 1.09 / looked_at 0 / the_way 0.27 / em_dash 0). Schemer voice matches rewrite Ch1–7, but L279 is a banned No-X / No-Y stack (hard fail). |
| 4 | Suspense | 9 | Live stakes: will the cow break to the line (L67–107); will the tendon hold or the seep take him (L163–201); will he eat before the pack arrives (L247–271); will the rough voice mark him (L291–323). |
| 5 | Mystery and foreshadowing | 9 | Wrong-sweet once on the bank trail, left unexamined (L95); second heartbeat distinct from the hum, unexplained (L191–197); Burr’s tendon silence (L301–307); mother’s non-look (L317–319). No R-32 answers. |
| 6 | Character introduction | 9 | Hale: “Again?” / “Your paw.” / “It holds.” then lets him go (L15–29); Burr denser on Ash’s prints then throat (L213–237); rough voice slow mark + “The runt eats last” (L309–323); mother tongue-touch, ears flat, no step (L317–319). Adults stay voice/patch labels. |
| 7 | Emotional investment | 9 | Mother’s “Stay with the stayers” paid with a non-look at the kill (L317–319); Burr’s “I took its throat” and the rest that never comes (L301–307); muzzle mark held while the pack watches (L311–315). Restraint lands. |
| 8 | Worldbuilding clarity | 9 | Hard line vs gray seeps earned in the flounder (L129–145); runners/stayers from the dawn leave; eat order shown two-by-two after the mark (L329–335). Practices as action first. |
| 9 | Magic or power-system clarity | 9 | Hum held under on the approach (L155); second beat felt-only and named as “something else” beside the hum (L191–197); hunger crash after the strain (L247–249); plain elk stays down vs strip’s refusal (L277–279, perception only). Limits on-page; Q1 unpaid. |
| 10 | Action readability | 9 | Hunt-by-ear blocked (L67–103). Bog flounder of young wolf / rough voice / Burr (L129–143). Tendon bite, kick, seep, cut, Burr throat (L163–237). Who/where/what changed stays clear. |
| 11 | Pacing | 9 | Three movements: dawn leave + hard-line wait (L1–65); hunt, bog, tendon, second beat, kill (L67–237); hunger/eat, mark, order, haul (L241–363). No summarized beat that needed staging. |
| 12 | Chapter ending | 9 | “Nobody looked back to see if he followed. Under his own heart, the second beat kept time with his feet.” (L363). Daylight motion on the slope; turns into Ch9 without den-night or vow close. |

## Must-fixes
1. **[style: banned Not-X / No-X stack]** L279: "Plain meat. No stone edge. No throat closing. He filed the difference and kept eating while the adults still dragged themselves free of the bog." — Stacked “No X. No Y.” is the same beta tic as rules.md `"Not X. Not Y."` (0/chapter) and the rewrite hard-fail checklist (“not X, not Y, it was Z” / “Not X. Not Y.”). Source: `_pipeline/rules.md` Editorial overrides / banned patterns; Ch7 rewrite v1 FAIL precedent. **Fix:** Replace with a positive observation, e.g. `The elk meat stayed down, hot and ordinary. He filed the difference from the strip and kept eating while the adults still dragged themselves free of the bog.`

## Should-fixes (non-blocking)
- **[M-2 edge]** L345: "A marked wolf ate last and slept at the edge." — Ash files the muzzle bite as a standing pack order, including sleep place not yet shown. **Suggest:** Keep it as observed consequence only, e.g. `He ate last and lay at the edge. Ash filed both against his face and kept still until the pack began to move.`
- **[colon density]** Body colon on L107 (“Winter math, written in breath and blood: …”) matches the ledger-colon habit flagged on Ch7. **Suggest:** Convert to a period or “and” join.
- **[fragment stack]** L145: "Bog against hard ground. The heavy wolves spent themselves in soft snow. The light one still had a path." — Three short beats in a row; risk of fragment-padding tic. **Suggest:** Join the first two.

## Hard-fail checklist
| Check | Result |
|---|---|
| Banned “not X. It’s Y” / “not X, not Y, it was Z” / “Not X. Not Y.” | **FAIL** — L279 “No stone edge. No throat closing.” |
| Invented / proposed / unapproved lore written as settled canon | None found; old Ch8 plot load carried; second beat shown-not-explained; schemer framing only; OQ-05 / Great Hunt / keepers / L numbers kept off page |
| Continuity breaks vs rewrite Ch5–7 | None; next-dawn after Ch7 last-light hard-line walk; wind reverse; split-stone strip; Hale/stayers; mother “Stay with the stayers”; wrong-sweet once; hum vs second beat distinct |
| Count or time-of-day contradictions | None; before light → gray → sun up → past highest → full-light haul |
| Bible canon edited | No (draft/review path only) |
| `style_check.py` | PASS |
| Word floor ≥ 3,000 | 3665 |

## Mechanical / continuity notes
- Hash verified before and after read: `fffaadfc3ce751ac28d6c16dfd5a1c15e42406e64e938e29eb06684c0e6c0ddc` (matches expected).
- Coverage vs REWRITE_RULES old-Ch8 must-carry: crust hunt; elk kill and haul; strip smell buried under elk trail; second heartbeat / hum under strain; mother’s non-look — all present. Also: Ash among stayers then hard line; hunt by ear; cow breaks downhill; heavy wolves flounder; tendon hold / seep / cut; Burr throat on Ash’s tracks; Ash eats soft meat early; young wolf drives him off; rough voice marks muzzle; “The runt eats last”; Ash last on the haul with second beat under his heart.
- Guardrails: no L1/L3 hits; no side-named paw/ear; adults unnamed; M-1 Hale unexplained; S-1/S4 eating separated from the change (beat at seep, eat later); Q1 unpaid; no “Great Hunt” / keepers / level words.
- Writer notes OQs left open on the page (not asserted): Q1 second beat; D-10 meat; mark / Burr silence; Hale; names; OQ-05; wrong-sweet perception only.
- Diff vs old-book Ch8 v2 is schemer framing + Hale paw exchange + mother callback + L279 meat comparison + minor line splits; plot facts unchanged.

## Verdict: FAIL
Lowest: Prose quality 8 · pass_min: 9 · must-fixes: 1 · hard fails: 1

## Smallest change to reach 9
- **Prose quality:** Fix or rewrite L279’s “No stone edge. No throat closing.” stack (must-fix 1). That clears the hard fail and lifts category 3 to 9 if nothing else is introduced.

This FAIL covers SHA-256 fffaadfc3ce751ac28d6c16dfd5a1c15e42406e64e938e29eb06684c0e6c0ddc only. Any edit voids prior bytes and requires a new hash and a new gate pass. Do not merge PR #15 on this draft.
