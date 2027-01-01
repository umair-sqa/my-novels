# Chapter 009 — Consolidated QA Audit Report

* **Draft audited:** `chapter-009-draft-v1.md` (2,090 words). **Final:** `chapter-009-final.md` (2,190 words; 10 under the soft 2,200 target, above the 2,000 floor). **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting.
* **Operating mode:** single operator. Four labelled passes by the drafting assistant, not independent agents; the cold read was not blind. A fresh external reader is still required.
* **Content note:** the killing is not shown. No restraint technique, method, disposal or evasion method is on the page.

## 1. Continuity & Logic Audit (Agent 08 role)
| ID | Severity | Location | Issue | Fix |
|---|---|---|---|---|
| CON-01 | MAJOR | S3 | Room count ("four people with him and a fifth") was wrong | "the room held five people, one of them bound" |
| CON-02 | MAJOR | S4 | Calendar circle "six days off" on the night of Day 114 (Moon #5 is Day 121) | "seven days off" |
| CON-03 | MAJOR | S4 | Sōma said "since the spring"; the season is not fixed | "for months" |
| CON-04 | MINOR | S1 to S3 | Beat sheet had the ask on Day 112 and the kill on Day 113; the draft puts both on Day 113 | Beat sheet note; the diff records Day 113 |
| CON-05 | MINOR | Gate | Seven-word overlaps with Chapters 6 to 8; one named emotion ("anger") | Reworded |
| CON-06 | NOTE (author review) | S1 to S3 | Kaito will not kill Muro himself because he does not know what it would do to an Anchor holder | AF-09 |
| CON-07 | NOTE | S3 | Method guard: killing, restraint and disposal not on the page | Confirmed |

Eight checks: Timeline (Day 109 admission; Day 111 empty cell; Day 113 kill; Day 114 count; Moon #5 Day 121): PASS after CON-02. Physical state: PASS. Inventory: PASS. Hard rules: PASS (gold to blue by a direct killing; coercion irrelevant to the colour). Knowledge asymmetry: PASS (Masanori chooses not to know; Sōma tells Kaito he is not asking; Iori unaware). POV: PASS. Character logic: PASS. Rationality: PASS.

## 2. Developmental & Pacing Audit (Agent 09 role)
* **Scene necessity:** S1 KEEP, S2 and S3 KEEP, S4 KEEP (consequence and trust). The Sōma beat is short and serves SP03.
* **Causality:** Therefore a killing is needed, but Kaito will not do it himself, therefore he coerces Nao, therefore the colour and the break in trust. PASS.
* **Hook:** Irreversible choice and loss of trust, ending on Rei's closed door; varied from Ch8's quiet revelation.

## 3. Adversarial Cold-Read Report (same-session simulation)
* **Engagement:** 8/10. **Credibility flag:** the lever (Genzō first, then Rei) is thin but argued on the page. **Questions remaining:** What will Nao say at her hearing? How long will the book hold?
* **Preserve:** "I will not do this to a man because you have a question." / "The colour did not care." / "I will not ask you where he went." / "A man who does not know can be taught."
* **Verdict:** NEXT CHAPTER LIKELY.

## 4. Character Personality & Development Audit
| ID | Character | Baseline | Observed | Class |
|---|---|---|---|---|
| CHAR-01 | Kaito | Investigator | Chooses coercion; will not take the act himself; names it a coward's choice | CONFIRMED; crossed deliberately |
| CHAR-02 | Nao | Honor-bound | Refuses, is coerced, refuses to lie afterward, stops using his name | CONFIRMED |
| CHAR-03 | Rei | Dry skeptic | Offers himself; withdraws warmth but not cooperation | CONFIRMED |
| CHAR-04 | Genzō | Survivor | "Do not do it for us." | CONFIRMED |
| CHAR-05 | Masanori | Rule-follower | Chooses not to ask | SITUATIONAL; tracked for Ch11 |
| CHAR-06 | Sōma | Hot-headed | Declares he is not asking | CONFIRMED |

## 5. Consolidation
No disagreement. Author flag AF-09 opened.

## 6. Post-Edit Regression Verification (separate pass)
CON-01 PASS ("the room held five people"). CON-02 PASS ("seven days off"). CON-03 PASS ("for months"). CON-05 PASS. Mechanical gate on final: PASS, 2,190 words, longest paragraph 70, no dashes, banned pivots, stat blocks or seven-word overlaps with Chapters 1 to 8. SHA-256 `dee14efde8ab60f72bda2a4e418a44d7422f9e61c3be6701bdfcc5fa111d4cf6`. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Character rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, Agent 07 next.
