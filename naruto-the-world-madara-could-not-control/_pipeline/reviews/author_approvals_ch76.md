# Author approvals - Naruto Ch76 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-09  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch76 v1 failed the cloud review (`_pipeline/reviews/ch76_review_v1.md`, commit `627a5babf28f10be1c03b5c8e5fcde3f9b538af6`): **5 hard fails** (unearned earlier carrying of the seat at L81, Magic or power-system clarity 7; Suzu keeping a signal-word Chapter 73 spent, Character introduction 8; a purchased height leaving the nail uncharged, Magic or power-system clarity 7; "Height is what this seat charges for" stated as a rule, Magic or power-system clarity 7; one knock with two results at L167, Action readability 8). Scores 9/9/9/9/9/8/9/9/7/8/9/9. **3020 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs Ch1-75 in four tokenizers, six-word echoes **0** in raw, kept, and stripped (one split-mode run is four words on the page). v1 SHA-256 `916482359c166bc53f5b995f84bff59b2d0ace561e7beb9331605d0ceb0bc48a` is not promoted.
- Ch76 v2 passed the final cloud review (`_pipeline/reviews/ch76_review_v2.md`, commit `c69a266b3dededf885deb403a3d9cf875490b8ee`): **9 in all 12 categories**, **0 hard fails**, **2962 words**, **0 em dashes**, **0 en dashes**, style_check **PASS** (under-target warning, above the 2000-word floor), seven-grams **0** vs Ch1-75 in four tokenizers, six-word echoes **0** in raw, kept, and stripped (one split-mode run is four words on the page), SHA-256 `3face222c4d3f94b776d3b68707e98e8ac966d5df2ee082bb9d40c0e0c601e28`.
- v2 was written with the reviewer's twelve replacements plus three paragraph splits. Those edits are inside the PASS bytes. The optional "filled" wording at L61 was not taken. The reviewer's v2 should-fixes are the standing lore holds. They were **not** applied as further edits. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - L61 keeps "Absence had charged her." The v1 review left the "filled" pair optional. It is not a hard fail and is not a required v3.
  - L-009, L-010, and L-011 remain proposed. L-008 stays approved (contested) and off this page. The lighter third, the name "light hit," the palm-press, the decision to stay for the rest of this color, and the word set on the page stay off Charter law. The pale stays the Chapter 72 seat. The pinch is Chapter 72's boot. The box stays the lock. "Buyer" and "table" stay for the Rain man's mouth only. Chapter 64 through Chapter 75 defaults stay not law. Do not adopt "a day," "the first bill," "the second bill," "the second plant," "the third move," "since before this color," "overnight," or "once this color." Do not adopt blood returning on the plank. Do not adopt pads meeting the seat earlier in this color, a purchased height leaving the nail uncharged, or "height is what this seat charges for" as a rule. Do not build on Chapter 69's stone line or hunt-payment line. Do not put the clinic, the well, or the stone back on the page. Do not assign Chapter 74's far voice or Chapter 75's strike. Shinjirō's question stays unspent.

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #88 | Ch76 v2 The Wool | `209fed76201944c2f09f29077218bbcc89948bef` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 76 | `_pipeline/drafts/chapter_76_v2.md` | `chapters/current/ch_0076_chapter-76-the-wool.md` | `3face222c4d3f94b776d3b68707e98e8ac966d5df2ee082bb9d40c0e0c601e28` | `reviews/ch76_review_v2.md` |

## Target publish slot

- **2026-12-31, 11:35 AM PKT** on book `37251226500641105`, after Ch75 (Dec 30) (human publishing; this record is promotion into `chapters/current` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-75 defaults stay not law. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on. "Buyer" and "table" stay for the Rain man's mouth only. Both are absent from this page. The pale stays on the nail.

- the third knock is lighter, and Akane calls it the light hit; that name is a description of Chapter 72's third knock, not a code
- a light hit lifts; any other knuckle meets iron, and the iron stays seated
- Suzu's Chapter 73 word stays spent; Karin sets a new word on the page
- the elbow stays in the wool
- Karin's press reading is her report of the weight she felt, not a charge rule
- she leaves the bar caught for the rest of this color unless the seat changes; this color's choice, not a door law
- Shinjirō's question stays unspent
- the key stays idle on the clinic box; the box is not opened
- Chapter 74's far voice and Chapter 75's strike stay unassigned
- Chapter 72's one pinch stays the only pinch

Counts that hold and are still not statutes:

- the nail reading stays: white inside the near nail, knuckle ahead, pale on the nail, no new stage of the cold
- these pads carried the dark's seat out as belief; this color left it unread until this touch; that history is not a meeting of the pads earlier in this color

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move", "since before this color", "overnight", "once this color", blood returning on the plank, pads meeting the seat earlier in this color, a purchased height leaving the nail uncharged, "height is what this seat charges for" as a rule.

## Gate / lore notes

- Ch76 had no ledger row from chapter PR #88 (drafts plus reviews only; no promotion). This promotion appends the Ch75-format FAIL (v1, commit `627a5bab`) and PASS (v2, commit `c69a266b`), plus the PROMOTED row. The PASS is recorded from `reviews/ch76_review_v2.md`, commit `c69a266b`. SHA-256 `3face222c4d3f94b776d3b68707e98e8ac966d5df2ee082bb9d40c0e0c601e28`. v1 (`chapter_76_v1.md`, SHA-256 `916482359c166bc53f5b995f84bff59b2d0ace561e7beb9331605d0ceb0bc48a`) failed review and is not promoted.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`.
- The Charter and story-book v1.4 stay out of this promotion.
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
