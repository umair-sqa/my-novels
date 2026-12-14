# Chapter 52, beta read (v2) — independent cloud review

File: `_pipeline/drafts/chapter_52_v2.md` · SHA-256: `81717286b49d0d079bc8b4a1bdc176419e832d4396dad90d362e824595def50b` · Words: 3055 · Read: 2026-11-14

**Independent cloud gate.** Supersedes the earlier same-hash PASS row for scoring purposes. not cold: caller required Ch49, Ch50, and Ch51 draft v2 for continuity, plus bible paths, `rules.md`, `lore_log.md`, and continuity-editor / beta-reader guidance. Did **not** open `_pipeline/reports/`, plans, or `chapter_52_v1_review.md` as scoring inputs. `continuity.md` is missing from this novel's `_pipeline/`; story-so-far built from Ch49–51 and bible only.

style_check.py: **PASS** (did_not 0.98, looked_at 0.0, the_way 0.0, em_dash 0.33 per 1k; no rule FAILs; no warns). Hash re-verified after reading: unchanged.

## Story so far (what the reader knew)

Naruto and Sasuke are the strongest living shinobi. Lab recoveries led to Shiohama’s purchase ledgers. On the salt barge beyond anyone’s water, the Salt Mistress withdrew the sale: sealed copies tonight to all five villages plus the land’s court, and she will enter land custody for trial. The man in wool left alone in the white boat; his three porters had gone down the midships hatch and never came up. Sasuke called Naruto to the open hatch.

## Scores

| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | "The midships hatch stood open to the dark." + empty ladder / one-man white boat raises who is below and what they are doing. |
| 2 | Atmosphere | 9 | Black swell, tilting deck, lamp-oil fire, violet light under the hull, lime steam — place and weather are concrete. |
| 3 | Prose quality | 8 | Mostly clean and within style_check limits, but L95 still uses the banned not-X / it-was-Z tic (see must-fix 1). |
| 4 | Suspense | 9 | Live stakes every section: sink clock, patches under load, boat chase, physician escape, packets still owed tonight. |
| 5 | Mystery and foreshadowing | 9 | Man in wool files the Susanoo; principals unnamed; Funayama recalculates; physician kept as witness — threads advance without lecture. |
| 6 | Character introduction | 9 | Kurotsuchi lime-to-elbows; Temari fan; Darui "Write the lift"; Toki writing wet; Salt Mistress calm on the chest; wool's "That's a pity." |
| 7 | Emotional investment | 9 | Sakura's quiet "Idiot" / "not something worse"; Toki's chattering teeth and crooked letters; Funayama's wordless glance. |
| 8 | Worldbuilding clarity | 9 | "The treaty did not hold the deck… His word still did" stages open-water limits in use; packets/custody deferred, not resolved by force. |
| 9 | Magic or power-system clarity | 9 | Full Susanoo lift, hold minutes, blood/soft vision, knees give; gold hands catch tags; costs visible. Magnitude still an open lore question (below). |
| 10 | Action readability | 9 | Tags → three breaches → porters swim the wake → lift → lime/brace → Naruto's boat fight on-page → physician rope — who/where/what changed is clear. |
| 11 | Pacing | 9 | Three beats (sink/lift, mend-and-captures, lower-and-aftermath); nothing that should be staged is summarised away. |
| 12 | Chapter ending | 9 | "Ah… That's a pity." turns the win into an unfinished purchase and pulls into packets/custody. |

## Hard-fail checks

| Check | Result |
|---|---|
| style_check.py | PASS |
| Banned "not X, not Y, it was Z" / "not X. It was Y" (any variant) | **FAIL** — L95 (must-fix 1) |
| Canon / head-count vs Ch49–51 | PASS — 3 porters via midships hatch → swim through tag breaches to white boat; 4 return (3 bound + wool); Toki recovered by white-rag strangers; cabin sea chest vs deckhouse originals consistent with Ch51 |
| Invented / unapproved canon as settled fact | No hard contradiction found; see open lore (L-004 brace; ocular-cost magnitude) |
| Author direction (strength shapes events; not paperwork-first) | Met — Susanoo lift and Naruto's gold chase decide the night; "Strength first. Paper in the morning." / packets still tonight |

## Must-fixes

1. **[hard rule: banned construction]** L95: "The glance held neither thanks nor challenge. It was the look of a man recalculating what a night on open water was worth, now that he had seen the price paid in public."
   - Why: Rules sheet bans `"not X. It was Y"` constructions (SB L1354); this is the same tic as neither-X-nor-Y / it-was-Z.
   - Source: `_pipeline/rules.md` → Banned and limited words; caller hard-fail list.
   - **Fix:** Replace with one direct sentence, e.g. `Funayama's glance toward the rail was a recalculation: what a night on open water was worth, now that he had seen the price paid in public.` (or cut the negation frame entirely).

## Open lore questions (not must-fixes)

- **L-004 (proposed):** improvised earth/stone brace under the cracked keel while Susanoo carries load — needed for 52-B; still proposed, not approved.
- **Ocular cost magnitude:** temporary right-eye blood and soft vision during the barge lift is staged as Susanoo strain (bible: strain costs chakra and vision). Confirm it stays temporary exertion, not the unapproved lasting "barge lift dims the eye" AU (rules.md citing RV-36 B7).
- **"Iwa's congealing lime":** village-branded hull craft — workable, not yet an approved named technique.

## Verdict: FAIL

Lowest: Prose quality **8** · pass_min: **9** · must-fixes: **1**

## Smallest change to reach 9

- **Prose quality:** Rewrite L95 to remove the neither-X-nor-Y / It-was-Z frame (must-fix 1). Re-run style_check and re-gate the new bytes.
