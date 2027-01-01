# Agent Execution Matrix

This matrix is the wiring index. Agent files remain authoritative for detailed responsibilities.

| Agent | Primary stage | Required inputs | Required outputs | Skills / references to load |
|---|---|---|---|---|
| 01 Concept & Audience Scout | Foundation | User premise, genre/audience constraints | `story-book/00-foundation-and-audience.md` | `premise-and-stakes-tester.md` |
| 02 World Architect | Foundation | Approved premise, world constraints | `01-world-and-rules.md`, sensory/motif anchors in `06` | `hard-rules-stress-tester.md`, `motif-and-image-system-weaver.md` |
| 03 Cast & Psychology Architect | Foundation | Premise, world, canon/AU sources | `02`, `03`, initial `10` ledger | `reference/personality-type-library.md`; `personality-type-and-development.md`, `voice-and-physicality-differentiator.md`, `relationship-leverage-mapper.md`, `offscreen-opposition-engine.md` |
| 04 Plot & Revelation Planner | Plot/arc | `00`–`03`, current state | `04`, `05`, arc brief; motif proposals in arc brief only | `causality-and-reversal-mapper.md`, `revelation-and-irony-matrix.md`, `offscreen-opposition-engine.md`, `relationship-leverage-mapper.md` |
| 05 Scene Choreographer | Chapter planning | Arc brief, `02`–`10` relevant slices, prior ending | Chapter beat sheet | `scene-blocking-and-beat-builder.md`, `time-compression-and-sequel-pacing.md`, `chapter-hook-optimizer.md`, `relationship-leverage-mapper.md` |
| 06 Chapter Writer | Drafting | Beat sheet, `01`, `02`, `06`, `07`, `08`, `10`, prior ending | Draft v1 | `reference/personality-type-library.md`, `personality-type-and-development.md`, `subtext-and-oblique-dialogue.md`, `pov-and-narrative-distance-guard.md`, `emotional-stacking-show-engine.md`, `motif-and-image-system-weaver.md`, `prose-style-linter.md` |
| 07 Memory & Story Book Manager | Post-final state | Final chapter, current Story Book, prior diff | Story Book diff and synchronized `00`–`10` dispositions | `story-book-diff-extractor.md`, `personality-type-and-development.md`, `reference/personality-type-library.md` |
| 08 Continuity & Logic Auditor | QA | Draft, beats, relevant canon and state | Continuity defect report | `hard-rules-stress-tester.md`, `revelation-and-irony-matrix.md`, `pov-and-narrative-distance-guard.md` |
| 09 Developmental & Pacing Editor | Arc QA + chapter QA | Draft, arc brief, beats, reader promise, motif register | Developmental defect report (max 5 prioritized directives) | `premise-and-stakes-tester.md`, `causality-and-reversal-mapper.md`, `developmental-cut-auditor.md`, `time-compression-and-sequel-pacing.md`, `chapter-hook-optimizer.md`, `motif-and-image-system-weaver.md` |
| 10 Adversarial Reader Simulator | QA cold read | Draft, reader promise only, previously published reader knowledge | Cold-read report | `info-dump-detector.md`, `chapter-hook-optimizer.md` |
| 11 Line Editor & Style Refiner | Final edit | Latest draft, consolidated QA, `02`, `07` | Final chapter and revision changelog | `subtext-and-oblique-dialogue.md`, `pov-and-narrative-distance-guard.md`, `emotional-stacking-show-engine.md`, `prose-style-linter.md`, `info-dump-detector.md` |

## Mandatory independent audit

Run the character-personality audit as a separate QA pass after the draft exists:

- Skill: `skills/editorial-and-qa/character-personality-and-development-audit.md`
- Personality authority: `reference/personality-type-library.md`
- Compare the draft with `02-characters-and-cast.md`, `10-character-development-ledger.md`, `reference/personality-type-library.md`, canon sources and approved AU decisions.
- Report evidence, severity, impact and repair direction.
- Keep this pass separate from Agent 08's continuity findings until consolidation.

## Ownership clarifications

- Agent 02 owns the authoritative `06-motifs-and-image-systems.md` register. Agent 04 proposes planned motif placements/meaning shifts in arc briefs; Agent 07 logs actual appearances and realized changes from finalized chapters.
- Agent 08 does not run the full character-personality audit. It checks factual continuity, logic and established capability. The dedicated personality audit remains a separate reviewer pass.
- Agent 11 edits; it does not verify its own fixes. Agent 08 and the relevant specialist reviewer perform post-edit regression checks as defined in `PIPELINE.md`.

## Loading rule

Before executing an agent, open its complete Markdown instruction and every listed skill. Do not assume a skill was applied because it appears in a mapping table. Record skipped or unavailable instructions in the stage handoff.
