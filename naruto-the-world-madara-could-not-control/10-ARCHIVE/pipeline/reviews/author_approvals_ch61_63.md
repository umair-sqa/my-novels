# Author approvals — Naruto Ch61–63 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-11-28  

## Quotes (Umair, 2026-11-28 PKT)

To the question "Merge PRs #42 and #44 and promote Ch61 v1 and Ch62 v1 for scheduling?":

- "Yes, merge and promote both"

To the follow-up to merge PR #47 and promote Ch63 v1:

- "Yes, merge PR #47 and promote Ch63 v1"

## Standing instruction (Umair, 2026-11-28 6:34 PM PKT)

- "auto approve please"

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Merged PRs (in order)

| PR | Chapter | Merge SHA |
|---|---|---|
| #42 | Ch61 v1 The Rut | `8cb79ff593152e67512439d81533f992cb15619d` |
| #44 | Ch62 v1 The Bend | `6095b2003a77391c18178f5d9b796de78392cb60` |
| #47 | Ch63 v1 The Wedge | `763ce93ff567d22dcae1915f162c21bec5d4a152` |

## Promoted (byte-for-byte from pipeline drafts)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 61 | `_pipeline/drafts/chapter_61_v1.md` | `chapters/current/ch_0061_chapter-61-the-rut.md` | `c5e81f2acd6ab129fb6ef7fc8823d5805184c590297c1d31ddababb4f5a0c701` | `reviews/ch61_review_v1.md` |
| 62 | `_pipeline/drafts/chapter_62_v1.md` | `chapters/current/ch_0062_chapter-62-the-bend.md` | `c9f0e5c9dfef693931c5e59b99639428fb4a78ab467bb6ef1d364ac4c3b594b3` | `reviews/ch62_review_v1.md` |
| 63 | `_pipeline/drafts/chapter_63_v1.md` | `chapters/current/ch_0063_chapter-63-the-wedge.md` | `8d5c92e25ab2a36f0d28fa9482d9dc2bca99eb4c5391da12222668306980bfa6` | `reviews/ch63_review_v1.md` |

## Gate / lore notes

- Ch61 v1, Ch62 v1 and Ch63 v1 each had a ledger **PASS** for the exact SHA above before / with promotion (recorded from the PASS reviews above; chapter PRs #42/#44/#47 did not append ledger rows themselves).
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`. L-011 was missing from the log and is appended as `proposed` only (hygiene; not approved).
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
