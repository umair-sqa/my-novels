# Chapter 007 — Consolidated QA Audit Report

* **Draft audited:** `chapter-007-draft-v1.md` (2,045 words after the first gate fixes). **Final:** `chapter-007-final.md` (2,181 words; 19 words under the soft 2,200 target, above the 2,000 floor).
* **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting.
* **Operating mode:** single operator. Four labelled passes by the drafting assistant, not independent agents; the cold read was not blind. A fresh external reader is still required.

## 1. Continuity & Logic Audit (Agent 08 role)

| ID | Severity | Location | Reference | Issue | Fix |
|---|---|---|---|---|---|
| CON-01 | MAJOR | S3 | Ch5 statements (Day 3 reserve, Day 32 residence); Ch6 (Day 62 shift traded to Sōma) | Iori described Day 62 as a "clan matter" sign-out | Day 62: no sign-out; shift traded to Sōma |
| CON-02 | MAJOR | S4 | Timeline | Rei's climb dated Day 84 while the calendar line says "three days away", which fits only Day 88 | Climb on Day 88; five quiet days added |
| CON-03 | MAJOR | S1 | Ch6 text | Genzō referred to a threat he never made in Ch6 | Rewritten to "I would have thought once was a mistake" |
| CON-04 | MINOR | S2 | No approved lore | Genzō's "hospital tent" memory | Removed |
| CON-05 | MINOR | S1, S4 | Gate | Seven-word overlaps with Ch3 and Ch4; an "X. Not Y" pivot; long paragraphs; named emotions ("anxious", "afraid") | Reworded and split |
| CON-06 | MINOR | S4 | Ch1 (pen on the calendar) | Calendar circled "on the first night he arrived" | "On the night his pulse stumbled" |
| CON-07 | NOTE | S1 to S4 | Method guard | No method of removal or evasion on the page; second Bite shown only in the chamber | Confirmed |
| CON-08 | NOTE (author review) | S2, S4 | D04, Alpha abilities | Pain Siphoning (Day 80) and Roar (Day 88) appear before any "control" is shown | AF-06 |
| CON-09 | NOTE (author review) | S1 | Source silent on gender | Rei Senda rendered male | AF-07 |

Eight checks: Timeline (Day 79 to 88; interview Day 83; Moon #4 Day 91): PASS after CON-02. Physical state: PASS (fever, blue eyes, black afterward; Kaito's arm marks and next-day tremor). Inventory: PASS. Hard rules: PASS (non-full-moon Bite; blue eyes during fever; Pain Siphoning transfers pain only; Roar drops both Betas at a few paces; no tether number). Knowledge asymmetry: PASS (nobody links blue to killing; Iori knows nothing of wolves). POV: PASS. Character logic: PASS. Rationality: PASS.

## 2. Developmental & Pacing Audit (Agent 09 role)

* **Scene necessity:** S1 KEEP (second sample and Rei's voice). S2 KEEP (siphon, blue repeats, Rei's questions). S3 KEEP (Iori on page; review broadens). S4 KEEP (Roar, neighbour, clock).
* **Causality:** Therefore a second sample, but Rei questions and the review broadens, therefore Kaito's night access ends, therefore three wolves on Moon #4. PASS.
* **Hook:** Clock and irreversible choice; adjacent chapters ended in dread, so the shape is varied.
* **Risk:** S2 and S3 are dialogue-heavy; they are separated by the shelter and the block. Rei is distinct from Genzō (dry questions against practical bargaining), as the Ch6 directive required.

## 3. Adversarial Cold-Read Report (same-session simulation)

* **Engagement:** 8/10. **Drop-off:** the interview exchange after "I did not think it was a matter for the register." **Credibility flag:** Iori's note that the full moons match is reasonable; Kaito's "I train on full moons" is thin, and the text admits it.
* **Questions remaining:** What happens on Moon #4? Will Masanori turn on him? What is the brother?
* **Preserve:** "According to whose report?" / "I have not been told what I am for." / "A man who does that is either very honest or very practiced." / "That was not in your report." / "no Anchor to give them."
* **Verdict:** NEXT CHAPTER LIKELY.

## 4. Character Personality & Development Audit

| ID | Character | Baseline | Observed | Class |
|---|---|---|---|---|
| CHAR-01 | Kaito | Investigator | Replicates a result; reports precisely and volunteers nothing; fails to ask consent again | CONFIRMED; moral cost visible |
| CHAR-02 | Rei | Skeptic: dry questions, folds a scrap | Folds and sets down the scrap; "According to whose report?" | CONFIRMED (first appearance) |
| CHAR-03 | Genzō | Survivor, blunt | Counts days; names the unkept promise | CONFIRMED |
| CHAR-04 | Iori Kameda | Investigator, fair, exact | Reads for the figure that does not add up; asks for a statement from the person responsible | CONFIRMED (first appearance) |
| CHAR-05 | Masanori | Rule-follower | Ends the night desk access | CONFIRMED |

No convergence. No earned development claimed.

## 5. Consolidation
No disagreement. Unresolved disagreement gate: NONE. Author flags AF-06, AF-07 opened.

## 6. Post-Edit Regression Verification (separate pass)

| Finding | Evidence in final | Result |
|---|---|---|
| CON-01 | "You traded your shift to Uchiha Sōma." | PASS |
| CON-02 | "On the eighty-eighth day the weak place showed itself." | PASS |
| CON-03 | "I would have thought once was a mistake." | PASS |
| CON-04 | no hospital tent | PASS |
| CON-05 | gate clean | PASS |
| CON-06 | "the night his pulse stumbled" | PASS |
| CON-07 | no method on page | PASS |

Mechanical gate on final: PASS, 2,181 words, longest paragraph 65, no dashes, no banned pivots, no stat blocks, no seven-word overlap with Chapters 1 to 6. SHA-256 `eafcac57a2769765c30c440867ea282a1c74f5a8da8abd094bf691bef6d0fddc`. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Character rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, Agent 07 next. Non-negotiable fixes closed: CON-01 to CON-03, CON-05, CON-06.
