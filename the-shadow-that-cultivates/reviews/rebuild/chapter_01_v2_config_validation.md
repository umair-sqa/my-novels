# Chapter 1 v2 — Config Validation and Chronology Evidence

**Date:** 2026-12-08  
**Candidate:** `chapters/rebuild/chapter_01_v2.md`  
**Branch:** `rebuild/shadow-ch1-validation-gates`  
**Candidate blob SHA (Git object ID):** `361ba156f84da1e366118248019c73e50ace7436`  
**Status:** Validation evidence only. The candidate remains NOT author-approved and NOT canon-promoted.

## 1. Style-checker availability

The archived pipeline config is present at:

`10-ARCHIVE/legacy-source/_pipeline/config.json`

The configured `style_check.py` source is not present anywhere in the repository tree on this branch. Therefore the original checker could not be executed, and no claim of running that script is made.

To improve on the earlier partial regex check, the Chapter 1 applicable rules in the archived config were evaluated directly against the exact candidate text. Chapter-gated rules beginning at Chapter 11 or later were not applied to Chapter 1. The evaluator checked the configured per-1,000-word limits, max-count rules, process-word patterns, Chapter 1-applicable regex rules, sentence rules, curly quote requirement, body word count, and paragraph-length warning.

## 2. Results

| Check | Result | Threshold |
|---|---:|---:|
| Body words | 3,728 | minimum 3,000; target 3,100 |
| `did not` family | 3 / 0.805 per 1,000 | max 3.5 per 1,000 |
| `looked at` | 2 / 0.536 per 1,000 | max 1.2 per 1,000 |
| `the way` | 0 | max 0.6 per 1,000 |
| Em dash | 3 / 0.805 per 1,000 | max 1.5 per 1,000 |
| `didn't` max count | 0 | max 15 |
| `very` max count | 4 | max 8 |
| Configured process/review terms | 0 | none |
| Chapter 1-applicable blocking regex rules | 0 hits | no blocking hits |
| Chapter 1-applicable sentence-rule warnings | 1 hit | warning only: orthodox spark/ember gone for good |
| Straight apostrophe/double quote violations | 0 | 0 |
| Paragraphs over 70 words | 0 | warning target: none |

**Result:** All Chapter 1-applicable blocking config checks pass. One configured sentence warning is expected in context: the candidate shows the ordinary dawn spark failing; it does not show the spark recovering. The later Chapter 16 permanent-loss rule is not being applied retroactively to Chapter 1.

This is a direct config-based validation, not an execution of the missing original script. The Git blob ID above is not a SHA-256 digest.

## 3. Timeline source comparison

### Source A — archived tracking timeline v4

Path: `10-ARCHIVE/legacy-source/worldbuilding/tracking/timeline.md`

It places the ditch incident on **Day 0 night**, before the dawn drum, and records the runner's broken arm and the dawn lamp check (24/24 bunks) as the Chapter 1 sequence.

### Source B — archived story-bible timeline

Path: `10-ARCHIVE/legacy-source/worldbuilding/story-bible/story_bible/timeline.md`

It records:
- **Pre-1, Day 0 night:** shadow twitches; Shen Li braces the shutter.
- **Chapter 1, Day 1 pre-dawn → morning:** shadow breaks the runner's arm; Fen witnesses; Shen Li binds the wound; drill and Mei's observation follow.

### Source C — promoted legacy Chapter 1

Path: `07-CHAPTERS/CHAPTER-0001-the-shadow-stood-first.md`

The prose places the shadow's independent standing and the ditch incident around the third night bell. It then continues through the aftermath and the pre-dawn/dawn checks. It does not establish a clearly separate earlier night in which the shadow merely twitched.

### Candidate v2

The candidate retains the third-night-bell incident before the dawn drum and shows the subsequent dawn lamp and spark checks. Chapter 2's line about the warden watching Shen Li's ember die at dawn consequently has an on-page referent.

## 4. Reconciliation status

**Confirmed:** The two archived timeline documents label the opening-night sequence differently and the story-bible timeline includes a separate `Pre-1` shadow-twitch entry that is not clearly separable from the first independent movement in the promoted Chapter 1 prose.

**Plausible interpretation, not canon:** The Day 0 night / Day 1 pre-dawn difference may partly be a midnight date-boundary convention. That alone does not resolve whether the `Pre-1` twitch is a distinct earlier event or a duplicated/obsolete timeline entry.

**Do not do:** Do not add a new prior-night incident, delete the `Pre-1` entry, or rewrite either archived timeline based on inference.

**Safe working boundary:** Keep the candidate's explicit sequence—third night bell, ditch incident, pre-dawn aftermath, dawn lamp check, dawn spark check—as a draft-only chronology. Preserve both archive sources unchanged. The candidate does not require an author-level historical reconciliation to retain its internally legible Chapter 1 → Chapter 2 handoff, but the provenance discrepancy remains open for canon cleanup.

## 5. Gate decision and next step

- Chapter 1 v2 configured style validation: **PASS (Chapter 1-applicable rules)**.
- Original script execution: **UNAVAILABLE** (script absent from repository tree).
- Chapter 1 → Chapter 2 state/chronology handoff: **PASS WITH LOW-SEVERITY POST-DRUM SCRAMBLE TRANSITION WATCH**, as recorded in the existing review.
- Archive chronology provenance: **OPEN**, with evidence now localized.
- Author approval / canon promotion: **NOT GRANTED**.

The next creative gate remains author acceptance or rejection of the Chapter 1 v2 candidate. Do not start a Chapter 2 rewrite or promote the candidate merely because the mechanical and internal editorial checks pass.
