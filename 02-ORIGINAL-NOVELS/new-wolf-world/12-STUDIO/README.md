# Studio Integration Spec, v1.3

> **Out of date since 2027-01-01.** This belongs to the first version of the book, which Umair scrapped. It is kept as a record and for ideas, and links in it to chapters no longer open. The plan that is waiting for Umair's word is [05-NEW-ARC-PLAN.md](../05-NEW-ARC-PLAN.md).

**Written by Claude, 2026-12-30.** Umair asked for it with "Can we get this for this novel?" and a review of v1.0. This is the working version. It says which file owns what, who reviews a chapter, what counts as proof of a fix, and when a chapter is locked. Version 1.2, the same day, came after a second review that he sent. It splits the mechanical check from the editor's, adds a release gate, and says what kind of authority a fact has. Version 1.3 came after a third review and the handoff that Umair posted with it. The findings register is the authority, nothing writes among the drafts, and what an AI has passed is kept apart from what somebody outside has accepted and what Umair has approved.

It adds what was missing and moves nothing. The 100 drafts, the approved backstory, the writing contract, the outlines and the continuity files stay where they are.

## 1. Which file owns what

One subject has one owner. Every other file links to the owner and doesn't repeat it. If two files disagree, the owner wins and the other one gets fixed.

| Studio document | Owner in this novel | State |
|---|---|---|
| 00 Foundation and audience | [00-FOUNDATION-AND-AUDIENCE.md](00-FOUNDATION-AND-AUDIENCE.md) | New |
| 01 World and rules: Umair's facts | [../02-STORY-BOOK.md](../02-STORY-BOOK.md) | Existing. His words. Never edited |
| 01 World and rules: how it works | [01-WORLD-MECHANICS.md](01-WORLD-MECHANICS.md) | New. Takes over from "The rules of power" in 05-STORY-STRUCTURE.md, which stays as the original proposal |
| 01 Calendar, travel, money | [01B-TIME-TRAVEL-MONEY.md](01B-TIME-TRAVEL-MONEY.md) | New |
| 02 Characters: backstory | [../04-CHARACTERS.md](../04-CHARACTERS.md) | Existing. Rusk's part is approved |
| 02 Characters: behaviour and voice | [02-CAST-PROFILES.md](02-CAST-PROFILES.md) | New |
| 03 Relationships and leverage | [03-RELATIONSHIPS.md](03-RELATIONSHIPS.md) | New |
| 04 Macro plot and arcs | [../05-STORY-STRUCTURE.md](../05-STORY-STRUCTURE.md) and the 06 outlines | Existing |
| 04 Antagonists and factions | [04-ANTAGONISTS-AND-FACTIONS.md](04-ANTAGONISTS-AND-FACTIONS.md). The other two empires are a proposal, in [04B-THE-OTHER-EMPIRES.md](04B-THE-OTHER-EMPIRES.md) | New |
| 05 Revelations | [05-REVELATION-MATRIX.md](05-REVELATION-MATRIX.md) | New. Takes over from the clue table in 05-STORY-STRUCTURE.md |
| 06 Motifs | [06-MOTIFS.md](06-MOTIFS.md) | New |
| 07 Style and prose contract | [../01-STYLE-GUIDE.md](../01-STYLE-GUIDE.md) | Existing. Settled. Only Umair changes it |
| 08 Living state | [../08-CONTINUITY/](../08-CONTINUITY/) | Existing, one file for each arc |
| 08 The 204 | [08-THE-204.md](08-THE-204.md) for who they are, [08B-LEDGER-OF-THE-204.md](08B-LEDGER-OF-THE-204.md) for one row a person | New |
| 09 Chapter and scene templates | [09-CHAPTER-MAP.md](09-CHAPTER-MAP.md) | New. What Chapters 1 to 100 do, and the beat sheet that every chapter needs from 101 on |
| 10 Development ledger | [10-DEVELOPMENT-AND-POWER.md](10-DEVELOPMENT-AND-POWER.md) | New |
| Findings | [findings.json](findings.json) is the authority. [11-FINDINGS-REGISTER.md](11-FINDINGS-REGISTER.md) is made from it, and [11-FINDINGS.md](11-FINDINGS.md) is the history | New |
| What to do about the old editorial findings | [15-EDITORIAL-REMEDIES.md](15-EDITORIAL-REMEDIES.md) | A proposal |
| Which reviews each arc has had | [arc-reviews.json](arc-reviews.json) | New |
| The hash of every protected file | [protected.sha256](protected.sha256) | New |
| Which chapter file is current | [12-MANUSCRIPT-REGISTER.md](12-MANUSCRIPT-REGISTER.md) | New. Made by `tools/build_book.py`, with the reading copies in [../READING-COPY/](../READING-COPY/) |
| Who read and passed which exact file | [signoffs.json](signoffs.json) | New. Read by `tools/release_gate.py` |
| Book to book | [13-BOOK-1-HANDOVER.md](13-BOOK-1-HANDOVER.md) | New |
| Release | [14-RELEASE-CHECKLIST.md](14-RELEASE-CHECKLIST.md) | New |
| Decisions | [../DECISIONS.md](../DECISIONS.md) | Existing. Every settled choice, with who made it |

### When sources disagree

1. Umair's own words, in DECISIONS.md, 01-STYLE-GUIDE.md and 02-STORY-BOOK.md.
2. The files in this folder and 04-CHARACTERS.md.
3. The continuity file for the arc.
4. The current chapter text, as evidence of what a reader has been told.
5. Outlines and proposals.

If a chapter contradicts 1 or 2, log a finding. Don't quietly change the rule to match the draft.

### What kind of fact is it?

Two files can agree and both be guesses. So a fact in these files is one of four kinds, and only the first is out of reach.

| Kind | What it is | Where it stands | Who can change it |
|---|---|---|---|
| **A. Umair's** | He said it, or said yes to it | "Settled" in DECISIONS.md, 01-STYLE-GUIDE.md, 02-STORY-BOOK.md, Rusk's part of 04-CHARACTERS.md | Only Umair |
| **B. Decided** | A writer chose it because he left it to us | "Decided by Claude" in DECISIONS.md | A writer, with a new dated entry and a reason |
| **C. On the page** | A passed or locked chapter says it. The chapter number stands beside it | The studio files and the continuity files | A new version of that chapter, and then the file |
| **D. Planned** | An outline, a "plan" column or anything about Arc 4 and later | 05-STORY-STRUCTURE.md, the outlines, rows marked Open | Anyone. It isn't true until it is on a page |

A beats B, B beats C, C beats D. **A line with no chapter number and no entry in DECISIONS.md is kind D**, however sure it sounds. When kind C goes against kind B, that is a finding.

## 2. What depends on what

A change in the left column means that somebody has to look at the right column before the change is closed.

| If this changes | Check these |
|---|---|
| Foundation and audience | Arcs, style, release |
| World mechanics | Every power scene, the power ledger, antagonists, time and travel |
| Time, travel, money | Living state, antagonist timeline, any chapter with a journey |
| Cast profiles | Relationships, dialogue in later chapters, development ledger |
| Relationships | Who would help, lie or leave in the next arc. Leverage in 04 |
| Antagonists and factions | Arc outline, revelation matrix, living state |
| Revelation matrix | Who may say what in every later chapter. The 204, the living state |
| The 204 | Relationships, the count in 05-STORY-STRUCTURE.md, the arc outline |
| Motifs | Chapter beat sheets only |
| A chapter | Living state, the 204, power ledger, revelation matrix, motifs, development ledger, register |

```
Foundation -> World mechanics -> Macro plot <-> Antagonists
                    |                 |              |
                    v                 v              v
                Cast profiles -> Relationships -> Revelation matrix
                    |                 |              |
                    +--------> Chapter beat sheet <--+-- Motifs, Style contract
                                      |
                                      v
                                   Chapter
                                      |
                                      v
     Living state, the 204, development, power, revelations, register
                                      |
                                      v
                          the next chapter's beat sheet
```

## 3. Who does what

The agents and skills are the ones in Umair's Novel Writing Studio v2. Paths below are inside the studio.

| Step | Agent | Skills to load | Reads | Writes |
|---|---|---|---|---|
| Arc plan | 04 plot and revelation planner | causality and reversal mapper, revelation and irony matrix, offscreen opposition engine | 00 to 05, living state, handover | Arc outline, new rows in 05 |
| Beat sheet | 05 scene choreographer | scene blocking and beat builder, time compression, chapter hook optimizer, relationship leverage mapper | Arc outline, slices of 01 to 10, previous ending | Beat sheet |
| Draft | 06 chapter writer | subtext and oblique dialogue, POV and narrative distance guard, emotional stacking show engine, motif weaver, prose style linter | Beat sheet, contract, living state, profiles of who is in the scene | Draft |
| Review A | 08 continuity and logic auditor | hard rules stress tester, revelation and irony matrix, POV guard | Draft, beat sheet, 01, 01B, 05, living state, the 204 | Findings |
| Review B | 09 developmental and pacing editor | premise and stakes tester, developmental cut auditor, chapter hook optimizer | Draft, arc outline, 00, 06 | Findings, five at most |
| Review C | 10 adversarial reader | info dump detector, chapter hook optimizer | Draft, earlier chapters, the reader promise in 00. **Nothing else** | Findings |
| Review D | Character audit | character personality and development audit | Draft, 02, 03, 10, the type library | Findings |
| Edit | 11 line editor | prose style linter, subtext, show engine, info dump detector | Draft, confirmed findings, 02, contract | Candidate revision |
| Check of the fix | 08 plus whoever raised it | the skill that found it | **The revised text itself**, and the finding | Verified or sent back |
| State update | 07 memory and story book manager | story book diff extractor | A chapter that has passed | Every row in section 2 marked "A chapter" |

### Keeping the reviewers honest

- The cold reader never sees an outline, a beat sheet, the revelation matrix or the arc plan. If they have, it isn't a cold read, and the report has to say so.
- The four reviewers work separately. Nobody sees another review before their own is written.
- The continuity auditor gets the authoritative files, never a summary of them.
- The character auditor gets the baselines and the scenes that person is in.
- The line editor doesn't change a plot fact, a name, a number, a date or an order of events. If a sentence can't be fixed without that, it goes back as a finding.
- The person who fixes something never closes it. That goes for the smallest fix too, down to one comma.
- **After any edit, somebody else reads the chapter again**, whole, and not only the changed line. In the third run that second read caught an offer to leave a ship made after the ship had sailed, and two stray quote marks. The writer had checked both.
- One Claude doing all the passes in turn is allowed. It has to be called that, and it can't claim a cold read.

### When two reviewers disagree

Canon and the contract come first, then what a reader can see on the page, then the arc's purpose. If it is still open, it goes in DECISIONS.md with a reason. Umair has left story choices to the writers, so only a change to his own words goes to him.

### Two checks that never stand in for each other

| | Mechanical check | A reader's pass |
|---|---|---|
| Asks | Does the file obey the rules a script can count? | Is it right, and is it good? |
| Done by | `tools/check_book.py` | A reader who didn't write it, in a session of their own. So far always an AI |
| Proof | It prints "0 problems" | A row in [signoffs.json](signoffs.json) with the SHA-256 of the exact file, the reader, the verdict and what is still open, and the reader's own report in `reader-reports/`, which has to say the same |
| Gives a chapter | Step 1 of 4 | Step 2 of 4, if nothing serious is unsettled |

### Four steps, and none stands in for another

| | Step | Evidence | Book 1 |
|---|---|---|---|
| 1 | Mechanical pass | `check_book.py` finds nothing | Yes |
| 2 | AI editorial pass | A sign-off for the exact file by an AI that didn't write it, the reader's own report that says the same, and no serious finding unsettled that touches the chapter, its arc or the book | **No chapter.** The register holds all of them |
| 3 | Outside acceptance | A row under "outside" in signoffs.json: a person, or an AI that isn't part of the writing, with a hash for each chapter | None |
| 4 | Author's approval | A row under "author": Umair's words, with a hash for each chapter | None |

**Independence is unverified.** The sign-offs name readers who are said to be Claude sessions of their own. No session IDs were kept, and none have been made up. The gate wants a reader's number and that same reader's report, and it prints that it can't prove the rest. From number 34 on, a report has to name the hash of each file, or it doesn't count. The reader writes it, with the session's ID where there is one. The gate also stops at any record that it can't read:

- `reader-N.json` has a row for each chapter: chapter, sha256, verdict (pass or hold) and open. The .md beside it is for people, and a hold that is only there stops the gate.
- A ruling on a finding is a table row in the .md, `| NWW-XXX-000 | FIXED | why |`, with GONE, FIXED, PARTLY, NOT FIXED or STILL THERE. The newest report that names the ID has the last word. The gate doesn't read running text.

**What the gate can't catch:** a record that lies. The name of an outside reader proves nothing by itself, so the row has to say where the yes came from. Nineteen old findings were settled by readers who used their own labels and not our IDs. The script lists them and lets nothing join that list, and the quotes were matched by the writing session. It also can't catch somebody who changes a chapter and then types the new hash into every record. The older reports hold no hashes. Only the history in git shows it, so compare `protected.sha256` with the last commit before you trust it.

### The scripts

Each has a `--selftest`.

| Script | Does | Writes |
|---|---|---|
| `check_book.py` | Files: Chapters 1 to 100 are there, the names are well formed, nothing is locked twice, every protected file has its old hash. Text: length, paragraphs, dashes, quote marks, animals that don't exist here, old mistakes that come back | Nothing |
| `check_style.py` | Counts seven habits, such as feelings named in the narration, "it wasn't X, it was Y" and endings on speech. **It only advises** | Nothing |
| `check_records.py` | These files: clue IDs, columns, references, clues that pay off before they are planted, dates, journeys, the sums of the 204, the register against its table, links | Nothing |
| `release_gate.py` | Says how far a range of chapters has got, and what stops it | `07-CHAPTERS/`, only with `--lock`, only a whole arc, and never over an existing file |
| `build_book.py` | Makes the registers and the reading copies, and compares the protected folders before and after | `READING-COPY/` and two registers |

**What no script here checks,** so a reader has to: strict point of view, whether the place is clear, flat or stiff speech, tidy summing up at the end of a scene, a hook that is only a trick, whether people sound different, and whether any of it is good.

## 4. Findings

Every finding has an ID and one entry in [findings.json](findings.json), with all of these: severity now and at first, lifecycle, scope (chapters, an arc, the book, the plan, the scripts or publishing), what it is, evidence, the fix, who ruled on it and the words in their report (rulings), what it depends on, every change of severity with a reason, and who accepted it.

`NWW-<type>-<number>`, where the type is CON (continuity), MEC (power or world rules), CHR (character), PAC (pacing), STY (contract), REV (who knows what), CLR (clear to a reader) or PKG (release).

| Lifecycle | What it means | Who can set it | Stops a chapter, if it is serious |
|---|---|---|---|
| detected | Somebody saw it, with a chapter and a quote or a number | Any reviewer | Yes |
| confirmed | A second look at the text agrees | Not the writer of the fix | Yes |
| fix proposed | New words exist, and they aren't in the book | The writer | Yes |
| partly fixed | Some of it is gone | Any reviewer | Yes |
| fixed | The new text or script is in place, and nobody else has looked | The writer | Yes |
| verified | A reader or an auditor with a report has looked at the new text. The old words are gone, the new ones are there, and nothing around them broke | That reader | No |
| closed | Verified, and every file in section 2 that depends on it is up to date | That reader | No |
| rejected | It isn't a problem, and the reason is there | A reader, for a serious one | No |
| accepted | A real weakness, left in | **A serious one only by Umair, in his own words** | Yes, unless he said so |

**Making a finding smaller** takes an independent reader, a reason and a line under "changes". Nobody does it to get past the gate.

"Fixed" in a report proves nothing. A finding is verified by a search or a quote from the new file.

**Severity.** *Blocker:* the reader would stop believing the story, or it breaks Umair's words. *Major:* a chapter or an arc is weaker for it. *Minor:* a careful reader would notice. *Opportunity:* nothing is wrong, and it could be better.

After two rounds on the same chapter, what is left is either accepted with a reason or the chapter goes back to its beat sheet. No third round of polishing.

## 5. The life of a chapter

| State | File | Who can change it |
|---|---|---|
| Working draft | `11-REVISION/CHAPTER-NNNN-draft-vK.md` | The writer, until it is saved to the repository. After that nobody |
| Proposed revision | `PROPOSED-REVISION/`, with the next version number | The writer. It isn't in the book until Umair says yes |
| AI pass | The current file, with step 2 above | Nobody. One changed letter ends it |
| Locked | A copy, byte for byte, in `07-CHAPTERS/` | Nobody. No script writes over it |
| **Lock on hold** | The same copy. Its text is the current one, and it no longer has an AI pass. **Four chapters of Arc 1 are here.** The other 26 have newer text, so their locked copies are out of date | Nobody |
| Accepted | Locked, with outside acceptance for that hash | Nobody |
| Published | Accepted, approved by Umair for that hash, with the date and the place it went up | Nobody. Mistakes become a note in the handover |

The highest version number is the current one. [12-MANUSCRIPT-REGISTER.md](12-MANUSCRIPT-REGISTER.md) says which that is, with a hash.

**What the AI pass and a lock take.** A chapter gets its AI pass from 1 and 3 here, and the reader who signs it answers for 4 and 5. A lock also takes 2 and 6:

1. `tools/check_book.py` passes: 2,000 to 2,500 words, no paragraph over 69 words, no em dashes, quotes balanced, none of the animals that don't exist here.
2. All four kinds of review have been done on the arc, in its current words, and the reports are in the folder.
3. `tools/release_gate.py` finds a sign-off for the exact file, by somebody who didn't write it, with no open blocker or major in the sign-off or in the problem log.
4. The place is clear in the first few lines of every scene.
5. Journeys fit 01B, power fits 01, and nobody says a thing they couldn't know from 05.
6. The state update is done.

**A chapter can be locked when** its whole arc is passed, the arc has been read through once in order by one reader, and Umair hasn't asked for a change. Only `release_gate.py --lock` makes the copy, for a whole arc, and it won't write over a different one. Umair publishes. Nobody else does.

**The three copies.** `11-REVISION/` holds every draft, and no script writes there. The three `ARC-0N-read-in-order.md` files in it are old and are left as they were. Read `READING-COPY/`. `07-CHAPTERS/` holds only what is locked. What has gone up on a site is recorded with its date and hash in the register, and until then there is no published version.

## 6. Exceptions to the contract (proposed, not in force)

The contract is Umair's and it holds. The review he sent says three of its rules can hurt a scene when they are followed every time. This is how an exception would work if he says yes. Until then there are none.

| Rule | What an exception could allow | Limit |
|---|---|---|
| Never name an emotion | One plain word where the body alone would mislead the reader about grief, shame or a mixed feeling | One a chapter, and never in place of showing it |
| Hard closing hook | A quiet last line after a chapter that has just paid off something large | One chapter in ten, and never two running |
| Paragraphs under 70 words | One longer paragraph for a place, or for a single unbroken action | One a chapter, up to 110 words |

Each one would need a line in the findings file: the chapter, the rule, the sentence, why the rule hurts here, and who agreed. No reason, no exception.

## 7. Moving files

Nothing moves now. If Umair ever wants the folder tidied, this is the order, one step to a commit:

1. The new files in this folder are used for one full arc.
2. 05-STORY-STRUCTURE.md keeps the arcs. Its rules of power and its clue table are cut down to a link.
3. 03-WORLD-AND-SETTING.md becomes a link page to 02-STORY-BOOK.md, 01 and 01B.
4. OPEN-QUESTIONS.md is merged into DECISIONS.md.
5. Links are checked. Nothing is deleted. Old files go to `10-ARCHIVE/`.

## 8. How honest the first run was

Book 1 went through this on 2026-12-30. One Claude did every pass in turn. About fifty chapters were read again in full, and all hundred were searched. The reader pass wasn't cold, because the same Claude wrote the outlines. The real test, a reader who has never seen the plan, hadn't happened then.

Chapters 1 to 30 had it later the same day: five separate Claude readers, fixes, and a sixth reader to check them. The scores and what is left are in [11-FINDINGS.md](11-FINDINGS.md), under "Second run". Chapters 31 to 100 hadn't had it then.

**Third run, the same evening.** Six more readers read Chapters 31 to 100, three for each arc. The writer fixed what held up. Then three new readers each read a whole arc again and tested the old findings one by one, and five more read every chapter that changed after that, until nothing had changed since its last reader. Two auditors read the whole book against these files.

**What that proves, and what it doesn't.** Every reader was Claude, in a session of its own. Most of those sessions showed some notes about the project, and the readers said so and set them aside. That is separate, and it isn't blind. It catches contradictions, dropped threads and dull stretches. It can't say whether a stranger on a phone would pay for Chapter 31. **No person has read Book 1 yet**, and the release checklist still asks for one.

**Fourth run, that night.** Two readers read Chapters 1 to 30 cold, in the locked text. One went through everything the writer had ever ruled on alone, and found a false one. Ninety chapters were corrected and read, and then moved to a proposal when Umair asked for the drafts to stay as they were. An auditor tried to fool the scripts, and managed it four times before they were rebuilt. **The next step that means anything is somebody outside.**

**Fifth run, the day after.** Umair said to put the 90 corrected chapters in. Two new readers read the result, one of them all of Arc 1. Ten of the eleven serious findings are gone or small now. The last one was his to decide, and he kept it.
