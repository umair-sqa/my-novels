# Chapter 006 — Consolidated QA Audit Report

* **Draft audited:** `chapter-006-draft-v1.md` (2,187 words after gate fixes). **Final:** `chapter-006-final.md` (2,192 words).
* **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting. One structural re-draft occurred before the gate (scene order), see CON-02.
* **Operating mode:** single operator. Four labelled passes by the drafting assistant, not independent agents; the cold read was not blind. A fresh external reader is still required.

## 1. Continuity & Logic Audit (Agent 08 role)

| ID | Severity | Location | Reference | Issue | Fix |
|---|---|---|---|---|---|
| CON-01 | MAJOR | S2 | Lunar calendar (Moon #3 Day 62) | "A sky with no moon in it" on Day 64 is wrong; the moon is two nights past full | "a moon two nights past its fullness, low and lopsided" |
| CON-02 | MAJOR | S4 | Timeline | First draft had the block's search on Day 66, but the empty cell would be found at the dawn count on Day 64 | Reordered: discovery and Masanori's question Day 64 morning; fever Days 64 to 67 |
| CON-03 | MINOR | Bite and S3 | Bond sensation | Second pulse first heard at the Bite, felt in the chest only after the fever | Kept as a progression; confirmed |
| CON-04 | MINOR | Mechanical | Gate | Seven-word overlaps with Ch2 and Ch4; a ", not" pivot; two paragraphs over 70 words | Reworded and split |
| CON-05 | MINOR | S1 | Duty | Moon #3 night needs cover | Traded to Sōma for two of his own |
| CON-06 | NOTE | S2 | Arc brief: no custody-transfer or evasion method | The page contains no method for removing a prisoner or defeating counts | Confirmed absent (cut from the first count to the chamber door) |
| CON-07 | NOTE (author review) | Bite | D04 partial shifts "once controlled" | Teeth shift on demand on Day 64, after claws on Day 20 | AF-04 |
| CON-08 | NOTE (author review) | S2, S4 | No approved lore | Genzō's scar, his younger brother who sells sandals in a northern town, the brother's situation | AF-05: minor invented details, to be confirmed or changed |

Eight checks: Timeline: PASS after CON-02 (Day 63 morning, Day 64 small hours, Day 64 dawn, Days 64 to 67 fever). Physical state: PASS (bite is non-graphic; fever, vomiting, blue eyes at the peak; later black and ordinary). Inventory: PASS. Hard rules: PASS (non-full-moon Bite succeeds; blue eyes only during the fever; no tether number, no rank or colour rule). Knowledge asymmetry: PASS (Kaito reads blue through the blue-eyed telling and holds it as one of three; does not say the creature's name). POV: PASS. Character logic: PASS. Rationality: PASS (the self-serving argument is shown and then punctured by Genzō).

## 2. Developmental & Pacing Audit (Agent 09 role)

* **Scene necessity:** S1 KEEP (decision on the page with its flaw). S2 KEEP (the line crossed; Genzō bargains). S3 KEEP (institutional response). S4 KEEP (aftermath: the blue eyes, the broken promise, the second pulse).
* **Causality:** Therefore a second sample, but Genzō is a person who bargains, therefore a custody breach and an unkept promise. PASS.
* **Hook:** Quiet dread (the second pulse), varied from Ch5.
* **Risk:** the chapter is darker; the guard is that Genzō is not a prop, Kaito is not redeemed on the page, and the cost is stated by Genzō. No method, no graphic content.
* **Directive for Ch7:** Rei must not be a copy of Genzō. Different voice, different bargain.

## 3. Adversarial Cold-Read Report (same-session simulation)

* **Engagement:** 8/10. **Drop-off:** none. **Credibility flag:** a prisoner who is calm and untied at the moment of the Bite is slightly convenient. It is justified by his stated character (orders his accounts) and by the barred door.
* **Questions remaining:** Did Genzō survive for good? What did Masanori really believe? What happens when the second pulse flares?
* **Preserve:** "The lamp says the second." / "I'd rather have this over than hear you lie about it." / "I'd wager you told yourself I'd be dead by the season anyway." / "Does not know." / "like a footstep on the stair above."
* **Verdict:** INSTANT NEXT CHAPTER.

## 4. Character Personality & Development Audit

| ID | Character | Baseline | Observed | Class |
|---|---|---|---|---|
| CHAR-01 | Kaito | Investigator, control | Reduces the decision to a question, builds a flawed argument, withholds method even from himself | CONFIRMED; moral cost visible |
| CHAR-02 | Genzō | Survivor, practical, bargains, "I asked about my brother" | Orders his accounts, bargains, refuses gratitude | CONFIRMED |
| CHAR-03 | Masanori | Rule-follower | Writes "Does not know" | CONFIRMED |
| CHAR-04 | Sōma | Hot-headed, sincere | Nervous denial, blurts a line | CONFIRMED |

No convergence. No earned development claimed; Kaito's act is a choice, not growth. Ledger records situational observations.

## 5. Consolidation
No reviewer disagreement. Unresolved disagreement gate: NONE. Author flags AF-04, AF-05 opened.

## 6. Post-Edit Regression Verification (separate pass)

| Finding | Evidence in final | Result |
|---|---|---|
| CON-01 | "a moon two nights past its fullness" | PASS |
| CON-02 | scene order; block discovery at dawn | PASS |
| CON-03 | pulse as a sound then a chest sensation | PASS |
| CON-04 | gate clean | PASS |
| CON-05 | "traded the night of the moon to Sōma" | PASS |
| CON-06 | no method on page | PASS |

Mechanical gate on final: PASS, 2,192 words, longest paragraph 68, no dashes, no banned pivots, no stat blocks, no seven-word overlap with Chapters 1 to 5. SHA-256 `06eb09036257f26a078bb0be6a305f830b9740e0d4522380dcf6f4b1e90b4c80`. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Character rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, Agent 07 next. Non-negotiable fixes closed: CON-01, CON-02, CON-04, CON-05.
