# Auditor 33

FIXED: the logged problem is gone (errors in the new text are below). PARTLY: some of it is still there.

| ID | Ruling | Evidence |
|---|---|---|
| PKG-001 | **PARTLY** | Passes the five basic tests. Fooled by 1 to 3 |
| PKG-002 | FIXED | `--out` refused both folders, a subfolder, a symlink. Only `--lock` writes in 07 |
| PKG-003 | FIXED | README 3 and `check_style.py` admit it |
| PKG-004 | FIXED | README, gate and sign-offs admit it. Only the report's verdict is checked (2) |
| PKG-005 | FIXED | `1-30 --publish`: HOLD. New hole: 4 |
| MEC-011 | FIXED | All six parts there. Correct 9 to 11 |
| MEC-012 | **PARTLY** | War dates and bonds don't fit (6, 7) |
| CON-030 | FIXED | Chapter weekdays fit |
| REV-010 | FIXED | IDs and cells right. Script overclaims (15) |
| MEC-013 | FIXED | "who is 81 years old" |
| CON-031 | **PARTLY** | 175 names, sums, parents' ages work. Dogs don't (5) |
| CHR-015 | FIXED | Six weaknesses. 4 and 8 end alike (14) |
| CHR-016 | FIXED | Fits 82, 87, the arcs |
| CHR-017 | FIXED | 43 has lamps and gate. One date wrong (12) |
| CHR-018 | FIXED | Belief, price, supporters, wins. Correct 6, 8 |

## Corrections, most serious first

1. **11-FINDINGS, PKG-001:** "says no when they disagree". It compares IDs only. With CON-032 marked "BLOCKER, STILL OPEN" in 11-FINDINGS.md: READY TO LOCK. Compare state and severity.
2. **release_gate.py:** the report "says the same as the sign-off". Only the verdict is compared. An edited chapter with its hash retyped in signoffs.json passes. So does a report with an open blocker. Put hashes in reports. Compare both. Seven holds in reports (17, 20, 29, 65, 81, 98, 100) have no row in signoffs.json, which promises one for each read.
3. **release_gate.py, `ruled_by`:** "Writer", "the writer" and "Claude, writing session" can close a major. "writer" can reject it or lower it to minor. Accept only "Reader N" or "Auditor N", for all three.
4. **`--publish`:** a person called "Reader 40 (Claude)" gives READY TO PUBLISH, and a yes survives later edits. Store hashes. README 5: `--lock` "won't write over a different one". It does, for the 23 "Reopened" chapters, for ever.
5. **08C:** "Had a dog called Button" (Tad Orme), "quick with dogs" (Hugh Orme). Umair's world has no dogs. Run the animal check here.
6. **War dates.** 81: peace "for thirty years". 04: Odran's wife left in "The seventh war", "twenty-six years" ago. Make it about thirty-four. 04B: Voss, 52, fought "four of the nine wars", so by 22, with "half a division". Make her about 62, or make it later border fighting.
7. **04B:** people swear "to the Watch, and not to a person", or "to a paper". 01, section 6: "An oath ties a person to an Alpha". Say who holds the other end, and where Vigil's seven Kings are.
8. **Names.** "Corporal Tibor Rask" beside Rusk (04). "Annot Birk" beside Annis and Daft Annet (10). Rename both.
9. **01, section 13:** cut "in the middle of a first shift". In 5 it is the night after, and section 8 agrees. Write "within a day of his first shift".
10. **01, section 2:** Odran imitates asking "in Arc 5". 04 says Arc 6. Pick one.
11. **01, section 9:** Odran's violet lasts "a breath at a time" until Arc 8. 05, Arc 6: "for the first time, they hold". Add a line.
12. **10, section 5:** "Four nights later". Day 27 to day 30 is three. Her quoted lesson isn't in 49 in those words. Drop the quotes.
13. **10, section 4, Arc 4:** the lost company "had a name off his list". 05 has all nine among the prisoners. The planned death is Noah Stone. Say how he got there.
14. **10, section 4, Arc 8:** he leaves the wall to others, as in Arc 4. Show the difference. Square "four thousand people" with 05's twelve thousand.
15. **05-REVELATION-MATRIX:** the script "fails if... a chapter doesn't exist". It checks only the "Planted" column. "480" in REV-01 passed, and so did an empty cell in section 2.
16. **11-FINDINGS, fourth run:**
   - "31 rows that the writer had closed alone": 28 Closed, 3 Partly.
   - "About 95 named feelings", but "about 75" plus "some 45 more" is 120.
   - "about sixty, are in signoffs.json": 29 are.
   - `@@RULING@@` is still there.
17. **10, section 6:** a line she "once nearly" crosses, then "she does it once". Pick one.
18. **08C:** Tam Askew shoed horses "under Osmund's roof", but the forge is Wendel's (4). Tolly's gran (50), the end house woman (45) and the girl cut after Ansel (5) are matched to nobody. The two sold on to Concord aren't marked.
19. **04:** Harrow is "the first person to tell Rusk that the tree is warm". The matrix, section 5, gives that to one of the 29 in Book 2.
20. **05, end:** "On his yes... Chapter 1 is written" and "killed by his own Lords" are out of date.

**Checked and true:** the status table in 05, the DECISIONS entry, 42 endings on speech, 90 chapters with new versions.
