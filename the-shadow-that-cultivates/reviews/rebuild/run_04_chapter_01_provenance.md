# Run 4 — Chapter 1 validation provenance report

**Date:** 2026-12-08  
**Scope:** Read-only provenance investigation for the remaining Chapter 1 v2 validation items.  
**Status:** EVIDENCE-BASED FINDING; PROPOSED SOURCE PRECEDENCE ONLY. No canon or manuscript changes.

## Sources compared

1. `07-CHAPTERS/CHAPTER-0001-the-shadow-stood-first.md` (promoted manuscript): places the ditch incident at the third night bell, then describes the wardens arriving and the dawn lamp check before the drum.
2. `10-ARCHIVE/legacy-source/worldbuilding/tracking/timeline.md` (v4/v5): explicitly records Day 0 night ditch incident, before dawn drum, followed by dawn lamp check.
3. `10-ARCHIVE/legacy-source/source/tracking/shadow/timeline.md` (v4/v5): independently repeats the same Day 0 night → dawn lamp check sequence.
4. `10-ARCHIVE/legacy-source/worldbuilding/story-bible/story_bible/timeline.md`: instead labels a separate “Pre-1” shadow twitch as Day 0 night and Chapter 1 ditch incident as Day 1 pre-dawn → morning.

## Finding

The promoted Chapter 1 text and both tracking timeline representations agree on the core event order: the ditch incident occurs at the third night bell before the dawn drum; the dawn lamp check follows. The story-bible timeline is the outlier because it separates a “Pre-1” twitch and assigns the ditch event to Day 1 pre-dawn.

The reviewed candidate v2 follows the promoted Chapter 1 and tracking-timeline order. Its post-incident dawn spark check also gives legacy Chapter 2's “watched his ember die at dawn” line an explicit referent.

**Best-supported provenance interpretation:** the story-bible timeline appears to be a stale or divergent summary, not sufficient evidence for an additional pre-1 incident. This is an editorial inference from source agreement, not an approved canon decision.

## Style-checker availability

The repository tree at the PR head contains `10-ARCHIVE/legacy-source/_pipeline/config.json`, which specifies style thresholds and historical paths, but no `style_check.py` file anywhere in the novel tree. The full original script cannot be run from the checked-out repository contents. The prior config-based checks remain accurately described as direct regex/count checks, not a full checker execution.

## Gate disposition

- The chronology *evidence comparison* is complete. No archive source has been rewritten.
- The original checker execution remains unavailable because the script is absent.
- Most importantly, Chapter 1 v2 remains an unapproved rebuild candidate. The revision plan explicitly requires author acceptance/rejection before Chapter 2 rewrite. Internal editorial PASS is not author approval.
- No Chapter 2 draft was started. No canonical timeline, Story Book, legacy chapter, clue ledger, or progression ledger was changed.

## Next permitted action

Await author acceptance/rejection of Chapter 1 v2. After acceptance, proceed to Chapter 2 rebuild and a connected Chapters 1–5 review, while retaining this provenance note as evidence and leaving the historical story-bible timeline untouched until a canon decision is authorized.
