# Novel Writing Studio — Multi-Agent & Modular Skill System

A complete, Markdown-native architecture for planning, drafting, auditing, and revising long-form fiction (standalone novels, multi-book series, or serialized web fiction).

This system separates **state** (`story-book/`), **roles** (`agents/`), **craft techniques** (`skills/`), and **active drafting artifacts** (`workspace/`) so no single prompt or workflow tries to invent lore, plot reversals, write prose, and verify continuity simultaneously.

---

## Core Architecture

```text
novel-writing-studio/
├── README.md                           # System overview, quick start, and mapping tables
├── PIPELINE.md                         # End-to-end production workflow & quality gates
├── CHATGPT-PROJECT-INSTRUCTIONS.md     # Copy into ChatGPT Project Instructions
├── AGENT-EXECUTION-MATRIX.md           # Auditable agent/skill wiring index
├── CHANGELOG-WIRING-CORRECTIONS.md     # Audit remediation record
├── VALIDATION-REPORT.md                # Static wiring validation results
├── reference/
│   └── personality-type-library.md     # Authoritative 93-pattern personality taxonomy
├── story-book/                         # Single source of truth (11 living state & design docs)
│   ├── 00-foundation-and-audience.md
│   ├── 01-world-and-rules.md
│   ├── 02-characters-and-cast.md
│   ├── 03-relationships-and-leverage.md
│   ├── 04-macro-plot-and-arcs.md
│   ├── 05-revelation-and-irony-matrix.md
│   ├── 06-motifs-and-image-systems.md
│   ├── 07-style-and-prose-contract.md
│   ├── 08-living-state-tracker.md
│   ├── 09-chapter-and-scene-templates.md
│   └── 10-character-development-ledger.md
├── agents/                             # 11 specialized pipeline workers
│   ├── 01-concept-and-audience-scout.md
│   ├── 02-world-architect.md
│   ├── 03-cast-and-psychology-architect.md
│   ├── 04-plot-and-revelation-planner.md
│   ├── 05-scene-choreographer.md
│   ├── 06-chapter-writer.md
│   ├── 07-memory-and-story-book-manager.md
│   ├── 08-continuity-and-logic-auditor.md
│   ├── 09-developmental-and-pacing-editor.md
│   ├── 10-adversarial-reader-simulator.md
│   └── 11-line-editor-and-style-refiner.md
├── skills/                             # 20 reusable craft & audit skills + 1 authoritative personality reference library
│   ├── planning-and-structure/
│   │   ├── premise-and-stakes-tester.md
│   │   ├── causality-and-reversal-mapper.md
│   │   ├── revelation-and-irony-matrix.md
│   │   ├── scene-blocking-and-beat-builder.md
│   │   └── time-compression-and-sequel-pacing.md
│   ├── world-and-character/
│   │   ├── hard-rules-stress-tester.md
│   │   ├── offscreen-opposition-engine.md
│   │   ├── voice-and-physicality-differentiator.md
│   │   ├── relationship-leverage-mapper.md
│   │   └── personality-type-and-development.md
│   ├── prose-and-craft/
│   │   ├── subtext-and-oblique-dialogue.md
│   │   ├── pov-and-narrative-distance-guard.md
│   │   ├── emotional-stacking-show-engine.md
│   │   ├── motif-and-image-system-weaver.md
│   │   └── prose-style-linter.md
│   └── editorial-and-qa/
│       ├── info-dump-detector.md
│       ├── chapter-hook-optimizer.md
│       ├── story-book-diff-extractor.md
│       ├── developmental-cut-auditor.md
│       └── character-personality-and-development-audit.md
└── workspace/                          # Active drafting directory & starter templates
    ├── README.md
    └── arc-01/
        ├── arc-brief.md
        ├── chapter-001-beats.md
        ├── chapter-001-qa-report.md
        └── chapter-001-story-book-diff.md
```

---

## Agent-to-Skill Mapping Matrix

| Stage | Agent | Primary Story Book Files | Mounted Skills |
|---|---|---|---|
| **1. Architecture** | `01-concept-and-audience-scout` | `00-foundation-and-audience.md` | `premise-and-stakes-tester` |
| **1. Architecture** | `02-world-architect` | `01-world-and-rules.md`, `06-motifs-and-image-systems.md` | `hard-rules-stress-tester`, `motif-and-image-system-weaver` |
| **1. Architecture** | `03-cast-and-psychology-architect` | `02-characters-and-cast.md`, `03-relationships-and-leverage.md`, `10-character-development-ledger.md` | `voice-and-physicality-differentiator`, `personality-type-and-development`, `relationship-leverage-mapper`, `offscreen-opposition-engine` |
| **1. Architecture** | `04-plot-and-revelation-planner` | `04-macro-plot-and-arcs.md`, `05-revelation-and-irony-matrix.md` | `causality-and-reversal-mapper`, `revelation-and-irony-matrix`, `offscreen-opposition-engine`, `relationship-leverage-mapper` |
| **2. Production** | `05-scene-choreographer` | `02`, `03`, `05`, `06`, `08`, `09`, `10` | `scene-blocking-and-beat-builder`, `time-compression-and-sequel-pacing`, `revelation-and-irony-matrix`, `chapter-hook-optimizer`, `relationship-leverage-mapper` |
| **2. Production** | `06-chapter-writer` | `02`, `06`, `07`, `08`, `10` + Chapter Beat Sheet | `personality-type-and-development`, `subtext-and-oblique-dialogue`, `pov-and-narrative-distance-guard`, `emotional-stacking-show-engine`, `motif-and-image-system-weaver`, `prose-style-linter` |
| **3. State** | `07-memory-and-story-book-manager` | `00`–`10` as applicable | `story-book-diff-extractor`, `personality-type-and-development`, `reference/personality-type-library.md` |
| **4. QA & Polish** | `08-continuity-and-logic-auditor` | Relevant `01`, `02`, `03`, `05`, `08`, `10` | `hard-rules-stress-tester`, `revelation-and-irony-matrix`, `pov-and-narrative-distance-guard` |
| **4. QA & Polish** | `09-developmental-and-pacing-editor` | `00`, `04`, `05`, `06` | `premise-and-stakes-tester`, `causality-and-reversal-mapper`, `developmental-cut-auditor`, `time-compression-and-sequel-pacing`, `chapter-hook-optimizer`, `motif-and-image-system-weaver` |
| **4. QA & Polish** | `10-adversarial-reader-simulator` | `00` (Reader Promise only — reads chapter cold!) | `info-dump-detector`, `chapter-hook-optimizer` |
| **4. QA & Polish** | Dedicated Character Personality Audit | `02`, `10`, canon/AU sources | `character-personality-and-development-audit` + `reference/personality-type-library.md` |
| **4. QA & Polish** | `11-line-editor-and-style-refiner` | `02`, `07` + QA Reports | `subtext-and-oblique-dialogue`, `pov-and-narrative-distance-guard`, `emotional-stacking-show-engine`, `prose-style-linter`, `info-dump-detector` |

---

## Quick Start

1. **Connect ChatGPT:** Upload the complete `novel-writing-studio/` folder to the relevant ChatGPT Project and copy `CHATGPT-PROJECT-INSTRUCTIONS.md` into that Project's Instructions. The files are not automatically loaded into unrelated chats.
2. **Verify wiring:** Use `AGENT-EXECUTION-MATRIX.md` to check each agent's required inputs, outputs and skills. Open the complete referenced instructions before execution.
3. **Load the personality reference:** Read `reference/personality-type-library.md` before character architecture or any type assignment.
4. **Lock the Foundation:** Run `01-concept-and-audience-scout` to fill out `story-book/00-foundation-and-audience.md`.
5. **Build the World & Cast:** Run `02-world-architect` and `03-cast-and-psychology-architect` to populate `01`, `02`, `03`, `06` and initialize `10`.
6. **Lock Prose Rules:** Customize `story-book/07-style-and-prose-contract.md` for voice, POV, formatting and constraints.
7. **Map Plot & Revelations:** Run `04-plot-and-revelation-planner` to fill `04` and `05`, then create the first `workspace/arc-01/arc-brief.md`.
8. **Run the Chapter Loop:** For each chapter, follow the production loop in `PIPELINE.md` (Choreographer → Writer → separate QA passes → Line Refiner → Story Book Manager).
9. **Commit State:** Never draft Chapter `N+1` until Agent 07 has reconciled Chapter `N`'s diff into the Story Book and reported the state as ready.
---

## Design Principles

* **Single Source of Truth:** If the prose contradicts the Story Book, either the prose is defective or an intentional canon change must be logged in the Story Book. Never leave ambiguity unrecorded.
* **Separation of Concerns:** Drafting agents never audit their own logic; cold-reader agents never peek at author intentions or future outlines.
* **Context Hygiene:** Pass each agent only the exact Story Book slices and skills listed in its spec. Dumping an entire 500-page manuscript into one prompt degrades precision.
* **Swappable Craft:** Want to shift from grimdark fantasy to cozy mystery or hard sci-fi? Edit `07-style-and-prose-contract.md` and swap or tune files in `skills/` without rewriting your pipeline.


## Character Personality & Development Standard

Every meaningful character receives a personality type from the 93-pattern author-supplied `reference/personality-type-library.md`, plus an individualized behavioural expression. Types are tools, not boxes. Characters may develop, regress or adapt, but material changes must be earned and evidenced. Canon characters retain recognizable canon personalities unless an approved AU change and on-page development justify a difference. See `reference/personality-type-library.md`, `skills/world-and-character/personality-type-and-development.md` and `skills/editorial-and-qa/character-personality-and-development-audit.md`.
