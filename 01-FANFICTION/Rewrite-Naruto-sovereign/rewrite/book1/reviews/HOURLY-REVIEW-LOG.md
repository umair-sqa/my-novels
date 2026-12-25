# Hourly review log: Uchiha Sovereign

This file says where the work is. Read it first, and add to it last. The task checks every hour whether the next job is free.

**Next job: 2**

## Jobs (plan set by Umair, December 25, 2026)

| Job | Pass | Chapters | Status | Last update (UTC) | Next chapter |
|---|---|---|---|---|---|
| 1 | First review and fix | 401 to 500 | done | 2026-12-25 10:43 | finished |
| 2 | First review and fix | 501 to 598 | working | 2026-12-25 11:36 | all chapters fixed; report and ledgers next |
| 3 | Second pass | 110 to 231 | not started | | 110 |
| 4 | Second pass | 232 to 353 | not started | | 232 |
| 5 | Second pass | 354 to 475 | not started | | 354 |
| 6 | Second pass | 476 to 598 | not started | | 476 |

## Rules for a run

- One run does one job. While it works, it updates its row and pushes at least every ten chapters.
- If a job says `working` and its last update is less than 2 hours old, another run stops without changing anything.
- If the last update is older than 2 hours, that run was cut off. The next run carries on from "Next chapter".
- "Next chapter" moves forward only after those fixes are pushed.

## Waiting for Umair (do not do these)

- 388 told by Naruto, and 390 told by Sasuke.
- Homura meeting Hotaru, in 254 or 256.

## Handed from job 1 to job 2

Details are in section 6 of CH401-500-REVIEW-REPORT-v0.1.md.

- Gai died in 430 and stays dead (D-103). He is alive again in 540 and 573, with single lines in 582 and 593. Use Kakashi.
- Cedarfall is 211 settlers and 13 rescuers, 224 in all (D-104). Fix 571, 574, 575, 576, 578, 581 and 598.
- Check Kazue in 571, and her nephew's name and age in 574 to 576.
- Check the names Daigo (536, 541) and Iori (519 to 521), and Suzu's hair in 501.

## Runs

| Batch | Started (UTC) | Status | Problems found | Chapters changed | Commit | Left open |
|---|---|---|---|---|---|---|
| 301 to 400 | 2026-12-24 | done by hand | see the report | 71 | d78e7d3 | the two items above |
| 401 to 500 | 2026-12-25 10:11 | done | see the report | 83 | 82a50d4, dfed428, b7c0004 | the job 2 list above |
