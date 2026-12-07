# Chapter 1 v1 — Independent Validation Report

**Draft:** `chapters/rebuild/chapter_01_v1.md`  
**Reviewed against:** rebuild mandate, reader promise, shadow progression system, canon/continuity notes, opening-20 plan, legacy story timeline, shadow timeline, clue ledger, legacy shadow rules, and legacy style configuration  
**Review date:** 2026-12-07  
**Status:** **REVISE BEFORE APPROVAL**  
**Manuscript status:** No chapter text changed. This report does not promote the candidate or replace the promoted legacy Chapter 1.

## 1. Executive verdict

The candidate is a strong opening and its central premise is clear. It should remain the rebuild candidate, but it is **not ready for author approval or promotion yet**.

The cold-read simulation confirms that the reader can identify the failed orthodox cultivation, the independently acting shadow, the physical danger, the immediate cost, Shen Li's moral choice, and the warning hook. The progression gain is visible but could be more legible. The most important blockers are a timeline handoff mismatch with Chapter 2 and mechanical style failures.

**Reader-test limitation:** This is a cold-read assessment of the chapter text, with worldbuilding explanations withheld during the reader-facing pass. It is not feedback from an external human beta reader or measured audience data.

## 2. Cold-reader pass

| Question | Result | Evidence |
|---|---|---|
| Is the protagonist's disadvantage clear? | PASS | The opening states that Shen Li fails to make a spark and explains the material consequences of remaining at the bottom of the sect. |
| Is the shadow's independent action unmistakable? | PASS | It sits up and stands while Shen Li remains still, then leaves the bunk area without his direction. |
| Is there an immediate practical danger? | PASS | The shadow approaches the shutter and later intervenes in the assault on Fen. |
| Does the event have a physical consequence? | PASS | The runner's wrist/arm is injured, Zhao is knocked into the mud, and Shen Li feels the force through his ribs. |
| Is the cost understandable? | PASS | Shen Li loses specific details of the incident, including the spear angle, Zhao's first words and his own route down the bank. |
| Does Shen Li make a meaningful choice? | PASS | He chooses to help Fen and bind the injured runner despite the risk of being connected to the incident. |
| Is the progression gain identifiable? | PARTIAL | The shadow returns with a denser outline and the narration says it has eaten something. A reader can infer growth, but the text does not make the before/after density change explicit enough to distinguish advancement from a temporary visual effect or residue. |
| Is the final hook effective? | PASS | The warning in Shen Li's own handwriting creates a concrete new question and changes how the reader interprets the shadow's behaviour. |

### Reader-facing improvement

At the moment the shadow first stands, its shape is described as a boy of Shen Li's height. After the ditch incident, it is described as denser than the surrounding night. The change is inferable, but the baseline is weak.

**Suggestion:** Add one concise visual comparison showing how its outline has changed since it first stood. Do not explain the origin, assign a rank, or add a new ability.

## 3. Shadow-system and canon checks

| Rule / element | Result | Notes |
|---|---|---|
| Orthodox cultivation remains separate | PASS | The failed spark is presented as an ordinary cultivation failure. The shadow's gain is not described as an orthodox rank increase. |
| Independent shadow action | PASS | Clearly demonstrated. |
| Shadow-to-shadow contact | PASS WITH CLARITY NOTE | The latch strip is manipulated through its cast shadow; the runner's wrist is affected through the shadow of his arm. These follow the contact-based model. |
| Zhao's physical impact | CLARIFY | The shadow tangles with Zhao's shadow, then moves to the runner's wrist. Zhao is subsequently struck from the side, but the exact contact path causing his fall is not explicit. The reader can follow the action, but the causal mechanism is less clear than the runner's injury. |
| Early range | PASS | The shadow acts at approximately fifteen paces. Shen Li experiences rib/eye strain, consistent with strain beginning around ten to fifteen paces and an early maximum near twenty. |
| Firelight vs steady light | PASS WITH READER-CLARITY NOTE | The shadow does not flicker with torch flame, and the flame does not pin it. Later, steady moonlight pins it. This matches the distinction between unstable firelight and steady light. Shen Li's early conclusion that it simply “does not like light” is a provisional theory; the later moonlight test usefully refines it. |
| Memory cost | PASS | The loss affects specific memory edges rather than conveniently erasing the whole event. No restoration rule is introduced. |
| Knot-cord | PASS | The counts progress from five to six, while the unexplained pre-existing knot remains unexplained. This is consistent with the established early cord state. |
| Moral constraint | PASS | Shen Li prevents the shadow from continuing its attack and helps the injured runner. |
| Daylight restriction | PASS | No daylight possession or unapproved daylight ability is introduced. |
| Warning wording | PASS | The final warning matches the wording preserved in the legacy Chapter 1: “IF IT STANDS UP, DON'T FOLLOW IT.” |

## 4. Continuity blockers

### [C1-01] The opening moves the ditch incident, but the project timelines still describe the legacy chronology
**Severity: HIGH**

The candidate now opens at dawn with a failed spark check, then places the shadow incident at the third night bell, followed by the next dawn's lamp check and ranks.

The legacy story-bible timeline places the ditch incident in the Day 1 pre-dawn-to-morning block. The shadow tracking timeline is more explicit: it places the ditch incident on Day 0 night, before the dawn drum, with the lamp check afterward. Those timelines have not been reconciled with the new opening's added dawn-before-the-incident sequence.

**Required action:** Once the candidate's chronology is accepted, update both timeline records and any dependent day labels. Do not silently preserve the old Day 0 / Day 1 labels.

### [C1-02] Chapter 2 refers to a dawn spark failure that Chapter 1 does not show at its ending
**Severity: HIGH**

The existing Chapter 2 says the warden watched Shen Li's ember die “at dawn.” The rebuilt Chapter 1 shows a failed spark check at its opening dawn, then reaches another dawn after the night incident. It shows the morning ranks at that second dawn, but does not explicitly show the spark/ember check there.

The Chapter 2 reference most naturally points to the dawn immediately before its midday opening, so the handoff currently leaves the reader to infer an off-page check.

**Required action:** Either show the second dawn's failed spark check briefly in Chapter 1, or revise Chapter 2 so its reference clearly points to an event actually shown or deliberately established. Do not rely on an ambiguous off-page repeat.

### [C1-03] The prior-self warning is not recorded in the current clue ledger
**Severity: MEDIUM**

The final warning is a major long-range mystery clue, but the current shadow clue ledger does not appear to record its wording, location, first appearance or intended payoff.

**Required action:** Add it to the clue/reveal ledger when the author approves the candidate or explicitly accepts the clue as retained canon. Record the exact wording and keep its author/origin unresolved.

## 5. Mechanical style validation

The checks below were applied to the exact fetched candidate text using the legacy `_pipeline/config.json` rules and style guidance. This was a config-based regex check; the original Python script was not run in a local checkout, so this is not represented as a complete execution of `style_check.py`.

**Word count:** 3,615. This is above the 3,000-word minimum and the 3,100-word target.

| Check | Result | Evidence |
|---|---|---|
| `did not` / `didn't` rate | FAIL | 16 occurrences; 4.43 per 1,000 words, above the configured 3.5 maximum. Reduce to no more than 12 occurrences at this length. |
| `looked at` rate | PASS | 2 occurrences; 0.55 per 1,000 words, below 1.2. |
| `the way` rate | PASS | 0 occurrences. |
| Em dash rate | PASS | 4 occurrences; 1.11 per 1,000 words, below 1.5. |
| `very` count | PASS | 4 occurrences; maximum 8. |
| Curly punctuation | FAIL | 37 straight apostrophe characters remain. The legacy config's curly-quotes-only rule rejects straight apostrophes as well as straight quotation marks. Convert prose apostrophes to curly apostrophes. |
| Long paragraphs | REVISE | Three prose paragraphs exceed the voice guide's “rarely over ~70 words” guidance (71, 74 and 84 words). Split where the idea or beat naturally turns. |
| US spelling | PASS | No “grey” spelling found in the candidate. |
| Chapter length | PASS | Above both minimum and target. |

### Mechanical fixes required

1. Convert all straight apostrophes to curly apostrophes, including contractions and possessives.
2. Reduce the `did not` / `didn't` family from 16 to 12 or fewer without merely replacing each instance with another repetitive negative construction.
3. Split the three paragraphs over 70 words where the beat changes.
4. Re-run the complete style checker against the exact revised file and retain its SHA-256 output.

## 6. Warning and rule interpretation

- The torch/firelight observation is not a contradiction: the shadow remains steady under flickering firelight, while steady moonlight later pins it.
- The line “It does not like light” reads as Shen Li's provisional interpretation, not as a confirmed universal rule. The moonlight test then narrows his understanding.
- The runner's injury is causally legible through shadow contact. Zhao's fall needs a slightly clearer physical path.
- “It had eaten something, and it was keeping it” is evocative, but should remain a character-level inference rather than an explanation of the shadow's origin.

## 7. Required actions before approval

| Priority | Action | Gate |
|---|---|---|
| High | Reconcile the new Day 1 dawn → third night bell → following dawn sequence with both timeline files | Continuity |
| High | Resolve the second-dawn spark-check handoff to Chapter 2 | Continuity |
| High | Fix straight apostrophes and the configured `did not` rate | Mechanical style |
| Medium | Make the density increase more clearly comparative | Progression readability |
| Medium | Clarify the shadow's causal contact with Zhao | Action readability |
| Medium | Add the warning to the clue ledger after author approval | Mystery tracking |
| Low | Split the three paragraphs over 70 words | Prose rhythm |

## 8. Final decision

**Keep Chapter 1 v1 as the rebuild candidate, but do not promote it yet.**

The premise, hook, moral choice and memory cost work. The remaining issues are fixable and do not justify restarting the chapter. Resolve the timeline and Chapter 2 handoff first, make the progression gain unmistakable, apply the mechanical fixes, then rerun the complete quality gate.

**No manuscript chapter, legacy source file, timeline, clue ledger or canon record was changed during this validation.**
