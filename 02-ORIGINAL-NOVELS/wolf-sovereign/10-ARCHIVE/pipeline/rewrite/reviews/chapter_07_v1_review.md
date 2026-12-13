# Chapter 7, beta read (rewrite v1)
File: wolf-sovereign/_pipeline/rewrite/drafts/chapter_07_v1.md · SHA-256: 6e79417561b36d99c284e407d50794649a262c2d9ba6419203baaefdfd230de0 · Words: 3967 · Read: 2026-11-16
Not fully cold: task required continuity against rewrite bible / REWRITE_RULES / CANON_RECONCILIATION (incl. approved Ch1 stranger-glance amend), old-book Ch7 plot facts (`_pipeline/drafts/chapter_07_v2.md`), rewrite Ch1–5 (`samples/opening_rework_v1/`), rewrite Ch6 (`rewrite/drafts/chapter_06_v1.md`), style rules, and the writer notes file in PR #14. Did not open editor reviews of other drafts beyond the Ch6 rewrite review format for output shape.

## Story so far (what the reader knew)
Ash hid a strip from the elders’ carcass under a spruce root after his gut rejected it; he shows the limp and keeps the hum unnamed. Winter hunting left an empty deer line, one frozen mouse (young wolf only), Burr denser, and Hale watching him without pity while adults go quiet near her. Wrong-sweet trail still runs toward the high rocks. Unresolved: why the mountain missed him, what Burr’s change is, the strip’s refusal, Hale’s silence, and winter’s hard math without Moss.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “The strip under the spruce root had frozen into the shape of his teeth.” (L3). Concrete cache image; no Ch6 recap dump. |
| 2 | Atmosphere | 9 | Pre-dawn spruce pocket, night-hard crust, reed flats with rime and steaming seeps, long blue sundown shadows (L3–19, L65–67, L183–191, L393). Early-winter texture holds. |
| 3 | Prose quality | 8 | `style_check.py` PASS (3967 words; did_not 2.27 / looked_at 0.50 / the_way 0 / em_dash 0). Schemer voice matches rewrite Ch1–6, but L329 is a banned Not-X pivot (hard fail). |
| 4 | Suspense | 9 | Live stakes: will the hum stay down on the sorting slope (L101–119); will scouts smell him at the bank (L267–291); will mother read the strip on his muzzle (L355–379). |
| 5 | Mystery and foreshadowing | 9 | Fresher wrong-sweet across the elk path, left unexamined (L257–273); Hale sorted out with no word (L85–99); mother scrub + “Protect or hide” held unanswered (L367–381). No R-32 answers. |
| 6 | Character introduction | 9 | White-patched male in mud and elk smell (L25–27); Hale’s neat feet / “I ran it” / silence (L85–97); Burr dense and warm once then put away (L81–83). Adults stay voice/patch labels. |
| 7 | Emotional investment | 9 | Mother’s fear-smell then hard scrub until his face burns (L367–379); Hale’s clean run sorted into waiting (L85–99). Restraint lands. |
| 8 | Worldbuilding clarity | 9 | Sorting run shown as action; runners/stayers split from the rough voice’s call (L59–71, L127); hard line of frozen tussocks earned by stepping off into mud (L219–229). Practices not lectured as law. |
| 9 | Magic or power-system clarity | 9 | Hum held on the slope with intentional fall (L103–119); far hearing tracks scouts (L169–177); private burst + hunger cost (L297–307); strip still closes his throat (L9–11). Limits on-page. |
| 10 | Action readability | 9 | Slope sorting blocked (L65–119). White-patched male through the seep (L193–205). Hard-line walk and three-hop retreat into reeds (L229–275). Who/where/what changed stays clear. |
| 11 | Pacing | 9 | Three movements: dawn cache + sorting (L1–149); scouting / reed flats / wrong-sweet / return (L153–311); runners’ talk, Hale look, mother scrub, cache move + hard-line walk (L315–401). No summarized beat that needed staging. |
| 12 | Chapter ending | 9 | Daylight motion on the hard line while light holds (L401), after strip under the split stone (L395–399). Turns into Ch8 without den-night or vow close. |

## Must-fixes
1. **[style: banned Not-X pivot]** L329: "It did not trail off. It stopped all at once, and the only sound left in the pocket was the rough voice’s breath through its scars." — Classic “not X. It [did] Y” pivot; hard fail under rewrite gate / rules.md recurring beta tic (“Not X. Not Y.” / “not X. It’s Y”). L327 already says “The talk stopped.” Source: `REWRITE_RULES.md` + `_pipeline/rules.md` Editorial overrides / banned patterns; Ch6 rewrite hard-fail checklist. **Fix:** Delete L329, or replace with: `It cut off all at once, and the only sound left in the pocket was the rough voice’s breath through its scars.`

## Should-fixes
- **[fragment stack]** L5: "Dark all through. Hard as the earth it had lain against." — Two stacked fragments where old Ch7 had one flowing sentence; risk of Ch3/Ch6 fragment-padding tic. **Suggest:** `Dark all through and hard as the earth it had lain against.`
- **[colon density]** Body colons run above the voice target (0–3/chapter) on several “filed …:” ledger lines (L43, L61, L99, L249, L343). **Suggest:** Convert two or three to periods or “and” joins so the ledger does not mark every beat the same way.
- **[M-2 edge]** L61: "runners would eat, stayers would wait" — Ash’s forecast edges toward stating pack practice as rule. **Suggest:** Keep it as observed consequence only, e.g. `runners went with the rough voice; the rest were left behind, and the crust would decide which bodies the pack could still spend.`

## Hard-fail checklist
| Check | Result |
|---|---|
| Banned “not X. It’s Y” / “not X, not Y, it was Z” / “Not X. Not Y.” | **FAIL** — L329 “It did not trail off. It stopped all at once…” |
| Invented / proposed / unapproved lore written as settled canon | None found; old Ch7 plot load carried; schemer framing only; OQ-05 frost / Great Hunt / keepers kept off page |
| Continuity breaks vs rewrite Ch1–6 | None; spruce-root strip, limp/hum, frozen mouse, empty deer line, Hale, Burr denser once, wrong-sweet/high rocks bridge cleanly from Ch6 |
| Bible canon edited | No (draft/review path only) |
| `style_check.py` | PASS |
| Word floor ≥ 3,000 | 3967 |

## Mechanical / continuity notes
- Hash verified before and after read: `6e79417561b36d99c284e407d50794649a262c2d9ba6419203baaefdfd230de0` (matches expected / PR-reported value).
- Coverage vs REWRITE_RULES old-Ch7 must-carry: spruce cache → split stone; sorting run; Ash holds hum / joins stayers; trails scouts; white-patched male through seep; hard line; elk by willows; fresher wrong-sweet; Hale silence/look; mother scrubs strip smell (“Stay with the stayers”); daylight hard-line walk — all present.
- Guardrails: no L1/L3 hits; no side-named paw/ear; adults unnamed; M-1 Hale silence unexplained; S-1 gut rejection only; Q1 unpaid; “long hunt” event-word only.
- Writer notes OQs left open on the page (not asserted): OQ-05 frost deferred; Hale with stayers unexplained; protect-vs-hide unanswered.

## Verdict: FAIL
Lowest: Prose quality 8 · pass_min: 9 · must-fixes: 1 · hard fails: 1

## Smallest change to reach 9
- **Prose quality:** Fix or delete L329’s Not-X pivot (must-fix 1). That clears the hard fail and lifts category 3 to 9 if nothing else is introduced.

This FAIL covers SHA-256 6e79417561b36d99c284e407d50794649a262c2d9ba6419203baaefdfd230de0 only. Any edit voids prior bytes and requires a new hash and a new gate pass. Do not merge PR #14 on this draft.
