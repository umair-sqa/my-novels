
# Ch9 Plan Check — `ch_0009_plan_v1.md`
Checked 23 Oct 2026, ~12:40 AM PKT. Read-only; no source was edited.

**Integrity:** sha256 = `f58aaac64284eb4c65d411b1a32c7277369d20eaf734230afa5d38e5c16dc4b9` — starts `f58aaac6`, ends `6dc4b9`. ✅ Matches.
`approved/SHA256SUMS` also checks OK (ch1–8).

**Checked against:** story book `/workspace/worldbuilding/shadow/` (world_bible.md, rules_sheet.md, v1.3 incl. v1.2 canon); Mac story book (`story_bible/` incl. characters, rules.md, open_threads.md, timeline.md; `briefs/ch_0009_brief.md`); approved Ch1–8 (`/workspace/shadow_rewrite/approved/`, = v4 final). Citations `apr chN:L` = approved chapter line; `M:` = Mac story book.

v1.2 canon items: plan is consistent. Shen Li 17, Zhao Thread, Second Yard, Old Bao and Lu Pan aren't contradicted (Lu Pan/Bao barely used). Mei's tallies match `M:characters/mei_quan.md:58` and apr ch6:104. The plan cites "story book v1.2"; v1.3 changed wording only, so that doesn't matter.

---

## Parked-items audit (rules 9, 13, 21, 25, 34 + ledger seed)
| Item | Plan's claim | Verdict |
|---|---|---|
| Rule 9 (torch doesn't pin) | Parked; no torch carries weight | ✅ True. |
| Rule 13 (touch only via shadow/body; knot 17 = his teeth) | Parked; B1 uses "only Ch8's on-page words" | ✅ True. Approved ch8 says it outright: "The shadow couldn't tie knots. It couldn't touch a thing except through another shadow, or through him." (apr ch8 end, after L306). Note for Umair: the approved text already states rule 13, but the story book still marks it [P]. |
| Rule 21 (memory tiers) | Parked; "no cost beat needed" because the lantern pins the shadow | ⚠️ The parking holds, but the fallback contradicts canon. See C-3. |
| Rule 25 (knot order) | Not needed; knot 18 goes at the end | ✅ True. Note: apr ch4:167 already says "The numbers were the order he'd tied them, not where they sat on the cord." Same lag as rule 13. |
| Rule 34 (bells) | Parked; "only bells already on page" | ❌ **Not parked.** B1 and §5 use "night bell 2 brings the midnight check" and list "night bell 2" as already on the page. It isn't: the pages only have the "third night bell" (apr ch1:8, ch8), the "midnight check" (apr ch5:200, ch8:8/18), the dawn drum, the noon meal and the afternoon labor bell (apr ch7:6). Tying the midnight check to night bell 2 is rule 34's own proposal. See C-1. |
| Ledger-tampering seed | Parked; Zhao pressure stays at canon level | ✅ The parking holds, but the canon cite is wrong. See C-2. |

---

## (a) Contradictions, with fixes
**C-1. "Night bell 2" (B1, §5).** Not on the page; it depends on rule 34 [P] (see audit).
*Fix:* say "the midnight check" with no bell number, as apr ch5:200 and ch8:18 do.

**C-2. B4/NP-6 quote "Ch6's 'squared a little too neatly'".** No such line exists in approved ch1–8; a grep for neatly/squared finds only apr ch3:78, ch7:296 and ch8:82, none of them this remark. What canon actually has: Zhao's rumor that the clerk falsifies logs/rotas (`M:characters/zhao_ren.md:55`); apr ch6:176 "since she wrote that pretty little lantern line in the night log"; and the rumor "climbed the hill" (apr ch8:204).
*Fix:* replace the quote with these.

**C-3. Office memory-cost fallback (§5, NP-3): "he holds nothing… because the lantern pins the shadow for him, so no cost beat is needed."** Canon says the opposite. In the last interview under the seal lantern, "He'd held his shadow rigid under that lamp for the whole interview, and the bill arrived as he walked": a dull ache behind the eyes and "the soft places in the last hour" (apr ch7:280). Being pinned also tires the shadow, "the same clench he'd felt in the office" (apr ch8:288).
*Fix:* keep a small cost after the office: headache plus the edges of the last hour going soft, using apr ch7:280 and rule 19 (edges first, [C]). That needs no tiers, so rule 21 stays parked.

**C-4. Office name (B2/B3: "enforcement office").** On the page, Yun He works from the **warden's office** with the warped door (apr ch8:30, 248; `M:story_bible/timeline.md:19`).
*Fix:* call it the warden's office, which Yun He has taken over.

**C-5. Pretext for the office visit (B2: Mei "summoned… at the noon break" with oil-issue tallies).** It isn't contradicted, but it ignores the canon errand already set up: "Clerk. Your lantern is in my office. You may collect it tomorrow." / "I've measured the oil." (apr ch8:234). Tomorrow is Day 7, Ch9's day. Also, Zhao was ordered to the office at noon on Day 6 (apr ch8:230), so a noon office scene on Day 7 should at least show the result of Zhao's visit or avoid echoing it.
*Fix:* Mei goes to collect her lantern, as Yun He ordered, and the oil questioning grows from that. Shen Li carrying the tally chest can stay as the reason he's there.

**C-6. B7 option "as a note through the stores hatch".** Writing his secret down goes against canon: apr ch3:112 shows him refusing even a memory slip because "he pictured the slip found." It would also be new physical evidence while he is under investigation, and genre_addendum says evidence is a cost.
*Fix:* he tells Mei aloud, briefly, at the aisle. Drop the note option.

**C-7. B2 "Mei pulls the purge tallies… slips them into the same chest" and carries them into Yun He's office.** This isn't a canon contradiction but a logic problem. The tallies sit in her own desk chest at the stores, where she can already read them (`M:mei_quan.md:58`; apr ch6:104). Carrying them into the room of the man investigating her adds risk without a reason, and B4 then reads them back at the stores anyway.
*Fix:* either give her a motive on the page (for example, she has learned Yun He will inventory the stores desk, so she moves them out by hiding them in the one chest he won't search), or have her read them at her desk in B4 and drop the smuggling. Umair's craft call.

**C-8. B7 "We feed it… where I choose" vs Shen Li's line he won't cross.** It's consistent if feeding means the Boundary, but the draft must not suggest a person: "Line he won't cross (yet): deliberately sacrificing an innocent to feed the shadow's advancement" (`M:characters/shen_li.md:16`).
*Fix:* point "where I choose" at the stones/south explicitly (he has already said "It eats there", apr ch8:276). This is also tied to BQ-3.

No conflicts found in: the pickup (lamp with glass chimney, inner outline south, knot 17, blank hour, Mei's starve-or-feed choice, Yun He's "If it goes out, I'll want to know why", apr ch8:242–306); the B3 symptoms (`M:rules.md` Shadow Binding: nausea, qi collapse, memory fog, strong light suppresses, ~20 paces); the doctrine lines (`M:rules.md` Orthodox vs Forbidden); "careful boys" (apr ch8:246 "Innocent boys aren't usually careful"); B6 history (the_shadow.md:53 Ch1 denser; timeline.md:9 Ch4 lags and densifies; "advances whether he consents or not", shen_li.md:29); Fen knowing about the shadow (fen.md:21, 24; apr ch4:76), so his B1 line is in bounds; no daylight possession.

---

## (b) Invented canon
**Needs Umair** (new facts about the world, the shadow or a plot thread):
1. **The inner outline turns toward him** (B7 last image). This is new shadow behaviour: it orients to the host as if listening. The story book only has the inner outline orienting south/away (`M:rules.md` Notes Ch7–8; apr ch8). It sets up stewardship and a "listening" shadow for Ch10+.
2. **A bound sect warning text that Yun He carries, plus his dated case list with an unreadable mark beside the corner bunk** (B3). The brief allows "warning scripture / elder lecture / seized pamphlet". Its exact content touches BQ-1/BQ-4, and the mark is a new clue that needs a payoff.
3. **Yun He keeps Mei's oil tally book** (B3/NP-8). This is a new escalation on T-11; the canon is only "measured, result withheld" (`M:open_threads.md` T-11).
4. **Mei moving the purge tallies out of the stores** (C-7). A new act with consequences for T-03.
5. **Any new tally line ("ash sacks", "returned as ash")**. Already flagged by the plan as BQ-2.
6. **Shen Li's decision to feed deliberately** (B7). This is the arc turn. It's consistent with the brief's beat 5, but it commits Ch10's direction. Confirm, together with BQ-3.

**Acceptable minor craft** (no world fact changes):
- Tying his wrist to the bunk frame with his belt (hook).
- The warden noticing the belt at the midnight check.
- Fen's line "Is it still facing the wall?" Fen already knows about the shadow.
- Shen Li carrying the tally chest as charity labor.
- Zhao's line "sleeps with a lamp like a baby".
- The doubting hanger-on working alone at the far rack. He stays unnamed, consistent with T-14.
- Knot 18 "Named it."
- Picking his spot by the lantern's lattice geometry (gray rim, apr ch7).
- Yun He's line "you read upside down".
- The wanted-notice aside.

---

## (c) The plan's four open canon questions: source evidence only (not decided)
**BQ-1: How explicit is the purge ↔ Shade Path link?**
- Brief purpose: "village token / purge hint linked"; "Leave open: who bound it / full purge conspiracy" (`M:briefs/ch_0009_brief.md`).
- Hinted, not stated: "Whether the village purge connects to the forbidden path (hinted yes)" (`M:story_identity.md:88`, open questions).
- T-03 "Connection between village purge and shade residue" has its payoff window at "Arc 1 end / Arc 2" (`M:open_threads.md:7`).
- Yun He is "already reviewing border-purge residue files"; his fear is "Another purge event repeating under his watch"; his goal is sealing Shade Path contamination (`M:characters/elder_yun_he.md:12, 14, 51`).
- Boundary "Linked (seeded) to border purge ash"; "the old purge road" lies beyond it (`M:locations/forbidden_boundary.md:19, 26`).
- On the page: "the last time this sect found a pattern near the border… They burned a village" (apr ch6:100). The token is "off the purge road… gate mark no one in this sect could read" (apr ch1:20).
- Hard consequences include "purge execution" (`M:rules.md:61`).

**BQ-2: What does the purge tally list?**
- Canon contents are only "oil, torches, wagons returned" (`M:mei_quan.md:58`).
- On the page, Mei says she's read "the supply records from the purge. Not the reports. The supply records." Tallies are "counted twice, once by the quartermaster…"; "The purge wagons came back through this courtyard" (apr ch6:100–104).
- Purge imagery elsewhere: wagons, oil, men with clean lists (v3 ch1:5).
- The ash link is seeded at the Boundary, not in the tallies (`M:forbidden_boundary.md:19`). The brief's beat 3 needs "ash description of purge" near the token, and nothing in canon places ash in the tallies.

**BQ-3: What counts as feeding the Path?**
- Advancement "Weight": denser after a decisive act that resolves a threat in darkness; leaves residue (`M:rules.md:32–34`). The Path cultivates through "shadow density, residual fear, and 'decisive cuts' in darkness" (`M:rules.md` Orthodox vs Forbidden).
- Boundary: sates it for hours; hunger returns about a day later (`M:rules.md` Boundary satiation / Notes Ch5–6).
- Ch4 "shadow lags & densifies" at the Boundary (`M:timeline.md:9`); "Lags/denser at boundary, moves near cost-free" (`M:the_shadow.md:57`). Densifying is the same word as the Weight rule.
- Ch1: "denser after act" (`M:the_shadow.md:53`).
- On the page, Shen Li: "It eats there. Then a day later it wants to go back" (apr ch8:276).
- The shadow's goal: "gather 'weight' through decisive acts" (`M:the_shadow.md:12`).
- Limit: no deliberate sacrifice of an innocent (`M:shen_li.md:16`).
- False warmth: accepting it creates a debt (`M:rules.md`).

**BQ-4: Can Shen Li read?**
The story book doesn't state it, but the approved text strongly implies yes:
- "He'd been writing in it for two years, on the back of ration slips" (apr ch1:240).
- He considers a slip "he could keep in his cuff and read at night" (apr ch3:112).
- "Someone with his handwriting" (apr ch3:174).
- "he'd learned that before he learned to read" (apr ch4:20).
- He reads the labor list (apr ch4:60).
- "Shen Li read it twice… He could tell Mei's writing from across a room" (apr ch5:6).
- He recognises Old Bao's hand on the rota board (apr ch8, around L264).
- Ink on one knuckle at the interview (apr ch7:198).
Against: the token's gate mark is one "no one in this sect could read" (apr ch1:20), which is a script question, not literacy. The brief's beat 1 also allows an overheard lecture.

---

## Summary
- **Must fix before drafting:** C-1 (unparked rule 34), C-2 (miscited quote), C-3 (missing canon cost), C-4 (office name).
- **Should fix:** C-5, C-6, C-7, C-8.
- **Umair:** six invented-canon items in (b); BQ-1–4 with the evidence above. Separately, rules 13 and 25 are already stated in approved ch8 and ch4 but are still [P] in the story book.

---

# v2 re-check — `ch_0009_plan_v2.md` (23 Oct 2026, ~12:55 AM PKT)
**Integrity:** sha256 `7e81b4563dd1b52cba6ed0d5c1f67c290515db01738de4dc7c8b039cf82ee535`. Starts `7e81b456`, ends `e535`. ✅

**Verdict: PASS.** There are three minor, non-blocking notes (N-1 to N-3). None breaks canon.

## v1 fixes
| Fix | Status | Where in v2 |
|---|---|---|
| C-1 night bell 2 | ✅ "the midnight check", unnumbered; §5 timekeeping uses only on-page markers; rule 34 parked | B1, §5 |
| C-2 miscited quote | ✅ Replaced with M:zhao_ren.md:55, apr ch6:176 and ch8:204 | B4, B5 |
| C-3 cost of pinning | ✅ Ache behind the eyes and the last hour going soft (apr ch7:280, rule 19); rule 21 stays parked | B3 |
| C-4 office name | ✅ Warden's office with the warped door | B3 |
| C-5 pretext / Zhao's noon visit | ✅ Lantern collection (apr ch8:234); scene set mid-morning; Zhao's visit is an unknown stake | B2 |
| C-6 written note | ✅ Told aloud, nothing written (apr ch3:112) | B7 (but see N-1) |
| C-7 tally smuggling | ✅ Now DU-4; default/fallback (a) is to read the tallies at her desk | B2, B4, §7 |
| C-8 feeding target | ✅ "At the stones"; never a person (M:shen_li.md:16) | B7 |

## New-canon items: marking and fallbacks
| Item | Marked PENDING UMAIR | Fallback | Fallback keeps canon? |
|---|---|---|---|
| DU-1 outline turns toward him | ✅ | Outline stays facing south; he faces the same way | ✅ Only canon orientation is used |
| DU-2 warning text / case list | ✅ | Yun He dictates a Shade Path summary to a junior enforcer; wording only from M:rules.md | ✅ The brief allows an "elder lecture fragment". It does make Yun He discuss doctrine in front of a suspect, which is a minor craft risk. |
| DU-3 Yun He keeps the oil book | ✅ | Returns the lantern and withholds the result; optional demand for the issue book | ✅ The oil is logged/measured (T-11). The optional line can be cut, as the plan notes. |
| DU-4 moving the tallies | ✅ | (a) Read them at her desk | ✅ M:mei_quan.md:58; apr ch6:104 |
| DU-5 new tally line | ✅ | Canon items plus Mei's volume line | ✅ Echoes apr ch6:100. The page never puts "shade" next to the village. |
| DU-6 deliberate feeding | ✅ | "Tomorrow I find out what feeding costs" | ✅ |

All six items from the v1 list in (b) are covered.

## New issues (minor, non-blocking)
- **N-1. B7 places Mei "at the end of the aisle as the warden comes with the lamp."** In approved Ch1–8, Mei never appears in the charity barracks. She is the records assistant, not a charity intake, and the warden's lamp round is the charity aisle (apr ch8:282). This isn't contradicted, but it's unsupported, and her being there at lights-out would be visible.
  *Fix:* he tells her aloud before lights-out somewhere she canonically is, such as the stores or the supper line, or at the barracks door.
- **N-2. Unmarked small inventions:**
  - old Bao told Mei that Zhao spent the noon break in the office (B2);
  - Shen Li carries an oil jar to refill the bunk lamp (B2/B3).
  Both are acceptable minor craft. They add no world rule, and Bao is v1.2 canon. Noted for completeness.
- **N-3. DU-3 fallback wording "before the third bell of night".** On the page it is "third night bell" (apr ch1:8, ch8). Use that wording, so it doesn't read like a new bell system.

No other contradictions were found. I checked the pickup against apr ch8 (lantern "tomorrow" = Day 7), the symptoms against M:rules.md, B6 against M:the_shadow.md:53, M:timeline.md:9 and M:shen_li.md:29, Fen's knowledge, and no daylight possession.

## Housekeeping done (status unchanged)
- rules_sheet.md, rules 13 and 25: appended "Note: stated in approved chapter text (ch8 / ch4:167); proposal status pending Umair." Both remain [P].
- world_bible.md, the matching PROPOSAL lines in §2.4 (rule 13) and §4 (rule 25): same note added. Neither is marked CANON.


<!-- END SOURCE: worldbuilding/shadow/ch9_plan_check.md -->


---
