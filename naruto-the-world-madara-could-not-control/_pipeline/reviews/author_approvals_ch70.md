# Author approvals - Naruto Ch70 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-03  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch70 v1 failed the cloud review (`_pipeline/reviews/ch70_review_v1.md`): **9 hard fails** (No-stacks, a "not by a wheel. By feet" pivot, a "Not the old count" opener, "first bill" framing, and the small key claimed as made for the latch). Fixed in v2. v1 SHA-256 `85f0f53437d78ee9d6e1a6e4d66bbc4619613788d1b382e1ef1ad55ea0d5c1a0` is not promoted.
- Ch70 v2 passed the final cloud review (`_pipeline/reviews/ch70_review_v2.md`): **9 in all 12 categories**, **0 hard fails**, **3038 words**, **0 em dashes**, style_check **PASS**, SHA-256 `3158271b79dfd9b20caadb9b05deee14bc408ac33d1d0e387d6cd58b3b5a73d5`.
- The reviewer's v2 should-fixes were **not** applied. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - L69 "They took." and L71 "The teeth took." say the turn twice
  - L111 and L115 both state the white line in the nails
  - L43 "She kept the hedge a hedge" is a six-word echo of Ch69

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #71 | Ch70 v2 The Latch | `7932b1302c0f3c73cf4141d921f1d3e5efd87d0f` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 70 | `_pipeline/drafts/chapter_70_v2.md` | `chapters/current/ch_0070_chapter-70-the-latch.md` | `3158271b79dfd9b20caadb9b05deee14bc408ac33d1d0e387d6cd58b3b5a73d5` | `reviews/ch70_review_v2.md` |

## Target publish slot

- **2026-12-25, 11:35 AM PKT** on book `37251226500641105`, after Ch69 (Dec 24) (human publishing; this record is promotion into `chapters/current` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-69 defaults stay not law. The hedge back-latch stays a default. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on.

- the trained-wood band (worn foot, one scuff older than this morning)
- the grass-hung latch and short packed passage into the room, with the yard door keeping its own latch
- the small key carried from the box, which opened nothing on the road and whose turn here is given no history (the box stays the lock, and this is not a second lock)
- Shinjirō's chair and the younger blankets where Ch65 left them
- she stays
- the hedge door rests unlocked
- the fold's press stays outside hearing
- the unnamed wheel rumor at the yard door

Counts that hold and are still not statutes:

- the live cold count (settled, short of the knuckle, pulse steady, white line held, Suzu asleep, the cold unmoved), the first count since she left

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move".

## Gate / lore notes

- Ch70 v2 had a ledger **PASS** for the exact SHA above before / with promotion (recorded from `reviews/ch70_review_v2.md`; chapter PR #71 did not append a ledger row itself). v1 (`chapter_70_v1.md`, SHA-256 `85f0f53437d78ee9d6e1a6e4d66bbc4619613788d1b382e1ef1ad55ea0d5c1a0`) failed review and is not promoted.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`.
- The Charter and story-book v1.4 stay out of this promotion.
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
