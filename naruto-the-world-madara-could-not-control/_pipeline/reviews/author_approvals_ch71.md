# Author approvals - Naruto Ch71 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-04  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch71 v1 failed the cloud review (`_pipeline/reviews/ch71_review_v1.md`): **1 hard fail** (L49 replayed the bar lowering already done in Ch70 L91 and Ch71 L33; Action readability 8). Fixed in v2, along with the L95-L99 pale should-fix. v1 SHA-256 `002bea06e503c2684c2c060d07ce90da9a115ced411dba70252ac850aeafae78` is not promoted.
- Ch71 v2 passed the final cloud review (`_pipeline/reviews/ch71_review_v2.md`, commit `d98da17fb9b4ca5acaa4c1c4ed9d85433d14ee63`): **9 in all 12 categories**, **0 hard fails**, **3000 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs Ch1-70 in four tokenizers, SHA-256 `71028a499ba30c0d643d9ea1388af53428319da86ef5d8eb521a01505795dc68`.
- The v1 hard fail and the L95-L99 pale should-fix were fixed in v2 before this PASS. The reviewer's v2 should-fixes were **not** applied. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - L47 "She set her palm on the bar." shares six words with Ch69 L23
  - L113 "and set it back on the wood." shares six words with Ch54 L167

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #74 | Ch71 v2 The Bright | `90fed68948860bb4002f0b948a44cafd5444f4cb` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 71 | `_pipeline/drafts/chapter_71_v2.md` | `chapters/current/ch_0071_chapter-71-the-bright.md` | `71028a499ba30c0d643d9ea1388af53428319da86ef5d8eb521a01505795dc68` | `reviews/ch71_review_v2.md` |

## Target publish slot

- **2026-12-26, 11:35 AM PKT** on book `37251226500641105`, after Ch70 (Dec 25) (human publishing; this record is promotion into `chapters/current` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-70 defaults stay not law. The hedge bar / back-latch stays a default. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on.

- she seats the bar fully down this afternoon as a physical action
- L145 refuses "locked" and the bar can still be lifted from inside
- the key stays idle
- the cup moves from the blanket to the shelf
- the unnamed man's reversed order stays inside Akane's report and the narration does not adopt it

Counts that hold and are still not statutes:

- the pale has taken the fingertips past the nails, nail fuller than the sleep mark, knuckle still ahead

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move".

## Gate / lore notes

- Ch71 v2 had a ledger **PASS** for the exact SHA above before / with promotion (recorded from `reviews/ch71_review_v2.md`, commit `d98da17f`; chapter PR #74 did not append a ledger row itself). v1 (`chapter_71_v1.md`, SHA-256 `002bea06e503c2684c2c060d07ce90da9a115ced411dba70252ac850aeafae78`) failed review and is not promoted.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`.
- The Charter and story-book v1.4 stay out of this promotion.
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
