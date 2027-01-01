# Chapter 010 — Consolidated QA Audit Report

* **Draft audited:** `chapter-010-draft-v1.md` (2,114 words after first fixes). **Final:** `chapter-010-final.md` (2,179 words; 21 under the soft 2,200 target, above the 2,000 floor). **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting.
* **Operating mode:** single operator. Four labelled passes by the drafting assistant, not independent agents; the cold read was not blind. A fresh external reader is still required.
* **Content note:** the harvest is not shown; no restraint technique, method, disposal or forged record is on the page.

## 1. Continuity & Logic Audit (Agent 08 role)
| ID | Severity | Location | Issue | Fix |
|---|---|---|---|---|
| CON-01 | MAJOR | S2 | Sōma could not go north and return within one day, and his departure on Day 131 was after the decision on Day 129 | Departure moved earlier (Day 126, mentioned in S1); return Day 132 dusk |
| CON-02 | MAJOR | S1, S5 | Day counts: Genzō asked Day 67, so sixty-five days to Day 132 (sixty-eight is since the Bite) | Corrected: "sixty-five days" for the unkept promise, "sixty-eight days" for the pulse |
| CON-03 | MAJOR | S5 | Last letter "five days before the moon" could not have reached the block by Day 136 and was vague | "nine days before the night in the first chamber" |
| CON-04 | MAJOR | S2, S4, S5 | Season words ("spring", "winter", "autumn", "leaves fall") when the season is not fixed | Removed |
| CON-05 | MINOR | Gate | "None of", "instead of", an "X. Not Y" pivot, overlong paragraphs, seven-word overlaps with Chapters 7 and 9 | Reworded and split |
| CON-06 | MINOR | S3 | A second "I will" from Kaito | Genzō rejects it: "Do not say it." |
| CON-07 | NOTE (author review) | S2, S5 | Brother's name Kuroda Kōji, sandal stall, third town (AF-05 extended) | AF-05 |
| CON-08 | NOTE (author review) | S1, S3 | Kaito takes a pack member's life to gain strength, reasoning from an old story; the rush then settles lower and keeps shifting | AF-10 |
| CON-09 | NOTE | S3 | Method guard: nothing shown of the act or disposal | Confirmed |

Eight checks: Timeline (Day 129; Sōma out Day 126, back Day 132; harvest Day 132; settle Days 133 to 135; letters Day 136): PASS after CON-01 to CON-03. Physical state: PASS (the rush then the fall). Inventory: PASS. Hard rules: PASS (harvest on a Beta bitten more than one cycle; gain not instant-final; no numbers). Knowledge asymmetry: PASS (Masanori holds the letters; Sōma not told). POV: PASS. Character logic: PASS. Rationality: PASS.

## 2. Developmental & Pacing Audit (Agent 09 role)
* **Scene necessity:** S1 KEEP (the accounting), S2 KEEP (the promise's partial payment), S3 KEEP (the act), S4 KEEP (the settling and Masanori), S5 KEEP (discovery).
* **Causality:** Therefore a harvest is considered, but the only qualifying Beta has asked for one thing, therefore the news is delivered first, therefore the act, therefore the discovery that the promise had been cheap. PASS.
* **Hook:** Discovery (prior: irreversible and loss of trust).

## 3. Adversarial Cold-Read Report (same-session simulation)
* **Engagement:** 8/10. **Credibility flag:** the old story as a motive is thin but argued on the page; Kaito himself will not defend it aloud.
* **Preserve:** "A coward would have asked someone else." / "Do not say it." / "the most beautiful thing he had ever felt, and he wished that it had not been." / "He had never once gone twenty paces down his own corridor and asked."
* **Verdict:** NEXT CHAPTER LIKELY.

## 4. Character Personality & Development Audit
| ID | Character | Observed | Class |
|---|---|---|---|
| CHAR-01 | Kaito | Does by his own hands what he refused in Ch9; honest accounting that changes nothing | CONFIRMED; the cost is visible |
| CHAR-02 | Genzō | Refuses to be spent, names Kaito's courage and cruelty, does not run | CONFIRMED |
| CHAR-03 | Masanori | Stays his pen; holds the letters | SITUATIONAL; tracked for Ch11 |
| CHAR-04 | Rei | Dry attention; "I do not like it" | CONFIRMED |
| CHAR-05 | Nao | Silent, lets the water stand | CONFIRMED |
| CHAR-06 | Sōma | Fetches the answer, asks nothing | CONFIRMED |

## 5. Consolidation
No disagreement. Author flag AF-10 opened; AF-05 extended.

## 6. Post-Edit Regression Verification (separate pass)
CON-01 PASS. CON-02 PASS. CON-03 PASS ("nine days before the night in the first chamber"). CON-04 PASS (no season words). CON-05 PASS. CON-06 PASS. Mechanical gate on final: PASS, 2,179 words, longest paragraph 67, no dashes, banned pivots, stat blocks or seven-word overlaps with Chapters 1 to 9. SHA-256 `ba1a557a19f568f9ba190ac38df577e9cd23a3417036820e9827ac76f339acd2`. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Character rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, Agent 07 next.
