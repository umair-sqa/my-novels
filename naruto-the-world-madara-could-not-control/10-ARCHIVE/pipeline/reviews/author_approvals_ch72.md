# Author approvals - Naruto Ch72 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-05  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch72 v1 failed the cloud review (`_pipeline/reviews/ch72_review_v1.md`, commit `8c61b14c25aae64652e15ec1a7652c508e763511`): **1 hard fail** (L199 put the pale on the fingertips, contradicting Ch71's "The pale went back to the nail and stopped"; Magic or power-system clarity 8). Fixed in v2 by the single sentence "Under the wool, the pale sat on the nail, where the earlier breath had returned it." v1 SHA-256 `1f209965526ba501633a51ae33e47e70d27d761b65342064a499b691c747f2be` is not promoted.
- Ch72 v2 passed the final cloud review (`_pipeline/reviews/ch72_review_v2.md`, commit `3ec681bffe2d8c90df6157962b87a0db22335be0`): **9 in all 12 categories**, **0 hard fails**, **3004 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs Ch1-71 in four tokenizers, six-word echoes **0**, SHA-256 `8e403583c2960d087f8fc425097895ac02fea196a325adc4100f92390874a202`.
- The v1 hard fail was fixed in v2 before this PASS. v2 has no six-word echoes. The reviewer's v2 should-fixes are the standing lore holds. They were **not** applied as edits. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - L-009, L-010, and L-011 remain proposed. L-008 stays approved (contested) and off this page. The night knock, the six paces, the third board, the unwalked hedge foot, his "floor," the two lengths in the groove, the one fraction, and the pale's seat on the nail stay off Charter law and off the key's original lock. The box stays the lock. A hand in the room can still lift the bar.
  - Chapter 64 through Chapter 71 defaults stay not law, including the hedge back-latch and the seated bar. Tonight's lifting and reseating are actions on that default. "Buyer" and "table" stay for the Rain man's mouth only. Do not adopt "a day," "the first bill," "the second bill," "the second plant," or "the third move."

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #77 | Ch72 v2 The Stalk | `fa07d69b8b01c8a57035ec0b86e719838caf67a6` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 72 | `_pipeline/drafts/chapter_72_v2.md` | `chapters/current/ch_0072_chapter-72-the-stalk.md` | `8e403583c2960d087f8fc425097895ac02fea196a325adc4100f92390874a202` | `reviews/ch72_review_v2.md` |

## Target publish slot

- **2026-12-27, 11:35 AM PKT** on book `37251226500641105`, after Ch71 (Dec 26) (human publishing; this record is promotion into `chapters/current` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-71 defaults stay not law. The hedge bar / back-latch stays a default. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on. "Buyer" and "table" stay for the Rain man's mouth only. Both are absent from this page.

- the return knock is two, then one; any other pattern leaves the iron down
- the swap is six paces, and a voice at the cot reaches the bend; the bend is at the third board; the frame is three boards after that
- an unwalked hedge foot meets the landward wheel ruts short of the narrow
- the yoke is gone; a pale rub remains; his "floor," the sending-back, and the rope man's place stay in his telling, and the narration does not adopt them
- the pressed stalk is broken; both lengths stay in the groove, pressed faces up, with the green smear she presses into the dirt, and both pieces are left for a wheel at returning light
- she will not spend a second approach on the rise; the morning approach is the one she counts as spent
- the bar is lifted from inside, seated behind her, and seated again on the return; a hand on the room's side can still lift it
- the key stays idle
- Shinjirō was let off the road; he sits the chair through the dark; the place he was is unfilled

Counts that hold and are still not statutes:

- the pale sits on the nail, where the earlier breath returned it, and shows no fresh travel
- the cold takes one fraction farther inside the near nail and stops; the knuckle keeps the lead

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move".

## Gate / lore notes

- Ch72 v2 had a ledger **PASS** for the exact SHA above before / with promotion (recorded from `reviews/ch72_review_v2.md`, commit `3ec681bf`; chapter PR #77 did not append a ledger row itself). v1 (`chapter_72_v1.md`, SHA-256 `1f209965526ba501633a51ae33e47e70d27d761b65342064a499b691c747f2be`) failed review and is not promoted.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`.
- The Charter and story-book v1.4 stay out of this promotion.
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
