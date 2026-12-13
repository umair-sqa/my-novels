# Chapter 23, writer report (rewrite draft v3)
File: wolf-sovereign/_pipeline/rewrite/drafts/chapter_23_v3.md · SHA-256: f19a471a33bb1702b26da96003c381068303039608e5eeb38b23c2c6617cee6b · Words: 3227 · Date: 2026-12-01

## What changed
Umair-approved v3: only the five exact-7-word lifts cited in `ch23_review_v2.md`. No restage, no soft-light reopen, no hollow-count change, no held-mystery payment, no canon / story book edits. v1 and v2 left byte-identical.

## Source hashes (unchanged)
- v1 `chapter_23_v1.md`: `b632f789234a9f3c8ef0cc2c6af0517c087e512a587ea3960d32be2836415cfb`
- v2 `chapter_23_v2.md`: `11c7bfb3cb4cfafc283d74e78382e427eb9e24af28b4ba3c4f30f9274c3efb7c`

## Exact new text of each changed sentence
1. **Moss (was L289):** Somewhere behind those prices sat mother’s blood on loose stone. Moss’s black-water sour-sweet stayed with that blood. He kept both off the shelf. Living coats already owned this stone. Memory could wait its turn.
2. **Burr firm (was L119):** They spent three breaths in the mouth. Neither finished the other. Burr’s denser weight held the firm stone. Ash’s crook owned the rub. Hale’s neat shoulder priced the gap beside them until Burr’s next shove threatened to spend her into the floor.
3. **Split ear (was L275):** Hale tipped her split ear toward the groove.
4. **Funnel lip + Hale (was L7):** Ash planted the crook on the kept lip of the funnel. Hale held her split ear flat at his shoulder. Six neat pads pressed the back wall. Mesh in the side groove whispered once and went quiet.
4b. **Funnel lip (was L309):** Ash planted the crook on the kept lip of the funnel.
5. **Crooked paw (was L255):** Comedy lived in a leftover coat earning a notice he had been warned not to buy. Competence lived in keeping the crook on the funnel rub while the whole field listened upward.

## v2→v3 diff (changed lines only)
Six lines differ; all other lines byte-identical to v2.

```
-Ash planted the crook on the funnel’s kept lip. Hale held her split ear flat at his shoulder. Six neat pads pressed the back wall. Mesh in the side groove whispered once and went quiet.
+Ash planted the crook on the kept lip of the funnel. Hale held her split ear flat at his shoulder. Six neat pads pressed the back wall. Mesh in the side groove whispered once and went quiet.

-They spent three breaths in the mouth. Neither finished the other. Burr’s denser body owned the firm stone. Ash’s crook owned the rub. Hale’s neat shoulder priced the gap beside them until Burr’s next shove threatened to spend her into the floor.
+They spent three breaths in the mouth. Neither finished the other. Burr’s denser weight held the firm stone. Ash’s crook owned the rub. Hale’s neat shoulder priced the gap beside them until Burr’s next shove threatened to spend her into the floor.

-Comedy lived in a leftover coat earning a notice he had been warned not to buy. Competence lived in keeping the crooked paw on the funnel’s rub while the whole field listened upward.
+Comedy lived in a leftover coat earning a notice he had been warned not to buy. Competence lived in keeping the crook on the funnel rub while the whole field listened upward.

-Hale’s split ear tipped toward the groove.
+Hale tipped her split ear toward the groove.

-Somewhere behind those prices sat mother’s blood on loose stone. Moss’s sour-sweet under black water stayed with that blood. He kept both off the shelf. Living coats already owned this stone. Memory could wait its turn.
+Somewhere behind those prices sat mother’s blood on loose stone. Moss’s black-water sour-sweet stayed with that blood. He kept both off the shelf. Living coats already owned this stone. Memory could wait its turn.

-Ash planted the crook on the funnel’s kept lip.
+Ash planted the crook on the kept lip of the funnel.
```

## Checks
- style_check: PASS · rates per 1k: did_not 0.93 · looked_at 0 · the_way 0 · em_dash 0 · warn: words 3227 < target 3300 (floor ≥3000 held)
- Em dash (U+2014): **0** · en dash (U+2013): **0**
- Seven-word scan method:
  - Prior corpus: highest rewrite version of each Ch6–Ch22
  - Modes: (1) reviewer `[A-Za-z0-9']+` with hyphen split and curly apostrophe outside the class (splits `funnel’s` → `funnel` `s`); (2) apostrophes kept (curly normalized to straight inside tokens); (3) apostrophes stripped; (4) apostrophes as their own tokens
  - Full-chapter consecutive 7+ token runs; maximal runs reported
- Results vs Ch6–Ch22:
  - reviewer: **0** (v2 had 6 maximal / 5 unique; all cleared)
  - kept: **0**
  - stripped: **0**
  - split: **8** remaining, all **preexisting in v2** and outside the five cited spans (cannot rewrite unrelated lines under this brief): scrub’s outer holds; Burr’s denser smell; What’s left Burr; Hale’s breath; scout’s empty weave; scout’s streak; mother’s blood on loose stone; true Hale’s neat line
- chapter_23_v1.md was not used as a lift corpus for clearing (reviewer convention in `ch23_review_v2.md` is Ch6–Ch22 only; including v1 would flag unchanged shared material outside the five spans)
- No self-review / no scores / no new review file
- Held unpaid: HYBRID; M-5/R-32; D-23; Q1; OQ-08; D-10; D-13; wrong light; meat/heart; nose partial return

## Artifact
`/opt/cursor/artifacts/chapter_23_v3.md` · same SHA-256
