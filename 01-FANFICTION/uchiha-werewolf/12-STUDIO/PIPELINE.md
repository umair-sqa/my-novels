# End-to-End Novel Production Pipeline

This document defines the exact execution order, handoffs, quality gates, and revision loops across all five phases of writing a novel with this system. It is the authoritative operating workflow for ChatGPT and other assistants; agent files define role-specific behaviour and skill files define reusable methods.

---

## Operating Modes & Execution Rules

### ChatGPT / Single-Operator Mode (Default)

When the Studio is operated inside a single ChatGPT conversation, one assistant coordinates the workflow and performs each specialist pass as a distinct, labelled role. Do not claim that separate agents ran in parallel unless actual independent agent execution occurred.

- Execute planning, drafting, editing and Story Book updates in the prescribed order.
- For independent QA, perform separate passes for Agents 08, 09, 10 and the character-personality audit. Keep each pass's scope and output separate before consolidating findings.
- Do not let the writer pass see or use its own QA verdict as a substitute for independent review.
- **Cold-read isolation:** Agent 10 receives only the draft, the high-level reader promise and a concise summary of previously published/locked chapters. Do not provide arc briefs, beat sheets, future plot notes, hidden setup matrices or author explanations. For a genuinely fresh reader simulation, use a separate fresh conversation where possible; otherwise disclose that prior conversation context may reduce blindness.
- Do not edit repository files unless the user has authorized edits. For review-only requests, report findings without changing prose or Story Book files.
- Never claim a file, branch, PR, commit, upload or repository change succeeded until the relevant tool confirms it.
- If a connected repository or file source is unavailable, ask for the relevant files or work only from the material actually attached.
- Ask the author before changing approved canon, major plot outcomes, character baselines, or unresolved creative decisions.
- If an input is missing, contradictory or ambiguous, flag it. Do not silently invent facts to complete a template.

### Multi-Agent / Coding-Agent Mode

When the runtime supports actual independent subagents, Agents 08, 09, 10 and the character-personality audit may run in parallel. Give each only its permitted inputs. Preserve Agent 10's strict blindness boundary. Merge findings only after each review is complete.

### Source Authority & Change Control

When sources disagree, distinguish historical evidence from prospective canon. Use this default precedence unless the author explicitly defines a different project-specific hierarchy:
1. Explicit, author-approved decisions and locked canon decisions (including recorded amendments).
2. Novel-specific approved canon / AU canon documents.
3. Current Story Book state, as the operational summary of approved canon.
4. Finalized/locked manuscript text, as evidence of what was actually published or locked—not automatic authority to amend canon.
5. Drafts, beat sheets, proposals, reviewer suggestions and unapproved notes.

A lower-ranked source never silently overwrites a higher-ranked one. A new author decision can amend prior canon, but the change must be recorded with date, rationale, approval status and affected documents. If the hierarchy does not resolve a conflict, mark `AUTHOR DECISION REQUIRED` and block affected work.

### Universal Handoff Contract

Every stage must state: (1) inputs read, (2) role/skill instructions applied, (3) outputs produced, (4) unresolved questions, and (5) gate verdict. A stage may not mark itself PASS when required source files were unavailable or a required check was skipped.

---

## Phase 1: Pre-Production & Story Book Architecture

**Objective:** Build a contradiction-free foundation before drafting Chapter 1.

1. **Concept & Market Fit**
   - **Agent:** `01-concept-and-audience-scout`
   - **Output:** Completed `story-book/00-foundation-and-audience.md`
   - **Gate:** Premise passes `premise-and-stakes-tester` (clear goal, active opposition, concrete personal + external failure cost).
2. **World & Hard Rules**
   - **Agent:** `02-world-architect`
   - **Output:** Completed `story-book/01-world-and-rules.md` + initial sensory anchors in `06-motifs-and-image-systems.md`
   - **Gate:** World systems survive `hard-rules-stress-tester` (no zero-cost exploits, broken travel math, or missing institutional pushback).
3. **Cast, Personality Types, Voices & Leverage**
   - **Agent:** `03-cast-and-psychology-architect`
   - **Output:** Completed `story-book/02-characters-and-cast.md`, `03-relationships-and-leverage.md`, and initialized `10-character-development-ledger.md`
   - **Gate:** Every meaningful character has a type from the approved personality library (or a justified incidental exception), an individualized expression, an independent agenda appropriate to role, distinct voice/behaviour, and a credible development baseline. Canon characters retain recognizable canon personalities. Record the baseline and later earned changes in `10-character-development-ledger.md`.
4. **Macro Plot & Information Architecture**
   - **Agent:** `04-plot-and-revelation-planner`
   - **Output:** Completed `story-book/04-macro-plot-and-arcs.md` and `05-revelation-and-irony-matrix.md`
   - **Gate:** Macro outline connects via `Therefore / But` causality, includes off-screen antagonist moves, and maps key revelations and dramatic irony.
5. **Style Contract Lock**
   - **Owner:** Author + `11-line-editor-and-style-refiner`
   - **Output:** Locked `story-book/07-style-and-prose-contract.md`
   - **Gate:** POV, tense, narrative distance, paragraph limits, emotional-showing rules, and banned crutches are explicitly defined.

---

## Phase 2: Arc Pre-Production

**Objective:** Zoom into one arc (typically 5–20 chapters) with strict cause-and-effect escalation.

1. Run `04-plot-and-revelation-planner` with `offscreen-opposition-engine` and `causality-and-reversal-mapper`.
2. Produce `workspace/arc-XX/arc-brief.md` containing:
   - Arc goal, localized stakes, and arc-level antagonist plan.
   - Off-screen faction moves scheduled by chapter window.
   - Mid-arc reversal (what breaks the protagonist's initial strategy).
   - Chapter-by-chapter causal chain (`Chapter N outcome -> Chapter N+1 pressure`).
   - Setups planted vs. setups paid off in this arc.
   - Permanent status quo change at arc end.
3. Run `09-developmental-and-pacing-editor` to audit the arc brief for filler chapters before drafting begins.

---

## Phase 3: The Chapter Production Loop (Per Chapter)

Run this exact loop for every chapter `N`:

```text
[1. Scene Choreographer]
        │  (Beat Sheet + Spatial Blocking + Hook Plan)
        ▼
[2. Chapter Writer]
        │  (Draft v1)
        ▼
[3. Independent QA Passes] ─► (A) Continuity & Logic Auditor
                           ─► (B) Developmental & Pacing Editor
                           ─► (C) Adversarial Reader Simulator (Cold Read)
                           ─► (D) Character Personality & Development Audit
        │  (Four reports + preserved findings + disagreement record)
        ▼
   ┌────┴───────────────────────────────────┐
   │ CRITICAL structural/logic defect?      │
   │  YES ──► Route back to Step 1 or 2     │ (Max 2 loops before human escalation)
   │  NO  ──► Proceed to Step 4             │
   └────┬───────────────────────────────────┘
        ▼
[4. Line Editor & Style Refiner]
        │  (Final Polished Chapter + Style Lint Pass)
        ▼
[4A. Independent Post-Edit Regression Verification]
        │  (Finding-by-finding verification + targeted regression checks)
        ▼
[5. Memory & Story Book Manager]
        │  (Diff + verified reconciliation of affected Story Book docs 00–10)
        ▼
[6. Chapter Locked & Archived]
        │
        ▼
[7. Author Approval / Release State]
```

### Detailed Step Rules

* **Step 1 — Scene Choreographer (`05-scene-choreographer`):**
  - **Reads:** `arc-brief.md`, `02-characters-and-cast.md`, `03-relationships-and-leverage.md`, `08-living-state-tracker.md`, `10-character-development-ledger.md`, `05-revelation-and-irony-matrix.md`, `06-motifs-and-image-systems.md`, previous chapter's final 300 words.
  - **Produces:** `workspace/arc-XX/chapter-NNN-beats.md`, including personality-consistent goals, reactions and dialogue intent for participating characters.
* **Step 2 — Chapter Writer (`06-chapter-writer`):**
  - **Reads:** `chapter-NNN-beats.md`, relevant character voice/personality cards from `02`, development ledger `10`, approved taxonomy reference `reference/personality-type-library.md` as needed, location anchors from `01`, `07-style-and-prose-contract.md`, previous chapter's ending.
  - **Produces:** `workspace/arc-XX/chapter-NNN-draft-v1.md`.
* **Step 3 — Parallel QA Audit:**
  - Run `08-continuity-and-logic-auditor`, `09-developmental-and-pacing-editor`, and `10-adversarial-reader-simulator` independently.
  - **Important:** Do NOT give `10-adversarial-reader-simulator` the arc brief or future plot notes. It must evaluate the chapter strictly from a cold reader's perspective.
  - Run `skills/editorial-and-qa/character-personality-and-development-audit.md` as a dedicated review separate from Agent 08. Agent 08 audits factual logic/rationality; the dedicated pass owns personality, voice, canon-character fidelity and earned development.
  - Consolidate all four reports without discarding Agent 10's `What Worked Best / Preserve` notes or `Turn-the-Page Verdict`. Normalize classifications: only evidence-confirmed defects receive global severity (`BLOCKER`, `MAJOR`, `MINOR`); `POSSIBLE`, `MISSING PROFILE`, `DEVELOPMENT OPPORTUNITY` and `PRESERVE` remain distinct non-defect statuses unless independently proven otherwise.
  - **Reviewer disagreement protocol:** Compare each claim against the exact manuscript passage and highest-authority source. Separate factual contradiction from interpretive preference. Preserve both positions and evidence when reviewers disagree; do not average or silently discard findings. If the disagreement changes canon, motivation, plot outcome or an authorial choice, mark `AUTHOR DECISION REQUIRED` and block the affected decision. Otherwise record the accepted interpretation and rationale in the QA report.
* **Step 4 — Line Editor & Style Refiner (`11-line-editor-and-style-refiner`):**
  - Applies only approved fixes. Preserve Agent 10's identified strengths unless a documented higher-priority defect requires a change.
  - Resolves approved `MAJOR` and `MINOR` prose, subtext, POV distance, info-dump and lint defects without breaking scene causality. `BLOCKER` structural/logic defects must return upstream before line editing.
  - Produces `workspace/arc-XX/chapter-NNN-final.md` and a finding-by-finding revision changelog.
* **Step 4A — Independent Post-Edit Regression Verification:**
  - A reviewer distinct from the line-editing pass checks every approved finding against the final chapter and records `PASS`, `FAIL`, or `NOT APPLICABLE` with paragraph evidence.
  - Agent 08 reruns targeted factual checks affected by edits (timeline, travel, physical state, inventory, blocking, hard rules, knowledge and POV). The dedicated character-personality audit reruns when character behaviour, voice, canon fidelity or development was edited. Agent 09 rechecks any changed structural/causal directive. Agent 10 repeats a targeted cold-reader check only if edits materially alter comprehension, engagement or the ending; keep its inputs within the reader-knowledge boundary.
  - Any failed fix, newly introduced regression or unresolved BLOCKER returns to the appropriate upstream stage. Do not proceed to Story Book merge while regression status is `FAIL` or `BLOCKED`.
  - Record results in Section 6 of `chapter-NNN-qa-report.md`.
* **Step 5 — Memory & Story Book Manager (`07-memory-and-story-book-manager`):**
  - Runs `story-book-diff-extractor` on `chapter-NNN-final.md`.
  - Produces `workspace/arc-XX/chapter-NNN-story-book-diff.md`.
  - Applies verified updates to `08-living-state-tracker.md`, `05-revelation-and-irony-matrix.md`, and (when relationships, personality development, motifs or world facts shift) `01`, `02`, `03`, `06`, `10`.
  - Completes the per-document `00`–`10` reconciliation register in the Story Book diff. Mark each file `UPDATED`, `UNCHANGED—CHECKED`, `NOT APPLICABLE` or `CONFLICT—BLOCKED`.
  - Reconcile character state against `02-characters-and-cast.md` and `10-character-development-ledger.md`; distinguish situational reactions from durable development and record the triggering event, choice, consequence and evidence.
  - **Readiness gate:** Agent 07 reports `READY` only when every Story Book document has a disposition, all applicable updates are actually written and verified, `02`/`10` agree, no unresolved canon conflict remains, and the Last Locked Chapter marker is correct. Otherwise report `BLOCKED`; Chapter N+1 cannot begin.

### Chapter Lock & Release Gate

A chapter is `LOCKED` only when all of the following are verified:
- Final manuscript exists at the agreed path and matches the reviewed version.
- QA report contains all four distinct review passes and the consolidated disagreement record.
- Every approved BLOCKER/MAJOR correction has a passing post-edit verification record; no unresolved BLOCKER remains.
- Agent 10 preservation notes have been checked.
- Story Book diff is `MERGED`, every document `00`–`10` has a disposition, and Agent 07 reports `READY`.
- Revision changelog and required production artifacts are present.

`LOCKED` means the chapter's text and canonical state are frozen for continuity. It does **not** mean the author has approved public release. Record `AUTHOR APPROVAL / RELEASE STATE` separately as `PENDING`, `APPROVED`, or `REJECTED`. Any later edit reopens the lock and requires targeted regression and state reconciliation.

### Severity & Loop Caps

| Severity | Definition | Required Action |
|---|---|---|
| **BLOCKER** | Breaks world rules, timeline/travel math, POV knowledge limits, or core character motivation; dead scene with zero plot/character change | Must fix before Line Edit. Return to Choreographer or Writer. |
| **MAJOR** | Flat subtext, info-dump block, weak chapter hook, sagging middle, emotional telling instead of showing, voice bleed | Must fix in Line Editor pass (or targeted Writer rewrite). |
| **MINOR** | Repetitive phrasing, filter words, minor rhythm or formatting slips | Fixed automatically during Line Editor pass. |

**Loop Cap:** Maximum **2 full rewrite loops** per chapter. If a chapter still fails a `BLOCKER` gate after 2 loops, halt automation and escalate to the author—the problem almost always lives upstream in the `arc-brief.md` rather than the chapter prose.

---

## Phase 4: Post-Arc Developmental Audit

Run after completing every arc (before starting Arc `X+1`):

1. **Macro Continuity Sweep (`08-continuity-and-logic-auditor`):** Audit `08-living-state-tracker.md` for orphaned threads, forgotten injuries, stale timers, and unresolved setups.
2. **Pacing & Redundancy Sweep (`09-developmental-and-pacing-editor`):** Run `developmental-cut-auditor` across all chapters in the arc to check whether any two chapters should be merged or tightened.
3. **Motif & Subtext Evolution (`02-world-architect` + `03-cast-and-psychology-architect`):** Confirm that recurring motifs evolved in meaning and that character relationship leverage shifted permanently.
4. **Off-Screen Catch-Up (`04-plot-and-revelation-planner`):** Run `offscreen-opposition-engine` to advance all antagonist and faction timelines during the arc's elapsed days.

---

## Phase 5: Manuscript-Level Finalization

Run once all arcs of a book are drafted:

1. **Full Cold-Read Pass:** Run `10-adversarial-reader-simulator` on key inflection chapters (Opening, Midpoint, Dark Night, Climax, Resolution) using only the chapter under review, the reader promise and reader-available knowledge from material published/locked before that point. Any recap must be a reader-safe recap of prior published events only; never provide whole-arc summaries containing future events, unpublished twists, hidden setup matrices or author-only explanations.
2. **Setup-to-Payoff Closure Audit:** Verify every `OPEN` item in `05-revelation-and-irony-matrix.md` is either paid off in this book or explicitly tagged `CARRIED_TO_BOOK_2`.
3. **Voice & Prose Uniformity Pass:** Run `prose-style-linter` across all final chapters to eliminate drift between early chapters and late chapters.
4. **Freeze Story Book Snapshot:** Tag a clean release version of `story-book/` (e.g., `v1.0-book1-locked`) as the canonical baseline for Book 2.


## Character Personality and Development Gate

- Before a character first becomes consequential, establish their personality type from the approved library and document observable expression; do not rely on a label alone.
- During each chapter plan, check participating characters against their current development stage, goals, knowledge, relationships and immediate pressure.
- During review, distinguish a credible exception from unexplained personality drift. Track actual changes through experience, choice and consequence; do not force every character to change.
- For fanfiction/AU work, compare canon characters with their recognizable source characterization and approved AU decisions. Original characters must not become replacements for canon cast agency by default.
- Update `story-book/10-character-development-ledger.md` only when a meaningful baseline, behaviour or development state changes. A character's type need not change for them to grow.
