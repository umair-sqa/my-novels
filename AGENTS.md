## Model selection

Always use the Auto model for every cloud agent, subagent or helper launched for this repo (omit the model or pass "default"). Never pin a specific named model. Instruction from Umair, Dec 9, 2026.

## Archived Naruto writing pipeline

**Current author decision (2027-01-01):** `naruto-the-world-madara-could-not-control` is archived and superseded by Uchiha Sovereign (`01-FANFICTION/Rewrite-Naruto-sovereign/`). `naruto-madara-wins-but-gives-up` is an archived duplicate. Do not draft, review for release, promote, or schedule publication for either archived project unless the author explicitly reopens it. The instructions below are retained as historical governance; they do not authorize new work or transfer approval to the rewrite. The author's decision also supersedes references below to a live pipeline.


Only `naruto-the-world-madara-could-not-control` uses this pipeline. `the-shadow-that-cultivates` and `wolf-sovereign` are under the author's own rebuild. Do not write, review, or promote in those folders until he says so.

From Dec 11, 2026, Naruto drafting, review, promotion, and ledger work happens in this repo. The live pipeline is `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/`. The copy under `01-FANFICTION/naruto-the-world-madara-could-not-control/10-ARCHIVE/pipeline/` is a historical snapshot. Do not write there, and do not push to novels-in-progress.

### Where files go

- Drafts: `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/drafts/chapter_NN_vK.md`
- Writer reports: `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/reports/`
- Reviews and the gate ledger: `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/reviews/` and `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/reviews/gate_ledger.md`
- Promoted chapters: `01-FANFICTION/naruto-the-world-madara-could-not-control/07-CHAPTERS/CHAPTER-NNNN-slug.md`
- Style check: `python3 .claude/skills/novel-chapter-writer/scripts/style_check.py <file>`

The checker loads `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/config.json` when the file sits inside that novel folder. Pass `--config` with that same path when you need to name it. Style checks and seven-word scans read the chapter corpus in `07-CHAPTERS/` (`CHAPTER-NNNN-slug.md`), using `paths.chapters_dir` and `chapters.filename_pattern` in that config.

Agents write only inside that novel's `_pipeline/`. Existing chapter files stay read-only except when the author explicitly says to promote. One novel per run. Do not carry names, rules, or lore from another novel. Missing material is never invented as canon.

### Order

1. Draft or revise in `_pipeline/drafts/`. Never overwrite a reviewed version. A revision is the next version number.
2. Run style_check until it passes. Rewrite the sentence. Do not swap in a synonym for the same tic.
3. Editorial review writes `_pipeline/reviews/chNN_review_vK.md` and does not edit the draft. At most two rounds. After that, what remains goes to the author.
4. Beta scores the exact file and appends the full SHA-256 and verdict to the gate ledger.
5. The author approves. Promotion happens only when the author says so, and only for a draft whose exact SHA-256 has a PASS in the ledger. An edit after a PASS voids that PASS.

### Review gate

Score the twelve categories in `config.gate.categories` from 0 to 10. A PASS needs at least `config.gate.pass_min` (9) in every category and no unresolved must-fix. Continuity errors, hard-rule breaches, and unapproved new lore are must-fixes. A PASS is valid only for those exact bytes. Append one ledger row with the full 64-character hash. On promotion, append a PROMOTED row with the new chapter path and the same hash.

### Hard fails for new Naruto chapters

The hard rules in `_pipeline/rules.md` are must-fixes. These prose gates are the ones the recent reviews treat as hard fails:

- A style_check FAIL, including a chapter under the 2000-word floor.
- Any em dash (U+2014). The title line uses a colon. Keep the en dash (U+2013) out of new chapters as well.
- Banned pivots: a sentence that is only "not."; "Not X. It's Y."; "X. Not Y."; "X, not Y."; "No X. No Y."; "No X. Just Y." or "No X. Only Y."; "None of"; "Nothing about"; "rather than"; "instead of".
- A seven-word run shared with any file in `07-CHAPTERS/` or with the recent drafts, in any of the four tokenizers: apostrophe as a break, apostrophes kept inside the word, apostrophes stripped, apostrophe as its own token. Hyphen is a break. Compare lowercased Unicode words.
- A paragraph over about 70 words. Keep paragraphs short and phone-friendly, usually one to four sentences.
- Process words in the prose. Call it the story book. The first process word in `config.style.process_words` is banned as a name for the story book, and the other process words are banned in the prose too.
- Unapproved new lore stated as settled fact.

### Promotion and ledger

1. Hash the draft. The ledger must show PASS for that exact SHA-256.
2. Copy the draft bytes unchanged to `01-FANFICTION/naruto-the-world-madara-could-not-control/07-CHAPTERS/CHAPTER-NNNN-slug.md`. Make the slug from the title: lowercase, words joined by hyphens.
3. Check that the new file's SHA-256 equals the passed hash.
4. Append a PROMOTED row to `01-FANFICTION/naruto-the-world-madara-could-not-control/_pipeline/reviews/gate_ledger.md`.
5. Publishing stays with the author.

Do not write into `10-ARCHIVE/`. If a promoted file for that chapter already exists, stop and ask the author before replacing it. Do not invent a `chapters/archive` folder.
