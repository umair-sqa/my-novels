# Author approvals - Naruto Ch73 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-06  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch73 v1 failed the cloud review (`_pipeline/reviews/ch73_review_v1.md`, commit `ac0f3d15bd6d72984546c812330a683640b3f21f`): **1 hard fail** (L9 "Leather had stayed off the hide" contradicted Ch72 L135's pinch; Worldbuilding clarity 8). Fixed in v2 by "Her boot in this light stayed off the hide. The night had already left one pinch in that green, and the wheel could take what remained." v1 SHA-256 `12d96fe83e7955a32bbcb0424fe8a487bde082391b04a0db1336a1323a901235` is not promoted.
- Ch73 v2 passed the final cloud review (`_pipeline/reviews/ch73_review_v2.md`, commit `f0173ae5ec6f85178488f010b28566b194fda9d0`): **9 in all 12 categories**, **0 hard fails**, **3119 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs Ch1-72 in four tokenizers, six-word echoes **0**, SHA-256 `2c1a6111ad28d2a3ffd040d8a10175005da0de31d676ba2e8afbb32462852585`.
- The v1 hard fail and the v1 should-fixes (L33 "its feet"; L53 "He had spent no other man on the walk back", matching Ch67's "spend") were fixed in v2 before this PASS. v2 has no six-word echoes. The reviewer's v2 should-fixes are the standing lore holds. They were **not** applied as edits. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - L-009, L-010, and L-011 remain proposed. L-008 stays approved (contested) and off this page. The side film, the night-wet corner, the green on the spoke, the red line, the killed turn, the one pinch, and "three reports" stay off Charter law. The pinch is Chapter 72's boot, remembered. The three reports stay his list. The box stays the lock. A hand in the passage can still raise the bar.
  - Chapter 64 through Chapter 72 defaults stay not law, including the hedge back-latch and the seated bar. The bar stays an action. "Bought ears," "purchases," and "the sale" stay his complaint or her metaphor. "Buyer" and "table" stay for the Rain man's mouth only. Do not adopt "a day," "the first bill," "the second bill," "the second plant," or "the third move." Do not turn the walk-back line into a hunt dispatch. The pale stays on the nail.

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #80 | Ch73 v2 The Spoke | `8aa1bc65644a7308b2bd0a3b4588ff1306b1f70e` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 73 | `_pipeline/drafts/chapter_73_v2.md` | `chapters/current/ch_0073_chapter-73-the-spoke.md` | `2c1a6111ad28d2a3ffd040d8a10175005da0de31d676ba2e8afbb32462852585` | `reviews/ch73_review_v2.md` |

## Target publish slot

- **2026-12-28, 11:35 AM PKT** on book `37251226500641105`, after Ch72 (Dec 27) (human publishing; this record is promotion into `chapters/current` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-72 defaults stay not law. The hedge bar / back-latch stays a default. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on. "Buyer" and "table" stay for the Rain man's mouth only. Both are absent from this page. The pale stays on the nail.

- a film on one side of the wider rut stays unbroken until this light's boot; it is this morning's mark, not a surveyed line
- this light's boot stays off the hide; the night already left one pinch in that green, and the wheel can take what remained; the pinch is Chapter 72's boot, remembered, and it is not a second pinch
- the driver returns at first color, the rope wet at the lower corner; he spent no other man on the walk back and put his own feet on the road; a second pair of feet stays refused; this is not a hunt dispatch
- the horse's feet are in the rut she occupies; it is the same horse, not a count of two
- both lengths are cut shorter; green dust holds on the cool spoke; the palm-print is a scuff; the night's pinch stays in that green
- one pull on the night-wet rope; the top sack kisses the rut; a thin red line stays on her lower finger; that is this halt's cost, not a rule about horses and not a diagnosis
- three reports stay a list in his mouth, and her order is to carry that list; the narration does not adopt three reports as a rule
- "bought ears," "purchases," and "the sale" stay his complaint or her metaphor
- the bar is an action; a hand in the passage can still raise it; the key's teeth do no work; the box stays the lock

Counts that hold and are still not statutes:

- the pale stays on the nail, quiet, with no fresh travel; white inside the near nail; the knuckle stays ahead of the white; the nail is not remeasured

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move".

## Gate / lore notes

- Ch73 v2 had a ledger **PASS** for the exact SHA above before / with promotion (recorded from `reviews/ch73_review_v2.md`, commit `f0173ae5`). Chapter PR #80 appended a v1 FAIL and a v2 PASS citing draft commit `0c7f6798`. This promotion appends the Ch72-format PASS citing review commit `f0173ae5`, plus the PROMOTED row. v1 (`chapter_73_v1.md`, SHA-256 `12d96fe83e7955a32bbcb0424fe8a487bde082391b04a0db1336a1323a901235`) failed review and is not promoted.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`.
- The Charter and story-book v1.4 stay out of this promotion.
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
