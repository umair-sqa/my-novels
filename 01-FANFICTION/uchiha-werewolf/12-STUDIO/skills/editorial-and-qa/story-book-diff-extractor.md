# Skill: Story Book Diff Extractor

* **Category:** Editorial & QA (State Management)
* **Primary Users:** `07-memory-and-story-book-manager`

---

## 1. Purpose

Forensically parse a finalized chapter (`chapter-NNN-final.md`) to extract every canonical delta—chronology, locations, injuries, inventory, character knowledge, setups/payoffs, world facts, relationship shifts, and open loops—into a clean, auditable diff file before merging into `story-book/`.

---

## 2. Core Principles

1. **Zero Silent State Drift:** If a character picks up a brass key in Chapter 4, breaks two ribs in Chapter 5, or promises to meet a smuggler at midnight in Chapter 6, that fact MUST enter `story-book/08-living-state-tracker.md` immediately.
2. **Text-Only Extraction:** Record ONLY what actually occurred in `chapter-NNN-final.md`—never copy unexecuted beats from `chapter-NNN-beats.md` that were cut during drafting or editing.
3. **Explicit Conflict Flagging:** If the finalized prose accidentally contradicts an existing Story Book entry, NEVER silently overwrite history—raise a `[CANON_CONFLICT]` flag for immediate resolution.
4. **Track Closures as Rigorously as Openings:** Closing resolved loops, paid-off setups, healed wounds, and spent resources keeps `08-living-state-tracker.md` lean and scannable across 100+ chapters.

---

## 3. Execution Procedure

Read `chapter-NNN-final.md` sequentially and extract deltas into the 7 mandatory buckets of `workspace/arc-XX/chapter-NNN-story-book-diff.md`:

1. **Timeline & Environment (`08`):** Start time, elapsed duration, end date/time, weather/season/lighting shifts.
2. **Character Live Status (`08`):** Final location of every on-page character, new injuries/ailments, healing progress, fatigue/hunger/mana drain, updated immediate next goal.
3. **Inventory & Economy (`08`):** Plot-relevant items acquired, lost, broken, hidden, traded, or consumed; major currency changes.
4. **Knowledge, Setups & Clocks (`05`):**
   - Exact updates to the Who-Knows-What table (who learned what, and *how*).
   - Newly planted clues/setups (`SET-XX`).
   - Paid-off setups moved to `PAID_OFF`.
   - Active clocks (`CLK-XX`) decremented by elapsed time or triggered/defused.
5. **World, Cast, Relationships & Motifs (`01`, `02`, `03`, `06`):**
   - Newly coined proper nouns (NPCs, streets, taverns, decrees, prices, lore details).
   - Permanent relationship leverage shifts, debts created or called in.
   - Motif appearances and meaning evolutions (`MOT-XX`).
6. **Character Personality & Development (`02`, `10`):** For every meaningful character, compare the finalized text with the approved profile and prior ledger baseline. Record no-change checks as well as evidence-backed changes. Use `Prior pattern → Trigger / pressure → Choice → Consequence → Observed behaviour`; classify as `SITUATIONAL`, `PROVISIONAL`, `DURABLE` or `REVERSED`. A type reassessment requires sustained evidence across scenes/chapters and author approval. Keep the exact approved type label from `reference/personality-type-library.md`; never invent a label. Update `02` and `10` together when a durable profile baseline changes, and explain any difference between current state and stable baseline.
7. **Open Narrative Loops (`08`):** New promises, appointments, threats, or unanswered questions (`LOOP-XX`); resolved loops marked `CLOSED`.

After producing the diff, merge each verified bucket into its target file in `story-book/`, including `02` and `10` when character state changes, and bump `Last Locked Chapter` in `08-living-state-tracker.md` only after all required updates are verified. Add a reconciliation record for every document `00`–`10` with disposition (`UPDATED`, `UNCHANGED—CHECKED`, `NOT APPLICABLE`, `CONFLICT—BLOCKED`).

---

## 4. Diagnostic Checklist

- [ ] Every delta came strictly from `chapter-NNN-final.md` (not outdated beat sheets)?
- [ ] Elapsed time reconciled with active ticking clocks in `05`?
- [ ] Every newly named NPC, place, or rule recorded so future chapters spell and treat it identically?
- [ ] Zero unresolved `[CANON_CONFLICT]` flags left unaddressed?
- [ ] `02` and `10` were compared and reconciled; personality type labels match the approved library?
- [ ] Every Story Book document `00`–`10` has a reconciliation disposition?
- [ ] `Last Locked Chapter` header in `08-living-state-tracker.md` incremented only after successful reconciliation?
