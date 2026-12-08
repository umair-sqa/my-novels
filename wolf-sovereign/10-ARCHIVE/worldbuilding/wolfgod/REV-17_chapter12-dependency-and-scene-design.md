# REV-17 — Chapter 12 Dependency and Scene-Design Package

**Date:** 2026-12-08  
**Branch:** main  
**Status:** PROPOSAL ONLY — NOT CANON; NOT AN AUTHORIZED DRAFTING PLAN  
**Scope:** Reconcile the current Chapter 10–11 candidates and the Draft 0.3 Chapter 12 outline; identify the exact dependencies that prevent safe drafting; develop story-serving options for the Level 4 confrontation and a provisional scene architecture.

This package does not modify the Story Book, Rules Sheet, full outline, decision register, active manuscript, or existing chapter candidates. It is a decision package, not an attempt to turn Draft 0.3 into an approved outline.

---

## 1. Source reconciliation and authority

### Sources inspected on current main

**Project and authority**
- `README.md`
- `01-NOVEL-BRIEF.md`
- `02-STORY-BOOK.md` v0.8.2
- `03-WORLD-AND-SETTING.md`
- `04-CHARACTERS.md`
- `05-STORY-STRUCTURE.md`
- `06-FULL-OUTLINE.md` Draft 0.3, explicitly not approved as a whole
- `10-ARCHIVE/pipeline/decisions.md`
- `10-ARCHIVE/pipeline/config.json`
- `10-ARCHIVE/pipeline/continuity.md`
- `10-ARCHIVE/worldbuilding/wolfgod/rules_sheet.md`
- `10-ARCHIVE/worldbuilding/wolfgod/open_questions.md`
- `10-ARCHIVE/worldbuilding/wolfgod/rank_mechanics.md`
- `10-ARCHIVE/worldbuilding/wolfgod/REV-12_progression-and-core-resource-design.md`
- `10-ARCHIVE/worldbuilding/wolfgod/REV-13_level4-aura-and-body-transition-design.md`

**Chapter material**
- Active manuscript inventory: six published chapters; Chapter 6 text was directly inspected in `07-CHAPTERS/CHAPTER-0006-new-skin.md`.
- Chapter 7, 8, and 9 plans under `10-ARCHIVE/pipeline/plans/`.
- Chapter 10 plan `ch10_plan.md` and candidate `_pipeline/drafts/chapter_10_v2.md`.
- Chapter 11 plan `ch11_plan.md` and candidate `_pipeline/drafts/chapter_11_v3.md`.

The config's `chapters_dir` is relative to the older pipeline workspace; the standard project README separately identifies `07-CHAPTERS/` as the active manuscript location. Do not confuse archived pipeline candidates with published manuscript files.

### Method modules applied

From the Novel Prompt Book:
- `docs/USAGE.md`: authorial control, modular task selection, scene-by-scene drafting, continuity and revision order.
- `prompts/02-planning/structure-and-outline.md`: causal outline, turning points, character/subplot progression, and provisional event labels.
- `prompts/03-drafting/draft-scene.md`: POV, goal, resistance, changed exit state, embodied detail, causality, restraint, and no silent invention.
- `prompts/08-storytelling-craft/storytelling-quality-audit.md`: orientation, character presence, immersion, exposition, emotional movement, tension, transitions, and ending value.
- `prompts/05-continuity/worldbuilding-consistency-audit.md`: physical rules, chronology, institutions, knowledge states, causal consequences, and bounded exceptions.
- REV-12/REV-13's referenced coherent power-system, progression, and worldbuilding design methods.

From the Novel Review Prompt Book:
- `guides/review-workflow.md`: intake, character/plot, pacing, worldbuilding, prose, serial review, revision/regression.
- `guides/reviewer-principles.md`: source precedence, evidence labels, preserve intent, diagnose before editing, downstream dependencies.
- `guides/evidence-and-severity.md`: severity separated from confidence.
- `prompts/05-web-novel-serial-review/chapter-and-batch-retention-audit.md`: chapter value, progression reward/cost, hooks/payoffs, and retention-risk hypotheses rather than invented analytics.

### Current authorization boundary

- AD-1, AD-2, and AD-3 explicitly authorize default-based planning/drafting and the full four-stage gate for Chapters 7–9.
- Chapter 10's plan says the author asked to draft Chapter 10; Chapter 11's plan says the author asked to draft Chapter 11. Those are recorded as DEFAULT plans, not canon.
- No Chapter 12 plan was found at `10-ARCHIVE/pipeline/plans/ch12_plan.md` or the previously checked chapter-plan path.
- The full outline is Draft 0.3 and says it is not approved as a whole.
- R-42 and its addenda require explicit author approval before any proposal becomes canon.

Therefore, Chapter 12 may be designed as a proposal, but it must not be drafted or treated as structurally authorized merely because its beats appear in Draft 0.3.

---

## 2. Evidence ledger

### Confirmed canon / binding direction

- Levels 1–3 are basic mortal levels; Levels 4–6 are super-being levels; Levels 7–9 are Demi-Gods.
- Every being produces Aura at Level 4.
- Seven Aura types are named: Chaos, Order, Magic, Physical, Psychic, Soul, Elemental. Their detailed capabilities are not canonically defined.
- The Level 7 source statement involving a choice and Chaos is truncated; it does not establish the complete choice mechanism.
- Chapters are at least 3,000 words.
- Every promotion must be seeded earlier and cost something.
- Only Umair's explicit approval canonizes a proposal.

### Manuscript-established

- Ash has a crooked, painful forepaw; it has not been healed by his increased speed or hearing.
- The hum/heat began around the river rescue and persists through Chapter 6.
- Chapter 6 shows short speed bursts, unusually separated hearing, and hunger after exertion.
- The hum has not been identified as Aura, assigned a type, or stated to be a level change.
- Ash buried a strip of meat from the elders' carcass. Chapter 6 records his gut rejecting a first bite.
- Chapter 6 ends with Ash following the pack across an open slope, still limping, while Burr's scent has become denser and unfamiliar.

### Existing candidate / plan facts, not canon

- Chapter 10 v2 follows the plan in which Ash retrieves and eats the buried strip, becomes feverish later, and is hidden by Hale. The plan expressly prohibits attributing the fever or any change to the meat.
- Chapter 10's plan says Ash keeps a scrap of an ordinary ground bird for later. It is not identified as an aura-bearing resource.
- Chapter 11 v3 follows the thaw, Hale being indicated as the young one expected to stand when the strangers return, Ash scouting a gap toward the high rocks, Burr discovering the excursion and remaining silent, and the mother's unexplained climbing fragment.
- Chapter 11's plan says the bird scrap remains buried.
- Chapter 12's Draft 0.3 outline proposes Ash defending Hale, Sedge being killed by Thorn, a Level 4 awakening, Physical Aura, a first humanoid shift, and Ash's exile. These are outline proposals, not established canon.

### Unknown

- Whether Ash's hum is related to Aura.
- Whether Ash's Level 4 affinity is Physical.
- Whether L4 changes wolf anatomy.
- Whether a resource is required, optional, useful, or irrelevant to advancement.
- Whether the bird scrap has any special property.
- What caused Chapter 10's fever.
- Whether Thorn's confrontation, Sedge's death, or the escape sequence must occur exactly as outlined.
- What formal authority Old Brand has at this point and why exile is an available response.
- Whether the strangers' return is governed by the same terms as the earlier meat-giving.

---

## 3. Critical dependency findings

### REV17-01 — The Chapter 10 resource continuity does not match the outline's Chapter 12 wording

- **Type:** Continuity / Progression system
- **Severity:** High for drafting; **Evidence:** Confirmed
- **Location:** Draft 0.3 level-up ledger and Ch12 beat 5; `ch10_plan.md`; `ch11_plan.md`
- **Observed evidence:** Draft 0.3 says Ash eats a hoarded core during the Chapter 12 fight. The Chapter 10 plan instead has him keep an ordinary ground-bird scrap; the strip is eaten and the fever is kept causally separate. Chapter 11 explicitly keeps the bird scrap buried.
- **Why it matters:** The Chapter 12 outline currently assumes a special resource that the Chapter 10 candidate has not established. Calling the bird scrap a core or aura resource now would silently rewrite the preceding chapter and violate the deliberate separation between the strip, fever, and progression.
- **Recommendation:** Do not make the bird scrap a core by implication. Keep it ordinary unless Umair explicitly approves a resource identity and its rules. If a resource is required for L4, reconcile the earlier outline/candidate relationship through an authorized structural decision before drafting.
- **Dependencies:** Chapter 10, Chapter 11, D-10, Q1, REV-12, and the L3→L4 ledger row.

### REV17-02 — The L4 trigger is not yet a complete, approved causal chain

- **Type:** Progression / Worldbuilding
- **Severity:** High for drafting; **Evidence:** Confirmed
- **Location:** Rules Sheet R-7 to R-9; REV-12; REV-13; Draft 0.3 L3→L4 row
- **Observed evidence:** Canon establishes Aura production at Level 4, but not the trial grammar, resource requirement, aura affinity, or anatomy change. REV-12 and REV-13 are explicitly proposals.
- **Why it matters:** The chapter's climax cannot safely treat the fight, the meal, the death, and the transformation as one unexplained causal bundle. Readers need a legible event, while the author must retain control over the rules.
- **Recommendation:** Choose the progression model and L4 architecture before drafting. Do not state that the hidden strip, bird scrap, fever, grief, or a particular injury causes L4.

### REV17-03 — The exile consequence lacks a fully specified political cause

- **Type:** Plot / Institution / Character agency
- **Severity:** Medium; **Evidence:** Likely
- **Location:** Draft 0.3 Chapter 12 beat 6; Chapter 11 candidate/plan
- **Observed evidence:** The outline says Ash is exiled by Old Brand “to keep the peace” after Thorn kills Sedge and Ash awakens. Chapter 11's plan has the young wolf already sorting patrols while the rough voice is weakening, but neither the candidate nor plan establishes the exact limits of Old Brand's authority.
- **Why it matters:** If the pack's leader can exile Ash immediately after Thorn kills a pack member, the decision needs a credible motive and enforcement mechanism. Otherwise the ending may feel like a plot convenience.
- **Recommendation:** Keep the exile outcome provisional. The strongest option is a coerced political settlement: Old Brand chooses the least immediate bloodshed and gives Thorn the result he wants, exposing Old Brand's weakness rather than making him suddenly omnipotent. This still requires an explicit plan-level decision and must not be narrated as established pack law.

### REV17-04 — Sedge's death needs agency and a clear tactical cause

- **Type:** Character / Plot
- **Severity:** Medium; **Evidence:** Possible
- **Location:** Draft 0.3 Chapter 12 beats 3–5
- **Observed evidence:** The outline states that Sedge intervenes and Thorn kills her, but does not specify the exact action that makes the death inevitable or what she is trying to protect.
- **Why it matters:** Her death is the emotional hinge of Ash's loss. If she simply steps into the scene to be killed, the event risks functioning only as a trigger for his power-up.
- **Recommendation:** Give Sedge a concrete objective independent of Ash's advancement: physically block Thorn from reaching Hale long enough for Hale to escape the immediate attack. Thorn kills her deliberately to remove that obstacle. Ash's arrival should not make her sacrifice pointless, and her death must not be described as the price that mechanically purchases his level.

---

## 4. Level 4 design choices — recommendation, not canon

### A. Aura and body architecture

| Model | Result | Strength | Cost / failure mode |
|---|---|---|---|
| A — Aura only | Ash manifests Aura but remains quadrupedal | Cleanest separation between energy and anatomy; preserves animal-centred identity | Does not deliver the outline's proposed humanoid adaptation arc |
| B — Coupled dual-form | L4 grants Aura and capacity to reconfigure one body between wolf and humanoid configurations | Strongest visible progression; produces tactical, sensory, social, and recovery consequences | Requires careful limits on shifting, injury, balance, equipment, and sensory trade-offs |
| C — Independent maturation | Humanoid form develops through species biology, separate from Aura | Allows species-specific development | Adds a second progression clock and weakens L4 as a clear turning point |

**Recommendation: Model B**, consistent with REV-13, if Umair wants the current Arc 2 premise. It is not canon and should be rejected if the animal-centred experience is more important than the transformation arc.

### B. Physical Aura capability envelope

If Physical is approved for Ash, keep it narrowly biological:

**Can potentially do**
- Reinforce Ash's own muscles, connective tissue, and skeletal load paths for brief exertion.
- Improve coordination and reduce wasted movement.
- Support repair when he has food, water, warmth, and rest.
- Later, focus reinforcement on a selected movement or body region.

**Cannot do**
- Project force at a distance.
- Manipulate another body.
- Heal instantly, regrow a limb, resurrect, or erase the crooked paw.
- Ignore leverage, momentum, terrain, fatigue, or starvation.
- Grant fighting technique or immediate humanoid coordination.

The first awakening should be unstable and poorly controlled. Aura access is not mastery.

### C. Dual-form rules under Model B

- One organism, one mass, one injury history; no duplicate body or storage space.
- Transformation takes time and interrupts movement.
- The first shift is involuntary or only weakly directed.
- Wolf form retains the best ground-level scent work, four-limbed sprinting, and familiar locomotion.
- Humanoid form grants hands and reach but initially loses sprint stability, fine-motor control, and efficient low-ground scent tracking.
- The old paw injury persists and may be loaded differently, not cured.
- Clothing and carried objects do not transform automatically.
- A shift cannot reset restraints, wounds, or fatigue.

### D. Cost and failure model

The first transition may cause specific fractures, joint displacement, muscle tearing, shock, and loss of coordination. It must not be a decorative pain paragraph followed by full combat capability.

Recovery requires calories, fluids, warmth, and time. A forced second shift during recovery risks worsening alignment or leaving Ash partially reconfigured and unable to move safely. Later practice may reduce wasted motion and collateral injury, but should not erase every cost.

---

## 5. Progression and resource choices

### Model 1 — Trial only

Readiness plus a meaningful threshold demand produces advancement; no resource is needed.

- **Strength:** clean causality and maximum character agency.
- **Risk:** D-10's resource economy becomes unnecessary and the outline's stored-resource payoff must change.
- **Use if:** Umair wants progression to be earned entirely through adaptation and action.

### Model 2 — Resource-triggered

A special resource initiates the transition.

- **Strength:** concrete, legible reward and a clear reason to pursue dangerous prey.
- **Risk:** creates a farming exploit; makes eating more important than readiness; contradicts Chapter 10's “meat does nothing” guardrail if retroactively attached to the strip.
- **Use if:** Umair explicitly wants a resource-driven progression system and is willing to revise the earlier causal setup.

### Model 3 — Readiness + threshold demand + optional catalyst + cost

Readiness makes advancement possible; a related trial exposes the old body's limit; a compatible resource may support preparation but cannot replace readiness or the demand; the transition has a cost.

- **Strength:** integrates survival, mastery, ecology, and resource economy without making food an automatic level-up button.
- **Risk:** can become a visible four-step formula if every chapter repeats the same sequence.
- **Use if:** Umair wants resources to matter without being sufficient.

**Recommendation: Model 3**, as in REV-12, with an important Chapter 12 restriction: do not use the bird scrap as a catalyst until its identity and function are explicitly approved. The cleanest current staging is that Ash's confrontation supplies the threshold demand; whether a resource is involved remains a separate author decision.

---

## 6. Sedge's death — competing dramatic models

| Model | What happens | Strength | Risk |
|---|---|---|---|
| A — Deliberate block | Sedge blocks Thorn's path to Hale; Thorn kills her to remove the obstacle | Gives Sedge agency and Thorn a comprehensible tactical choice | Must be staged clearly so Ash's rescue still matters |
| B — Collateral death | Sedge is struck during a chaotic fight | Fast, tragic, unpredictable | Weakens Thorn's responsibility and Sedge's agency |
| C — Ash-caused misdirection | Ash draws Thorn toward Sedge or makes a tactical error that exposes her | Strong guilt and a costly mistake | Risks making the mother a punishment for Ash's choice; needs careful moral framing |

**Recommendation: Model A.** Sedge chooses to hold a physical line because she knows Hale cannot outrun Thorn in the open. Thorn deliberately removes her. Ash reaches the conflict too late to prevent the killing but soon enough to change the outcome for Hale. This gives the scene two distinct consequences: the loss is irreversible, while the rescue is still earned.

Do not have Sedge explain the tribute mystery, the climber legend, or Ash's hum in her final moments. Her death should not conveniently answer any open thread.

---

## 7. Provisional Chapter 12 scene architecture

**Status: PROPOSED ARCHITECTURE ONLY. Not an approved plan and not permission to draft.** It preserves the broad Draft 0.3 event sequence while marking unresolved choices rather than pretending they are settled.

### Scene 1 — The stones before the return
- **POV:** Ash, close third.
- **Goal:** stay near Hale and understand the immediate arrangement of the adults and strangers.
- **Conflict:** the pack's practiced submission and Ash's limited strength.
- **Stakes:** Hale's immediate safety and Ash's ability to act without exposing himself.
- **Change:** the escape route is no longer merely a route; someone must choose to use it.
- **Continuity:** moon remains decorative only; no new calendar mechanics.

### Scene 2 — The escape attempt
- **Goal:** get Hale through the previously scouted gap.
- **Conflict:** the route is narrow, wet/thawing, and not suited to a group moving together.
- **Stakes:** separation, noise, and the risk of being intercepted.
- **Change:** Burr's earlier silence resolves into an action only if the author retains the outline's betrayal beat.
- **Continuity:** do not make Burr omniscient; he knows only what he discovered in Chapter 11.

### Scene 3 — Thorn intercepts
- **Goal:** Ash must keep Thorn away from Hale long enough to open a path.
- **Conflict:** Thorn is larger, more experienced, and (in the outline proposal) already L4.
- **Stakes:** Ash cannot win by raw force; terrain and timing must matter.
- **Change:** Ash chooses loose scree or another previously established feature as a tactical tool.
- **Continuity:** do not display a new aura ability for Ash before the L4 event. Thorn's frost/Elemental affinity remains an outline proposal, not canon.

### Scene 4 — Sedge's intervention
- **Goal:** Sedge buys Hale time by physically blocking Thorn.
- **Conflict:** Thorn removes the obstacle deliberately.
- **Stakes:** Sedge's life; Hale's escape; Ash's ability to keep acting after witnessing the death.
- **Change:** Ash loses the protection and social anchor of his mother.
- **Continuity:** no final exposition, no explanation of M-1/M-2/M-5, no “sacrifice purchases a level” framing.

### Scene 5 — Threshold and first manifestation
- **Goal:** Ash acts despite being physically outmatched.
- **Conflict:** the old body cannot perform the required action; the injured paw remains a real limit.
- **Stakes:** Hale's survival and Ash's own body.
- **Change:** if the author approves L4 and Model B, Aura manifests and the body begins its first reconfiguration. The transformation must interrupt or compromise the fight, not instantly solve it.
- **Continuity:** do not explain the earlier hum or second heartbeat as Aura unless separately approved. Do not attribute the fever to the strip or the L4 event to the bird scrap without an approved resource rule.

### Scene 6 — Immediate aftermath and exile
- **Goal:** Ash must understand what remains possible after the confrontation.
- **Conflict:** Old Brand, Thorn, and the pack's survival interests.
- **Stakes:** Ash's place in the pack, Hale's position, and whether anyone can protect him.
- **Change:** the pack's response makes exile a political outcome rather than an arbitrary authorial punishment.
- **Continuity:** the reason for exile, Old Brand's authority, and Thorn's standing need a defined plan-level decision before prose is written. End on the physical transition toward the Barrens only if that transition is retained.

### Serial-chapter value

The chapter's value should come from the convergence of three promises: Ash's attempt to protect Hale, the cost of the pack's hierarchy, and the first canon-level Aura threshold. A cliffhanger is unnecessary. The ending can be a consequence-driven departure if the chapter has delivered the emotional and progression turn.

---

## 8. Decision package — recommended order

These are the decisions Umair must explicitly approve before Chapter 12 drafting:

| Decision | Recommendation | Why it is a dependency |
|---|---|---|
| REV17-A: L4 architecture | Model B, coupled Aura + dual-form | Defines what physically happens in the climax and Arc 2 |
| REV17-B: Ash's L4 affinity | Physical, narrowly bounded | Defines the first capability and its costs |
| REV17-C: progression grammar | Model 3, readiness + threshold demand + optional catalyst + cost | Prevents the meal, fever, trial, and level-up from collapsing into one unexplained cause |
| REV17-D: bird scrap | Remains ordinary until proven otherwise; do not call it a core | Resolves the Chapter 10 / Chapter 12 continuity mismatch |
| REV17-E: Sedge's death | Deliberate block; Thorn kills her to remove the obstacle | Preserves her agency and gives Thorn a causal action |
| REV17-F: exile | Coerced political settlement, not an unexplained decree | Makes the chapter's exit state credible |
| REV17-G: Chapter 12 scope | Approve a dedicated scene plan before drafting | Draft 0.3 is not approved as a whole |

These are recommendations, not recorded decisions. No row becomes canon by appearing in this table.

---

## 9. Downstream dependency map

- **Chapter 13:** depends on the body model, recovery cost, and whether Ash can shift involuntarily after exile.
- **Chapter 14:** depends on whether Lichen can perceive Aura and what Soul Aura is allowed to sense; do not use her to explain the hum automatically.
- **Chapter 15:** depends on the humanoid form's actual hand, balance, and scent trade-offs if Model B is approved.
- **Chapter 16–19:** depend on the progression grammar and whether resources are required, optional, or unrelated.
- **Chapter 23:** depends on whether costs and injuries persist across multiple levels.
- **Chapter 33–35:** depends on the separate unresolved Level 7 choice and refusal mechanism. REV-17 does not solve that system.

---

## 10. Review verdict and next safe action

### Verdict
- **Chapter 12 drafting:** BLOCKED by unapproved outline structure and unresolved L4/resource dependencies.
- **Chapter 12 planning:** useful to continue as a clearly labelled proposal; this package supplies the provisional architecture.
- **Chapter 10–11:** their existing candidates and DEFAULT plans remain separate from published prose. Their diagnostic reviews do not promote them.
- **Story Book / Rules Sheet:** unchanged.
- **Full outline:** unchanged.
- **Active manuscript:** unchanged.

### Next safe action
Umair reviews REV17-A through REV17-G. After explicit approval, record only the approved choices in the decision register, build the formal Chapter 12 scene plan from the approved outline, and then draft scene by scene. Until then, preserve the current mysteries and do not draft Chapter 12.
