# Chapter 004 — Consolidated QA Audit Report

* **Draft audited:** `chapter-004-draft-v1.md` (2,146 words after first gate fixes). **Final:** `chapter-004-final.md` (2,203 words).
* **Overall gate status:** PASS WITH REVISIONS. **Loop count:** 1 of 2. **Beat sheet:** written before drafting.
* **Operating mode:** single operator. The four passes were labelled passes in one session by the drafting assistant. They are not independent agents and the cold read was not blind. A fresh external reader is still required before release.

## 1. Continuity & Logic Audit (Agent 08 role)

| ID | Severity | Location | Reference | Issue | Required fix |
|---|---|---|---|---|---|
| CON-01 | MINOR | S1 | Season (early autumn, Ch2/Ch3) | Frost on Day 9 is too early | Dew; breath "faintly" smoking |
| CON-02 | MINOR | S3 | Season | "First frogs of evening" in late autumn on Day 32 | Crickets |
| CON-03 | MINOR | S1 | Season | Bare plum on Day 9 | Yellowing plum |
| CON-04 | MAJOR | S4 | Ch1 (Kaito an orphan) and no approved lore | Tadayoshi says "Your father did the same", inventing a father | Change to Tadayoshi's own memory |
| CON-05 | MAJOR | S3 | Seven-word overlap with Ch2 | "a wooden piece set down on a board" repeats Ch2 | Reword ("a lacquered piece clapped onto a board") |
| CON-06 | MINOR | S1 | Physics | "Short of the bone" for a wooden sword | Remove; add welt |
| CON-07 | MINOR | S1 | Process word | "arc" of a swing | "swing" |
| CON-08 | MINOR | S3 | Register motif | Kaito signs out before the moon, nothing on return | Signs back in at noon, Masanori writes the hour |
| CON-09 | NOTE | S2/S3 | New AU details | Silversmith (east market), granary wall, dry stream bed, second vent under the woodpile, double-plank inner door with bar | Log in `01` |
| CON-10 | NOTE (author review) | S2 | D04 partial shifts "once controlled" | Claws appear on demand on Day 20, earlier than "once controlled" | Author to confirm (AF-03) |

Eight checks: Timeline (Day 9 to 43; Moon #2 Day 32; roster Day 43): PASS. Physical state: PASS. Inventory: PASS (coat returned clean, LOOP-03 closed). Hard rules: PASS (silver no effect; no rank or colour rule stated; no kill; wolf form unseen). Knowledge asymmetry: PASS. POV: PASS. Character logic: PASS. Rationality: PASS (builds a safer room before the next moon, uses a plausible pretext for timber, hides claws entry).

## 2. Developmental & Pacing Audit (Agent 09 role)

* **Scene necessity:** S1 KEEP (real conflict). S2 KEEP (compressed). S3 KEEP (the physical cost and the Anchor lengthens). S4 KEEP (visibility hook).
* **Causality:** Therefore compares, but conflicting data, therefore digs and survives Moon #2, but now seen. PASS.
* **Risks:** (1) S2 is list-like; mitigated by the coat return and the claw moment. (2) Ch3 and Ch4 both end on a social complication hook. **Directive for Ch5:** end on a different hook type (discovery or irreversible choice).
* **Repetition check:** Ch4 does not repeat Ch2's aftermath beat; Moon #2 is compressed to a page.

## 3. Adversarial Cold-Read Report (same-session simulation)

* **Engagement:** 7/10. **Drop-off:** the data paragraph in S2. **Credibility flag:** eleven nights of hand digging relies on strength; the text lets him notice it. **Questions remaining:** What did he do on the moon night? Who is watching? What will he do with a class of juniors?
* **Preserve:** "Don't make it a lesson. I asked for a real bout." / "People who leave in the middle of a review look like they left because of it." / "the ledger of a careful man who bought grain." / "Some entries were too clear to keep." / the final heartbeats.
* **Verdict:** NEXT CHAPTER LIKELY.

## 4. Character Personality & Development Audit

| ID | Character | Baseline | Observed | Class |
|---|---|---|---|---|
| CHAR-01 | Kaito | Investigator | Measures, labels notebook as prices, strikes silver from the list | CONFIRMED |
| CHAR-02 | Sōma | Hot-headed, sincere | Demands a real bout, grips lower, asks career question, "annoyingly sensible" | CONFIRMED |
| CHAR-03 | Tadayoshi | Mentor, gentle | Notices thinness and earth smell, "Your turn" | CONFIRMED |
| CHAR-04 | Masanori | Rule-follower | "Sign out at the desk", writes the hour | CONFIRMED |

No convergence. No earned development claimed. Ledger records situational observations.

## 5. Consolidation
No reviewer disagreement. Unresolved disagreement gate: NONE. Two author-review flags carried: AF-02 (shelter dug by hand, no new ability), AF-03 (claws on Day 20).

## 6. Post-Edit Regression Verification (separate pass)

| Finding | Evidence in final | Result |
|---|---|---|
| CON-01 | "Dew lay on the edges" | PASS |
| CON-02 | "last crickets of the year" | PASS |
| CON-03 | "yellowing plum" | PASS |
| CON-04 | "I dug one myself, the winter before the border closed." | PASS |
| CON-05 | "a lacquered piece clapped onto a board" | PASS |
| CON-06 | "It would leave a welt for a day." | PASS |
| CON-07 | "inside the swing" | PASS |
| CON-08 | signs back in at noon | PASS |

Mechanical gate on final: PASS, 2,203 words, longest paragraph 66, no dashes, no banned pivots, no stat blocks, no seven-word overlap with Chapters 1 to 3. SHA-256 `fe7224e11046d4e7b4d69a8b9f255824c5ff052eca49dbd4287a8ceec0482ded`. Remaining lint advisories are intentional sensory "could hear" lines. **Regression gate: PASS.**

## 7. Eight-check record
Timeline PASS. Physical state PASS. Inventory PASS. Hard rules PASS. Knowledge asymmetry PASS. POV PASS. Character logic PASS. Rationality PASS.

## 8. Routing
Agent 11 done, Step 4A verified, then Agent 07. Non-negotiable fixes closed: CON-01 to CON-08.
