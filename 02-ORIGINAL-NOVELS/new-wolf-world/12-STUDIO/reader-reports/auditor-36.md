# Auditor 36

I made none of this. A clean artificial state locked Arc 2 and reached READY TO PUBLISH for Arc 1. The real state says NOT READY TO LOCK for all three arcs.

| ID | Ruling | Evidence |
|---|---|---|
| NWW-PKG-001 | PARTLY | Auditor 35's cases are refused or disclosed. A newer "no" can still be lost (1 to 3) |
| NWW-PKG-004 | PARTLY | Honest about independence. The session ID in a reader's report is never compared (4) |
| NWW-PKG-005 | PARTLY | Four lines hold. A "no" for "1-30" is dropped (5) |

Auditor 35's items 1, 2, 5, 7 and 8 are closed or disclosed. 3, 4 and 6 are closed as tested, with the gaps below.

## Still wrong in `release_gate.py`. Each reached READY TO PUBLISH

1. **`settled`, `if smaller: return any(...)`** skips the newest-report check. Auditor 42 makes a major minor, Auditor 43 writes "STILL THERE, major again", and it stays minor. Fix: the newest ruling wins here too.
2. **`rulings`** ignores a newer Markdown row that says "Partly fixed" or "STILL OPEN", has the ID in its second cell, or reads "FIXED | NOT FIXED". Fix: ignore case, search every cell for the ID, let any negative cell win, stop on an unknown verdict.
3. **`editorial`, `row.get("sha256", sha(data)) == sha(data)`** drops a later hold whose hash is null, empty, shortened or in capitals. So does a sign-off with a short hash. Fix: only a full, valid, different hash excuses a hold.
4. **`last.get("session_id")`** reads only the sign-off. README has the reader put the ID in the report, and one equal to `writer_session_id` passes. Fix: compare the report's ID too.
5. **`acceptance`** says "A no counts however badly it is written down", but `["1-30"]` matches no chapter. Fix: a no with unreadable chapters covers everything.

## The records

`findings.json`, the register, the fourth run and 16 agree. Two slips: `reader-reports/` has no `auditor-35.md`, though the fourth run cites it, and "about" in `signoffs.json` leaves out `source`, which a yes needs.
