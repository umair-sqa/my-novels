# Author approvals - Naruto Ch75 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-08  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch75 v1 failed the cloud review (`_pipeline/reviews/ch75_review_v1.md`, commit `8b2a9dfff95d43f118cbc30b9c65ffa9f8d55133`): **5 hard fails** (two "X, not Y" pivots at L75 and L135, Prose quality 7; sack count, L13 against L21 then L105 and L133; "three lacks" at L107; blood returned on the plank at L147, against Chapter 71 L173 and Chapter 72 L215). Scores 9/9/7/9/9/9/9/8/8/8/9/9. **3022 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs Ch1-74 in four tokenizers, six-word echoes **0**. v1 SHA-256 `6b1d7e0cbc87607078affac3cc1967536705d97d86063674ca074c4924bba87f` is not promoted.
- Ch75 v2 passed the final cloud review (`_pipeline/reviews/ch75_review_v2.md`, commit `e2c37858d871d10b7cf19d1e50fd02c017142528`): **9 in all 12 categories**, **0 hard fails**, **3025 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs Ch1-74 in four tokenizers, six-word echoes **0**, SHA-256 `f8aed6cab9fafc4e499f023458e750e03d25d1b7368710ff608a9d080442226d`.
- v2 was written with the reviewer's seven minimal sentences plus the ordered should-fixes. Those edits are inside the PASS bytes. The optional whole-paragraph cuff trim was not taken. The reviewer's v2 should-fixes are the standing lore holds. They were **not** applied as further edits. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - The cuff sentences at L137 stay. v1 marked that whole-paragraph replacement optional. The pivot sentence was replaced. The residue is not a hard fail and is not a required v3.
  - L-009, L-010, and L-011 remain proposed. L-008 stays approved (contested) and off this page. The chalk woman's three marks, the open gap, the unnamed boy, and the spare-rope call stay off Charter law. The pale stays the Chapter 72 seat. The pinch is Chapter 72's boot. The box stays the lock. "Buyer" and "table" stay for the Rain man's mouth only. Chapter 64 through Chapter 74 defaults stay not law. Do not adopt "a day," "the first bill," "the second bill," "the second plant," "the third move," "since before this color," "overnight," or "once this color." Do not adopt blood returning on the plank. Do not build on Chapter 69's stone line or hunt-payment line. Do not put the clinic, the well, or the stone back on the page. Do not assign Chapter 74's far voice.

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #86 | Ch75 v2 The Boards | `798863a8b24cf684779e51e849028e440650a681` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 75 | `_pipeline/drafts/chapter_75_v2.md` | `chapters/current/ch_0075_chapter-75-the-boards.md` | `f8aed6cab9fafc4e499f023458e750e03d25d1b7368710ff608a9d080442226d` | `reviews/ch75_review_v2.md` |

## Target publish slot

- **2026-12-30, 11:35 AM PKT** on book `37251226500641105`, after Ch74 (Dec 29) (human publishing; this record is promotion into `chapters/current` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-74 defaults stay not law. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on. "Buyer" and "table" stay for the Rain man's mouth only. Both are absent from this page. The pale stays on the nail.

- the unnamed chalk woman scores loads with a stick; she wants hearing, plant, and witness as three marks; she writes an open gap and does not close the row; the three marks are her want, not a statute
- the unnamed boy waits on her scores; the spare-rope call is a near call; neither is Chapter 74's far voice
- Karin blocks the spoke-green scrape; the green stays on the iron
- the key stays idle on the clinic box; the box is not opened
- Chapter 74's far voice stays unassigned
- Chapter 72's one pinch stays the only pinch; this halt does not add a second pinch

Counts that hold and are still not statutes:

- the pale stays on the nail, quiet, with no fresh travel; white inside the near nail; the knuckle stays ahead of the white; the nail is not remeasured
- this load arrives with three sacks already down and one still on the cart; that last sack then leaves; a far-row sack is a separate load; the tally is this morning's cart, not a road law

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move", "since before this color", "overnight", "once this color", blood returning on the plank.

## Gate / lore notes

- Ch75 had no ledger row from chapter PR #86 (drafts plus reviews only; no promotion). This promotion appends the Ch73-format FAIL (v1, commit `8b2a9dff`) and PASS (v2, commit `e2c37858`), plus the PROMOTED row. The PASS is recorded from `reviews/ch75_review_v2.md`, commit `e2c37858`. SHA-256 `f8aed6cab9fafc4e499f023458e750e03d25d1b7368710ff608a9d080442226d`. v1 (`chapter_75_v1.md`, SHA-256 `6b1d7e0cbc87607078affac3cc1967536705d97d86063674ca074c4924bba87f`) failed review and is not promoted.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)`.
- The Charter and story-book v1.4 stay out of this promotion.
- Publishing and Inkstone screenshots remain human; this record is promotion into `chapters/current` only.
