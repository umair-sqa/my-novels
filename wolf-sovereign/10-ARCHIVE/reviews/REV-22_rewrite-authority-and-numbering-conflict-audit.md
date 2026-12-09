# REV-22 — Rewrite authority, chapter numbering, and production-workfront audit

**Date:** 2026-12-09  
**Branch:** main  
**Status:** DIAGNOSTIC COMPLETE / NO PROSE DRAFTED / AUTHOR DECISION REQUIRED  
**Scope:** Reconcile the binding rewrite rules, coverage map, active manuscript, archived rewrite candidates, chapter plans, canon freeze, and previous Chapter 29 reports. This report corrects workfront assumptions; it does not amend canon or governance.

## 1. Executive result

The next rewrite chapter is **not safely established as Chapter 29**.

The binding `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md` explicitly says:
- rewrite Ch1–5 are the opening rework sample;
- rewrite Ch6 is the next chapter and carries the old-book Ch6 plot load;
- rewrite Ch7 onward must carry old-book Ch7–11 facts in sequence;
- later old-book outline events remain the same storyline, not a re-plotted sequence;
- no PENDING / HOLD / R-32 mystery may be answered without approval.

The same file's coverage map says rewrite Ch6 is not yet rewritten and must carry the old Ch6 plot load. However, the repository also contains a candidate at `rewrite/drafts/chapter_06_v1.md`, an existing beta review, and an independent editorial review. These establish a **candidate**, not a completed production gate, author adoption, or promotion.

Separately, archived files named rewrite Chapters 25–28 v2 and Chapter 29 proposals exist. REV-19–REV-21 treat these as a rewrite/rebrand sequence. That interpretation conflicts with the binding rewrite coverage map and its explicit next-chapter instruction. The records do not contain a later author decision that supersedes the coverage map or authorizes renumbering the rewrite around the later outline's Chapter 25–36 arc.

Therefore, the Chapter 25–29 artifacts must remain **unreconciled archived candidates / proposal material** until Umair explicitly resolves which sequence governs. They cannot be treated as the current rewrite production line merely because their chapter numbers are higher.

## 2. Source-of-truth reconciliation

### Active project
- `README.md`: active manuscript has six chapters under `07-CHAPTERS/`.
- `01-NOVEL-BRIEF.md`: one POV, Book 1 chapters at least ~3,000 words, canon labels preserved.
- `02-STORY-BOOK.md`: v0.8.2; Umair is sole canon approver.
- `03-WORLD-AND-SETTING.md`: Rules Sheet v0.7; R-42 canon freeze remains binding.
- `06-FULL-OUTLINE.md`: Draft 0.3, explicitly **not approved as a whole**.
- `08-CONTINUITY/CONTINUITY-LEDGER.md`: Moss confirmed dead; Ash's hum mechanism unknown; crooked forepaw remains impaired.
- `08-CONTINUITY/OPEN-THREADS.md` and `TIMELINE.md`: unresolved decisions and chronology retained.
- `10-ARCHIVE/pipeline/decisions.md`: AD-1/AD-2/AD-3 authorize the **legacy pipeline Chapters 7–9 only**. They do not authorize the separate rewrite track or Chapter 29.

### Rewrite authority
`10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md` governs the rebrand:
- same world, storyline, characters, and power/rank rules;
- restructuring order/framing/pacing is permitted;
- canon changes, changed motives/outcomes, and invented mystery answers are prohibited;
- rewrite prose and reviews belong under `rewrite/drafts/` and `rewrite/reviews/`;
- its next-chapter instruction is rewrite Ch6;
- its coverage map assigns rewrite Ch6 the old Ch6 material, then rewrite Ch7 the old Ch7 material, and so on.

The rule file's path statement refers to `_pipeline/rewrite/`, while its own paths table and actual files use `10-ARCHIVE/pipeline/rewrite/`. This is a path-label inconsistency; the actual archived location is used for this report. No governance file was edited.

## 3. Chapter 6 candidate audit

### Material verified
- Current candidate: `10-ARCHIVE/pipeline/rewrite/drafts/chapter_06_v1.md`, blob `073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb`.
- Chapter 6 plan: `rewrite/bible/worldbuilding/wolfgod/ch06_plan.md`, blob `3a39951b1572924542a495ce785fec87657bfde6`.
- Plan check: `ch06_plan_check.md`, blob `14e91456cd914f6c3f48c4f67c5967decf97c843`.
- Existing beta record: `rewrite/reviews/chapter_06_v1_review.md`, blob `227a6271e108e3440ea6dd79f3198380ce5a8e67`.
- Independent editorial record: `rewrite/reviews/chapter_06_v1_editorial_review.md`, blob `6743b886fc110781c272f5d51315091ff05b2526`.

The plan's six beats are: test the river-change through speed/hearing; introduce Hale through the adults' silence and her attention to Ash's paw; find the empty/torn prey line; follow the wrong-sweet trail to a weather-broken branch and be dismissed; observe Burr's denser change without naming it; steal a strip from the elders' separated carcass, fail to eat it, and cache it.

The plan check is WB PASS with M-1/S-1/S-2 guardrails. The candidate's existing beta record reports PASS for its recorded SHA-256, 4,087 words, no must-fixes, and all 12 categories at 9. The independent editorial record reports PASS with watch items and no prose rewrite recommended.

**Important verification limitation:** the beta record names an earlier path under `_pipeline/rewrite/drafts/` and a specific SHA-256. The current fetched candidate is under `10-ARCHIVE/pipeline/rewrite/drafts/` and has a different Git blob SHA. The editorial review says it read the current candidate but did not independently recompute the beta SHA or rerun the style script. Consequently, the prior beta PASS is evidence for the beta-recorded content only; it is not claimed as a fresh hash-matched gate for the current fetched blob.

### Candidate findings to preserve
- Ash's hum remains unclassified; speed and hearing are observed, not explained.
- The crooked forepaw remains painful and limiting.
- Moss remains dead; her absence is carried without reopening her status.
- Hale's social situation and the adults' silence remain unexplained.
- The wrong-sweet trail and carcass association remain a mystery, not a proven shared cause.
- The elders' carcass and the stolen strip do not establish a resource, core, poison, or advancement mechanic.
- Burr's denser change is observed but not diagnosed.

No structural rewrite is justified from the available candidate review. But no production gate completion, author adoption, or promotion is evidenced.

## 4. Chapter 25–29 sequence conflict

### Confirmed
- The repository contains rewrite candidates Ch27 v2 and Ch28 v2 and provisional Chapter 29 Soul Aura / scene-plan documents.
- Ch28 v2 ends with Burr taking two young coats, four remaining with Hale, the scout and thinner upright remaining separate, and an unnamed old she-wolf leaving alone after the two.
- Ch28 does not name the old she-wolf as Lichen, establish her Aura, identify the attackers as Thorn's band, or show shielding.
- The full outline's Ch29 event (Lichen shields Ash and dies) is PROPOSAL because Draft 0.3 is not approved as a whole.
- Soul is a canon Aura category; defensive shielding capabilities are not canon. Aura transfer remains a separate pending decision.

### Conflict
The later numbered candidates and REV-19–REV-21 describe Ch25–29 as the current rewrite workfront. The binding rewrite coverage map instead defines rewrite Ch6 as the next chapter and maps subsequent rewrite chapters to old-book Ch7–11 before later outline events. No supplied author decision explicitly authorizes skipping that coverage sequence, renumbering the rewrite, or adopting the Ch25–29 candidate sequence as the governing rewrite.

**Finding REV22-01 — Competing rewrite sequence authority**
- **Type:** Production governance / continuity
- **Severity:** High
- **Evidence:** Confirmed (both sets of repository records exist and conflict)
- **Recommendation:** Do not draft or promote Ch29 as the next rewrite chapter. Preserve the Ch25–29 material as archived proposal/candidate material. Resolve the sequence authority before using those candidates as production continuity.
- **Dependencies:** rewrite coverage map; old-book Ch6–11 plot carry; rewrite Ch6 candidate adoption; later candidate numbering and continuity.

**Finding REV22-02 — Chapter 6 beta evidence is not freshly hash-matched to current candidate**
- **Type:** Review evidence / QA
- **Severity:** Medium
- **Evidence:** Confirmed metadata mismatch; actual content identity not proven by the records supplied
- **Recommendation:** Before calling the candidate's full gate complete, recompute the exact candidate SHA-256 and word/style checks against the current file, then rerun only the review stages whose input hash differs. Do not rewrite prose absent a defect.
- **Dependencies:** beta review, editor review, revision record, gate ledger, candidate adoption.

## 5. Methodology modules retrieved and applied

### Novel Prompt Book
Read and applied:
- Novel Director operating contract;
- power-system design;
- progression-arc design;
- structure and outline;
- scene design;
- scene drafting;
- developmental editing;
- line editing;
- continuity and canon audit;
- worldbuilding consistency audit;
- storytelling quality audit;
- staged usage workflow.

The serial-planning module path referenced by prior reports was not retrievable under the guessed filename during this run; no claim is made that that specific file was freshly read. Its relevant requirements were cross-checked against the project plan and the Review Prompt Book's serial audit.

### Novel Review Prompt Book
Read and applied:
- ordered review workflow;
- reviewer principles;
- evidence and severity;
- Web Novel review model;
- chapter/batch retention audit.

Editorial quality and serial readiness remain separate. No audience analytics, platform, cadence, or platform requirements were supplied; retention and platform fit remain Unknown.

## 6. Work performed and tests

- Re-fetched current project README, brief, Story Book, Rules Sheet, character/structure files, full outline, continuity ledger, open threads, timeline, changelog, legacy decisions, rewrite rules, rewrite canon reconciliation, Chapter 6 candidate/plan/plan-check/beta/editor review, Chapter 27–28 candidates, Chapter 29 proposal/design, and REV-20/REV-21.
- Checked the exact current blob SHAs listed above.
- Compared the binding rewrite coverage map against the later candidate sequence and production reports.
- Reviewed Chapter 6 candidate's narrative/continuity against its plan and guardrails.
- Did not rerun the project's style script or recompute the beta SHA-256; those checks are explicitly not claimed.
- Did not draft prose, alter canon, revise the outline, change Story Book / Rules Sheet, promote any candidate, or edit binding rewrite rules.

## 7. Next safe action

1. Treat rewrite Ch6 as the next governed coverage position, but keep the existing v1 candidate as candidate-only until its exact hash and gate evidence are reconciled.
2. Verify current candidate hash, word count, and mechanical checks; compare candidate against the Ch6 plan and prior beta SHA.
3. Resolve whether Ch6 v1 is the intended rewrite candidate to adopt or whether another version is authoritative.
4. Only after that, proceed to rewrite Ch7 using the coverage map and old Ch7 carry requirements (cache, elk hunt setup, face sting/smell risk, runners/stayers), preserving all unresolved lore.
5. Keep Ch25–29 proposals out of the production sequence until Umair authorizes the numbering/sequence and the relevant structural events.

**No canon changes. No outline changes. No chapter promotion.**
