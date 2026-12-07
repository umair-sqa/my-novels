# Chapter 23, beta read (rewrite v3)
File: wolf-sovereign/_pipeline/rewrite/drafts/chapter_23_v3.md · SHA-256: f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b · Words: 3227 · Read: 2026-12-01
Expected SHA-256: f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b · **Actual matches.**
Branch head: `8912994d96cd713044f7841dce1c617311ebb012` · **matches expected.**
Artifact: `/opt/cursor/artifacts/chapter_23_v3.md` · same SHA-256 · byte-identical.

Not fully cold: final review required reading rewrite story book / REWRITE_RULES / CANON_RECONCILIATION / open_questions / foreshadowing / book1_outline_v3 Ch23 beats, rewrite Ch22 v1 (sha 44ffa48a…efa), `ch23_review_v1.md`, `ch23_review_v2.md`, `ch23_writer_v3.md`, `style_check.py`, a v2↔v3 line diff, and independent seven-word scans in four tokenizers vs highest rewrite versions Ch6–Ch22. Full fresh read of v3 prose before scoring. Did not edit the draft. Did not touch canon or story book files. Did not merge or promote.

## Prior-file integrity
| File | Expected SHA-256 | Actual | Status |
|---|---|---|---|
| `chapter_23_v1.md` | b632f789234a9f3c8ef0cc2c6af0517c087e512a587ea3960d32be2836415cfb | same | **unchanged** |
| `chapter_23_v2.md` | 11c7bfb3cb4cfafc283d74e78382e427eb9e24af28b4ba3c4f30f9274c3efb7c | same | **unchanged** |
| `chapter_23_v3.md` | f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b | same | **matches** |

## Scope check (v2 → v3)
Exactly **six** lines differ; all other lines byte-identical to v2. Changed lines: **L7, L119, L255, L275, L289, L309.** No other line changed. Scope hard-fail: **clear.**

### Claimed new sentences — verified on the page
| Claim | Where | Present |
|---|---|---|
| “Moss’s black-water sour-sweet stayed with that blood.” | L289 | **yes** |
| “Burr’s denser weight held the firm stone.” | L119 | **yes** |
| “Hale tipped her split ear toward the groove.” | L275 | **yes** |
| “Ash planted the crook on the kept lip of the funnel.” | L7 and L309 | **yes** |
| “Competence lived in keeping the crook on the funnel rub while the whole field listened upward.” | L255 | **yes** |

### Five v2 cited lifts — gone (reviewer tokenizer)
| v2 cited 7-gram | in v2 | in v3 |
|---|---|---|
| moss s sour sweet under black water | yes | **no** |
| burr s denser body owned the firm | yes | **no** |
| hale s split ear tipped toward the | yes | **no** |
| on the funnel s kept lip hale | yes | **no** |
| the crooked paw on the funnel s | yes | **no** |

## Story so far (what the reader knew)
Same bridge as v2: Ch22 first pale → Ch23 hard light; Hale + six under count; Burr open-then-late unpaid; near musk / far blank; tall shape shut; pinch-heart belly unpaid; wrong light shut. Unresolved: soft-hold / Hale terms / Burr split as law; HYBRID; M-5/R-32; D-23; Q1; OQ-08; D-10; D-13.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “Hard light took the scrub.” (L3). Steam / denser coats already on outer holds (L5); count continues without a pocket dump. |
| 2 | Atmosphere | 9 | Hard-light steam; near/far smell limit; mesh / lee / groove; hollow blood; field notice (L5–9, L55–61, L87–91, L227–247, L259–273). |
| 3 | Prose quality | **9** | `style_check.py` PASS (3227 words; did_not 0.93 / looked_at 0 / the_way 0 / em_dash 0; soft warn words < 3300). Comedy/Competence ×3 pairs across L103 / L255 / L305–307. Banned pivots / em dashes clean. The five v2 lift hard fails are gone under reviewer / kept / stripped. Prose re-earned on this page; the v2 score of 8 is not carried forward. |
| 4 | Suspense | 9 | Mesh-first assault → hollow → Burr enter → offering → denser coat for Hale → field notice → downhill (L55–317). |
| 5 | Mystery and foreshadowing | 9 | Wrong light shut (L9, L229, L239); tall brace unpaid (L121–133); notice / quieter count unpaid (L237–247, L301–315); meat/heart not causal (L49, L163, L183); near/far smell uncaused (L5, L283–285). Held items unpaid. |
| 6 | Character introduction | 9 | Scout / tap-hook; Hale; Burr; pale eyes; hollow vs denser spent; adults unnamed. |
| 7 | Emotional investment | 9 | Hollow cost (L91–99); refusal (L169–183); denser coat spent defending Hale (L213–215); mother/Moss kept off shelf (L289). |
| 8 | Worldbuilding clarity | 9 | Place words only; HYBRID labels off. Clock hard light after first pale held. Soft light not reopened. Six + Hale clean. Hollow singular. |
| 9 | Magic or power-system clarity | 9 | Tall lean brief then shut; smell limit uncaused; belly/gut/nose denies cause; notice as felt weather unpaid. |
| 10 | Action readability | 9 | Mesh drop through downhill stays readable; who stands where holds. |
| 11 | Pacing | 9 | Three movements; no Ch22 rush reprint. Phone paragraphs: 0 ≥45; 0 ≥70; max 44. |
| 12 | Chapter ending | 9 | Downhill buy; unpaid notice; quieter count unpaid; L317 pull into Ch24. |

## Must-fixes
None.

## Seven-word scan results (full v3 vs Ch6–Ch22 highest versions)
Ch22 prior used: `chapter_22_v1.md` sha `44ffa48a22d69e902c0f583bc4c4b4870a68fa99f5090e27eafb844eb98c4efa`.

| Tokenizer | Unique shared ≥7 | New in v3 vs v2 | Overlap with edited character spans | Verdict |
|---|---|---|---|---|
| reviewer (`[A-Za-z0-9']+`, hyphen splits, curly apostrophe outside class → `funnel’s` = funnel + s) | **0** | 0 | 0 | **PASS** |
| apostrophes kept (curly→straight, kept in token) | **0** | 0 | 0 | **PASS** |
| apostrophes stripped | **0** | 0 | 0 | **PASS** |
| apostrophe-split (`'` as its own token) | **8** | **0** | see note | **PASS** (grandfathered; see list) |

Maximal contiguous reviewer runs ≥7 vs any prior: **0**.

### Apostrophe-split 7-grams (confirm / correct manager list)
Manager list of 8: **confirmed exact set** (no extras, none missing). Correction on location for one item:

| # | 7-gram | Line(s) | Same byte-for-byte in v2? | Cited as v2 hard fail? | Notes |
|---|---|---|---|---|---|
| 1 | the scrub ' s outer holds and | L47 | yes | no | outside six changed lines |
| 2 | burr ' s denser smell thickened until | L107 | yes | no | outside |
| 3 | what ' s left burr said soft | L113 | yes | no | outside |
| 4 | hale ' s breath came short against | L135 | yes | no | outside |
| 5 | the scout ' s empty weave flashed | L147 | yes | no | outside |
| 6 | the scout ' s streak found ash | L179 | yes | no | outside |
| 7 | mother ' s blood on loose stone | **L289** | yes | no | Manager said “outside the six changed lines.” **Corrected:** line number L289 is one of the six changed lines. Character-level delta on L289 is only `sour-sweet under black water` → `black-water sour-sweet` (starts at col 72). The mother clause (cols 34–63) lies entirely in the **unchanged common prefix** and is byte-identical to v2. Not new in v3; not a v2 cited fail; does not overlap the edited span. Listed, not failed. |
| 8 | true hale ' s neat line breathing | L291 | yes | no | outside |

No split-mode 7-gram is new in v3. No split-mode 7-gram overlaps a character-level edit span. Under Umair’s five-span scope and the grandfather rule for preexisting uncited split hits, these eight are **listed, not hard fails**.

## Open lore / held items
HYBRID felt-only held. M-5 / R-32, D-23, Q1, OQ-08, D-10, D-13 unpaid. Wrong light unexplained. Meat/heart never causal. Nose partial return uncaused. Ten open questions remain open for Umair (same list as v2). Soft-hold / Hale terms / Burr split / lee move / hollow kill / tall brace / offering refuse / field notice stay DEFAULTs, not story book canon.

### Clock / counts / restage
- Hard light after Ch22 first pale (L3, L17); soft light not reopened (`Soft ends` / `Soft stayed shut` absent; scout uses “Count still holds… Past that look is another price.” L295).
- Six + Hale consistent; hollow singular (“One hollow. One denser.” L215; L285).
- Mesh-first assault (L55–57); Ch22 first rush not restaged.

## Should-fixes (non-blocking)
- Word count 3227; floor ≥3000 held; soft style_check warn only (`words 3227 < target 3300`).
- Eight grandfathered apostrophe-split 7-grams remain in unchanged prose; optional later cleanup if Umair wants split-mode zero everywhere, outside this five-span brief.

## Hard-fail checklist
| Check | Result |
|---|---|
| Banned pivots / stacks | **PASS** |
| Em dash (U+2014) / en dash | **PASS** — em **0**, en **0** |
| Unapproved lore as settled canon | **PASS** (DEFAULT flags only) |
| Continuity vs Ch22 / story book | **PASS** |
| Count or time contradictions | **PASS** |
| Canon or story book file changed | **PASS** — none in PR vs `origin/main` |
| `style_check.py` | PASS; rates did_not 0.93 · looked_at 0 · the_way 0 · em_dash 0; warns [words 3227 < target 3300] |
| Word floor ≥ 3,000 | 3227 |
| Phone-friendly paragraphs | **PASS** — 0 ≥45; 0 ≥70; max 44 |
| Duplicated beats / Ch22 rush restage | **PASS** |
| v3 scope beyond six lines | **PASS** — only L7, L119, L255, L275, L289, L309 |
| 7+ word lifts (reviewer / kept / stripped) | **PASS** — 0 |
| 7+ word lifts (apostrophe-split new or in edit span) | **PASS** — 0 new; 8 grandfathered listed |
| Five v2 cited lifts cleared | **PASS** |

## Mechanical notes
- Em dash count: **0**. En dash: **0**.
- style_check: PASS · words 3227 · fails [] · warns [words 3227 < target 3300].
- Curly quotes only; no grey / semicolon / exclamation.
- R-17 floor held; Ch1 stranger-glance amend not reopened.
- Title: **Chapter 23: The Pass Battle**.
- This review is not a merge and not a promotion.

## New facts for the author (defaults / page facts; not approved canon)
Same spine as v2: mesh-first distinct assault; lee move; one hollow + one denser spent; tall brace shut; offering refused; field notice / quieter count unpaid; denser knot downhill; six under count. v3 changes wording of five lift spans only.

## Verdict: PASS
Lowest: all categories 9 · pass_min: 9 · must-fixes: 0 · hard fails: 0 · em dash count: 0 · style_check: PASS · v1/v2 hashes unchanged · only six lines changed from v2 · five cited lifts gone

This PASS covers SHA-256 f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b only. Any edit voids this PASS. **Not a merge. Not a promotion.** Author promotion remains a separate human step.
