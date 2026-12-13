# REV-21 — Chapter 29 proposal regression and dependency audit

**Date:** 2026-12-09  
**Branch:** `main`  
**Status:** DIAGNOSTIC COMPLETE / CH29 NOT CLEARED / NO PROSE DRAFTED  
**Scope:** Reconcile the current repository state and re-test the existing Chapter 29 scene-plan and Soul Aura proposals against the latest rewrite Chapter 28 v2, the active Story Book / Rules Sheet, the full outline, and the canon decision register.

## 1. Repository state reconciled

The repository's global `main` HEAD is `7bff3478dae1a9e2bf652be398ac8d81f8cb264b`; that latest commit changes only The Last Winter of Wyrm. The latest Wolf Sovereign path-specific commit remains `d101dbed4deed2e1fd5889b732755853369e6e9a` (Chapter 29 scene-plan proposal). Do not mistake the global HEAD's unrelated commit for a Wolf Sovereign production update.

The current Wolf Sovereign tree confirms three distinct tracks:

1. Active project manuscript: `07-CHAPTERS/`, Chapters 1–6.
2. Legacy pipeline: separate archived candidates and AD-1/AD-2/AD-3 authorization for the full gate on Chapters 7–9 only.
3. Rewrite/rebrand candidates: `10-ARCHIVE/pipeline/rewrite/drafts/`, through Chapter 28 v2. These are candidates, not automatically active manuscript chapters or canon amendments.

The rewrite's `REWRITE_RULES.md` still says “Next chapter to draft: rewrite Ch6.” This conflicts with its own later rewrite candidate inventory through Ch28. The line is stale metadata. It was not edited: the file is a binding governance record, and this run has no author authorization to change it.

### Sources inspected

- `README.md`, `01-NOVEL-BRIEF.md`
- Active `02-STORY-BOOK.md` v0.8.2 and `03-WORLD-AND-SETTING.md` / Rules Sheet v0.7
- `04-CHARACTERS.md`, `05-STORY-STRUCTURE.md`, `06-FULL-OUTLINE.md` Draft 0.3
- Active `07-CHAPTERS/` inventory and Chapters 1–6
- `08-CONTINUITY/CONTINUITY-LEDGER.md`, `OPEN-THREADS.md`, `TIMELINE.md`, `CHANGELOG.md`
- `10-ARCHIVE/pipeline/decisions.md`, `rewrite/REWRITE_RULES.md`, `rewrite/CANON_RECONCILIATION.md`
- Rewrite Story Book and Rules Sheet copies, outline v3, Chapter 28 v2 and its review
- Existing `ch29_scene_plan_proposal_v1.md`, `ch29_soul_aura_design_v1.md`, and REV-20

## 2. Methodology retrieved and applied

### Novel Prompt Book

Read current modules for power-system design, structure and outline, progression arc, scene design, serial chapter planning, scene drafting, developmental editing, line editing, continuity audit, worldbuilding consistency, and canon / revision governance.

Applied the required separation of canon from proposals; causal scene planning; explicit capability, limit, cost, counter and edge-case testing; progression reward/cost analysis; and diagnosis before revision.

### Novel Review Prompt Book

Read the ordered review workflow, reviewer principles, evidence/severity guide, web-novel review model, and chapter/batch retention audit.

Applied the sequence: intake/scope → character/plot and knowledge → pacing/repetition → world/system → prose only after structural diagnosis → serial chapter value, promise/payoff and reader-friction hypotheses. Editorial quality and serial readiness remain separate. No reader analytics were available, so no measured-retention claim is made.

## 3. Chapter 28 v2: verified handoff

The current `chapter_28_v2.md` ends with these manuscript-established facts:

- Burr has taken two young coats uphill; Ash's chase and confrontation do not recover them.
- The unnamed old she-wolf, on three good legs, leaves alone after the two.
- Hale holds four remaining young coats; the scout and thinner upright remain separate from that four.
- Ash continues climbing with the living row and the empty place in the count.
- The old she-wolf is not named Lichen in this chapter.
- The chapter does not identify her Aura, show a ledge confrontation, identify the attackers as Thorn's band, or depict shielding.

The Chapter 28 v2 review reports PASS across its 12-category gate and no must-fixes. It is a candidate-specific review, not author promotion or a canon amendment.

## 4. Chapter 29 outline vs. candidate evidence

The full outline Draft 0.3 proposes:
1. Ash finds Lichen holding a ledge against Thorn's band.
2. Ash is L6 against three L5 attackers.
3. Lichen shields him with Soul Aura and receives a mortal wound.
4. She says: “Whatever's up there, don't spend yourself on it.”
5. Aura transfer is pending; the fallback is that she has nothing left to give.
6. Ash buries her toward the Barrens.

The outline explicitly says it is **not approved as a whole**. The rewrite rule also forbids new lore, altered outcomes, or answers to PENDING / HOLD / R-32 mysteries without approval.

### Finding REV-21-01 — Chapter 29's causal bridge is under-specified

- **Type:** Plot / Continuity
- **Severity:** High
- **Evidence:** Confirmed (candidate ending and outline text); likely (the proposed scene transition)
- **Location:** Rewrite Chapter 28 v2 ending; outline Ch29 beats 1–2; `ch29_scene_plan_proposal_v1.md` §3–5
- **Observed evidence:** Chapter 28 ends with the old she-wolf already moving alone after the two taken young coats, while Ash climbs with Hale and four. Chapter 29 starts with Ash finding her on a ledge against Thorn's band. The proposal's recommended bridge has Ash delegate the four to Hale and follow. However, the candidate already has Hale physically holding and leading the four; it has not established Ash as their sole custodian or a fresh delegation decision.
- **Why it matters:** A redundant “delegation” can make Ash repeat a responsibility transfer the previous chapter has already staged, while a sudden arrival at the ledge can feel like missing travel / pursuit causality.
- **Recommendation:** Rework the bridge as a *new choice with a changed risk*, not a repeated hand-off. Establish only what the text can support: Ash recognizes the old she-wolf's trail ahead, judges the four's immediate position with Hale, and chooses whether to leave the row temporarily. Make the choice carry a concrete cost or risk for Ash. Do not invent a new duty, route, elapsed duration, or rescue success. The exact action and its authorization remain an outline decision.
- **Dependencies:** Hale's agency and knowledge; the four young coats' safety; location and travel continuity; the two captured coats' fate; Ash's injured forepaw and endurance limits.

### Finding REV-21-02 — Attacker identity and geography remain unproven

- **Type:** Plot / Worldbuilding / Continuity
- **Severity:** High
- **Evidence:** Unknown / Intentional-verify
- **Location:** Chapter 28 v2 ending; outline Ch29 beats 1–2; scene proposal §4–6
- **Observed evidence:** The outline names Thorn's band and three L5 attackers. Chapter 28 v2 shows denser coats and “pale eyes” / ownership language, but does not establish that the old she-wolf has reached the ledge or that the same group contains exactly three L5s.
- **Why it matters:** Combat numbers, position, and who is holding whom determine whether Ash's disadvantage is legible and whether Lichen's intervention has a credible tactical cause.
- **Recommendation:** Before a production plan, create a spatial beat map with attacker count, approach vectors, ledge boundaries, Ash's entry point, Lichen's position, and the two young coats' location. Treat “three L5s” as outline proposal until the applicable rank mechanics and chapter sequence authorize its use. Do not label every denser coat as Thorn's band by inference.

### Finding REV-21-03 — Soul Aura proposal still lacks a fully specified force destination

- **Type:** Magic / Worldbuilding
- **Severity:** Medium
- **Evidence:** Confirmed design gap
- **Location:** `ch29_soul_aura_design_v1.md` §4–5
- **Observed evidence:** The proposed single-impact technique redirects an impact and says its energy is not erased, but does not yet specify a consistent destination for the redirected force in the actual ledge geometry.
- **Why it matters:** “Redirect” can become functionally equivalent to negation if the prose does not show where the force goes. That risks making the ability an unlimited defensive answer by visual implication.
- **Recommendation:** If Umair selects this model, the scene plan must choose one physically visible destination before drafting: e.g. the force is angled into a nearby rock face / empty ledge surface, causing a local fracture or debris movement. The target is not the attacker unless the approved geometry supports that direction. The technique changes the vector; it does not cancel momentum, absorb unlimited energy, or stabilize the whole ledge. This is a proposed implementation detail, not canon.
- **Dependencies:** Ledge material and shape; strike direction; Lichen's position; the mortal wound's physical cause; no collateral harm to the two young coats.

## 5. Soul Aura option assessment

The existing options remain:

- Persistent barrier: reject for this scene; it requires radius, duration, permeability, movement, recovery and repeated-use rules, and risks making the attackers ineffective.
- Single-impact interception: best *provisional* fit because it has a narrow target, immediate range, one committed impact, no healing and no group protection. It still needs explicit approval and a force destination.
- Tether / transfer: reject as part of the shielding mechanism. It introduces consent, compatibility, retention, severance and inheritance rules and entangles the independent Aura-transfer and D-12 decisions.

A clean causal model, if approved, is: Lichen redirects one committed impact away from Ash; the redirected force strikes the environment or follows through into Lichen because of her chosen position; she is mortally wounded by the physical attack, not by an invented “Soul Aura kills its user” rule. No automatic Aura transfer or Ash advancement follows.

## 6. Canon and decision status

| Item | Current status | Treatment |
|---|---|---|
| Soul is one of seven named Aura types; Aura begins at L4 | Confirmed canon | Category only; capability not defined |
| Old she-wolf has three good legs and pursues the two | Manuscript-established | Preserve |
| Old she-wolf = Grandmother Lichen | Likely inference | Do not silently canonize |
| Lichen's Soul Aura and death shielding Ash | Draft 0.3 outline proposal | Requires structural authorization |
| Single-impact redirection | Design proposal | Requires explicit approval |
| Force destination / exact wound causality | Underspecified proposal | Complete in scene plan after geometry is authorized |
| Aura transfer | PENDING UMAIR | Separate decision; omit unless approved |
| D-12 Level 7 refusal mechanism | HOLD / PENDING UMAIR | Not needed to draft shielding; keep separate |
| M-1 / R-32 history and high-place mysteries | HOLD | Preserve |

## 7. Recommended next production sequence

1. Keep Chapter 28 v2 unchanged; its existing PASS is tied to its exact hash.
2. Resolve whether the outline's Chapter 29 event sequence is authorized for the rewrite track. Do not treat Draft 0.3 as approval.
3. If the event sequence is authorized, confirm the unnamed old she-wolf's identity as Lichen for this chapter without retroactively inserting a name into Ch25–28.
4. Select / revise the Soul Aura model and define the physical force destination and wound causality.
5. Reconcile the three attackers, their levels, and ledge geometry against the current rank rules and Ch28 evidence.
6. Produce a formal scene-by-scene plan with POV, objective, resistance, stakes, decision, emotional change, exit state and downstream continuity.
7. Draft only from that cleared plan, at the project's ≥3,000-word floor; then run the complete ordered review workflow.

## 8. Run record

- **Chapter range reviewed:** Rewrite Chapter 28 v2 in full; Chapter 27 v2 and its review used as immediate context from REV-20; active manuscript Chapters 1–6 inventory reconciled.
- **Project records reconciled:** Story Book, Rules Sheet, full outline, rewrite rules, canon reconciliation, decisions, continuity ledger, open threads, timeline, changelog and approval ledger.
- **Changes made:** Added this diagnostic report only.
- **Manuscript prose drafted:** None.
- **Story Book / Rules Sheet / outline / canon changed:** None.
- **Tests:** No new style-check or tokenizer run. Existing Chapter 28 v2 review evidence was inspected, not re-reported as a newly executed test.
- **Unresolved blockers:** Chapter 29 structural authorization; identity confirmation; attacker/rank/geography reconciliation; Soul Aura approval and force destination; Aura transfer remains separate.
- **Next safe action:** revise the provisional Chapter 29 plan to address REV-21-01 through REV-21-03, then hold for the required author decisions. Do not draft Chapter 29 yet.
