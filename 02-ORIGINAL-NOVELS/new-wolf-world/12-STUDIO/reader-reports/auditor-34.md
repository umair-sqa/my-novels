# Auditor 34

I made none of this. Break tests ran in a copy.

| ID | Ruling | Evidence |
|---|---|---|
| NWW-PKG-001 | **PARTLY** | Stops for a missing, corrupt or duplicated register. See 1 to 3 |
| NWW-PKG-002 | FIXED | Changed, deleted and added files caught. The builder refused `07-CHAPTERS` |
| NWW-PKG-003 | FIXED | README 3 lists what no script checks |
| NWW-PKG-004 | **PARTLY** | "Independence unverified" is printed. Plain aliases pass (4) |
| NWW-PKG-005 | **PARTLY** | Four separate lines. A later "no" is ignored (3) |
| NWW-PKG-006 | FIXED | Partial arcs, bad ranges, double locks, missing reviews, overwriting refused. See 6 |
| NWW-CON-030 | FIXED | Days 27, 139, 195, 202 are Mondays. 43, 57 and 82 agree |
| NWW-REV-010 | FIXED | IDs unique, cells full. See 7 |
| NWW-CON-031 | FIXED | Counted: 29, 22, 153. No biographies |
| NWW-MEC-013 | FIXED | "Pell, who is 81 years old" |

**Protected folders:** 298 files, identical to 8a829c87 in the working tree. `protected.sha256` matches it.

## Corrections, most serious first

1. **`release_gate.py`, `has_report`** only asks if a file exists. An empty `auditor-34.md` closed every open major and blocker. Reader 23 could close CON-032, which that report calls major. Fix: the report must name the ID with a closing verdict.
2. **`release_gate.py`, scope.** `"arc": "1"`, `"chapters": ["7"]`, Chapter 700 and Arc 9 passed, and the major stopped nothing. Fix: demand whole numbers that exist.
3. **`--publish`.**
   - READY TO PUBLISH with CLR-001 open. The register says "It stops publishing", and 14 says "The gate checks that as well".
   - An open blocker of scope "tools" stops nothing.
   - A yes counts after a later "no" from the same person, Umair too. The last row should win.
   - "Opus session 40", "Reader Forty" and "Umair" pass as outside. Print that names prove nothing.
4. **README 3:** "The gate refuses a reader whose name is an alias of the writer's session". "Claude (the writer)" passes. So does "Reader 99" with `reader-13.json`. Fix: only "Reader N", with N the report's number.
5. **Hashes.** An edited Chapter 35 passes once its hash is retyped in `signoffs.json`, `arc-reviews.json` and `protected.sha256`. No report holds a hash. Only git catches it. Say so, and refuse new reports without hashes.
6. **Smaller holes.**
   - A later pass with an open blocker is ignored. So is a hold in an auditor's JSON, or in the first of two rows for one chapter.
   - "." counts as evidence for a review.
   - "Chapter 81: a later report, reader-28.json, puts it on hold" is false. Reader 28 read the proposed text, and the quoted line isn't in v3.
7. **05, introduction, and README 3:** "learns a thing before it is on the page". Rusk learning REV-05 in 3, planted in 5, passed.
8. **README 3:** "Each has a `--selftest`". `check_style.py` has none, and crashes.
9. **16, P2:** CHR-007 and MEC-008, "Readers 13 and 26". Only 13 ruled.
10. **16, P2:** PAC-004 and STY-004, "partly fixed". The register says "accepted", by the writer.
11. **16, P0, last row:** add that Arc 1's continuity review was on older wording.
12. **README 5:** "What the AI pass and a lock take" includes all four reviews. The gate gives an AI pass without them.
13. **01, section 13:** "Nine heartbeats... forced oaths break" is marked B, from DECISIONS.md. It isn't there. Mark it D.
14. **01, section 13:** two fingers as Rusk's price. They went numb in 30.
15. **10, section 4, Arc 7:** "a third of the town goes". 05 says "they are all still there". Say so.
16. **04B:** Voss was "a captain of twenty-two", but officers stay on after twenty-five. Change one.
17. **DECISIONS, calendar:** "It writes down what the chapters already say". November 23 is "chosen to fit" (01B).
18. **PROPOSED-REVISION/README:** "No event... is different" but for 23. 13 and 16 add facts too.

**Counted and true:** 44 endings and their table, 42 in the proposal, 90 files with matching sign-offs, all hashes in 15, ten serious findings on chapters.
