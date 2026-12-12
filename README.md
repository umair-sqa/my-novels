# My Novels

A central home for every original novel project written and developed here. Each novel lives in its own self-contained folder.

```text
my-novels/
├── README.md
├── NOVEL-INDEX.md
├── _templates/
│   ├── NOVEL-README-TEMPLATE.md
│   └── PROJECT-STRUCTURE.md
└── novel-name/
    ├── README.md
    ├── 01-NOVEL-BRIEF.md
    ├── 02-STORY-BOOK.md
    ├── 03-WORLD-AND-SETTING.md
    ├── 04-CHARACTERS.md
    ├── 05-STORY-STRUCTURE.md
    ├── 06-FULL-OUTLINE.md
    ├── 07-CHAPTERS/
    ├── 08-CONTINUITY/
    ├── 09-RESEARCH/
    ├── 10-ARCHIVE/
    └── 11-REVISION/   # optional
```

## Repository rules
1. One folder per novel, using lowercase hyphenated names.
2. Keep each novel's canon, outline, drafts, continuity, and research inside its folder.
3. Reusable writing methodology belongs in the separate [Novel Prompt Book](https://github.com/umair-sqa/novel-prompt-book).
4. Mark facts as `CANON`, `PROVISIONAL`, or `OPEN`. Suggestions are not canon until approved.
5. Store chapters as separate files named `CHAPTER-0001-title.md` inside `07-CHAPTERS/`.
6. Update continuity after drafting or revising chapters.
7. Preserve useful superseded material in `10-ARCHIVE/` rather than silently deleting it.
8. Put active rebuild or revision packages in optional `11-REVISION/`, after the standard `01`–`10` layout, so they do not collide with `09-RESEARCH/`.

## Status values
- IDEA
- PLANNING
- READY
- DRAFTING
- REVISION
- ON-HOLD
- COMPLETED

See [NOVEL-INDEX.md](NOVEL-INDEX.md) for the catalogue and [RELEASE-REGISTER.md](RELEASE-REGISTER.md) for the current manuscript, approval, canon, and release gates. This repository stores the novels; the prompt book stores the reusable process.
