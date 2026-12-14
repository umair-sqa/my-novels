# Migration Rollback Plan

## Current state

As of 2026-12-14, the repository migration is on `feature/universe-aware-repository-layout` and remains an open pull request. The app changes are in a separate feature branch and pull request. Neither PR has been merged; `main` has not been changed by this migration.

For the current unmerged state, rollback is not necessary: close the relevant pull request(s) and leave the feature branches available for investigation.

## Recommended merge order

1. Merge the Novel Release Manager compatibility PR first, only after its CI is green and the production-deployment behavior of the connected Vercel project has been reviewed.
2. Merge the `my-novels` repository migration PR second. The app resolver supports the old Markdown index and root-folder layout, so the app remains compatible before the repository migration and switches to manifests/new paths when they appear on the default branch.
3. Verify project loading, chapter reading, document reading, ZIP export and release-state behavior before authorizing any production deployment.

A merge to the app's default branch may trigger a connected Vercel production deployment. Do not merge either PR until the deployment side effect is understood and explicitly authorized.

## If the migration has already merged

- Revert the repository migration merge commit with a normal Git revert; do not force-push or rewrite history. This restores the old project folder layout and root index.
- Keep the app compatibility PR if it is functioning; its legacy-index fallback is designed to read the restored old layout.
- If the app change itself must also be rolled back, revert its merge commit separately.
- Do not delete project folders, archives, the `novelcrafter-import/` staging area, shared references, or PR #37 source material as part of rollback.
- Do not edit, regenerate or reset release-state data as a rollback shortcut. The app continues to use legacy project folder slugs as state keys, and this migration did not transform those keys.

## State verification gate

The `api/state.js` implementation was not changed. However, the configured GitHub path `data/release-state.enc.json` returned 404 on the inspected `main` snapshot; the endpoint's current read path falls back to an empty default when that file is absent. This does **not** establish whether release records exist in browser-local storage or another location.

Before merging or deploying, verify the actual release records from the user's active dashboard/session and determine whether persistent encrypted state should exist at that path. Do not claim that user-specific release records were independently verified from this repository snapshot.

## After any rollback

Confirm that all six registered projects are discoverable, the original folder paths and README links resolve, the import staging files remain, PR #37 remains untouched, and chapter approval/canon/publication decisions have not changed.
