
# Canon check: Arc outline v1, Ch11–28 (`/workspace/shadow_rewrite/arc/arc_ch11-28_v1.md`)
Checked 23 Oct 2026 (PKT). This is a check only: no canon or source file was edited and nothing was marked canon.

**Integrity:** sha256 `7278560c31c99765b88684f9aba26984d25f7f1671372de970f87f8187e6a0bd`. Starts with `7278560c` and ends with `a0bd`. ✅

**Checked against:**
- world_bible.md, rules_sheet.md and open_questions.md, at CHANGELOG v1.5.
- The story book's arc outline, `M:outlines/arc_01.md`, cited `A1:L`. It's the only arc outline, and it covers Ch1–12.
- `/workspace/shadow_bible/story_bible/rules.md`, cited `BR:L`.
- Approved Ch1–8 (`apr chN:L`).

**Labels:**
- **CANON** = stated in the story book or the approved chapters.
- **PROPOSAL** = the outline's own invention.
- **PENDING UMAIR** = waits on Umair's decision.

**Severity:** MUST, SHOULD or NOTE.

## Verdict
- **Ch11–12: FAIL.** The structure follows arc_01. But there are four must-fix issues (M-1 to M-4): wrong source citation, missing U-list items, a Ch10 draft dependency, and pinning/exposure.
- **Ch13–28:** acceptable as proposals once M-5 to M-6 and the should-fix items are addressed.

## 0. Source caveat (NOTE)
The box copy `/workspace/shadow_bible/story_bible/` is **older than the Mac story book**.
- `BR` sha is `bf5f574e…`; the Mac `rules.md` is `0a4dbbc3…`.
- BR has no v1.2 rank line. On the Mac, M:rules.md:13 reads "Known ranks on page: Zhao Ren is **Thread**. The **Second Yard** is the Bottom Courtyard yard that drills closest to promotion."
- The box `zhao_ren.md:8` is also the pre-v1.2 text.

Where the two differ, the Mac (v1.2+) wins. BR line numbers below are the box file's.

## 1. Ch11–12 against arc_01 (story book)
| # | Item | Label | Finding | Sev |
|---|---|---|---|---|
| 1 | Ch11 purpose: "Preparation + bargain attempt with shadow / First true technique seed / Setup climax control" (A1:38) | CANON | Ch11 has a bargain attempt plus a technique seed (outline :47–53). ✅ Follows it. | — |
| 2 | Ch12 purpose: "Climax choice; controlled technique; uneasy equilibrium / Arc exit state / Local win; Arc 2 debt opened" (A1:39). Climax step: "deliberately uses (and pays for) first controlled technique to stop a worse outcome" (A1:20). | CANON | Ch12 (:55–60) matches. ✅ | — |
| 3 | Exit state: "Shadow partially bargained with; … person of interest but not executed; one technique usable with clear cost; Arc 2 problem: the path wants a larger 'weight'" (A1:11) | CANON | All four exit-state points are present (:58). ✅ The verdict wording is still U-6. | — |
| 4 | Technique "short duration, heavy host cost" (A1:70); "No free power without residue/cost" (A1:76) | CANON | Short count; fog plus nosebleed (BR:62 canon cost); residue read. ✅ | — |
| 5 | Sources line :6, "Approved Ch1–8 (v8c)" | — | **v8c is not the approved text.** This is the X-8 error again. Cite `/workspace/shadow_rewrite/approved/` as apr chN:L. | **MUST (M-1)** |
| 6 | Ch11 depends on Ch10 outcomes beyond U-1 (see §3) | PENDING UMAIR | The burned hand at drill needs **P-3**. "Zhao, hoarse" needs **P-9**. The bargain term "he goes to the boundary when hungry" needs **P-1** (test vs commitment) and **DU-6**. Zhao's account of the night needs **P-8**, which was refuted as written (ch10_plan_check v2 re-check). None of these is on the U-list. | **MUST (M-2)** |
| 7 | Ch11 scheme: the "off-book oil jar" (:41, :49) | PENDING UMAIR | This exists only in **unapproved** Ch10 drafts (`ch_0010_v1_NOTES.md:23`, `ch_0010_v2_NOTES.md:23`). It isn't in Ch10 plan v2, where the warden makes him fill the lamp at the office reservoir. It is "non-blocking" yet drives Ch11's main scheme. It needs a U-item: Ch10 draft approval and the source of the refill. | **MUST (M-3)** |
| 8 | Ch12: the shadow moves "in front of Yun He's lantern", in public, with the whole Bottom Courtyard watching (:56–57) | PROPOSAL vs CANON | Strong light suppresses motion (BR:20, "strong light suppresses motion"). A seal-lantern flare "pins all shadows ~3 count" (BR:66). A shadow moving where it chooses under a lit seal lantern contradicts this unless the lantern is unflared and out of range ("Requires proximity", BR:39) and the act is in real shade. A public, seen act also clashes with A1:8 ("need to remain invisible"), with "Sect justice cares about pattern + residue + witnesses" (BR:45–46), and with the exit-state requirement that he isn't executed (A1:11). Fix: the act must stay deniable. The courtyard sees Zhao stopped, not what stopped him; the lantern is at range and unflared. | **MUST (M-4)** |
| 9 | Ch12's default target is Mei again (:57) | PROPOSAL | This repeats Ch10's "Mei endangered" beat. A1:45 says "Mei Quan matters as a person, not a prop". Give her agency in the climax: for example, her records or her lantern decide something. | SHOULD (S-1) |
| 10 | Ch11 bargain under full sun; "release it a hand's width" | PROPOSAL | Uses canon tools only: restraint (BR:25) and satiation (BR:26). The technique itself is U-4. ✅ | — |
| 11 | Ch11 ending: the doubter walks to the warden's office with the warped door | PROPOSAL | Consistent with T-14 and with apr ch7:144 (Yun He uses that office). ✅ | — |
| 12 | Ch12 seal test "at dusk" | PROPOSAL | OK. "less effective in absolute dark without preparation" (BR:40) doesn't apply at dusk. ✅ | — |
| 13 | U-2 row conflates BQ-4 | — | BQ-4 is "**Can Shen Li read?**" (ch9_plan_check:103), not the naming of the path. The row should list BQ-4 on its own. | SHOULD (S-2) |

## 2. Ch13–28 (all PROPOSAL)
| Ch | Item | Label | Finding | Sev |
|---|---|---|---|---|
| 13 | He reads the elder's case labels | PENDING UMAIR | Depends on **BQ-4 (literacy)**, which is unresolved and mislabeled in U-2. | **MUST (M-5)** |
| 13 | "border-purge residue files" | CANON | "Already reviewing border-purge residue files" (M:elder_yun_he.md:51). ✅ | — |
| 13 | The files name his village's district | PROPOSAL | A T-03 reveal at Ch13, ahead of U-12's Ch18. Add it to U-12 or create a new U-item. | SHOULD (S-3) |
| 14 | Mei loses her stores desk | PROPOSAL | A major status change for a lead ally. It cuts her canon record access ("Returned-supply tallies cross my desk", apr ch6:104). It also conflicts with Ch19, which still uses "the stores desk chest". Not on the U-list. | SHOULD (S-4) |
| 14 | The sleeve strip is gone from the rag basket | PENDING UMAIR | T-09 payoff is TBD (M:open_threads.md). U-18 is listed. ✅ | — |
| 15 | Torch-lit west wall; dark gaps | PENDING UMAIR | Relies on **R9** (U-11 listed ✅). CANON anchors: firelight doesn't make it flicker (BR:28); it runs in dark gaps up to ~20 paces; strong lantern light snaps it back (BR:62); the west-wall second watch and torch brackets (apr ch5:4, 32). | NOTE |
| 15 | The doubter as a witness on night watch | PROPOSAL | Second Yard west-wall watch is canon (apr ch5:32, 178), but the doubter's yard is unstated. | NOTE |
| 16 | Spark "holds … or collapses forever" | PENDING UMAIR | U-14 and BQ-1 are listed. ✅ "Collapses forever" is a new rule; keep it inside U-14. | NOTE |
| 17 | "The hunger now returns faster than a day" | PROPOSAL (invented rule) | BR:63 says hunger "returns within about a day". The acceleration isn't in the rules sheet and isn't on the U-list. | **MUST (M-6)** |
| 17 | "Mei's labor scraps (canon Ch3)" | CANON | ✅ Correct. M:mei_quan.md:54 reads "issued daylight labor scrap toward boundary hours"; also M:shen_li.md:55. *(Correction made during the Ch11 check: an earlier version of this row said it was miscited.)* | — |
| 17 | Zhao's cousin, inner court | CANON | "a cousin in an inner courtyard" (M:zhao_ren.md:8). His visit is a PROPOSAL. ✅ | — |
| 18 | Gate mark vs fragment; purge link | PENDING UMAIR | U-12 is listed. ✅ But "the purge used the same lantern craft" is an extra reveal not in U-12's text. Add it. | SHOULD (S-6) |
| 19 | "oil and torch counts too large for a cleansing" | PENDING UMAIR | Depends on **BQ-2 / DU-5** (what the purge tally lists). Not on the U-list. CANON anchor: "Returned-supply tallies…" (apr ch6:104); purge "wagons, oil, men with clean lists". | SHOULD (S-7) |
| 20 | First death | PENDING UMAIR | U-13 is listed. ✅ "Deaths escalate" is canon (BR:32; BR:58). | — |
| 21 | Zhao stages an "accident" | CANON skill | "staging 'accidents'" (M:zhao_ren.md:20). Lu Pan is U-8. ✅ | — |
| 21 | Shadow says "*Advance.*"; it "has decided he's too slow" | PROPOSAL | Within the voice rule (R3). Giving the shadow strategic judgment is new characterisation. | NOTE |
| 22 | Accepting the false warmth | PENDING UMAIR | "accepting creates a debt (unexplored)" (BR:24). U-15 is listed. ✅ | — |
| 23 | Seal branding ordered | CANON | "Hard: seal branding, imprisonment, purge execution" (BR:58). Escape and Mei being implicated are PROPOSAL. Yun He's motive is U-6. ✅ | — |
| 24 | "The inner outline acts alone in daylight shade" | PROPOSAL (invented rule) | Canon only allows the inner outline to *orient* under steady lamplight (BR:67). Independent action by one outline is a new mechanic. Lifting the daylight limit is "confirm whether it lifts in Arc 2" (A1:74, "No daylight full possession in Arc 1"). **Neither is on the U-list.** | **MUST (M-7)** |
| 25 | A severed cultivation | PENDING UMAIR | "continuity / completion of a severed cultivation" (M:the_shadow.md:13). U-16 is listed. ✅ "Its prior host died in the purge" is an extra reveal not in U-16. | SHOULD (S-8) |
| 26 | Mei clears him of the Ch20 death; the culprit is "up-courtyard" | PENDING UMAIR | This presumes U-13's answer is "the shadow is not responsible". Make Ch26 depend on U-13 explicitly. Mei never fabricates (mei_quan.md). ✅ | SHOULD (S-9) |
| 27 | Shadow used as an instrument with a chosen target; lasting cost | PROPOSAL | Consistent with Weight (BR:31–32) and with "decisive cuts" (BR:16), if residue is paid. Check it against Ch28's "a death he chooses … refuses": if the Ch27 target dies, Ch28's refusal contradicts it. Define Ch27 as non-lethal, or reword Ch28. | SHOULD (S-10) |
| 28 | Yun He as an uneasy ally | PROPOSAL | Cites a yun_he.md "growth" line that I didn't verify. Cite the line. | NOTE |
| all | R13 (U-3), R21 (U-5), R25/R34 (U-17), ledger (U-10) | PENDING UMAIR | Listed. ✅ The guardrails (:86–92) keep on-page timekeeping and steady-light pinning. ✅ | — |

## 3. Decisions missing from the U-list
1. **Ch10 P-1** (test vs commitment). Ch11 bargain terms.
2. **Ch10 P-3** (burn). Ch11 hook.
3. **Ch10 P-8** (why Zhao was out; refuted as written). Ch11 ending.
4. **Ch10 P-9** (marks on Zhao, hoarse). Ch11 ending.
5. **Ch10 P-5 and P-7** (summons, shover). Ch11–12, if referenced.
6. **Ch10 draft approval and the oil-jar provenance**. Ch11 scheme.
7. **BQ-4, literacy**, listed on its own. Ch13.
8. **BQ-2 / DU-5, the tally contents**. Ch19.
9. **DU-1** (inner outline faces south). DU-4 (tally access) needs no listing; it is already canon via OQ-14.
10. **Mei loses her stores desk**. Ch14.
11. **Hunger acceleration**. Ch17.
12. **Inner outline acting alone, and lifting the daylight limit in Arc 2**. Ch24.
13. **Extra reveals:** the district named (Ch13); the same lantern craft (Ch18); the prior host died in the purge (Ch25).

## 4. Ranked list
- **MUST:**
  - M-1: v8c is cited as approved.
  - M-2: Ch10 P-1, P-3, P-8 and P-9 are missing from U-1.
  - M-3: the oil-jar dependency on an unapproved draft.
  - M-4: Ch12 shadow motion under the seal lantern, and public exposure.
  - M-5: Ch13 literacy (BQ-4).
  - M-6: Ch17 invented hunger acceleration.
  - M-7: Ch24 invented independent inner outline and the daylight lift.
- **SHOULD:**
  - S-1: Mei as a prop in Ch12.
  - S-2: BQ-4 mislabeled.
  - S-3: early district reveal.
  - S-4: desk loss, and the Ch19 conflict.
  - S-5: withdrawn; it's canon.
  - S-6: lantern-craft reveal.
  - S-7: tally contents.
  - S-8: prior-host reveal.
  - S-9: Ch26 depends on U-13.
  - S-10: Ch27/Ch28 consistency.
- **NOTE:**
  - The box story-book copy is stale.
  - Ch15 R9 and the doubter's yard.
  - Ch16 "forever".
  - Ch21 shadow judgment.
  - Ch28 citation.

---

## v2 re-check: arc_ch11-28_v2.md (23 Oct 2026, PKT)
**sha256:** 65a988978614e57a…05da26a465. Matches 65a98897…a465. ✔
**Verdict: FAIL on labels only.** Every M-item is fixed. Two cheap fixes are left: R-1 and R-2.

### M-items
| Item | Status | Evidence |
|---|---|---|
| M-1 v8c cited as approved | FIXED | v2:6; changelog :112. No v8c cite left |
| M-2 P-1/3/8/9 missing | FIXED | U-1a–e (v2:24–28) |
| M-3 jar depends on unapproved Ch10 | FIXED | U-0 blocks Ch11 (v2:22) |
| M-4 Ch12 public move under the lantern | FIXED | v2:70–72: lantern at range and unflared, real shade, reads as a fumble; residue read at close range afterwards (BR:39–40, 45–47) |
| M-5 Ch13 literacy | FIXED | U-2a (v2:30); Ch13 fallback (v2:86) |
| M-6 hunger faster than a day | FIXED | Cut and retired (v2:54, 90) |
| M-7 Ch24 outline acts / daylight | FIXED | Orientation only (BR:67), no daylight possession; U-20 (v2:52, 97) |

### U-list additions
All present: U-0 :22, U-1a–e :24–28, U-2a/b/c :30–32, U-12a :43, U-16a :48, U-19 :51, U-20 :52. Types and earliest blocked chapters are sensible.
- **R-1 (must-fix, labels):** the literal label "PENDING UMAIR" appears **0 times** in v2. The table is headed "BLOCKING DECISIONS (Umair)", and U-19/U-20 carry a "v2 default". Each of U-0…U-20 needs a status column reading PENDING UMAIR. Defaults should be marked PROPOSAL (fallback), never CANON.

### New findings
- **R-2 (should-fix, consistency):** the Ch11 row (v2:61) says "the jar is gone before the barracks search". Ch11 plan v2 B2–B4 has the jar on his body through the search and returned at the hatch afterwards. Align the arc row with the plan.
- **R-3 (note):** Ch10 is now at v2c (56a862f2). In v2c, Zhao's flight and the doubter's look sit inside the recovered lost minute (v2c:165). The arc's Ch11 dependencies still hold.
- No new invented rules found in the changed rows (Ch12, 13, 14, 17, 19, 24, 26, 27).


<!-- END SOURCE: worldbuilding/shadow/arc_ch11-28_check.md -->


---
