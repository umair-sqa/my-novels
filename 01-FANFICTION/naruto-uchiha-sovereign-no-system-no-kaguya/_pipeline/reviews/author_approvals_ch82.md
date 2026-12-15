# Author approvals - Naruto Ch82 promotion

**Author:** Umair (repo owner)  
**Recorded:** 2026-12-13  

## Standing instruction (Umair, 2026-11-28, Naruto agent chat)

- "auto approve please."

From **Ch64 on**, a chapter that passes the gate (9+ in all 12 categories, no hard fails, exact sha verified, 0 em dashes) is **pre-approved** for merge / promote / scheduling. Failed or held chapters, and any lore or story-book change, still need Umair's explicit yes.

## Gate history (exact SHA)

- Ch82 v1 failed the cloud review (`_pipeline/reviews/ch82_review_v1.md`, commit `072d52413bf2c491ae7e64b83e9aa991e215a6a1`): **1 hard fail** (replayed the Chapter 78 to Chapter 81 shape, inventories, and exit ritual). Scores 7/8/6/6/6/7/6/6/7/7/6/6. **3224 words**, **0 em dashes**, **0 en dashes**, style_check **PASS**, seven-grams **0** vs `07-CHAPTERS/` and Chapter 71 to 81 drafts in four tokenizers (raw, kept, stripped, apostrophe-as-token), six-word echoes **0** in raw, kept, stripped, and split. v1 SHA-256 `07e7a61dc5647d1762b84335cf19fd384083726ef3a700f2e029c10f7d0f94ec` is not promoted.
- Ch82 v2 passed the final cloud review (`_pipeline/reviews/ch82_review_v2.md`, commit `ace25f16f76e12f6220a9e0325c169e3a3cc3e6a`): **9 in all 12 categories**, **0 hard fails**, **2821 words**, **0 em dashes**, **0 en dashes**, style_check **PASS** (under-target warning, above the 2000-word floor), seven-grams **0** vs `07-CHAPTERS/` and Chapter 71 to 81 drafts in four tokenizers (raw, kept, stripped, apostrophe-as-token), six-word echoes **0** in raw, kept, stripped, and split, SHA-256 `0e5c98334fd10d540d40571c04cb4d1f17935dab08c0eafd295ead2da9cde341`.
- The review checked draft commit `9ab6482871ccaf4fab845dbcd04f455f318b7d9a`. PR #33 squash-merged that draft and this review as `faaa00938657add09cc7acc3ec68b5ddb0dbe111`. The draft file on that merge has the same SHA-256. This promotion re-hashed that file before copying it. v1 stays in `_pipeline/drafts/chapter_82_v1.md` and stays out of `07-CHAPTERS`.
- 0 must-fixes on v2. The reviewer's should-fixes are non-blocking. They were **not** applied as edits. Any edit would void the PASS on these exact bytes. They stay optional notes for the author:
  - Do not make a v3 to chase the notes. L115 repeats L113 in thicker words. L119 already gives the horse the drink and keeps his mouth dry. L195's "he said" is the man at the reed. L213's "a halt would hire the horse" is the least pictured stake, and the halt is already plain in the same speech. L173's "twice the air" stays his count. L137 shows a longer stretch of dry wood. A later chapter leaves "twice" unsurveyed.
  - L-009, L-010, and L-011 remain proposed. L-008 stays approved (contested) and off this page. The pan, the cord, her hire, her report, and the two tracks stay off Charter law. The cleft, the barrow, her taking, her picture, the wet thread, and the larger gap stay off Charter law. The stand, the clay seep, the man at the reed, the nick, the spare reed, and the younger green stay off Charter law. The picture stays unsworn. "Unhired leaving" stays his Chapter 81 compression, and it stays off this page. Chapter 80's wider glosses stay off this page. The pale stays the Chapter 72 seat, on the nail. The pinch is Chapter 72's boot. The box stays the lock. "Buyer" and "table" stay for the Rain man's mouth only. Chapter 64 through Chapter 82 defaults stay not law. Do not adopt "a day," "the first bill," "the second bill," "the second plant," "the third move," "since before this color," "overnight," or "once this color." Do not adopt blood returning on the plank. Do not build on Chapter 69's stone line or hunt-payment line. Do not assign Chapter 74's far voice, Chapter 75's strike and call, Chapter 77's unowned strike, Chapter 78's unowned call and strikes, or Chapter 79's packed-line voice and tick. Do not adopt Chapter 77 L27 ("a made shape could call you toward the work") as a sentence Karin said. Shinjirō's question stays unspent. Suzu's word stays unspent. The short chaff grade from Chapter 75 stays unpriced. The far voice, the Chapter 75, Chapter 77, and Chapter 78 strikes and calls, and the Chapter 79 packed-line voice and tick stay unassigned. The stick stays a stick. He still has not climbed to the scores. The halves stay two, and this page does not recite them. The new Chapter 82 facts in the review (the stand, the clay seep, the man at the reed, the nick, the spare reed, the younger green) are proposals, not canon.

## Merged PR

| PR | Chapter | Merge SHA |
|---|---|---|
| #33 | Ch82 v2 The Seep | `faaa00938657add09cc7acc3ec68b5ddb0dbe111` |

## Promoted (byte-for-byte from pipeline draft)

| Chapter | Source draft | Promoted path | SHA-256 | Review (PASS for exact SHA) |
|---|---|---|---|---|
| 82 | `_pipeline/drafts/chapter_82_v2.md` | `07-CHAPTERS/CHAPTER-0082-the-seep.md` | `0e5c98334fd10d540d40571c04cb4d1f17935dab08c0eafd295ead2da9cde341` | `reviews/ch82_review_v2.md` |

## Target publish slot

- **2027-01-06, 11:35 AM PKT** on book `37251226500641105`, after Ch81 (Jan 5) (human publishing; this record is promotion into `07-CHAPTERS` only)

## Defaults recorded (not law; need author review)

These new details stay **defaults**, not approved lore or statute. Ch64-81 defaults stay not law, and every new Chapter 82 default stays not law. Chapter 64 through Chapter 82 defaults stay not law. The new Chapter 81 facts in the review (the cleft, the woman with the low wheel and two waxed jars, the bead and speck, the wet thread, the picture she carries back) stay proposals. The new Chapter 82 facts in the review (the stand, the clay seep, the man at the reed, the nick, the spare reed, the younger green) are proposals, not canon. Ch69's stone line ("and the stone stayed quiet") and hunt-payment line ("Somebody already refused to pay for a hunt this morning") are not built on. "Buyer" and "table" stay for the Rain man's mouth only. Both are absent from this page. The pale stays on the nail. The short chaff grade from Chapter 75 stays unpriced. The far voice, the Chapter 75, Chapter 77, and Chapter 78 strikes and calls, and the Chapter 79 packed-line voice and tick stay unassigned. The pan, the cord, her hire, her report, and the two tracks stay proposals.

- the living stems at Chapter 81's limit of seeing are the near edge of a longer stand; deeper in, a seep of scooped clay sits under side-light, the same day, after the sun leaves the top of its arc; the stand and the seep stay off any road name and any place name; the chaff grade stays unpriced
- an unnamed man at a planted reed has watched the water climb toward a nick since two jars left on a low wheel while the sun stood high; a spare reed lies dry on the bank; dry wood shows between the water and the nick; he stays unnamed; he stays a separate man from the woman with the barrow and from the woman at the peg; his hours stay off any statute
- he allows one tongue; a second tongue would turn his count into a quarrel; the walker gives the drink to the horse and stays dry; the horse drinks; the water drops; the dry wood under the nick lengthens; the drink stays the horse's, off any technique and off any map
- he asks the dry walker to say the tongue missed; the walker refuses; the man says the nick stands clear by twice the air it held when the hoof arrived, says that width again, and begins from the shorter nick; "twice" stays his mouth and stays unsurveyed; the spare reed stays unplanted and stays a reed, off the name "the second plant"
- side-light puts a younger green on the center while a bar lies across the spoke; the green belongs to the bar; he stores the look; the walker keeps the smaller green the heat had already set; the bar leaves, and the young look leaves with it; the cold stays where Chapter 72 left it; the sun's slide stays a sun's slide
- they leave under the stems; the horse goes on with a wet muzzle; the walker goes on with a dry mouth; the sun sits in the tops a little lower than at the hoof test; the shorter nick is the one the reed man spoke; the rested belief stays off any map
- the halves stay two, and this page does not recite them; the picture, the report, and the Chapter 81 cargo stay off this page

Counts that hold and are still not statutes:

- the nail reading stays unread on this page: no new stage of the cold, and the words "pale" and "nail" stay off this page
- Shinjirō's question and Suzu's word stay unspent
- the key stays idle; the clinic box stays unopened
- Chapter 72's one pinch stays the only pinch
- the short chaff grade from Chapter 75 stays unpriced
- the far voice, the Chapter 75, Chapter 77, and Chapter 78 strikes and calls, and the Chapter 79 packed-line voice and tick stay unassigned
- one tongue; one drink for the horse; one dry mouth on the walker; the shortness spoken twice; one spare reed left dry; one bar of side-light; the younger green leaves with the bar

Not adopted: "a day", "the first bill", "the second bill", "the second plant", "the third move", "since before this color", "overnight", "once this color", blood returning on the plank, Chapter 77 L27 as a sentence Karin said, "She came. The gap shut." as an event, "Halt done. One story." as an event, "call the gap shut" as an event, the picture as a swear, "unhired leaving" as her sentence, "twice" as a surveyed width, the younger green as a stage of the cold, the spare reed as "the second plant", the brim's rested belief as a map.

## Gate / lore notes

- Ch82 had no ledger row from chapter PR #33 (draft plus both reviews; no promotion). v1 FAIL is recorded from `reviews/ch82_review_v1.md`, commit `072d5241`, SHA-256 `07e7a61dc5647d1762b84335cf19fd384083726ef3a700f2e029c10f7d0f94ec`. v1 is not promoted. This promotion appends that FAIL row, the PASS citing review commit `ace25f16`, and the PROMOTED row. The PASS is recorded from `reviews/ch82_review_v2.md`, commit `ace25f16`. SHA-256 `0e5c98334fd10d540d40571c04cb4d1f17935dab08c0eafd295ead2da9cde341`. The promoted file is byte-identical to the v2 draft, so the promoted SHA-256 equals the v2 SHA-256.
- **L-009, L-010, and L-011 are not covered by this approval.** They remain `proposed` in `_pipeline/lore_log.md` (not approved / not canon). L-008 stays `approved (contested)` and off this page.
- The Charter and story book v1.4 stay out of this promotion.
- Publishing remains human. This record is promotion into `07-CHAPTERS` only.
