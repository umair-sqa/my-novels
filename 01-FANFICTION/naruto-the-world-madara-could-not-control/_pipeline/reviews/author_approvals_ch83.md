# Author approvals - Naruto Ch83 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-13  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch83 v1 failed the cloud review (`_pipeline/reviews/ch83_review_v1.md`, commit `d263336573a8371627603955334eef1de4ecfb2e`): **0 mechanical hard fails**. Score fail: 9 categories under 9. The posture was recited until the walk was the chapter. Scores 8/9/8/7/8/8/7/8/9/9/7/7 (Opening 8, Atmosphere 9, Prose 8, Suspense 7, Mystery 8, Character 8, Emotional 7, Worldbuilding 8, Magic 9, Action 9, Pacing 7, Ending 7). **3000 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs `07-CHAPTERS/` and Chapter 71 to 82 drafts in four tokenizers (raw, kept, stripped, apostrophe-as-token), six-word echoes **0** in raw, kept, stripped, and split. v1 SHA-256 `1f45dbe463440af3ac161d68ee43b149faa27639220d7b4d79d80e1547b21b32` is not promoted.
- Ch83 v2 passed the final cloud review (`_pipeline/reviews/ch83_review_v2.md`, commit `090b9cf3e6b929e2bb35daa6470a7e544263beee`): **9 in all 12 categories**, **0 hard fails**, **2895 words**, **0 em dashes**, **0 en dashes**, style_check **PASS** (under-target warning, above the 2000-word floor), seven-grams **0** vs `07-CHAPTERS/` and Chapter 71 to 82 drafts in four tokenizers (raw, kept, stripped, apostrophe-as-token), six-word echoes **0** in raw, kept, stripped, and split, SHA-256 `9a7e339b818b4e25df9de79964688904d54f2a036061b6c1c26b610f04ebfba0`.
- The review checked draft commit `eac9f0c5ef6f189458e6390bcbb8b5c929d79467`. PR #35 squash-merged that draft and this review as `35f2fd92b7e28d77b319d166844281c6a6fe3118`. The draft file on that merge has the same SHA-256. This promotion re-hashed that file before copying it. v1 stays in `_pipeline/drafts/chapter_83_v1.md` and stays out of `07-CHAPTERS`.
- 0 must-fixes on v2. The reviewer's should-fixes are non-blocking. They were **not** applied as edits. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - Do not make a v3 to chase the notes. L253, "The shake sat closer with each stride," reuses the noun L145 used for his hands. L251 has already shown the air shaking and a thing that sat there and wavered. L259, "The yank came back through his palm," is the feeling of the catch, and the hand is off the rein. A later chapter leaves that feeling as a feeling. L55's "three times" stays his count of the stem. The swing is on the page. A later chapter leaves the three unsurveyed.
  - L-009, L-010, and L-011 remain proposed. L-008 stays approved (contested) and off this page. The pan, the cord, her hire, her report, and the two tracks stay off Charter law. The cleft, the barrow, her taking, her picture, the wet thread, and the larger gap stay off Charter law. The stand, the clay seep, the man at the reed, the nick, the spare reed, and the younger green stay off Charter law. The lane through cut stalks, the dry ditch, the packed track, the bolt and catch, the walk beside the head, "second driver," and the quiet ahead stay off Charter law. The picture stays unsworn. "Unhired leaving" stays his Chapter 81 compression, and it stays off this page. Chapter 80's wider glosses stay off this page. The pale stays the Chapter 72 seat, on the nail. The pinch is Chapter 72's boot. The box stays the lock. "Buyer" and "table" stay for the Rain man's mouth only. Chapter 64 through Chapter 83 defaults stay not law. Do not adopt "a day," "the first bill," "the second bill," "the second plant," "the third move," "since before this color," "overnight," or "once this color." Do not adopt blood returning on the plank. Do not build on Chapter 69's stone line or hunt-payment line. Do not assign Chapter 74's far voice, Chapter 75's strike and call, Chapter 77's unowned strike, Chapter 78's unowned call and strikes, or Chapter 79's packed-line voice and tick. Do not adopt Chapter 77 L27 ("a made shape could call you toward the work") as a sentence Karin said. Shinjirō's question stays unspent. Suzu's word stays unspent. The short chaff grade from Chapter 75 stays unpriced. The far voice, the Chapter 75, Chapter 77, and Chapter 78 strikes and calls, and the Chapter 79 packed-line voice and tick stay unassigned. The stick stays a stick. He still has not climbed to the scores. The halves stay two, and this page does not recite them. The new Chapter 82 facts in the review (the stand, the clay seep, the man at the reed, the nick, the spare reed, the younger green) are proposals, not canon. The new Chapter 83 facts in the review (the lane through cut stalks, the dry ditch, the packed track, the bolt and catch, walking beside the head, "second driver", the quiet ahead) are proposals, not canon.

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #35 | Ch83 v2 The Rein | `35f2fd92b7e28d77b319d166844281c6a6fe3118` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 83 | `_pipeline/drafts/chapter_83_v2.md` | `07-CHAPTERS/CHAPTER-0083-the-rein.md` | `9a7e339b818b4e25df9de79964688904d54f2a036061b6c1c26b610f04ebfba0` | `reviews/ch83_review_v2.md` |

## Target publish slot

- **2027-01-07, 11:35 AM PKT** on book `37251226500641105`, after Ch82 (Jan 6) (human publishing; this record is promotion into `07-CHAPTERS` only)
- Regular chapter. It covers the missed Dec 13 daily run.

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-82 defaults stay not law, and every new Chapter 83 default stays not law. Chapter 64 through Chapter 83 defaults stay not law. The new Chapter 81 facts in the review (the cleft, the woman with the low wheel and two waxed jars, the bead and speck, the wet thread, the picture she carries back) stay proposals. The new Chapter 82 facts in the review (the stand, the clay seep, the man at the reed, the nick, the spare reed, the younger green) are proposals, not canon. The new Chapter 83 facts in the review (the lane through cut stalks, the dry ditch, the packed track, the bolt and catch, walking beside the head, "second driver", the quiet ahead) are proposals, not canon. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on. "Buyer" and "table" stay for the Rain man's mouth only. Both are absent from this page. The pale stays on the nail. The short chaff grade from Chapter 75 stays unpriced. The far voice, the Chapter 75, Chapter 77, and Chapter 78 strikes and calls, and the Chapter 79 packed-line voice and tick stay unassigned. The pan, the cord, her hire, her report, and the two tracks stay proposals.

- past the stand, the same afternoon, a lane runs through cut stalks beside a dry ditch deep enough to take a hoof; the near edge has slumped; the ditch quits after a bend; the lane ends at a packed track worn into two dark lines by wheels; the lane, the ditch, and the track stay off any road name and any place name; the chaff grade stays unpriced
- a dead stem strikes the wet muzzle; the horse bolts; the burned fingers open; the rein runs loose; he catches it, keeps the near hoof above the bed, and gives the leather back; the hoof wall is whole; this stays one yank; the opening stays off a new injury, off a stage of the cold, and off the rule "the burn cannot hold a hard load"
- the brim says a man at the head with the leather in his fists will be called a second driver; empty hands at the head can still be called leading; the walker stays beside the head, hands off the leather, while the ditch remains, and he stays after the ditch ends because the glare still turns the horse; "second driver" stays in the brim's mouth; the walk beside the head stays his choice on this lane
- far along the packed track the air shakes and stays quiet; as they walk, that quiet sits closer; the ears lock; a shiver dies under the rein; the feeling of the yank returns in his palm; his hands rise toward the leather and stop short; the quiet stays an unseen approach; it stays off a cart, a voice, a strike, a call, and a tick; the feeling stays off a second yank; the rein stays in the burned hand
- he walks on with a dry mouth, beside the head, the rein in the burned hand, and the cut field behind them; the dry mouth continues from Chapter 82; the new place stays this halt's result and stays off any map
- the halves stay two, and this page does not recite them; the picture, the report, and the Chapter 81 cargo stay off this page; the stand, the seep, the nick, the spare reed, and the younger green stay off this page

Counts that hold and are still not statutes:

- the nail reading stays unread on this page: no new stage of the cold, and the words "pale" and "nail" stay off this page
- Shinjirō's question and Suzu's word stay unspent
- the key stays idle; the clinic box stays unopened
- Chapter 72's one pinch stays the only pinch
- the short chaff grade from Chapter 75 stays unpriced
- the far voice, the Chapter 75, Chapter 77, and Chapter 78 strikes and calls, and the Chapter 79 packed-line voice and tick stay unassigned
- one tongue; one drink for the horse; one dry mouth on the walker; the shortness spoken twice; one spare reed left dry; one bar of side-light; the younger green leaves with the bar
- one stem strike; one lost rein; one miss; one catch; one handoff; two steps back and one return when the ditch ends; one step down onto the track; one quiet ahead; the three stem-crossings stay his count

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move", "since before this color", "overnight", "once this color", blood returning on the plank, Chapter 77 L27 as a sentence Karin said, "She came. The gap shut." as an event, "Halt done. One story." as an event, "call the gap shut" as an event, the picture as a swear, "unhired leaving" as her sentence, "twice" as a surveyed width, the younger green as a stage of the cold, the spare reed as "the second plant", the brim's rested belief as a map, "second driver" as a record, the walk beside the head as a law of where he walks, the quiet ahead as a cart, the yank's return as a second yank, "three times" as a surveyed count, the burn's opening as a new injury, "the burn cannot hold a hard load" as a rule.

## Gate / lore notes

- Ch83 had no ledger row from chapter PR #35 (draft plus both reviews; no promotion). v1 FAIL is recorded from `reviews/ch83_review_v1.md`, commit `d2633365`, SHA-256 `1f45dbe463440af3ac161d68ee43b149faa27639220d7b4d79d80e1547b21b32`. v1 is not promoted. This promotion appends that FAIL row, the PASS citing review commit `090b9cf3`, and the PROMOTED row. The PASS is recorded from `reviews/ch83_review_v2.md`, commit `090b9cf3`. SHA-256 `9a7e339b818b4e25df9de79964688904d54f2a036061b6c1c26b610f04ebfba0`. The promoted file is byte-identical to the v2 draft, so the promoted SHA-256 equals the v2 SHA-256.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)` and off this page.
- The Charter and story book v1.4 stay out of this promotion.
- Publishing remains human. This record is promotion into `07-CHAPTERS` only.
