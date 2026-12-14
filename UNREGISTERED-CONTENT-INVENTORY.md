# Unregistered Content Inventory

**Snapshot:** 2026-12-14  
**Rule:** inventory and classify before migration. No unregistered material is deleted or automatically promoted.

| Path | Observed content | Classification | Handling |
|---|---|---|---|
| `novelcrafter-import/` | 9 Markdown files: consolidated Wyrm manuscript bundles, character/location/lore codices, Story Bible reference and README | Import staging; not a registered project | Retained at repository root. Do not merge into Wyrm or treat as newer/authoritative without explicit reconciliation. |
| `.claude/` | Novel-writing skill and helper script | Repository tooling | Retained unchanged. |
| `_templates/` | Novel README and project-structure templates | Repository templates | Retained unchanged. |
| `AGENTS.md` | Repository writing, review and promotion governance | Repository governance | Retained; only Naruto path references adjusted for its new storage prefix. |

## Explicit non-decisions

- `novelcrafter-import/` is not registered as a separate project.
- Imported Wyrm bundles are not assumed to supersede current project content.
- No paused, archived, provisional, or unapproved manuscript is promoted.
- No Orwa universe is created: no matching registered project or source folder exists in this repository snapshot.
