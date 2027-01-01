# Answer to the Handoff of 2026-12-30

Umair posted a handoff on pull request 69 at 18:54 UTC. This goes through it point by point. **Verified** means that an auditor who didn't make the change has checked it. The auditors are Claude sessions too. **Fixed** means that nobody else has yet. **Proposed** means that it waits for Umair.

**Since then, 2026-12-31:** Umair said "Put them in" about the 90 corrected chapters, and they are the current text. Two new readers read the result. Later that day he kept the first rise in Chapter 29, so **no serious finding is open in the text.** Book 1 is still on hold, because nobody outside has accepted it, Arc 1 has no character review or development report, and three findings about the gate wait for a new reviewer. What came of each finding is in [11-FINDINGS.md](11-FINDINGS.md), fifth and sixth run. **The rest of this file is about commit b43a24ab, the evening before,** and is left as it was.

**Verdict on that commit: Book 1 is on hold.** Not one chapter has all the evidence that the notes ask for. That is about the evidence and eleven serious findings, and it doesn't say that the chapters are bad.

## The rule about the drafts

`11-REVISION/` and `07-CHAPTERS/` are byte for byte what they were at commit 8a829c87. 298 files, and `protected.sha256` has a hash for each. Check it with:

```
python3 12-STUDIO/tools/check_book.py
git diff --stat 8a829c87 b43a24ab -- 02-ORIGINAL-NOVELS/new-wolf-world/11-REVISION 02-ORIGINAL-NOVELS/new-wolf-world/07-CHAPTERS
```

The second one prints nothing.

**One thing to know.** When the handoff came, corrections to 90 chapters had just been written, for the review before it. Nothing had been saved to the repository. They were moved to [PROPOSED-REVISION](../PROPOSED-REVISION/README.md), and Umair decides about them.

## P0. The review system

| Point | Finding | State | Where |
|---|---|---|---|
| 1. One register, and the gate reads it | NWW-PKG-001 | Fixed. **Auditor 36 still said partly.** Those last gaps are closed, and nobody else has checked | `findings.json`. Each entry has its severity now and at first, lifecycle, scope, evidence, the fix, who ruled, what it depends on, changes with a reason, and acceptance. The table is made from it |
| 1. No quiet downgrades | NWW-PKG-001 | Fixed. **Auditor 36 still said partly.** Those last gaps are closed, and nobody else has checked | Five from the third run had no ruling behind them, and are serious again: STY-002, STY-003, STY-005, PAC-002 and PAC-005. The false closing of STY-001 is reopened |
| 2. The checker only reads, the builder writes elsewhere | NWW-PKG-002 | Verified, by Auditor 34 | `check_book.py`, `build_book.py`, `protected.sha256` |
| 2. Coverage, names, double locks, ranges, whole arcs | NWW-PKG-002, 006 | Verified, by Auditor 34 | `check_book.py`, `release_gate.py` |
| 2. Locked copies that are stale or on hold | NWW-PKG-006 | Verified, by Auditor 34 | The gate names them and overwrites nothing. All thirty locks are on hold |
| 3. Four separate kinds of yes | NWW-PKG-005 | Fixed. **Auditor 36 still said partly.** Those last gaps are closed, and nobody else has checked | README, section 3 |
| 3. Who the reader was | NWW-PKG-004 | Fixed. **Auditor 36 still said partly.** Those last gaps are closed, and nobody else has checked | **No session IDs were kept, so independence is unverified for every row.** Nothing was made up to fill the gap |
| 3. Four review types, the read-through, the state update | NWW-PKG-006 | Verified, by Auditor 34 | `arc-reviews.json`. Missing: a character review of any arc, and a development report for Arc 1. Arc 1's continuity review, and all of the reviews of Arcs 2 and 3, were done on older wording |

## P1. World and continuity

| Point | Finding | State | Where |
|---|---|---|---|
| 4. One Howl | NWW-MEC-011 | Proposed, still a blocker for Arc 6 | 01, section 13, with a table of what is Umair's, decided, on the page and proposed |
| 5. Calendar | NWW-CON-030 | Verified, by Auditor 34 | 01B. Umair's documents don't name a year, so it is the twenty-sixth of King Brannoc, from Chapter 93. No real year is claimed |
| 6. Clue table | NWW-REV-010 | Verified, by Auditor 34 | 05. Section 7 lists the IDs that have changed |
| 6. Pell at 81 | NWW-MEC-013 | Verified, by Auditor 34 | It is her age, from Chapter 64. Odran does come up in Chapter 81, through Madam Tell, so those references stay |
| 7. The 204 | NWW-CON-031 | Verified, by Auditor 34 | 08B. 29 named, 22 seen in a group, 153 only counted. No biographies |
| 7. The other empires | NWW-MEC-012 | Proposed | 04B, with what they live on and what they can't do in a war |
| 8. Which source wins | | Fixed before this | README, section 1: Umair's facts, then decisions, then the page, then plans |

The review before this one also asked for harder tests for Rusk, Sorrel and Una Birk and a philosophy for Odran (NWW-CHR-015 to 018). They are proposals, in 10 and 04.

## P2. The old editorial findings

All of them are in [15-EDITORIAL-REMEDIES.md](15-EDITORIAL-REMEDIES.md), with the exact text, the evidence and one remedy each.

| Finding | Now |
|---|---|
| CON-014 | Closed, by Readers 13 and 26 |
| CHR-007, MEC-008 | Closed, by Reader 13 |
| PAC-004, STY-004 | Reader 26: partly fixed, and what is left is minor. Claude left that in for now |
| CHR-008 | Major again. A remedy is written and proposed |
| STY-002, STY-003, STY-005 | Major, not settled |
| PAC-002 | Major again, partly fixed. It wasn't in the handoff. The rebuilt gate found that its reader had said "partly" |
| PAC-005 | Major, for Umair to accept or not. The advice is to keep the arc as he approved it |

## Tests, and what they printed

105 of the 124 tests of the gate are things that it has to refuse.

```
$ check_book.py --selftest   (exit 0)
check_book: 14 of 14 self-tests pass

$ release_gate.py --selftest   (exit 0)
release_gate: 124 of 124 self-tests pass, 105 of them refusals

$ build_book.py --selftest   (exit 0)
build_book: 7 of 7 self-tests pass

$ check_records.py --selftest   (exit 0)
check_records: 24 of 24 self-tests pass

$ check_style.py --selftest   (exit 0)
check_style: 7 of 7 self-tests pass

$ check_book.py   (exit 0)
100 chapters, 214,903 words, 0 mechanical problems

$ check_records.py   (exit 0)
0 problems in the records

$ build_book.py   (exit 0)
wrote two registers and 3 reading copies. 298 protected files are the same before and after

$ release_gate.py 1-30   (exit 1)
UNRESOLVED, 30 chapters (1-30): major NWW-STY-001 is fix proposed: The narration names feelings, which the contract forbids. The first run said that this was fixed, and it was not
UNRESOLVED, 30 chapters (1-30): major NWW-STY-002 is detected: The narrator leans on "you could" and "you'd", on "it was" and "there was", and on "had got". In Arc 1 "it was" opens 5 sentences in a thousand words, and in Arc 2 ...
UNRESOLVED, 30 chapters (1-30): major NWW-STY-003 is partly fixed: 44 of 100 chapters end on somebody speaking, from 68. In Arc 3 it is 20 of 35
UNRESOLVED, 30 chapters (1-30): major NWW-STY-005 is partly fixed: One homely voice for every comparison, and thumbs feeling along things
UNRESOLVED, 30 chapters (1-30): major NWW-PAC-005 is detected: He first goes up in Chapter 29, which is late for a web novel
UNRESOLVED, 1 chapters (13): major NWW-CON-032 is fix proposed: The break-in is not needed. Pym has offered him a bed beside the books
UNRESOLVED, 1 chapters (16): major NWW-CON-033 is fix proposed: The next raid happens to be on the back of the page that he is tearing out
UNRESOLVED, 12 chapters (19-30): major NWW-STY-007 is fix proposed: "He'd got" and "had got" take over the narration in the second half of Arc 1
UNRESOLVED, 3 chapters (23-25): major NWW-CHR-008 is fix proposed: The milking woman, the boy at the wall, the foreman and Dunn all help within three nights, and it makes a frightened country feel safe
UNRESOLVED, 1 chapters (28): major NWW-CLR-004 is fix proposed: Twice in the fight you cannot tell who "he" is
Arc 1: the continuity was done on other wording than the current text
Arc 1: no evidence of the development
Arc 1: no evidence of the character
THE REVIEW SYSTEM ITSELF: blocker NWW-PKG-001 is fixed: The release gate never read the findings, so a chapter could be called ready with a serious problem open
THE REVIEW SYSTEM ITSELF: major NWW-PKG-004 is fixed: The gate compared two names, and names do not prove two sessions
THE REVIEW SYSTEM ITSELF: major NWW-PKG-005 is fixed: Passed by an AI, accepted by somebody outside and approved by the author were one word
LOCKED COPIES ON HOLD: 30. The text is the current one, and it no longer has an AI pass. Nothing was overwritten
1. mechanical pass: yes
2. AI editorial pass: 0 of 30 chapters. Independence unverified: every reader so far is a Claude session, and no session IDs were kept
3. outside acceptance: NO
4. author's approval: NO
NOT READY TO LOCK

$ release_gate.py 31-65   (exit 1)
1. mechanical pass: yes
2. AI editorial pass: 0 of 35 chapters. Independence unverified: every reader so far is a Claude session, and no session IDs were kept
3. outside acceptance: NO
4. author's approval: NO
NOT READY TO LOCK

$ release_gate.py 66-100   (exit 1)
1. mechanical pass: yes
2. AI editorial pass: 0 of 35 chapters. Independence unverified: every reader so far is a Claude session, and no session IDs were kept
3. outside acceptance: NO
4. author's approval: NO
NOT READY TO LOCK

$ release_gate.py 1-30 --publish   (exit 1)
major NWW-CLR-001 is detected: No person has read the book. It stops publishing, and not locking
OUTSIDE ACCEPTANCE: nobody outside the writing sessions has accepted these files
AUTHOR'S APPROVAL: Umair hasn't approved these files
HOLD FOR PUBLICATION

$ release_gate.py 1-20 --lock   (exit 1)
refused: a lock is for a whole arc, from its first chapter to its last
refused: something above stops it

$ release_gate.py 1-30 --lock   (exit 1)
refused: something above stops it

$ release_gate.py 30-1   (exit 2)
refused: give a range inside 1-100, the smaller number first

$ release_gate.py --outline 4   (exit 1)
Arc 4: NOT READY TO OUTLINE

$ release_gate.py --outline 6   (exit 1)
Arc 6: NOT READY TO OUTLINE

$ all 298 protected files joined and hashed, now and at commit 8a829c87
78d58e244302e6f02f130c6ac6696a4e410bae94b9ccb3b7831c7791d5cb2cb1
78d58e244302e6f02f130c6ac6696a4e410bae94b9ccb3b7831c7791d5cb2cb1
```

## What only Umair can decide

1. **Whether the 90 corrected chapters go into the book.** Everything else about the prose waits for this.
2. Whether Rusk's first rise in rank may stay as late as Chapter 29.
3. Who reads Chapters 1 to 30 from outside.
4. The proposals for the One Howl, the other empires, Odran and the harder tests. None of them is needed before Arc 4, but for the last two.

**Please have this commit reviewed afresh by somebody who didn't work on it.** Start with `release_gate.py` and NWW-PKG-001, 004 and 005. Three Claude auditors in a row found ways past earlier versions of it. Until somebody else rules on them, the gate itself says that the review system isn't settled, and locks nothing.
