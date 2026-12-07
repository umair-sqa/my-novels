# Opening rework sample v1 — NOTES

**Status:** REVIEW ONLY. Not for promotion, publishing, or gate-ledger entry. Lives only under `_pipeline/samples/opening_rework_v1/`.

## Hook pitch

Scene one opens mid-assault: Zhao Ren’s boot is already on Fen’s shoulder in the ditch when something in the dark breaks a Mid Courtyard arm—and fifteen paces up the bank, the “weak” charity kid is watching his own shadow finish a job he never authorized. The hook is competence under horror: Shen Li starts managing the cover-up before dawn (sleeve, wash, moonlight nail, warden-lamp performance) while Zhao picks him as a direction. No system prompt, no reincarnation dump—just a schemer discovering his shadow has better posture, better instincts, and a body-count policy he didn’t vote for.

## How this differs from the current opening

| Current Ch1–5 | This sample |
|---|---|
| Opens with a “three ways to die” ranking essay, then the shadow stands | Cold-open in the ditch; the “shadow stood” beat is a short flashback after the grab |
| Competence builds across Ch1–2 (cover story in Ch2) | Cover-up and dry inventory start in scene one; claw-forge scheme still in Ch2 |
| Title style uses em dash (`Chapter 1 — …`) | Colon titles per later house style (`Chapter 1: Fifteen Paces`) |
| ~3,000–3,600 words/chapter | Author-requested tight band ~2,000–2,800 |
| Same beat spine (ditch → forge → trough hold → boundary → night watch) | Same canon events, reordered framing and sharper pulls; Ch1 title/hook reframed around distance and leash |

## Style_check

Ran `.claude/skills/novel-chapter-writer/scripts/style_check.py` with `--chapter N`.

- **Banned pivots / fragment padding:** no `Not X. Not Y.`, no `not X, it was Y`, no em/en dashes, no `the way`, curly quotes only, US `gray`.
- **Rates:** all `did_not` / `looked_at` / `the_way` / `em_dash` within config limits.
- **Only FAIL vs novel config:** `words < 3000` (novel floor). Author brief for this sample overrides to 2,000–2,800; every chapter sits in that band.

## SHA-256 (exact bytes after final style_check)

| File | Words | SHA-256 |
|---|---|---|
| `chapter_01.md` | 2306 | `14d232075cd79e2c71673e422fc16d67d0fc6a0f89a1477423981cfe6efec417` |
| `chapter_02.md` | 2149 | `a6a2c0e8c93139fe4bee9c822301bc71cb0b6244c50a2e5bf4ac5e96efd67ca1` |
| `chapter_03.md` | 2161 | `797e5cbc9d00eb64588f9f5b0f682c8e52332018dc6bf6366417347936753fbf` |
| `chapter_04.md` | 2009 | `43ddc5617cd0271a313fa36a998ae6a6e0535dce85850a204874373319ab50b3` |
| `chapter_05.md` | 2079 | `5e16bb34490e66c30c9e88c0a61cf27bc0116a32bb841880b0f1561c872f6187` |

## Canon liberties (flagged, not silent)

1. **Opening order:** ditch violence before the bunk “shadow stood” sequence (canon Ch1 order inverted for hook). Events themselves match approved Ch1.
2. **Word band:** sample length below the novel’s usual 3,000 floor by author instruction for this review pack.
3. **Title punctuation:** colon titles instead of the published Ch1–9 em-dash titles (house style since Ch10 / voice.md).
4. **Torch → flame wording on the wall (Ch5):** same props as canon night watch; wording leans “flame” to stay friendly with later torch-ban muscle memory. Canon Ch1 ditch still uses firelight that does not pin (RS #8/#9).
5. **Nation-building aside (Ch4–5):** brief internal framing of lists/tallies/sect-as-machine. Tone seed for audience appeal; not new world lore.
6. **Seal scrap at the markers (Ch4):** kept as glimpse/rhyming angles with the token, unread and untouched—aligned with later fragment/token threads, not a new named artifact.
7. **Mei noon laundry-lines beat:** announced in Ch4 dialogue as well as Ch5 (canon plants it in Ch5). Slight earlier plant for pull continuity.

## Open questions (left ambiguous on the page)

- Who cut `IF IT STANDS UP, DON’T FOLLOW IT` in Shen Li’s hand, and when (pre-story host / lost-time self / other)?
- What the Mid runners’ ash cloth will buy, and whose office reads it.
- Exact text of Mei’s falsified night-log line (memory cost; Ch5 keeps only *lantern / log / angle*).
- Whether the Second Yard disciple with the cold reports the wall shape (D-11 later names a Second Yard watchman with a cold as drum-night victim—identity/responsibility stay off-page here).
- What the seal scrap at the marker root is, and how it relates to the village token (U-12 / fragment threads later).
- Knot-count bookkeeping vs U-17 (sample keeps “named vs unnamed” without asserting numbering rules).
- U-11 firelight-pinning still PENDING; sample uses canon “doesn’t flicker / doesn’t like that light” without claiming firelight pins.

## Chapter map (this sample)

1. **Fifteen Paces** — ditch cold-open; follow/cleanup; moonlight nail; lamp performance; Zhao marks him; shutter warning.
2. **Flat Bottoms** — forged claws; Mei sees through them; Mid ash sample; tether to the cloth.
3. **Hold Still** — public trough; *Solve him.*; first daylight hold; *He would have killed you later.*; Fen: “You stopped it.”
4. **The Slope List** — boundary labor; sun drag; names lost; seal scrap glimpsed; patrol takes four names, his first.
5. **What the Log Will Say** — forced watch; leash past twenty; Mei lantern lie; truth debt at noon; south pull.
