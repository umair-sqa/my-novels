# Auditor 35

I made none of this. Tests were real edits in a copy. A clean artificial state locked Arc 2 and reached READY TO PUBLISH for Arc 1.

| ID | Ruling | Evidence |
|---|---|---|
| NWW-PKG-001 | PARTLY | Auditor 34's cases are refused. A real, unrelated report can still settle a serious finding (1 to 3) |
| NWW-PKG-004 | PARTLY | Honest about independence. Still passes a reader labelled as the writing session (4) |
| NWW-PKG-005 | PARTLY | Four lines, and a well-formed later no wins. A no with a gap in its row is dropped (5) |

**Rightly refused:** empty report, PARTLY quote, new report with no ID or hash, every bad scope, tools and publication scopes, "Claude (the writer)", Reader 99, a later pass with a blocker, an auditor's hold, two rows, "." as evidence.

## Still wrong in `release_gate.py`, most serious first

1. **`in_report`, smaller severities.** STY-001 became minor on Reader 29's "The leftovers are minor", which isn't about it. New reports needn't name the ID here either. Fix: the line must name the ID.
2. **`in_report`, old reports.** CON-032 (13) closed on Reader 17's "not one of them would be the first to put a foot", which is about 60. README doesn't say that this is possible. Fix: check the report's own row label, or say so.
3. **Later rulings are ignored.** PKG-004 closed on Auditor 33's FIXED, though 34 says PARTLY. A row "OPEN | not fixed; writer says FIXED" also closes. Fix: the newest report naming the ID wins. Read the verdict cell only.
4. **`session`** deletes brackets before comparing. "Reader 40 (Claude, writing session)" and "Reader 40, the writer" pass. Fix: refuse "writer" or "writing" in a reader's name.
5. **`acceptance`.** A no from "umair", or from an outsider with no source or kind, is skipped: READY TO PUBLISH. So is Bob's no on Chapter 1, once he says yes to 2. Fix: demand a full row only for a yes, and keep the last word per chapter.
6. **`editorial`.** These stop nothing: "Blocker" with a capital in a sign-off, a later "fail" or "on hold", `"chapter": "5"`, and a hold in `auditor-40.json` or `reader-40-b.json` beside Reader 40's pass. Fix: lower the case, stop on anything but "pass", demand whole numbers, use `>=`.
7. **Outside names.** "Assistant" passes. Neither the gate nor README 3 says that a name proves nothing.
8. **`is_file`.** `signoffs.json` counts as a character review. Accept only reports, or the state file.

## Auditor 34's items 7 to 18

All twelve are corrected.

Left over: 16 still has `@@PKG-001@@` and the like, and `@@TESTS@@`. 11-FINDINGS has `@@A35@@`.
