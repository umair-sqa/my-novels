# REV-9 — Pipeline Evidence Correction and Chapter 11 v3 Continuity Check

**Date:** 2026-12-08  
**Branch:** main  
**Scope:** Reconciliation of the Chapter 9 and Chapter 11 pipeline evidence; focused elapsed-time regression check of Chapter 11 v3. This is not a full gate or full prose review.

## Executive result

REV-8 contains a material factual error about Chapter 9. Its claim that the Chapter 9 beta report contains an elapsed-time hard FAIL is withdrawn. The current report `10-ARCHIVE/pipeline/reviews/ch09_beta_v2.md` explicitly states **“Must-fixes: None”** and **“Verdict: PASS”** for the exact Chapter 9 v2 content hash recorded in the report and gate ledger. The specific elapsed-time FAIL belongs to the independent review of Chapter 11 v2, not Chapter 9.

Chapter 11 v3 contains the documented minimal repair: the baseline phrase now says “the day he had come back to the rim.” The prior independent review's sole elapsed-time finding is therefore addressed at the cited location. This focused check does not grant Chapter 11 v3 a full-gate PASS.

## Source reconciliation

| Item | Current evidence | Result |
|---|---|---|
| Chapter 9 v2 | `pipeline/drafts/chapter_09_v2.md`; report SHA-256 `8f4cf7423cf12b4bc573565ac959e40d0997938653de8b840856fd531b5bb92f` | Matches report and gate-ledger entry |
| Chapter 9 beta | `pipeline/reviews/ch09_beta_v2.md` | PASS; zero must-fixes |
| Chapter 9 gate ledger | `pipeline/reviews/gate_ledger.md` | PASS for the same report SHA-256 |
| Chapter 11 v2 | `pipeline/drafts/chapter_11_v2.md`; report SHA-256 `a8c9d4e3dcafe064ae0ab612e52dd0facaecf50e8732c8b74e06f09b63d8bc60` | Independent review FAIL: one elapsed-time contradiction |
| Chapter 11 v3 | `pipeline/drafts/chapter_11_v3.md`; Git blob SHA `49c9b62779bd8a86092e9ca36242e44eb8f6db9c` | Minimal wording repair present; no v3 full-gate report found in reviewed records |

## Findings

### REV9-01 — Chapter 9 false-positive status claim

- **Classification:** Confirmed record error.
- **Severity:** High (pipeline integrity; not a manuscript defect).
- **Evidence:** `ch09_beta_v2.md` ends with “Must-fixes: None”, “Verdict: PASS”, and states that the PASS applies to SHA-256 `8f4cf742…b5bb92f`. `gate_ledger.md` records PASS for that same SHA-256.
- **Correction:** The Chapter 9 PASS stands for that exact v2 content. Any later edit would require a new gate, but no such edit is evidenced here.
- **Action:** Withdraw REV-8's statement that Chapter 9 has an elapsed-time hard FAIL or conflicting PASS ledger. Do not rewrite Chapter 9 on that basis.

### REV9-02 — Chapter 11 v2 elapsed-time contradiction

- **Classification:** Confirmed manuscript continuity issue in v2.
- **Severity:** High for v2; fixed in the v3 candidate at the cited location.
- **Evidence:** Independent review `chapter_11_v2_independent_review.md` identifies v2 L25 (“the morning he had come back to the rim”) as conflicting with Chapter 10 v2 L213 and L271–279, which place Ash's wake and return in midday-or-later hard light.
- **Repair:** Chapter 11 v3 L25 says “the day he had come back to the rim.” This removes the false morning precision without adding chronology.
- **Regression result:** **PASS for this specific elapsed-time finding.** The remaining Chapter 11 v3 text retains two other references to “the morning the strangers…”; these refer to the strangers' arrival/taking of the haunches in Chapter 9, which Chapter 9 v2 L139 explicitly places on a still morning. They are not the disputed return-to-rim event.
- **Gate status:** Chapter 11 v3 remains **NOT FULL-GATE REVIEWED**. The v2 PASS and independent FAIL are hash-specific and do not transfer to v3.

### REV9-03 — Chapter 10 gate remains unknown

- **Classification:** Unknown.
- **Severity:** Medium (workflow completeness).
- **Evidence:** Chapter 10 v2 and its writer report exist; the reviewed gate ledger has no Chapter 10 row.
- **Action:** Do not infer PASS from the writer report. Locate or produce the prescribed editor → revision → beta evidence before promoting it.

## Authorization and canon boundary

The current `pipeline/decisions.md` records AD-1 and AD-2 as explicit author approvals for the Chapter 7–9 refresh/draft workflow and full gate, with AD-3 delegating the Chapter 7–9 direction. These are defaults and workflow permissions, not canon approval. The active manuscript directory still contains Chapters 1–6; archived pipeline drafts remain archived candidates.

Do not extend AD-1/AD-2 to Chapter 12 by inference. The outline is still explicitly a draft and not approved as a whole. The rank-mechanics package, Q1–Q5 progression proposals, Level 7 refusal mechanism, and other pending lore remain provisional under R-42. No Story Book or canon changes are authorized by this audit.

## Methodology applied

- Novel Prompt Book: stage discipline; power-system source/limit/cost separation; causal outline checks; scene-drafting constraints; storytelling-quality preservation.
- Review Prompt Book: source precedence; evidence labels; character knowledge and chronology; pacing/context limits; magic-system audit; serial chapter/batch assessment.
- Applied specifically: reviewer evidence/severity principles, knowledge-and-relationship continuity, pacing audit, magic-system audit, chapter/batch serial audit, and the Chapter 11 v2 independent elapsed-time finding.

## Next safe actions

1. Keep Chapter 9 v2's PASS; no repair is indicated by the cited gate evidence.
2. Run the complete prescribed gate against Chapter 11 v3 as a new artifact/hash. The focused elapsed-time regression above is not a substitute.
3. Retrieve or generate Chapter 10's missing editor/revision/beta gate evidence.
4. Continue work on Chapter 12 only as provisional planning until its dependencies and outline authorization are explicitly covered. Do not make pending progression mechanics factual in prose.
