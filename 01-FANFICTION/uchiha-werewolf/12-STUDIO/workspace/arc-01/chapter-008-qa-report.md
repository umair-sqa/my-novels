# Chapter 008 — Consolidated QA Audit Report

* **Draft audited:** `chapter-008-draft-v1.md` (2,201 words). **Final:** `chapter-008-final.md` (2,204 words). **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting.
* **Operating mode:** single operator. Four labelled passes by the drafting assistant, not independent agents; the cold read was not blind. A fresh external reader is still required.

## 1. Continuity & Logic Audit (Agent 08 role)

| ID | Severity | Location | Reference | Issue | Fix |
|---|---|---|---|---|---|
| CON-01 | MAJOR | S1 | Scene position | Kaito "dragged himself up the ladder at dawn" while standing at the chamber door at dawn | Replaced with a vent listen; he stays below |
| CON-02 | MAJOR | S3 | Ch7 Rei knowledge | Rei referred to Kaito's mirror description, which Kaito never gave him | Rei speaks only of the three eye colours he saw |
| CON-03 | MAJOR | S2 | Method guard | A line implied a quiet night to take the subject | Removed; the transfer stays off the page |
| CON-04 | MINOR | S1 | Ch7 layout | "Two of us in the next room" while Rei sits in the same chamber | Reworded |
| CON-05 | MINOR | S1 to S3 | Gate | Overlong paragraphs, "Not X" pivot, "none of", "No X. Only Y" fragment | Rewritten and split |
| CON-06 | MINOR | S3 | Named emotion | "troubled" | "it had landed" |
| CON-07 | NOTE (author review) | S2 to S3 | Source silent on gender | Nao Furuya rendered female | AF-07 (extended) |
| CON-08 | NOTE (author review) | S4 | No approved lore | Elder: "the clan eye shows its marks or it shows nothing" | AF-08 |
| CON-09 | NOTE | S3 | Hard rules | Gold at the fever peak for an unblooded subject, blue for killers; no kill rule stated by Kaito | Consistent with R03 plan |

Eight checks: Timeline (Day 96 to 108; Moon #4 Day 91 behind; Nao admitted Day 94, Bitten Day 101, fever to 104; Elder Day 106): PASS. Physical state: PASS (Rei's ribs, Genzō's hand, Kaito's voice and tremor). Inventory: PASS. Hard rules: PASS (non-full-moon Bite; Pain Siphoning by touch; gold and blue). Knowledge asymmetry: PASS (Elder knows no wolves; Masanori unaware). POV: PASS. Character logic: PASS. Rationality: PASS (the ethical fork is argued on the page).

## 2. Developmental & Pacing Audit (Agent 09 role)
* **Scene necessity:** S1 KEEP (cost of Moon #4, Rei). S2 KEEP (Nao and the decision). S3 KEEP (control subject and gold). S4 KEEP (R02, R06 plant). S5 KEEP (hook).
* **Causality:** Therefore a clean test is needed, but the only clean subject refuses to lie, therefore he bites her without agreement, therefore gold. PASS.
* **Hook:** Quiet revelation (prior: dread, dread, clock). Varied.
* **Risk:** S4 is short and mostly a question; it carries R02 and R06 and ends with the Elder's return request.

## 3. Adversarial Cold-Read Report (same-session simulation)
* **Engagement:** 8/10. **Drop-off:** none flagged. **Credibility flag:** Kaito's decision in S2 is argued quickly; the page admits it ("the steadiness frightened him").
* **Questions remaining:** Will he make her blue? What will Nao do when she is released from the fever? What did the Elder see?
* **Preserve:** "A wrong day is a different crime." / "I did not agree to that." / "The colour of a cheap lamp." / "exactly as wide as a name."
* **Verdict:** NEXT CHAPTER LIKELY.

## 4. Character Personality & Development Audit
| ID | Character | Baseline | Observed | Class |
|---|---|---|---|---|
| CHAR-01 | Kaito | Investigator | Chooses a clean test on an unwilling subject; apologises in words and not in action | CONFIRMED; the line is crossed knowingly |
| CHAR-02 | Nao | Honor-bound; refuses to lie | Corrects the book against her own interest; "I did not agree to that." | CONFIRMED (first appearance) |
| CHAR-03 | Rei | Dry skeptic | Reasons the pattern aloud; folds and sets down the scrap | CONFIRMED |
| CHAR-04 | Genzō | Survivor | Brings water, looks at the floor when his past is named | CONFIRMED |
| CHAR-05 | Masanori | Rule-follower | Corrects the book; offers the shorter hold once | CONFIRMED |
| CHAR-06 | Tadayoshi | Mentor | Hospitality, changes nothing, misses the cup | CONFIRMED |

## 5. Consolidation
No disagreement. Unresolved disagreement gate: NONE. Author flags AF-07 (extended), AF-08 opened.

## 6. Post-Edit Regression Verification (separate pass)
| Finding | Evidence in final | Result |
|---|---|---|
| CON-01 | "He had listened at the vent for a dog." | PASS |
| CON-02 | "Genzō and I came up blue." | PASS |
| CON-03 | no night-timing line | PASS |
| CON-04 | "Two of us in one room, you at the door" | PASS |
| CON-05 | gate clean | PASS |
| CON-06 | "it had landed" | PASS |

Mechanical gate on final: PASS, 2,204 words, longest paragraph 67, no dashes, no banned pivots, no stat blocks, no seven-word overlap with Chapters 1 to 7. SHA-256 `a0e515541f65613c26366bbbabc3e193302a13056a1bdafa946731e0f029beaf`. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Character rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, Agent 07 next.
