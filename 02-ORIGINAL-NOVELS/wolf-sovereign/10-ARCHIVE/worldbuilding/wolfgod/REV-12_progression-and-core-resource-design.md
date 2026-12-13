# REV-12 — Progression and Core-Resource Design Package

**Date:** 2026-12-08  
**Branch:** main  
**Status:** PROPOSAL ONLY — NOT CANON  
**Scope:** Levels 1–9 progression logic, readiness, trials, optional resource acceleration, consumption risks, costs, failure states, and dependencies for future chapter planning. This package does not revise the Story Book, approved canon, outline, or manuscript.

## 1. Source precedence and scope

Reviewed against the current main-branch:
- `02-STORY-BOOK.md` v0.8.2, especially §§1–3 and the canon/proposal distinctions.
- `03-WORLD-AND-SETTING.md` and its rules references.
- `06-FULL-OUTLINE.md` Draft 0.3, explicitly not approved as a whole.
- `08-CONTINUITY/CONTINUITY-LEDGER.md`, `OPEN-THREADS.md`, and `TIMELINE.md`.
- `10-ARCHIVE/pipeline/decisions.md`, `config.json`, `rules.md`, and the Chapter 7–8 DEFAULT plans.
- `10-ARCHIVE/worldbuilding/wolfgod/rank_mechanics.md` and `proposals_q1-20.md`.
- REV-10 and REV-11, including their active-manuscript/candidate distinction.

Method applied: Novel Prompt Book README's author-control and modular workflow; its worldbuilding consistency audit (physical/system capability, costs, exceptions, causality, and unknowns); progression-arc and serial-chapter design principles as reflected in the project's existing Q1 and Chapter 7–8 planning records. Review controls applied from Novel Review Prompt Book: ordered review workflow, reviewer principles, and evidence/severity guide. The exact workflow files inspected were `guides/review-workflow.md`, `guides/reviewer-principles.md`, and `guides/evidence-and-severity.md`, plus `prompts/05-continuity/worldbuilding-consistency-audit.md`.

This is a design proposal, not a claim that every archived chapter or every outline beat has been fully audited.

## 2. Evidence classification

### Confirmed canon / direction
- Levels 1–3 are the basic mortal band; 4–6 are super-being levels; 7–9 are Demi-God levels [Story Book §1.1; IL:L13–15].
- Aura appears at Level 4 [§2.1; IL:L37].
- Seven aura names are listed: Chaos, Order, Magic, Physical, Psychic, Soul, Elemental [§2.1; IL:L38–44]. Their full mechanics are not canonically defined.
- The Level 7 source line says beings “can choose” in connection with Chaos, but is truncated [§2.2; IL:L38].
- Umair's direction requires each promotion to be seeded earlier and to cost something (R-33 to R-36, recorded in project history); chapter minimum is 3,000 words (R-17).
- Canon freeze R-42: only Umair's explicit approval makes a proposal canon.

### Manuscript-established facts
- Ash's hum/heat appears during the river rescue and remains afterward; it accompanies improved performance but does not erase his crooked, painful forepaw (Continuity Ledger).
- Chapter 6 establishes exertion-linked hunger after a burst.
- Chapter 7 and 8 are archived candidates/plans under the AD-1/AD-2 Chapters 7–9 workflow, not active manuscript chapters. Chapter 8's DEFAULT plan deliberately keeps the second-heartbeat change unexplained and separates it from the subsequent meal.

### Existing proposals, not canon
- Q1 proposes readiness, a survived trial, optional resource acceleration, and a cost.
- D-10 proposes aura-bearing prey as a resource.
- The Chapter 8 plan's “second heartbeat” is a proposed felt-only change; its plan explicitly forbids saying that meat, the elk, or the trial caused it.
- The current outline's level-up ledger and all Q1–27 mechanics remain provisional where not explicitly approved.

### Unknown
- Whether every level-up requires a trial.
- Whether a resource is required, optional, or unrelated to advancement.
- What a “core” physically is and whether every aura-bearing creature has one.
- Whether eating a core can directly cause a level change.
- The exact L4 aura manifestation and transformation mechanism.
- Whether levels are strictly sequential for every species.
- The exact scope of recovery, poisoning, and lasting damage.

## 3. Design objective

Build one progression grammar that:
1. makes advancement legible through embodied changes rather than a status screen;
2. rewards preparation and demonstrated adaptation, not arbitrary danger;
3. allows resources to matter without turning eating into an automatic level-up button;
4. makes failure consequential but survivable enough to sustain a long serial;
5. supports the existing Ash arc without retroactively explaining his hum;
6. keeps L4 aura awakening distinct from L1–3 bodily progression and from the L7 Order/Chaos question.

## 4. Competing models

| Model | Rule | Strength | Main failure mode |
|---|---|---|---|
| A — Trial-only | Readiness plus a survived limit-test produces advancement; resources irrelevant | Clean, character-driven | Resource economy and D-10 become unnecessary; repeated trials may feel arbitrary |
| B — Resource-triggered | Consuming a potent core initiates advancement | Concrete progression reward | Farming/exploitation; makes meals mechanically decisive; risks contradicting Ch8 guardrail |
| C — Readiness + threshold trial + optional catalyst + cost | Readiness makes advancement possible; a relevant trial tests adaptation; resource can accelerate/reduce preparation but cannot replace readiness or trial; every successful step imposes a cost | Integrates body, action, economy and consequence while preserving agency | Requires careful distinction between catalyst and cause; can become overcomplicated if every step has four visible stages |

**Recommendation: Model C**, with one important refinement: the “trial” is not a universal ritual or an external test administered by an institution. It is a meaningful demand that exposes the current body's limit and requires a changed response. It may occur during ordinary survival, conflict, travel, or deliberate training. This avoids making every promotion look like the same arena fight.

## 5. Recommended progression grammar (PROPOSAL)

### Stage 1 — Readiness
Readiness is a sustained state, not a momentary feeling of excitement. The body has adapted enough that its current capacity is no longer wholly unstable. It is indicated by repeatable behavior across more than one scene: recovery, control, endurance, coordination, perception, or another capability relevant to the being.

- Readiness is necessary, not sufficient.
- A single lucky feat does not prove readiness.
- Readiness can be lost temporarily through illness, starvation, injury, exhaustion, or malnutrition.
- A character cannot reliably force readiness by repeatedly injuring themselves.

### Stage 2 — Threshold demand
A threshold demand places the character in a situation where the old capacity is insufficient. Success requires a changed adaptation, not simply more effort.

- The demand must be causally related to the capability being developed.
- It may be accidental or chosen.
- Survival alone does not guarantee advancement; the character must adapt rather than merely endure.
- A failed demand can still teach, but it does not award a level.

### Stage 3 — Optional catalyst
An aura-bearing resource may support the body's preparation or make the transition less difficult. It cannot create readiness, substitute for the threshold demand, or guarantee success.

Recommended resource interpretation:
- Ordinary food restores ordinary energy and supports recovery.
- A genuinely aura-bearing resource contains a usable concentration of power, but its usefulness depends on compatibility, preparation, dose, and the recipient's readiness.
- A “core” should be a specific anatomical/energetic structure only if Umair approves that concept. Until then, use the neutral term “resource” in design notes and do not put “core” into prose.
- Resource quality affects efficiency and risk, not the level awarded.

### Stage 4 — Integration and cost
A successful transition changes the body's stable baseline. The cost is not a random tax: it should be a predictable consequence of the kind of adaptation.

Possible costs (all proposals):
- temporary depletion and increased hunger;
- pain or loss of coordination while structures adapt;
- reduced access to a previous capability during transition;
- a lasting limitation when the character chooses an extreme adaptation;
- social exposure, resource debt, or vulnerability during recovery.

Not every level must use the same cost. Repeating identical hunger after every advancement would become a formula rather than progression.

## 6. Failure modes and edge cases

| Case | Expected result under recommended model |
|---|---|
| Resource consumed before readiness | No advancement. Possible nausea, fever, inflammation, disorientation or rejection proportional to dose/compatibility. |
| Ready character avoids all threshold demands | No advancement yet; readiness may persist, plateau, or decline depending on circumstances. |
| Unready character survives a dangerous event by luck | No automatic advancement. Survival is not proof of adaptation. |
| Ready character attempts a demand and fails | Injury, exhaustion, fear, or useful learning; no level awarded. |
| Ready character succeeds without a catalyst | Advancement remains possible; slower preparation or higher recovery burden is a viable cost. |
| Character consumes a large dose | Risk rises non-linearly; more is not always better. Severe poisoning can incapacitate or kill, but exact thresholds require species/resource rules. |
| Character consumes incompatible resource | Rejection or harmful symptoms; never silently convert incompatibility into a rare power-up. |
| Character is injured during a successful transition | Advancement may occur while injury remains. A new level does not automatically heal old damage. |
| Character is interrupted during integration | Partial destabilization or delayed recovery, not a free reroll. The exact failure outcome should be specified per species before use. |
| Two characters consume the same resource | No guaranteed equal result; readiness, compatibility and condition differ. |
| Resource is stolen or withheld | Creates social conflict and access inequality, not a universal mechanical lock unless approved. |

### Anti-exploit rules
1. No stacking unlimited doses.
2. No “consume more to skip levels”.
3. No resource duplication through a creature's death without ecological and availability consequences.
4. No safe mass-production assumption until ecology, reproduction and scarcity are designed.
5. No automatic recovery loop that makes injury meaningless.
6. No level increase merely because a chapter needs a cliffhanger.

## 7. What this means for the existing material

### Chapters 7–9
- Chapter 7 v2's editorial PASS and existing beta evidence apply only to that archived candidate/hash.
- Chapter 8's DEFAULT plan explicitly places the second-heartbeat event at the limit of the trial, then places eating in a separate later section. It explicitly says the meat does nothing and that no cause is named.
- Therefore, the recommended model must **not** be inserted as explanatory narration into Chapter 8. The plan's ambiguity is deliberate and currently safer than retroactive exposition.
- Chapter 9 must not infer a resource rule from Ash's hunger, the mark, or the pack's feeding order.

### Chapters 10–11
- Chapter 10's fever cannot be declared resource poisoning unless the reviewed manuscript establishes a relevant exposure and the author approves the mechanic.
- Chapter 11 v3's elapsed-time repair is only a focused regression check, not a full gate PASS. No progression explanation should be retrofitted into it on the basis of this package.

### Chapter 12 and later
- The Level 4 transition is a separate design problem: it introduces aura, and possibly a body-plan shift, not merely another L1–3 bodily step.
- Before planning an L4 chapter, define at minimum: what changes, what remains, how control is learned, what the cost is, what recovery requires, and what the character cannot yet do.
- The current L4 body/aura proposal must not be treated as approved just because it appears in the draft outline.

## 8. Downstream plot effects

If Model C is approved:
- resource access becomes a strategic and social advantage, not a guaranteed level-up;
- withholding or monopolizing resources can create conflict without changing the core rules;
- injuries can persist across level changes, protecting the credibility of Ash's paw;
- failed attempts remain narratively useful;
- characters can advance through different trials while sharing one consistent progression grammar;
- later aura types can have distinct integration costs without inventing separate advancement systems;
- the L7 Order/Chaos decision remains independent and must not be derived from this model.

Potential risk: readers may find the system vague if “readiness” and “threshold demand” are only asserted after success. Mitigation is to seed observable readiness indicators and demonstrate a failed or incomplete attempt before the first fully explained advancement. This is a craft recommendation, not a mandate to expose mechanics in early chapters.

## 9. Approval boundary and unresolved decisions

This package recommends Model C but does not decide:
- D-10 (whether aura-bearing prey is the chosen resource);
- Q1 (the advancement mechanism);
- whether “core” is an actual structure;
- whether the catalyst is optional for every species and every level;
- the detailed L4 aura/body transition;
- any L7 Order/Chaos mechanics;
- any unresolved mystery or outline beat.

Only Umair can approve these proposals. Until then, all recommendations remain PROPOSAL. No Story Book or rules-sheet edits are authorized by this report.

## 10. Review evidence and severity

| ID | Finding | Severity | Evidence | Recommendation |
|---|---|---|---|---|
| P12-01 | Q1's four-part progression model is coherent but not canon | High governance risk if presented as fact | Confirmed: Q1 is explicitly PROPOSAL | Keep in archive until explicit approval |
| P12-02 | Chapter 8 plan deliberately separates the second-heartbeat event from eating | High if revised to imply food caused the change | Confirmed: Ch8 DEFAULT plan guardrail | Preserve separation; do not explain retrospectively |
| P12-03 | “Core” anatomy and universal availability are not established | High system exploit risk | Unknown in Story Book and rank/progression records | Avoid the term in prose until defined |
| P12-04 | L4 aura/body transition remains a separate dependency | High for any chapter depicting L4 | Confirmed: aura begins at L4; detailed mechanics are proposal | Design L4 separately before drafting its transition |
| P12-05 | Chapter 10 fever's cause is not established by this design package | Medium continuity risk | Unknown without a full Chapter 10 review | Do not relabel it as poisoning |
| P12-06 | Readiness can become retroactive hand-waving if not seeded | Medium reader-comprehension risk | Likely craft risk | Show observable preparation and a meaningful failed attempt before explaining the system |

## 11. Scope limitations

- This is a systems-design package, not a full manuscript review.
- Chapters 1–6 were not re-edited in this cycle.
- Archived Chapters 7–11 were not re-reviewed in full; their status is taken from the current pipeline records and REV-10/REV-11.
- The full outline remains Draft 0.3 and is not approved as a whole.
- No actual reader analytics, platform data, or market evidence was supplied.
- No canon, manuscript prose, chapter plan, or outline structure was changed.

## 12. Next safe action

Use this package as the decision basis for Q1 and D-10. In parallel, design the L4 transition as a separate proposal, but do not draft Chapter 12 or promote any old Chapter 12 rewrite until its current outline dependencies and authorization are reconciled.
