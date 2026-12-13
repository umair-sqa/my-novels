# Migration Verification Report

**Inspection date:** 2026-12-14  
**Source repository:** `umair-sqa/my-novels`  
**Source commit:** `055f3bf3cb174215b2b863d13a974e666c015926`  
**Migration branch:** `feature/universe-aware-repository-layout`  
**Migration branch head:** `002f1280e0376ee307c15731d1d5425870333a27`

## Repository structure

The recursive Git tree was complete (not truncated): 1,798 entries at source and 1,822 entries on the migration branch. All six registered project directories and their `project.json` manifests exist in the target sections. No legacy root project folders remain on the migration branch.

| Project | Target path | Chapter files present |
|---|---|---:|
| Naruto: The World Madara Could Not Control | `01-FANFICTION/naruto-the-world-madara-could-not-control` | 83 |
| Ember of the Fallen Leaf | `01-FANFICTION/ember-of-the-fallen-leaf` | 29 |
| The Last Winter of Wyrm | `02-ORIGINAL-NOVELS/the-last-winter-of-wyrm` | 34 |
| The Shadow That Cultivates | `02-ORIGINAL-NOVELS/the-shadow-that-cultivates` | 23 |
| Wolf Sovereign | `02-ORIGINAL-NOVELS/wolf-sovereign` | 6 |
| Science-Based Fantasy Worldbuilding | `02-ORIGINAL-NOVELS/science-based-fantasy-worldbuilding` | 0 |

These are raw `CHAPTER-*.md` file counts in the named `07-CHAPTERS/` folders, not editorial, approval, canon or external publication counts. In particular, the current Naruto folder contains 83 such files, while the Release Register snapshot dated 2026-12-12 records 79 active chapter files. The four-file difference is recorded, not adjudicated, by this migration.

## Blob integrity comparison

Compared all 1,612 existing blobs inside the six registered project folders by mapping each old path to its new path and comparing Git blob SHAs.

- 1,610 blobs retain their original SHA.
- Two blobs have intentionally updated contents: the Naruto project README and Ember project README. These now point to the shared universe libraries and explain local adaptation ownership.
- Existing project-relative folder structures were retained.
- Root README, project index, release register and governance references were updated separately for the new layout.
- `novelcrafter-import/` remains outside the registered project groups and was not merged into Wyrm. Its 9 Markdown files remain as import staging.

## Universe and character references

- Naruto is registered as shared reference version `1.0.0`. Its character directory is a research-only, unverified reference copied from the source of open PR #37.
- DOTA: Dragon's Blood is registered as version `1.0.0` but explicitly marked incomplete; no character or lore material was invented.
- Naruto and Ember pin the exact universe versions they reference.
- The two franchise source layers are shared; project-specific deviations and original characters remain project-owned.
- PR #37 remains open and unmerged; its duplicate project-local content must not be merged as-is.

## Release-state preservation

- Project folder slugs and `legacy.stateKey` values remain unchanged.
- The app branch does not modify `api/state.js`; its blob SHA is identical to the app repository source snapshot.
- No release-state migration or key rewrite was performed.
- **Unresolved verification item:** `data/release-state.enc.json` returned 404 on the inspected app `main` snapshot. The existing state endpoint falls back to an empty default if this file is absent. This does not prove that no client-local records exist. Verify release records from the active dashboard/session before merge or deployment.

## Application checks

The Novel Release Manager branch includes:

- A shared resolver for manifest identity and storage paths, with legacy aliases.
- Traversal checks and cross-project path mismatch rejection.
- Dashboard aggregation for new paths.
- Chapter and project-document readers using the canonical storage path.
- ZIP export keyed by `projectId`, while retaining the legacy `?novel=` parameter.
- All Projects, Fanfiction, Original Novels and Shared Universes views.
- Pinned universe references and shared character-source links.
- Node syntax checks, resolver unit tests and ZIP archive integrity tests.

GitHub Actions passed on app branch commit `88ba120ea8dee6ecd2f2964913d3e9bd1f75365f` (run [49165894996](https://github.com/umair-sqa/novel-release-manager/actions/runs/49165894996)): all 7 tests passed, including 5 resolver/path compatibility tests and 2 ZIP archive integrity tests. Live serverless endpoint and browser UI regression have not been performed because no deployment was authorized. This report does not claim the deployed site has been tested.

## Open verification gates

1. Inspect active dashboard/session release data and determine whether an encrypted state file should exist.
2. After the repository PR and app PR are merged in the approved order, verify dashboard refresh, chapter reader, reference-document reader and ZIP download in a non-production test environment.
3. Confirm all existing approval, scheduling, release and contract flags are displayed from the existing slug-keyed state.
4. Complete browser/UI regression and path/auth security review before production deployment.
