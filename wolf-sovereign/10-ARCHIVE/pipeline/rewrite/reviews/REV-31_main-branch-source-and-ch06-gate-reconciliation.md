# REV-31 — Main-branch source and Chapter 6 gate reconciliation

**Run date:** 2026-12-09  
**Branch inspected:** `main`  
**Scope:** Current Story Book, full outline, rewrite rules, canon reconciliation, Rules Sheet, active Chapter 6, rewrite Chapter 6 candidate, rewrite Chapter 7 candidate (opening excerpt only), and project changelog.  
**Verdict:** No prose drafted or promoted. The binding rewrite sequence still starts at rewrite Chapter 6, and the active manuscript Chapter 6 is not byte-identical to the reviewed rewrite candidate.

## 1. Source inventory and identity

| Artifact | Main-branch path | Blob SHA | Size / count |
|---|---|---|---|
| Story Book v0.8.2 | `02-STORY-BOOK.md` | `9db76d1523ae0bf7f8e7e2ca04099ea8fb3395d7` | 23,743 chars |
| Full outline Draft 0.3 | `06-FULL-OUTLINE.md` | `55e55461849ac7e3c436acd397957c482422c543` | 42,685 chars |
| Rewrite rules | `10-ARCHIVE/pipeline/rewrite/REWRITE_RULES.md` | `191a8ec9e086b409d801d284a954171a17de0ed6` | 8,509 chars |
| Rules Sheet v0.7 | `10-ARCHIVE/pipeline/rewrite/bible/worldbuilding/wolfgod/rules_sheet.md` | fetched from main | inspected |
| Canon reconciliation | `10-ARCHIVE/pipeline/rewrite/CANON_RECONCILIATION.md` | fetched from main | inspected |
| Active Chapter 6 | `07-CHAPTERS/CHAPTER-0006-new-skin.md` | `f031ed46c8592c59bb318239ea00f5c115ff0145` | 19,782 chars / 3,654 whitespace tokens |
| Rewrite Chapter 6 v1 | `10-ARCHIVE/pipeline/rewrite/drafts/chapter_06_v1.md` | `073dde0ce7050196a0fd9b4c1c54a94ce0cc4acb` | 22,202 chars / 4,087 whitespace tokens |
| Rewrite Chapter 7 v2 | `10-ARCHIVE/pipeline/rewrite/drafts/chapter_07_v2.md` | `72282609f59e88c65cf79b4afeccf37338282816` | 20,730 chars / 3,963 whitespace tokens; opening excerpt inspected |

Chapter 6 comparison was performed against the complete fetched file contents: **exactMatch = false**. The active manuscript file is 433 whitespace tokens shorter than rewrite Chapter 6 v1. The prior beta/editorial PASS records must remain attached only to their exact reviewed candidate, not transferred to the active manuscript.

## 2. Production authority

The current binding rewrite rules say:
- This is a rebrand, not a new story: same world, storyline, characters, power/rank rules and outcomes.
- Old-book Chapters 1–6 are read-only source material; old-book Ch7–11 v2 are the continuation source.
- Rewrite numbering maps rewrite Ch6 to old Ch6, rewrite Ch7 to old Ch7, and so on.
- **Next chapter to draft: rewrite Ch6.**
- Rewrite prose belongs in the rewrite drafts area; reviews belong in the rewrite reviews area.
- Canon, PENDING, HOLD and R-32 mysteries cannot be silently changed.

The rewrite rules file itself states a canonical path layout using `rewrite/...`, while the live repository paths fetched in this run are nested under `10-ARCHIVE/pipeline/rewrite/...`. This is a repository-path documentation drift, not permission to relocate or rename files. No path cleanup was attempted.

## 3. Chapter 6 gate — finding

**[REV31-01] Candidate/adoption identity split**
- **Type:** Governance / continuity / review provenance
- **Severity:** High
- **Evidence:** Confirmed
- **Location:** Active Chapter 6 and rewrite Chapter 6 v1, paths listed above.
- **Observed:** Both files exist on main, differ byte-for-byte, and have different lengths. Rewrite rules designate rewrite Ch6 as next. Historical review evidence identified in prior records concerns the 4,087-token rewrite candidate.
- **Why it matters:** Treating the active manuscript as if it inherited the rewrite candidate's PASS would misstate review coverage and could silently promote an unadopted version.
- **Recommendation:** Keep the active manuscript and rewrite candidate separate. Reconcile the exact candidate against its review record and author adoption status. Do not copy, overwrite, promote, or rewrite either file until the required gate is verified.
- **Dependencies:** rewrite Ch7 handoff, chapter numbering, manuscript adoption ledger and any review record tied to Chapter 6.

## 4. Chapter 7 dependency check

The current full outline Draft 0.3 contains a proposed new-story Ch7, **“The Elk That Glows”**, with Great Hunt preparation, Thorn's frost display, the shares system, Hale's tribute-list placement and shrine-keeper material. That outline is explicitly **not approved as a whole** and carries pending decisions.

Separately, the binding rebrand coverage map says rewrite Ch7 must carry old-book Ch7's plot facts: the meat cache under the spruce root and its move to the split stone, planning the elk hard-line, the face sting/smell risk, and the runners-versus-stayers setup.

A rewrite Ch7 v2 draft exists (3,963 whitespace tokens; title “Before the Long Run”), but this run inspected only its opening excerpt, not the complete candidate or its review records. Its existence does not authorize promotion or override the binding order.

**Conclusion:** Chapter 7 is not the next production action. First resolve rewrite Chapter 6's candidate identity/adoption gate. Then assess rewrite Chapter 7 against the rebrand coverage map and its own plan/review evidence. Do not transplant the unapproved full-outline Chapter 7 beats into the rebrand draft unless an explicit authorized structural decision permits it.

## 5. Canon and system boundaries

The inspected Story Book and Rules Sheet preserve the following:
- Confirmed canon: Levels 1–3 mortal, 4–6 super beings, 7–9 Demi-Gods; Aura begins at Level 4; seven named aura types; 24-universe clock; Light/Shadow halves; approved Sovereign rank ladder and approved Warden / tribute-paying-pack facts.
- Proposal / pending: Level 7 choice mechanics and refusal cost; aura resource rules; aura transfer; clock's on-page mechanics; mystery answers; Warden motives beyond approved facts.
- Unknowns remain unknown. No explanation was added for the hum, aura classification, Burr's development, the mountain/high-rock scent, or the old mysteries.

No open worldbuilding issue was converted into canon.

## 6. Prompt-book workflow applied

Writing prompt book:
- Read repository README and usage workflow.
- Read the flexible structure/outline prompt.
- Read the scene-drafting prompt.
- Read the developmental-edit prompt.
- Read the continuity/canon audit prompt.
- Read the line-edit prompt.
- Read the Storytelling Craft Engine operating guide.
- Attempted additional specialist paths for power-system design, progression-arc design, serial-chapter planning and worldbuilding audit; the attempted paths returned 404 and are **not claimed as read**. The actual README links and directory names should be resolved before claiming those specialist prompts were applied.

Review prompt book:
- Read review workflow, reviewer principles, evidence/severity guide, Web Novel review model, prompt index and chapter/batch retention audit.
- Applied canon-first source precedence, exact evidence labels, severity distinct from confidence, and separation of editorial quality from serial-readiness.
- No retention, platform readiness, or reader analytics claims made.

## 7. Work completed / not completed

**Completed**
- Re-fetched current main-branch Story Book, full outline, rewrite rules, Rules Sheet, canon reconciliation, active Chapter 6, rewrite Ch6 candidate, rewrite Ch7 candidate opening, and changelog.
- Compared complete active Chapter 6 and rewrite Chapter 6 candidate content.
- Confirmed the exact active/candidate difference and the binding next-chapter instruction.
- Recorded the path-layout documentation drift and the Ch7 outline-vs-rebrand scope distinction.

**Not completed**
- Full read/review of all active manuscript Chapters 1–6.
- Full review of rewrite Chapter 7 v2 and its plan/review records.
- Recalculation of SHA-256 against the historical Chapter 6 beta record.
- Chapter 6 adoption authorization.
- Drafting, line revision, or canon changes.

## 8. Next safe action

1. Fetch the Chapter 6 beta/editorial records and compute/verify the exact file digest for rewrite Ch6 v1.
2. Reconcile whether rewrite Ch6 v1 is the authorized version for adoption; do not infer approval from a review PASS.
3. If adoption is authorized and the exact review gate matches, proceed to rewrite Ch7 using the old-book Ch7 coverage map, not the unapproved full-outline alternative.
4. Read the complete rewrite Ch7 v2, its scene plan and its review records before revising or promoting it.
5. Update only the relevant rewrite ledger/revision records after an authorized decision. Keep Story Book and canon unchanged.

**No manuscript, Story Book, Rules Sheet, full outline, chapter plan, or canon file was modified in this run.**
