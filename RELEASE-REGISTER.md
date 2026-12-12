# Release Register

**Snapshot:** 2026-12-12  
**Repository:** [umair-sqa/my-novels](https://github.com/umair-sqa/my-novels)  
**Scope:** Repository manuscript and approval state. External platform publication is not inferred from GitHub promotion.

## How to read the statuses

These are separate lifecycle states and must not be collapsed:

1. **Manuscript presence** — a chapter file exists in the repository.
2. **Editorial gate** — a specified version passed a review. A PASS applies only to the exact version/revision reviewed.
3. **Author approval** — the author accepted that exact text.
4. **Canon promotion** — the approved text was installed as the canonical manuscript.
5. **External publication** — the chapter was actually released on a platform.

A chapter-level PASS does not automatically satisfy the other stages. Archived or candidate reviews do not transfer to a different manuscript.

## Portfolio status

| Project | Main-branch manuscript | Editorial / approval state | Current release position |
|---|---|---|---|
| [Naruto: The World Madara Could Not Control](naruto-the-world-madara-could-not-control/) | 79 active chapter files | Chapters 78 and 79 each have 12-category PASS records with zero must-fixes and matching PROMOTED rows in the live gate ledger. | **Individual chapter releases queued.** The ledger records Jan 2 and Jan 3, 2027 target slots. No full-series 79-chapter release certification is asserted here. |
| [The Last Winter of Wyrm](the-last-winter-of-wyrm/) | 34 chapter files; Chapters 1–20 are the active canon baseline; 21–34 remain non-canon continuation drafts | Chapters 1–20: PASS WITH SCOPE RESTRICTIONS. Chapters 21–34: PASS WITH WATCHPOINTS for continued development. PR #19 contains revised candidate text for 21–34 and an updated revision log; this revised branch still needs its own integrated regression and author review. | **Not publication-ready.** Continuation may proceed under the documented watchpoints; this does not promote Chapters 21–34 or authorize publication. |
| [The Shadow That Cultivates](the-shadow-that-cultivates/) | 23 imported legacy chapter files; rebuild architecture and an initial rebuild candidate on main | Chapter 1 v3 exists on `rebuild/shadow-ch1-v3-focused-revision` and has an internal review PASS WITH OPEN VALIDATION ITEMS. It is not author-approved or canon-promoted. | **Rebuild not release-ready.** The new opening and subsequent chapters need author acceptance and sequential integration. Archived timeline provenance remains an explicit open decision. |
| [Ember of the Fallen Leaf](ember-of-the-fallen-leaf/) | 29 active chapter files; expanded sequence merged by PR #15 on Dec 9, 2026 | Chapters 1, 3 and 4 are author-approved. Chapter 2 v0.3 was recorded as author-approved, but its exact text was not recovered; active v0.4 is an unapproved reconstruction. Chapters 5–29 remain unapproved. | **Not release-ready.** Exact Chapter 2 v0.3 and a complete sequential review are still required. |
| [Wolf Sovereign](wolf-sovereign/) | 6 active chapter files | Main's Chapter 6 is the current authoritative manuscript. A separate archived rewrite Chapter 6 v1 has a historical PASS, but the review applies only to that candidate's exact text/hash and no adoption is recorded. | **Not release-ready.** The exact active Chapter 6 must be reviewed, or the author must explicitly adopt the separate candidate before its review can be used. |
| [Science-Based Fantasy Worldbuilding](science-based-fantasy-worldbuilding/) | 0 chapter files | IDEA / planning stage. | **No manuscript to release.** |

## Evidence and boundaries

### Naruto
- The live `_pipeline/reviews/gate_ledger.md` records Chapter 78 v1 PASS and PROMOTED, then Chapter 79 v1 PASS and PROMOTED.
- The PASS records specify all twelve categories at 9, zero must-fixes, exact SHA-256 hashes, and target publication slots of Jan 2–3, 2027.
- Only those chapter-level states are asserted. Do not infer that all prior chapters have been freshly re-reviewed as one complete publication package.

### The Last Winter of Wyrm
- `11-REVISION/CHAPTER-PIPELINE-RELEASE-READINESS.md` and `11-REVISION/CHAPTERS-01-34-INTEGRATED-RELEASE-AUDIT-2026-12-11.md` supersede the older README hold wording for manuscript-gate status.
- Chapters 1–20 retain PASS WITH SCOPE RESTRICTIONS.
- Chapters 21–34 have PASS WITH WATCHPOINTS and are allowed to continue as manuscript development, while remaining outside canon until separately approved.
- The audit explicitly says the 34-chapter sequence is not publication-ready. The next arc must change the survival problem or deepen its consequences; do not repeat the same shelter/resource inspection loop.
- PR #19 is a revision candidate, not a merged or canon-promoted release.

### The Shadow That Cultivates
- The rebuild architecture is stored under `11-REVISION/`; the 23 chapter files in `07-CHAPTERS/` are legacy material.
- The Chapter 1 v3 review says the candidate passed its focused internal gate but retains open validation items, including the Chapter 1–2 handoff watch and missing execution of the original checker.
- The Day 0 night / Day 1 pre-dawn labels may reflect differing day-boundary conventions; the material unresolved conflict is whether the false-claw-mark operation occurs before the dawn drum or during the post-drum scramble. Chapter 1 v3 uses the latter, but remains an unapproved candidate.
- The Chapter 1 v3 candidate remains separate from the active manuscript until the author accepts it.

### Ember of the Fallen Leaf
- PR #15 is merged; its body explicitly says the expansion is structural/integration work, not a final line edit or series-wide approval.
- The original approved Chapter 2 v0.3 cannot be reproduced from fragments or replaced by an older version. The currently stored v0.4 is a reconstruction candidate, not the approved v0.3.
- Do not mark Chapters 5–29 approved based on mechanical checks or a structural review.

### Wolf Sovereign
- REV-33 confirms two distinct Chapter 6 texts: active main Chapter 6 (3,654 whitespace-delimited words) and archived rewrite candidate v1 (4,087).
- The candidate's historical review PASS is bound to its own declared SHA-256; it is not evidence that the active main Chapter 6 passed.
- The active main text remains the current manuscript authority unless the author expressly adopts the candidate.

## Decisions still requiring the author

1. **Ember:** Supply the exact previously approved Chapter 2 v0.3 file or identify its authoritative source. The current v0.4 must remain unapproved until this is resolved or you explicitly choose to review/adopt a new version.
2. **Shadow:** Should the false-claw-mark operation occur before the dawn drum (one archived tracker) or during the post-drum scramble (the other archived tracker and the Chapter 1 v3 candidate review)? The day labels around the preceding night may simply reflect different day-boundary conventions.
3. **Wolf:** No choice is required to keep current main Chapter 6 authoritative. A decision is needed only if you want the separate archived rewrite candidate adopted instead.

## Operating rule

Do not promote, publish, or change canon solely because a chapter exists, a review says PASS, a PR is mergeable, or a revision log says “accepted.” Preserve the version/hash relationship and the author's approval boundary.
