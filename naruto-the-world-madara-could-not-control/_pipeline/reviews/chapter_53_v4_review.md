# Chapter 53, independent review (draft v4)

File: `_pipeline/drafts/chapter_53_v4.md` · SHA-256: `c4e2cb53e564df1403285f4d90f12b02c3064ab829a36e78cd94120d175f7a2f` · Words: 3127 · Reviewed: 2026-11-15

Config unconfirmed: rules may change

**Independent reviewer gate for PR #13 (Umair-approved one review of v4).** not cold: caller required AGENTS.md, bible paths, `rules.md`, `lore_log.md`, Ch50 (`chapters/current/ch_0050_…`), Ch51 (`chapters/current/ch_0051_…`), Ch52 draft **v3** only (`bc7cd3da0e33a4b634875a96f9019fa49d3675fae34481085b52772d15312958`; ignore orphaned Ch53 v3), prior `_pipeline/reviews/chapter_53_v1_review.md` and `chapter_53_v2_review.md`, and the open lore-question comment on PR #13 (L-007 / **L-008** / mandate-vs-fitting / seasonal inspection / ocular cost). Did **not** open `_pipeline/reports/` as a scoring input. Draft was not edited. Ignore v3.

style_check.py: **PASS** (did_not 0.0, looked_at 0.32, the_way 0.32, em_dash 0.96 per 1k; no FAILs; no warns). Words 3127 (≥ `min_words` 2000; at/above target 3000). Expected sha `c4e2cb53…175f7a2f`: **verified match**. Hash re-verified after reading: unchanged.

## Story so far (what the reader knew)

Naruto and Sasuke are the strongest living shinobi. On open water beyond Kiri's line, the Salt Mistress withdrew the sale and promised sealed ledger packets the same night to all five villages plus the land's court. Porter tags cracked the barge; Sasuke held a full Susanoo under the hull while Kurotsuchi patched; Naruto's gold took the white boat — wool-man and three bound porters — and Sakura meant the house physician for Iron. Packets were still owed that night. The man in wool called it a pity.

## Scores

| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | "Naruto handed them out in the last of the night, on the deck, with everyone watching." — concrete image; raises what and to whom. |
| 2 | Atmosphere | 9 | Lime-patched barge, gray swell, smoke/salt/wet wood, sky "still black at the edges," evening shingle lanterns, border stone with rows/wells/toll board. |
| 3 | Prose quality | 9 | style_check PASS; classic banned not-X / It's-Y pivot removed (wool-man refusal is plain). Mild fragment "Not the council. Her." (L15) and "Not all of it yet." (L145) are not the banned "not X. It's Y" form. |
| 4 | Suspense | 9 | Beach arrest vs paper+gold; "what Kumo would bind to a yes"; strangers on the thinning crowd; Akane at the stone — live stakes each movement. |
| 5 | Mystery and foreshadowing | 9 | Unnamed principals "watching"; Funayama's twenty-year hate; cellar people claiming the gallery — threads advance without lecture. |
| 6 | Character introduction | 9 | Funayama redirecting Kiri's packet to Mei; Darui "Dull" / "Good answer"; Salt Mistress's unsteady hands; Akane "I'm going to be in it." |
| 7 | Emotional investment | 9 | "He hates me… And he'd rather I had a court"; Akane going still "like cold water"; Sasuke turning back alone at the stone. |
| 8 | Worldbuilding clarity | 6 | Custody-end counting and seasonal inspection stage cleanly, and Iron/wool split is honest — but Funayama's shingle diversion is written as settled working law (L55–L89) while lore_log **L-008 is only `proposed`**, not approved source/canon (see hard fails). |
| 9 | Magic or power-system clarity | 9 | Right-eye blood/linen, "most of the sight. Not all of it yet," outside anyone's water, hold ~quarter hour; gold climbs and goes out in one breath — costs and limits visible. |
| 10 | Action readability | 9 | L77: coast-guard hand on hilt → Naruto's gold up → hand comes off empty → gold out → stand-down follows. Who/where/what changed is clear; strength shapes the decision without gratuitous combat. |
| 11 | Pacing | 9 | Dawn handout → shingle → inspection/strangers → border; gold beat balances politics; L201 travel compresses but does not erase a staged turn. Politics tests what strength cannot (court/counting) after strength is felt. |
| 12 | Chapter ending | 9 | "Then he turned round, and went back down the road the way he had come." — court becomes the land's, not his; pulls into custody/trial. |

## L-008 status (explicit)

| Item | Status in `_pipeline/lore_log.md` | In source/ bible as approved instrument? | In v4 prose |
|---|---|---|---|
| **L-008** — Funayama alone, as Kiri councillor present, writes the shingle diversion to the land's court (no Mei land-court signature on the barge) | **`proposed` only** (not `approved`) | **No.** Bible lists Funayama as councillor (means: council votes, envoy); Ch50 gives Mei investigator consent only; Ch51 land-court bargain is cabin-side, after cliffs; no approved rule that a councillor present may bind Kiri's coast guard / divert a Kiri merchant arrest to the treaty land's court. PR #13 open lore Q: "Does Mei later ratify Funayama's shingle order, or does council authority stand alone?" | Settled as fact: L55 signs "as Kiri's councillor present"; L61 "Funayama's council order"; L87 "On Funayama's authority as Kiri's councillor present, Kiri would not take the Salt Mistress…" |

**Hard fail:** proposed lore written as settled canon. Rules: unresolved/PROPOSAL stays ambiguous on the page, never filled (`rules.md`; SB labels).

Related (not the same hard fail): **L-007** remains `proposed` but the page correctly leaves the wool-man's forum **unnamed** (L47–L49, L107) — proper handling of unresolved lore.

## Prior must-fix resolution (v1 + v2)

### From `chapter_53_v1_review.md` (gate body)

| # | Must-fix | Status | Quote / note from v4 |
|---|---|---|---|
| 1 | Temari packet: Naruto still holds "Temari's packet" after Suna's copy went to Temari | **RESOLVED** | L9: `"Suna's to Temari."` · L193: `"Temari, who still held Suna's sealed packet under her arm"` |
| 2 | Banned not-X / It's-Y at wool-man refusal | **RESOLVED** | L35: `"I don't have their names. That's what they pay me for."` — no classic "not X. It's Y" pivot found |
| 3 | Iron "neutral host" for wool-man (L-006) | **RESOLVED** | L43 physician→Iron for fitting only; L47–L49 / L107 wool-man temporary holding, `"Forum unnamed"` / `"forum still unnamed"`; L-006 is `cut` in lore_log |
| 4 | No decisive Naruto/Sasuke power beat after Ch52 | **RESOLVED** | L77: `"Naruto let the gold climb his arms… The man's hand came off the hilt empty."` — capability changes the stand-down path on-page |

### First-pass v1 extras (PR #13 first comment / alternate hard-fail set)

| # | Must-fix | Status | Quote / note from v4 |
|---|---|---|---|
| A | Mei's seal already drying on the barge with no courier | **RESOLVED** (path removed) | No Mei land-court seal on the barge. L55 Funayama writes alone. (Replacement is L-008 — see hard fail.) |
| B | Handout timing vs Ch51/Ch52 "tonight" | **RESOLVED** | L3: `"in the last of the night"`; L5 sink ate first hours; L25: `"The same night. The same hour."` |
| C | Temari packet (same as v1 #1) | **RESOLVED** | See above |

### From `chapter_53_v2_review.md`

| # | Must-fix | Status | Quote / note from v4 |
|---|---|---|---|
| 1 | Mei's pre-cliff contingency / invented signature timing | **RESOLVED as removal; NOT RESOLVED as approved replacement** | Mei pre-cliff paper gone. L55–L89 replace it with Funayama's council order — lore_log **L-008 `proposed` only**. Settling that instrument without author approval is a **new hard fail**. |
| 2 | Banned not-X / It's-Y (L35 and inspection pivot) | **RESOLVED** | L35 plain refusal; L149 `"The live question still sat in the quiet: what Kumo would bind to a yes."` — no "not whether… It was…" |
| 3 | Iron "neutral host" for wool-man | **RESOLVED** | See v1 #3 |
| 4 | No new decisive power beat | **RESOLVED** | See v1 #4 |

## Hard-fail checks

| Check | Result |
|---|---|
| style_check.py | PASS |
| Length under ~2000 / `min_words` 2000 | **No** — 3127 ≥ 2000 |
| Banned "not X. It's Y" / "not X, not Y, it was Z" pivot | **PASS** — none found (L15 / L145 are not the banned form) |
| Canon / continuity vs Ch50–52 v3 (packets night, Temari packet, physician→Iron promise, Susanoo cost) | **PASS** for those beats |
| Invented / unapproved / **proposed** lore written as settled | **FAIL** — **L-008** Funayama council-order diversion settled in prose while lore_log status is `proposed` only; PR #13 still asks Umair whether Mei must ratify |
| Author direction (Naruto/Sasuke strongest; strength felt; politics tests what strength can't) | **Met on the page** — gold reshapes the hilt moment; court/counting/custody remain what strength cannot finish. Does **not** clear the L-008 lore hard fail. |

## Must-fixes (this review)

1. **L55 / L61 / L79 / L87 (Funayama's council order — L-008 `proposed` only) — unapproved lore written as settled.** Quotes: `"Then he signed his name as Kiri's councillor present"`; `"Funayama's council order"`; `"On Funayama's authority as Kiri's councillor present, Kiri would not take the Salt Mistress on Kiri soil…"`. (source: `_pipeline/lore_log.md` L-008 status `proposed`; PR #13 open lore question 2; `rules.md` — unresolved/PROPOSAL never filled as fact; Ch50 = Mei investigator consent only; bible Funayama = councillor/votes/envoy, not an approved unilateral diversion power.) **Fix:** Do not settle councillor-alone land-court diversion until Umair approves L-008 (or an alternate). Keep the path ambiguous on the page, or stage an honest post-Ch51 Mei ratification / courier, or leave venue contested while gold + cost buy time — and only then log/approve the instrument.

## Should-fixes

- **[prose habit]** L15 `"Not the council. Her."` — adjacent to the banned pivot family; not a hard fail. **Suggest:** `"Give it to the Mizukage. Not to the council."` in one breath, or `"The Mizukage. Personally."`
- **[lore hygiene]** L-007 still `proposed`; forum-unnamed staging is correct — get author name-or-keep-blank before later chapters invent a court.

## New lore

| Item | Where | In bible / decisions / approved lore? | Action |
|---|---|---|---|
| Funayama councillor-present shingle diversion / "council order" | L55–L89 | lore_log **L-008 `proposed` only** | **Must-fix** — do not settle |
| Wool-man joint temporary holding, forum unnamed | L47–L49, L107 | lore_log L-007 `proposed`; left blank on page | Flag for author; OK as written |
| Physician→Iron fitting / witness only | L41–L43, L107 | Aligns with Sakura Ch52 promise; not mandate criminal forum | OK if author confirms split (PR open Q3) |
| Seasonal "every season… wherever you are" | L155 | Held 53-C / outline residue; still unbounded | Open lore Q; not settling a new criminal forum |

## style_check rerun

Verdict: PASS · fails: none · rates per 1k: did_not 0.0, looked_at 0.32, the_way 0.32, em_dash 0.96 · warnings reviewed: none

## Recurring issues checked (from past Ch53 reviews)

- Temari packet contradiction: clear
- Banned not-X / It's-Y: clear
- Iron neutral host / L-006: clear (cut)
- Mei pre-cliff contingency: clear (removed)
- Packet "tonight" timing: clear
- Power-felt after Ch52: clear (gold beat)
- Unapproved legal instrument on the shingle: **found** — L-008 proposed settled as fact (must-fix 1)

## Verdict: FAIL

Lowest: **Worldbuilding clarity 6** · pass_min: **9** · must-fixes: **1** · hard fails: **yes** (L-008 proposed lore settled)

Merged: **no**

## Smallest change to reach 9

- **Worldbuilding clarity / hard fail:** Resolve L-008 with Umair first. Until approved, strip or hedge Funayama's unilateral "council order" so the diversion is not settled working law (ambiguous holding / need for Mei's hand / contested venue), while keeping the gold beat and the Iron/wool split.
- Without that, the gate cannot PASS regardless of the other eleven scores.
