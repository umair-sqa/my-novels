# Chapter 005 — Consolidated QA Audit Report

* **Draft audited:** `chapter-005-draft-v1.md` (2,132 words after first gate fixes). **Final:** `chapter-005-final.md` (2,200 words).
* **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting.
* **Operating mode:** single operator. Four labelled passes by the drafting assistant, not independent agents; the cold read was not blind. A fresh external reader is still required before release.

## 1. Continuity & Logic Audit (Agent 08 role)

| ID | Severity | Location | Reference | Issue | Fix |
|---|---|---|---|---|---|
| CON-01 | MAJOR | S3 | No approved lore of a past "leave" | Masanori said "since the day you came back from your leave", inventing history | "since the day you took this desk" |
| CON-02 | MINOR | S2 | Units | "The count at the top" has no unit against the notebook's timed column | "The time at the top" |
| CON-03 | MINOR | S2 | Timeline | "Held off for forty days" vs Day 46 | "more than forty days" |
| CON-04 | MINOR | S4 | Seven-word overlap with Ch1 | "with the ledger in front of him" | Reworded |
| CON-05 | MINOR | S2 | Gate | Banned "none of" twice; two paragraphs over 70 words | Reworded and split |
| CON-06 | NOTE | S2 | Safety rule (Arc brief: no wolfsbane quantities or preparation) | Dose, preparation and form of the plant are not shown | Confirmed absent; effect and cost only |
| CON-07 | NOTE | S4 | Scope | Closing thought that nobody would be surprised if a prisoner went missing | Kept as a temptation seed only. No method, no plan, no transfer detail |

Eight checks: Timeline (Day 43 to 60; review notice Day 52; admission Day 57; Moon #3 Day 62): PASS. Physical state: PASS (surge, crash, a lost day, missed shifts, no lasting harm). Inventory: PASS. Hard rules: PASS (plant strengthens briefly then costs; no percentages or minutes; no rank or colour rule). Knowledge asymmetry: PASS. POV: PASS. Character logic: PASS (a lone test after forty days of delay; avoids Yui to avoid a written record). Rationality: PASS (does not name Tadayoshi in the statement).

## 2. Developmental & Pacing Audit (Agent 09 role)

* **Scene necessity:** S1 KEEP (shows teaching and visibility; short). S2 KEEP (benchmark in conflict, with cost). S3 KEEP (oversight meets study; decision on page). S4 KEEP (assignment and Genzō).
* **Causality:** Therefore tests the plant, but it strengthens then costs, therefore the notice turns it into a record, therefore he moves to the custody wing. PASS.
* **Hook:** Quiet dread and temptation, varied from Ch3 and Ch4 (both complications), as Ch4's directive required.
* **Risk:** S1 sits at the front and carries little tension; mitigated by the girl's line and Sōma's warning.
* **Tonal guard:** The dark thread is limited to a ledger line and a thought; no method, no graphic content.

## 3. Adversarial Cold-Read Report (same-session simulation)

* **Engagement:** 7.5/10. **Drop-off:** S1 opening. **Credibility flag:** none beyond the plant's convenience; the cost is shown.
* **Questions remaining:** What will he do on the Moon #3 night? What is Genzō's brother? Why did Masanori ask no more?
* **Preserve:** "You stand like you're listening to something." / "A man usually offers one when he has one." / "Your hand has not changed since the day you took this desk. Your explanations have." / "I make it fifty-nine, but I've only the meals to go on." / "The moon was two days off."
* **Verdict:** NEXT CHAPTER LIKELY.

## 4. Character Personality & Development Audit

| ID | Character | Baseline | Observed | Class |
|---|---|---|---|---|
| CHAR-01 | Kaito | Investigator, control | Delays the risky test, tests alone with safeguards, refuses to name Tadayoshi | CONFIRMED |
| CHAR-02 | Masanori | Rule-follower, dry | Sees the pattern in sign-outs, withholds a question | CONFIRMED |
| CHAR-03 | Sōma | Hot-headed, sincere | Covers a shift, jokes, envies the night desk | CONFIRMED |
| CHAR-04 | Genzō | Survivor, blunt, tracks time by meals | "I've only the meals to go on", "the one who answers when I ask" | CONFIRMED (first appearance) |
| CHAR-05 | Junior girl | Incidental | Honest observation | UNPROFILED |

No convergence. No earned development. Ledger records situational observations.

## 5. Consolidation
No disagreement. Unresolved disagreement gate: NONE. No new author flags.

## 6. Post-Edit Regression Verification (separate pass)

| Finding | Evidence in final | Result |
|---|---|---|
| CON-01 | "since the day you took this desk" | PASS |
| CON-02 | "The time at the top" | PASS |
| CON-03 | "more than forty days" | PASS |
| CON-04 | "opened the book" | PASS |
| CON-05 | reworded and split | PASS |
| CON-06 | no dose or preparation anywhere | PASS |
| CON-07 | thought only, no method | PASS |

Mechanical gate on final: PASS, 2,200 words, longest paragraph 70, no dashes, no banned pivots, no stat blocks, no seven-word overlap with Chapters 1 to 4. SHA-256 `18a4cab5afa8665babf6483a61c2907cfe68b53c22db40b6175494e6231b358f`. Lint advisories accepted as intentional. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Character rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, Agent 07 next. Non-negotiable fixes closed: CON-01 to CON-07.
