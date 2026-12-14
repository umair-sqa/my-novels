
# Ch19 plan v1 check: "Purge Tallies"
- Checked 31 Oct 2026, about 9:50 PM PKT. This is a check only: no canon or source edited, and nothing marked CANON.
- **Plan sha256** f4c8cac2dedd5b889df6400649e0fffee593410fa8df1d2aa4262941cf669a46 matches the expected hash ✅.
- **Baseline: Ch18 v2b** 3ba375c3a359b5bb624237c88fe413c504d8a9f75cc4f9db47c9a8b17f9c159d matches ch18/SHA256SUMS ✅. It ends at v2b:263, and the plan's pickup matches.
- **Mac v1.2 not reached** (not attempted, to save usage). Box copies were used. One item to re-check on the Mac: M:mei_quan.md §Purge supply records.

## Ch18 conditions carried through
- **D-1 ✅** Ch18 v2b:111: "one sheet with the junior's inkstone sitting across its top edge", so the heading is covered.
- **D-2 ✅** The same line is a single plain sighting in the B3 setup. It pays off at v2b:263.

## VERDICT: FAIL (3 must-fix items, all quick)

### Must-fix
**F-1. The U-2c columns go beyond Ch6.**
- CANON apr ch6:104 lists only:
  - (a) the count is done twice, by the quartermaster and "whoever he can make do it for him";
  - (b) "how much oil went out";
  - (c) "how many torches";
  - (d) "how many wagons came back, and how much lighter".
- Plan B3 has "oil out, oil back, wagons out, wagons back". "Oil back" and "wagons out" are not in Ch6. They come from Ch9 v2b:176 (draft: "oil and torches issued and returned, wagons out and back"), which is cited as if it were ch6.
- Fix, either:
  - limit the columns to the four ch6:104 items, with the torch column as "the next column"; or
  - label the extra columns "draft Ch9 v2b:176, unapproved" under U-2c, PENDING UMAIR.
- Also: Ch9 v2b:178 already has Mei work out the oil out/back difference, so B3's "one line on the volume" must not re-derive it.

**F-2. The gray case "first time it left the elder's arm" is false.**
- Ch18 v2b:111 has it on the floor "by the elder's foot", and v2b:255 has it by the table leg.
- B6 says "first time Shen Li has seen it leave the elder's arm since he took it back (Ch13 v2b:247)". Ch13 v2b:247 only says the elder will carry it himself.
- Fix: "the first time Shen Li had seen anyone but the elder hold it".

**F-3. Mei's "two-year-old wish" is mis-cited.**
- §3/B2 cite Ch9 v2b:186 for her never having set the two counts against each other in two years. Line 186 only says "Somebody counted this oil twice… nobody ever asked a question with it."
- Her tenure ("years before it was mine", apr ch6:104) isn't fixed at two years.
- Fix: label the wish PROPOSAL and drop the "two years" figure, or tie it to Ch9's line without the number.

## Question (1): U-2c, what Ch6 says the purge tallies record (line by line)
- **apr ch6:100 (CANON):** "I've read the supply records from the purge. Not the reports. The supply records."
- **apr ch6:104 (CANON):**
  - "Returned-supply tallies cross my desk."
  - Everything out and back "gets counted twice, once by the quartermaster and once by whoever he can make do it for him."
  - "The purge wagons came back through this courtyard. Through my desk, years before it was mine; the old tallies are still in the chest."
  - Contents: "How much oil went out. How many torches. How many wagons came back, and how much lighter."
- **apr ch6:106 (CANON):** "she'd gone to an old chest and counted the oil that burned it."
- **apr ch6:222 (CANON):** "the chest of old tallies stood against the wall with its lid shut", at the rota desk under the storehouse overhang.
- **Also:** world_bible:179, 213, and open_questions.md:43 OQ-14 (CANON, Umair v1.2): she sees the records via the returned-supply tallies at her desk.
- **Verdict:**
  - The two-count cross-check is lawful: the second count is CANON ch6:104.
  - "The counts agree" (P-19b) adds no column content. It's a PROPOSAL inside the fallback ✅.
  - The column list fails (F-1).
  - Note: the arc row (arc_ch11-28_v2b.md:94) plans a cross-check "against the case files", with success meaning "the counts don't fit a cleansing". The plan checks count against count instead, and the agreeing result doesn't produce that "success". This deviates from the arc. It's acceptable as PROPOSAL, but log it with P-19b.

## Question (2): P-19a, the elder takes the chest
- **Is it a direction change that needs Umair? Yes, PENDING UMAIR.**
  - It ends a CANON access route (world_bible:179, 213; OQ-14) for the rest of Arc 1.
  - The arc row does plan it ("The tallies are requisitioned from the stores desk chest", arc:94), but the arc is an unapproved plan. The Editor or a plan agreeing is not Umair's approval.
- **Does it conflict with canon? No.**
  - Past canon only places the chest at her desk (apr ch6:104, 222).
  - It's an in-world power: confiscated notes are a canon soft consequence (world_bible:107).
  - It's the canon pressure point "Her logs could be seized" (mei_quan.md:31).
  - The elder seizing physically by his own hands needs no outside authority, which keeps P-18c clean ✅.
- **Does it conflict with later planned payoffs? None outright.**
  - Ch23 (arc:98, "Mei is implicated") and Ch26 (arc:101, Mei builds a true record) need her *current* books, which stay (U-19 default) ✅.
  - Ch27/28 (arc:102–103): the chest in Yun He's hands can feed "evidence complicates guilt". That's a plus.
  - **Risk:** if Ch20–28 drafts expect Mei to re-read the purge tallies, that now needs the elder. Flag it in the arc tracker.
- **The fallback in the plan (seal across the hasp, chest left in place) is sound** and keeps access ambiguous.

## Other findings
- **N-1 (PENDING UMAIR, U-2a):** in B5 Mei tells the elder "He can't read the headings". That puts Shen Li's illiteracy in front of the elder for the first time. It's a new reveal and a lever. Either log it under U-2a or cut the line. Her full truthful answer still stands without it.
- **N-2:** hunger timing ✅.
  - The calm from Ch18 at midday (v2b:229) has the lean back by late morning the next day, which is within ~1 day (#15, rules_sheet:20 CANON).
  - There's no calming scene and no nearness calming ✅.
- **N-3:** the burn stays on the right hand; the chest is dragged by Mei and his left hand ✅. No torches; the seal lantern is never opened ✅. Old Bao and the struck-scrap hand are kept apart (world_bible:206) ✅.
- **N-4:** the count is staged in full sun, so no motion in shade arises ✅.
- **N-5:** "Grey" vs "gray" is a lint conflict with draft Ch13 v2b:247 ("grey case"). The plan's "gray" rule is fine. Just note the earlier drafts need the same pass.
- **Holds:**
  - **U-12 held ✅:** the case is shut and the bundle sits on the lid with nothing matched.
  - **P-18a, P-18b and P-18c kept pending ✅:**
    - P-18a: token kept, fragment in the dirt.
    - P-18b: Shen Li's perception only.
    - P-18c: the sheet goes in the sleeve unread, and the second counter's hand isn't compared with it.
  - U-6, U-8, U-11, U-14=B, U-15, U-19 are all on their defaults ✅.
- **Ending:** an outward action, varied from Ch17 and Ch18 ✅.

## New PENDING UMAIR items
- **P-19a:** the chest leaves the stores desk, ending Mei's canon access route.
- **P-19b:** what the cross-check finds (default: agree), plus the deviation from the arc's "against the case files" and "don't fit a cleansing" success.
- **P-19c:** the junior holds the gray case.
- **P-19d (new):** Mei reveals Shen Li's illiteracy to the elder (U-2a), unless the line is cut.
- **P-19e (new, if F-1 is fixed by labelling rather than cutting):** whether Ch9 v2b's extra columns (oil returned, wagons out) become canon.


<!-- END SOURCE: worldbuilding/shadow/ch19_plan_check.md -->


---
