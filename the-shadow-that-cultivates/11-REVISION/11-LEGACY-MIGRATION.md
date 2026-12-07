# 11 — Legacy Source and Migration Map

## Source repository

- Repository: `umair-sqa/novels-in-progress`
- Legacy project path: `_shared/box-sync-2026-11-09/remainder/the-shadow-that-cultivates/`
- Legacy manuscript and review materials are archival inputs. They must not be deleted or modified as part of this rebuild.
- A large concatenated source file also exists at `_shared/box-sync-2026-11-09/remainder/Shadow_Remaining_Source_Text.md`; it is a mechanical archive, not a clean canonical manuscript.

## What is known from inspection

- The source repository contains a dedicated legacy project subtree with exports, planning notes, beta reviews, editorial reviews, and rewrite-continuity material.
- The approved v5 continuity document explicitly records the live Chapter 1–8 rewrite decisions and word counts.
- The Chapter 1–8 clarity audit identifies concrete reader-facing friction, including unclear referents, geography/light continuity, hidden emotional implications, and buried hooks.
- Beta feedback for Chapters 11–23 repeatedly flags long recap sections, repeated phrasing, predictable ending shapes, and opportunities for stronger immediate scene turns.
- The source repository also contains an all-chapters PDF and overview PDF. The PDFs should be inspected before final canon extraction; they have not been imported into this branch.

## Import policy

Do not indiscriminately copy the entire 2,452-entry source repository or its archive mirrors. Import only verified canonical artifacts into these destinations:

| Source category | Destination |
|---|---|
| Approved canonical chapters | `chapters/legacy-approved/` |
| Story identity and story bible | `worldbuilding/story-bible/` |
| Shadow rules sheet | `worldbuilding/systems/` |
| Timeline, geography, continuity | `continuity/` |
| Approved arc/volume outlines | `planning/legacy/` |
| Beta/editorial reviews | `reviews/legacy/` |
| Exports | `exports/legacy/` |

Preserve filenames and source provenance. If multiple versions exist, do not choose one based only on filename; consult checksums, approval records, and latest review evidence.

## Rebuild sequence

1. Inventory canonical files and approval manifests.
2. Resolve source-of-truth conflicts between v5/v8c, current project exports, and later chapters.
3. Build the full canon ledger and chronology.
4. Compare the new architecture against Chapters 1–45 and identify keep / re-sequence / rewrite / retire decisions.
5. Redesign and validate opening 20 chapter beats.
6. Rewrite opening chapters only after structural decisions are stable.
7. Continue through the existing manuscript in arc-sized batches.
8. Rebuild the commercial submission package separately from the manuscript.

## Current migration status

- [x] Target repository and branch created.
- [x] Rebuild architecture package created.
- [x] Canonical source inventory completed (legacy pack imported under `10-ARCHIVE/legacy-source/`).
- [x] Legacy chapters 1–23 imported into `07-CHAPTERS/` (PDF inspection still optional).
- [ ] Full Chapter 1–45 keep/rewrite/re-sequence map completed.
- [ ] Opening 20 outline validated against legacy canon.
- [ ] New Chapter 1 drafted and reviewed.
