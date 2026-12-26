# My Novels & Shared Universes

GitHub is the source of truth for manuscripts, project canon, shared franchise references and release evidence. The Novel Release Manager reads this repository; it does not publish chapters.

## Repository layout

```text
my-novels/
├── 00-SHARED-UNIVERSES/
│   ├── naruto/
│   └── dota-dragons-blood/
├── 01-FANFICTION/
│   ├── naruto-the-world-madara-could-not-control/
│   ├── naruto-madara-wins-but-gives-up/
│   ├── ember-of-konoha/
│   └── naruto-the-empty-graves/
├── 02-ORIGINAL-NOVELS/
│   ├── the-last-winter-of-wyrm/
│   ├── the-shadow-that-cultivates/
│   ├── wolf-sovereign/
│   └── science-based-fantasy-worldbuilding/
├── novelcrafter-import/     # retained, unregistered import staging
├── PROJECT-INDEX.json
├── UNIVERSE-INDEX.json
├── NOVEL-INDEX.md
└── RELEASE-REGISTER.md
```

## Governance

1. Every registered project has a stable `projectId` in its `project.json`; this ID is independent of its physical folder.
2. `PROJECT-INDEX.json` is the portfolio catalogue. Each `project.json` is the individual project manifest.
3. Projects pin exact shared-universe versions. Updating a library never silently changes project pins.
4. Franchise character references have one authoritative shared-library location. Project-specific adaptations remain within the project. Original characters remain project-owned.
5. Research, proposals and unverified material are not automatically canon.
6. Chapter presence, editorial review, author approval, canon promotion and external publication are separate states. See `RELEASE-REGISTER.md`.
7. Preserve superseded, archived and imported material unless an explicit author decision authorizes removal.

## Compatibility

Each manifest retains the prior folder slug as a legacy alias and release-state key. The Release Manager supports both legacy root paths and the new organized paths during the compatibility period. Internal project-relative paths are preserved.

Ember of Konoha (formerly Ember of the Fallen Leaf) retains its existing project ID and legacy release-state key. The current storage path is `01-FANFICTION/ember-of-konoha/`. Historical migration records and commit-pinned references retain the former path.

## Indexes

- [Project index](PROJECT-INDEX.json)
- [Universe index](UNIVERSE-INDEX.json)
- [Human-readable novel index](NOVEL-INDEX.md)
- [Release register](RELEASE-REGISTER.md)
- [Migration manifest](MIGRATION-MANIFEST.json)
- [Migration verification report](MIGRATION-VERIFICATION.md)
- [Migration rollback plan](MIGRATION-ROLLBACK.md)
- [Unregistered content inventory](UNREGISTERED-CONTENT-INVENTORY.md)
