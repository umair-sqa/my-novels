# Release Checklist

Umair publishes. Nobody else does. This is what has to be true before he presses the button.

## The book

- [ ] Every chapter in the batch is **locked** in [the register](12-MANUSCRIPT-REGISTER.md), and its hash matches the file in `07-CHAPTERS/`.
- [ ] `tools/check_book.py` passes with no problems. That is the mechanical half, and it covers a small part of the contract.
- [ ] `tools/release_gate.py 1-30 --publish` says READY TO PUBLISH. That takes an AI pass, a lock, outside acceptance and Umair's approval, for the same exact files. Today it says HOLD FOR PUBLICATION.
- [ ] No open blocker or major in [the findings register](11-FINDINGS-REGISTER.md) for these chapters. The gate checks that as well.
- [ ] A person, and not Claude, who has never seen the plan has read the first ten chapters at least and said where they would have stopped. Then there is a row for them under "outside" in [signoffs.json](signoffs.json).
- [ ] Chapter numbers and titles run in order, with no two the same.
- [ ] No notes, IDs, file names or comments are left in the text.
- [ ] Italics, scene breaks and the rhyme in Chapter 10 look right on a phone, in the site's own preview.

## The page

- [ ] Title: *New Wolf World: The Packless Wolf*. It can't easily be changed later, so check it once more.
- [ ] The first two lines of the synopsis say that he is a man, that he has the lowest rank, and that people were stolen from him. They don't say romance.
- [ ] Category: fantasy, male lead. Tags: progression, found family, underdog, shapeshifter, war. Never: mate, luna, rejected.
- [ ] Cover: a lean man or a grey-brown wolf on a snow road, with a notched left ear. No couple. Readable as a thumbnail.
- [ ] Content notes: children in danger, people sold, death in battle. No sexual content.
- [ ] The site's own rules on writing made with AI have been read that week, and the form is filled in truthfully. **That is Umair's to decide.**

## The schedule

- [ ] At least thirty locked chapters in hand on the first day.
- [ ] One chapter a day, or whatever Umair can keep up. Never stop inside Birk Dale (58 to 64) or Oath Day (90 to 96).
- [ ] The first arc goes up quickly, because the climb starts at 29.
- [ ] A line at the end of 30, 65 and 100 says what comes next.

## Afterwards

- [ ] The date, the site and the hash are in the register, and the state is Published.
- [ ] After a hundred readers, look at where they stop. Check 5, 10, 30, 45 to 50 and 73 to 82 first.
- [ ] A reader's comment is a finding at the state "Detected". It isn't an order.
- [ ] A mistake in a published chapter goes in the handover file, and gets fixed in the locked copy only if Umair says so.
