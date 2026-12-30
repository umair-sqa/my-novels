# Active Drafting Workspace

Keep all in-progress arc briefs, chapter beat sheets, drafts, QA reports, and Story Book diffs inside `workspace/arc-XX/` folders.

## Recommended Naming Convention

```text
workspace/
└── arc-01/
    ├── arc-brief.md                     # Produced by 04-plot-and-revelation-planner
    ├── chapter-001-beats.md             # Produced by 05-scene-choreographer
    ├── chapter-001-draft-v1.md          # Produced by 06-chapter-writer
    ├── chapter-001-qa-report.md         # Consolidated from Agents 08, 09, 10
    ├── chapter-001-final.md             # Polished by 11-line-editor-and-style-refiner
    └── chapter-001-story-book-diff.md   # Extracted by 07-memory-and-story-book-manager
```

## Golden Rule

Never edit `story-book/` files informally mid-draft. Log every canon change inside `chapter-NNN-story-book-diff.md` first, verify no regressions against prior chapters, and then merge cleanly into `story-book/`.


## Mandatory QA and state gates

Every chapter QA report must preserve all four reviewer outputs, include evidence and Story Book references, record reviewer disagreements, and contain the post-edit regression verification table. The Story Book diff must disposition every document `00`–`10`; `MERGED` and `READY` require verified updates and no unresolved canon conflicts.
