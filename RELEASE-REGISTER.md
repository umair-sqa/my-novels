# Release Register

**Historical baseline:** 2026-12-12  
**Portfolio status reconciliation:** 2027-01-01  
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

## Portfolio status — historical baseline with current exclusions

| Project | Main-branch manuscript | Editorial / approval state | Current release position |
|---|---|---|---|
| [Naruto: The World Madara Could Not Control](01-FANFICTION/naruto-the-world-madara-could-not-control/) | 79 active chapter files | Chapters 78 and 79 each have 12-category PASS records with zero must-fixes and matching PROMOTED rows in the live gate ledger. | **ARCHIVED — SUPERSEDED BY UCHIHA SOVEREIGN.** The historical ledger records Jan 2 and Jan 3, 2027 target slots; these are not an active release instruction. Existing PASS/PROMOTED evidence is retained. Main now contains 83 numbered files; no full-series certification is asserted. |
| [The Last Winter of Wyrm](02-ORIGINAL-NOVELS/the-last-winter-of-wyrm/) | 34 chapter files; Chapters 1–20 are the active canon baseline; 21–34 remain non-canon continuation drafts | Chapters 1–20: PASS WITH SCOPE RESTRICTIONS. Chapters 21–34: PASS WITH WATCHPOINTS for continued development. PR #19 merged on 2026-12-12 with revised text for Chapters 21–34 and an updated revision log. The changed passages received a focused manual regression against the integrated audit and governing canon references; the chapters remain non-canon continuation drafts. | **Not publication-ready.** Continuation may proceed under the documented watchpoints; this does not promote Chapters 21–34 or authorize publication. |
| [The Shadow That Cultivates](02-ORIGINAL-NOVELS/the-shadow-that-cultivates/) | 23 imported legacy chapter files; rebuild architecture and an initial rebuild candidate on main | Chapter 1 v3 exists on `rebuild/shadow-ch1-v3-focused-revision` and has an internal review PASS WITH OPEN VALIDATION ITEMS. It is not author-approved or canon-promoted. The false-claw-mark timing choice is deferred to the rebuild. | **PAUSED — REBUILD PLANNED.** Do not promote v3 or choose either historical timing yet. Reconcile the event order as part of the future rebuild and obtain author approval before updating canon. |
| [Ember of the Fallen Leaf](01-FANFICTION/ember-of-the-fallen-leaf/) | 29 active chapter files; expanded sequence merged by PR #15 on Dec 9, 2026 | Chapters 1, 3 and 4 are author-approved. The author has authorized rebuilding Chapter 2 using the existing v0.4 reconstruction as the starting point. The rebuild is paused; current v0.4 remains unapproved. Chapters 5–29 remain unapproved. | **PAUSED — REBUILD PLANNED.** No exact v0.3 recovery is required for the next rebuild; create a fresh, canon-checked Chapter 2 from the v0.4 working source when resumed, then review and request approval. |
| [Naruto: The Empty Graves](01-FANFICTION/naruto-the-empty-graves/) | 15 draft chapter files | Arc 1 (Chapters 1 to 15) is a first draft with no independent review. Added 2026-12-24, after this snapshot. | **Not release-ready.** |
| [Naruto: The Infinite Dream](01-FANFICTION/naruto-the-infinite-dream/) | 12 v4 drafts in `11-REVISION/` | Arc 1 revised after two reviews of v1. Independent v4 review and approval pending. | **Not release-ready.** |
| [Wolf Sovereign](02-ORIGINAL-NOVELS/wolf-sovereign/) | 6 active chapter files | Main's Chapter 6 is the current authoritative manuscript. A separate archived rewrite Chapter 6 v1 has a historical PASS, but the review applies only to that candidate's exact text/hash and no adoption is recorded. | **Not release-ready.** The exact active Chapter 6 must be reviewed, or the author must explicitly adopt the separate candidate before its review can be used. |
| [Science-Based Fantasy Worldbuilding](02-ORIGINAL-NOVELS/science-based-fantasy-worldbuilding/) | 0 chapter files | IDEA / planning stage. | **No manuscript to release.** |

## Current branch-aware release reconciliation (2027-01-01)

| Project | Current manuscript evidence | Release boundary |
|---|---|---|
| Uchiha Sovereign (Rewrite) | 598 draft chapters on main; PR #70 publication pass through 210, separate Claude branch named for 211–310 | No blanket approval inferred from branch or PR titles. |
| New Wolf World | 100 draft chapter numbers merged via PR #69, 30 locked copies; register reports 100 AI PASS rows | HOLD FOR PUBLICATION; no author publication approval or outside acceptance recorded. |
| The Last Winter of Wyrm | 80 rewrite chapters on main, distinct from legacy 34 | Rewrite not promoted or published; legacy scoped approvals unchanged. |
| Ember of Konoha | 56 v0.10 drafts on PR #63; same project as Ember of the Fallen Leaf | All 56 unapproved, legacy records below preserved but not transferred. |
| Naruto: The Infinite Dream | 12 v4 draft chapters merged via PR #73 | Independent review and prose approval pending. |
| Uchiha Werewolf | 12 manuscript chapters on PR #74 | Arc 1 locked on branch; public-release approval pending. |
| Naruto: Madara Wins but Gives Up | Author-designated duplicate; historical working drafts retained | Archived; no new drafting, promotion or release. |

The table above supplements the historical baseline; it does not adopt any open PR, change a chapter's approval, or infer external publication. See [NOVEL-INDEX.md](NOVEL-INDEX.md) and [chapter inventory](CHAPTER-INVENTORY-2027-01-01.md) for source SHAs and counting rules.

## Evidence and boundaries

### Naruto (archived predecessor; historical evidence)
- The former live `_pipeline/reviews/gate_ledger.md` records Chapter 78 v1 PASS and PROMOTED, then Chapter 79 v1 PASS and PROMOTED.
- The PASS records specify all twelve categories at 9, zero must-fixes, exact SHA-256 hashes, and target publication slots of Jan 2–3, 2027.
- Only those chapter-level states are asserted. Do not infer that all prior chapters have been freshly re-reviewed as one complete publication package.

### The Last Winter of Wyrm
- `11-REVISION/CHAPTER-PIPELINE-RELEASE-READINESS.md` and `11-REVISION/CHAPTERS-01-34-INTEGRATED-RELEASE-AUDIT-2026-12-11.md` supersede the older README hold wording for manuscript-gate status.
- Chapters 1–20 retain PASS WITH SCOPE RESTRICTIONS.
- Chapters 21–34 have PASS WITH WATCHPOINTS and are allowed to continue as manuscript development, while remaining outside canon until separately approved.
- The audit explicitly says the 34-chapter sequence is not publication-ready. The next arc must change the survival problem or deepen its consequences; do not repeat the same shelter/resource inspection loop.
- PR #19 merged on 2026-12-12. The revised passages in Chapters 21–34 received a focused manual regression against the integrated audit and governing canon references. The merge is not canon promotion: Chapters 21–34 remain quarantined continuation drafts, and Chapters 1–20 remain the active canon baseline.

### The Shadow That Cultivates
- The rebuild architecture is stored under `11-REVISION/`; the 23 chapter files in `07-CHAPTERS/` are legacy material.
- The Chapter 1 v3 review says the candidate passed its focused internal gate but retains open validation items, including the Chapter 1–2 handoff watch and missing execution of the original checker.
- The Day 0 night / Day 1 pre-dawn labels may reflect differing day-boundary conventions; the material unresolved conflict is whether the false-claw-mark operation occurs before the dawn drum or during the post-drum scramble. Chapter 1 v3 uses the latter, but remains an unapproved candidate.
- The Chapter 1 v3 candidate remains separate from the active manuscript until the author accepts it.
- **Rebuild pause:** The author has deferred the false-claw-mark timing decision to the future rebuild. Neither before-drum nor post-drum timing is selected as canon now. Keep the candidate and both archived source records unchanged.

### Ember of the Fallen Leaf
- PR #15 is merged; its body explicitly says the expansion is structural/integration work, not a final line edit or series-wide approval.
- The original approved Chapter 2 v0.3 was not recovered. The author has now authorized a rebuild using the current v0.4 reconstruction as the working source. The rebuild is paused for now; v0.4 must not be relabelled as v0.3 or treated as approved. When resumed, create a fresh revision from the v0.4 working source and review it against the Story Book, outline, character records, and adjacent chapters.
- Do not mark Chapters 5–29 approved based on mechanical checks or a structural review.

### Wolf Sovereign
- REV-33 confirms two distinct Chapter 6 texts: active main Chapter 6 (3,654 whitespace-delimited words) and archived rewrite candidate v1 (4,087).
- The candidate's historical review PASS is bound to its own declared SHA-256; it is not evidence that the active main Chapter 6 passed.
- The active main text remains the current manuscript authority unless the author expressly adopts the candidate.

## Decisions still requiring the author

1. **Ember — resolved for planning:** The author authorizes a fresh Chapter 2 rebuild using the existing v0.4 reconstruction as its working source. Execution is paused. The current v0.4 remains unapproved; it must not be represented as the lost v0.3.
2. **Shadow — deferred:** The author has not selected before-drum or post-drum timing for the false-claw-mark operation. Resolve the event order during the future rebuild; do not force either option into canon now.
3. **Wolf:** No choice is required to keep current main Chapter 6 authoritative. A decision is needed only if the author wants the separate archived rewrite candidate adopted instead.

## Operating rule

Do not promote, publish, or change canon solely because a chapter exists, a review says PASS, a PR is mergeable, or a revision log says “accepted.” Preserve the version/hash relationship and the author's approval boundary.
