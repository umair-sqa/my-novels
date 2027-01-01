# Chapter inventory — 2027-01-01

Read-only audit of the eight existing branch tips returned by GitHub and five open PRs (#63, #69, #70, #73, #74). Full recursive Git trees were returned with truncated=false. All counts are nonempty Markdown blobs in the selected current manuscript path; extract the numeric chapter identifier, collapse revisions into one identifier, exclude outlines/reports/reviews/archives and inherited copies. First and last chapter openings were read at the pinned SHA for each nonzero counted set below; the entire prose was not editorially reviewed. File presence is not approval.

## Inspected branch tips

| Ref | Commit | Role |
|---|---|---|
| `chatgpt/sovereign-release-continuity` | `8ea3524b66ad34f51118e70bb0ed2edb31ec381b` | PR #70 publication pass |
| `claude/sovereign-release-211-310` | `86c675c06ffe1a12efb477dc34b074bab65ae6a5` | Additional Sovereign release branch |
| `main` | `02b400914cce3c7aa5e7952276324d715c189f06` | Catalogue and merged manuscript baseline |
| `planning/ember-of-konoha` | `2a2aca39c73ba7cf3d27adbcfc1d684ab46aecc0` | Earlier Ember planning; no prose in renamed folder |
| `planning/naruto-the-infinite-dream` | `004463ae6b202b9c6fff1d8fc013518d9e74d68f` | PR #73 |
| `planning/new-wolf-world-foundation` | `1d744f9e3c996b18934ab092d5f6ea62f30f4767` | PR #69 |
| `rebuild/ember-arc-01` | `ff15b5a6617da527dc584418d44850a6672d9a73` | PR #63 |
| `writing/uchiha-werewolf` | `4c7b4a8944edf951577d5ba33458cad843454cbb` | PR #74 |

## Reproducible counts

Paths below are relative to the project folder. Patterns are anchored regular expressions; only blob entries count. Each listed sequence is contiguous from 1 to its maximum (zero missing numbers).

| Project/path | Ref | File pattern | Files | Unique IDs | Range | Smallest blob (bytes) |
|---|---|---|---:|---:|---|---:|
| `01-FANFICTION/Rewrite-Naruto-sovereign` | `main` | `^rewrite\/book1\/arc[^/]+\/chapter_(\d+)\.md$` | 598 | 598 | 1–598 | 10177 |
| `02-ORIGINAL-NOVELS/new-wolf-world` | `planning/new-wolf-world-foundation` | `^11-REVISION\/CHAPTER-(\d+)-draft-v\d+\.md$` | 390 | 100 | 1–100 | 9898 |
| `02-ORIGINAL-NOVELS/the-last-winter-of-wyrm` | `main` | `^_pipeline\/rewrite\/book1\/arc[^/]+\/chapter_(\d+)\.md$` | 80 | 80 | 1–80 | 8232 |
| `01-FANFICTION/ember-of-konoha` | `rebuild/ember-arc-01` | `^11-REVISION\/CH01-56-v0\.10\/CHAPTER-(\d+)\.md$` | 56 | 56 | 1–56 | 5186 |
| `01-FANFICTION/naruto-the-infinite-dream` | `planning/naruto-the-infinite-dream` | `^11-REVISION\/CHAPTER-(\d+)-draft-v4\.md$` | 12 | 12 | 1–12 | 8515 |
| `01-FANFICTION/uchiha-werewolf` | `writing/uchiha-werewolf` | `^07-CHAPTERS\/CHAPTER-(\d+)\.md$` | 12 | 12 | 1–12 | 10115 |
| `01-FANFICTION/naruto-the-empty-graves` | `main` | `^07-CHAPTERS\/CHAPTER-(\d+)-[^/]+\.md$` | 15 | 15 | 1–15 | 9375 |
| `02-ORIGINAL-NOVELS/the-shadow-that-cultivates` | `main` | `^07-CHAPTERS\/CHAPTER-(\d+)-[^/]+\.md$` | 23 | 23 | 1–23 | 16108 |
| `02-ORIGINAL-NOVELS/wolf-sovereign` | `main` | `^07-CHAPTERS\/CHAPTER-(\d+)-[^/]+\.md$` | 6 | 6 | 1–6 | 16454 |
| `01-FANFICTION/naruto-the-world-madara-could-not-control` | `main` | `^07-CHAPTERS\/CHAPTER-(\d+)-[^/]+\.md$` | 83 | 83 | 1–83 | 8491 |

- New Wolf World: 390 draft files collapse to 100 distinct numbers; 30 separate copies in 07-CHAPTERS are not additional chapters. Its branch [manuscript register](https://github.com/umair-sqa/my-novels/blob/1d744f9e3c996b18934ab092d5f6ea62f30f4767/02-ORIGINAL-NOVELS/new-wolf-world/12-STUDIO/12-MANUSCRIPT-REGISTER.md) reports 100 AI pass, 4 same-text locked copies and 26 older-text locked copies. Its release checklist states HOLD FOR PUBLICATION; register states no author publishing approval or outside acceptance. These QA results are reported, not rerun by this audit.
- Wyrm: 80 rewrite IDs; do not add the 34 existing legacy chapter files. The rewrite README explicitly says the merged rewrite is unpromoted and unpublished. Preserve the legacy scope restrictions and watchpoints.
- Ember: v0.10 README explicitly states all 56 unapproved; prior versions and the 29 legacy main files are not additional works. The main manifest ID remains unchanged pending the rename PR.
- Infinite Dream: v4 README says independent review/prose approval pending, while main is planning-only.
- Werewolf: branch README reports Arc 1 complete/locked and release pending. The 12 numbered chapter files establish manuscript presence, not publication approval.
- Sovereign: all eight refs contain 598 direct arc chapter files; nested versions do not increase the count. PR #70 is a publication pass through 210; branch named for 211–310 is not by itself a certification. The rewrite README calls them drafts and notes chapter 1 locked as style reference.
- Archived World Madara Could Not Control: 83 numbered legacy files vs 79 in the historical release snapshot. Preserve exact historical approval records; no reactivation.
- Archived Madara Wins but Gives Up: 82 numbered files: arc01=5, arc02=24, arc02a=7, arc03 old=20, arc03 v2=26. The older index and README have differing arc totals; the 82 is file presence including alternatives, not unique current chapters. Excluded per author decision, not because of a byte-identity test.
- Shadow's 23 imported chapters and Wolf Sovereign's 6 main chapters are retained/paused. Archived later drafts are intentionally not included in current counts. Science-Based Fantasy Worldbuilding has no manuscript. Main New Wolf World has no chapter files before PR #69.

## Change boundaries

The machine catalogue and two archived project manifests record the author-confirmed lifecycle state without changing IDs, legacy paths, universe pins, or manuscript bytes. The human index captures unmerged branch work, without adding missing manifests, changing branch-only paths on main, or merging open PRs. No chapter, review, QA ledger, canon document, or external publication was modified. Release status refers to documented evidence only.
