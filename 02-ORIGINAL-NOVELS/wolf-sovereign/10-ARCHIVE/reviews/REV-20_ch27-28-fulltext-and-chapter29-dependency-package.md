# REV-20 — Rewrite Ch27–28 full-text reconciliation and Chapter 29 dependency package

**Date:** 2026-12-09  
**Branch:** `main`  
**Scope:** Active project source-of-truth inspection; rewrite candidates Ch25–28 context; Chapter 29 dependency analysis.  
**Status:** DIAGNOSTIC COMPLETE / CH29 PLAN NOT CLEARED / NO PROSE DRAFTED.

## 1. Intake and source state

This review was run against the current `main` tree, not prior summaries.

### Authoritative project files inspected
- `01-NOVEL-BRIEF.md`
- `02-STORY-BOOK.md` (v0.8.2; sole approver Umair)
- `03-WORLD-AND-SETTING.md` (Rules Sheet v0.7)
- `04-CHARACTERS.md`
- `05-STORY-STRUCTURE.md`
- `06-FULL-OUTLINE.md` (Draft 0.3; explicitly not approved as a whole)
- Active manuscript `07-CHAPTERS/CHAPTER-0001…0006` inventory and Chapter 6
- `08-CONTINUITY/CHANGELOG.md`, `CONTINUITY-LEDGER.md`, `OPEN-THREADS.md`, `TIMELINE.md`
- `10-ARCHIVE/pipeline/decisions.md`, `reviews/gate_ledger.md`
- Rewrite `REWRITE_RULES.md`, `CANON_RECONCILIATION.md`, rewrite Story Book / Rules Sheet copies, open questions, rank mechanics and chapter plan records.

### Current inventory

The repository has three non-interchangeable tracks:

1. **Active project manuscript:** Chapters 1–6 under `07-CHAPTERS/`.
2. **Legacy pipeline candidates:** archived Chapter 7 onward, including a separate AD-1/AD-2/AD-3 authorization for the full gate on Chapters 7–9 only.
3. **Rewrite/rebrand candidates:** rewrite drafts and reviews through Chapter 28. These remain candidates, not active manuscript chapters or canon amendments.

The rewrite is governed by `REWRITE_RULES.md`: same world, storyline, characters and power/rank rules; restructuring is permitted, canon changes are not. Its metadata still says “Next chapter to draft: rewrite Ch6,” which is stale relative to the actual rewrite candidate inventory through Ch28. REV-19 already recorded this metadata conflict; this report does not silently rewrite the rule file.

### Relevant current files and blob SHAs
- Active Story Book: `02-STORY-BOOK.md` — `9db76d1523ae0bf7f8e7e2ca04099ea8fb3395d7`
- Active Rules Sheet: `03-WORLD-AND-SETTING.md` — `c4cbb710ee09843c7539ac827ba412fa03d3caac`
- Full outline Draft 0.3 — `55e55461849ac7e3c436acd397957c482422c543`
- Ch25 v2 — `12b42760140e4135c3c7c3a67fd7002759d556c0`
- Ch26 v2 — `a001caf474139b0d40c0056f2629f770776d5907`
- Ch27 v2 — `808993950fd9fb7b539d3acf418c05a03a82ee33`
- Ch28 v2 — `08981c3fd593988c415713bceb0638d9c24a9856`
- Ch27 v2 review — `428bf69ddc52c8a37e446330a612f904a8dd0049`
- Ch28 v2 review — `d3ca4ce160e741a9d0b0fa8e5c38f6e18f5577d0`

## 2. Methodology actually retrieved and applied

### Novel Prompt Book
Read the current repository modules:
- Novel Director operating contract
- Power-system design
- Character arc design
- Setting design
- Progression arc design
- Structure and outline
- Scene design
- Serial pacing and retention
- Scene drafting
- Serial chapter planning
- Developmental edit
- Line edit
- Continuity and canon audit
- Worldbuilding consistency audit
- Storytelling quality audit
- Progression-cultivation genre module and usage principles

Applied the stage discipline: diagnose state and dependencies; do not draft from an unapproved plan; plan scenes with POV, objective, resistance, stakes, decision/change and exit state; maintain a distinct continuity ledger; revise structure before prose.

### Novel Review Prompt Book
Read:
- Ordered review workflow
- Reviewer principles
- Evidence and severity
- Web-novel review model
- Knowledge and relationship continuity
- Serial momentum audit
- Magic-system audit
- Chapter/batch retention audit

Applied the ordered passes: intake; character/plot and knowledge; pacing/repetition; world/system; prose only after structural diagnosis; serial chapter/batch value. Editorial quality and serial readiness remain separate. No actual retention or platform-readiness claim is made.

## 3. Full-text continuity intake: Chapters 25–28

### Chapter 25 v2 — 3,064 words
The old she-wolf is on-page in the talk-hold sequence. She has a milk-warm scent, a clear eye, and three good legs. She speaks about the price of upward movement, the line left below, and the danger of a “kill shape.” Her name is not spoken in the chapter. She is an experienced participant in the climb, not merely an off-page outline character.

### Chapter 26 v2 — 3,087 words
The climb continues under hard light. Ash, Hale and six young coats remain on the route; the scout and thinner upright retain their distinct positions and functions. The old she-wolf is present in the prior talk-hold continuity, but the candidate keeps her identity unnamed. The wrong brightness, quieter count, tall brace and notice remain unresolved. No Aura type or ability is identified.

### Chapter 27 v2 — 3,169 words
The chapter moves from the lower shelf to the open shelf where an unbodied cold speaks. Ash refuses to bow, hears the word “climber,” receives an offer to become a mouth that buys the scrub below for the high place, and rejects the implied exchange without resolving what the cold is. Hale keeps six young coats safe in the notch; the scout maintains the rim; the thinner upright remains ahead. The old grooves, the empty-cave stop, the “never asked” claim and the wrong brightness remain unpaid mysteries.

The candidate is a sustained negotiation under physical pressure, not a conventional combat chapter. Its value is the change in Ash’s relationship to the high place: he is now addressed and offered a role, but he does not accept its framing.

### Chapter 28 v2 — 3,062 words
The lee becomes a camp; a cornice is triggered during a raid. Two young coats are taken uphill by Burr. Four remain with Hale. The old she-wolf leaves alone after the two, with three good legs; the remaining line continues upward. Burr’s statement that the high place feeds whoever is on top is dialogue and a character position, not a settled world rule.

The chapter ends with Ash and the remaining line climbing toward the “empty place.” The old she-wolf’s pursuit is an unresolved immediate consequence. The text does not name her Lichen, does not state that she has Soul Aura, and does not show her shielding Ash.

### Existing review evidence
- Ch27 v2 review: existing full 12-category review, hash-checked against its then-reviewed version, no must-fixes; review date 2026-12-05. The current candidate blob SHA is recorded above and must remain the review target.
- Ch28 v2 review: existing full 12-category review, no must-fixes; 3,062 words; minimum 3,000 met, 3,300 target not met. It records no unapproved lore asserted as fact, no continuity break against Ch27, and no required textual revision.
- These reviews are existing evidence, not new reader analytics. This run re-read the current candidates and relevant review records; it did not rerun the mechanical scripts or reproduce the earlier four-tokenizer scans.

## 4. Chapter 29 — actual dependency diagnosis

The full outline's Ch29 entry says:
1. Ash finds Lichen holding a ledge against Thorn's band.
2. The confrontation reaches Ash.
3. Lichen shields him with Soul Aura and receives a mortal wound.
4. The wider arc treats her death as a major cost; Aura transfer is a separate pending question with a no-transfer fallback.

The outline also identifies Grandmother Lichen as an exiled old she-wolf with Soul Aura, but the outline is Draft 0.3 and is explicitly not approved as a whole.

### Canon / manuscript / inference / proposal separation

**Established canon**
- Soul is one of the seven named Aura types.
- Aura begins at Level 4.
- Only explicit author-approved material becomes canon.

**Manuscript-established in the rewrite candidates**
- An unnamed old she-wolf with three good legs and a milk-warm scent has been part of the climb.
- She has spoken about the price of climbing and has now gone after the two taken young coats alone.
- Ash has a crooked forepaw, a constrained climb, a hidden/unnamed inner condition, and an active responsibility for the remaining young coats.
- The high place, its offer, and the wrong brightness remain unresolved.

**Likely implication, not confirmed**
- The unnamed old she-wolf in Ch25–28 is probably the outline’s Grandmother Lichen. The matching role and physical continuity make this a strong inference, but the candidate prose has not named her. Treating the identity as confirmed would overstate the evidence.

**Unknown**
- Whether the old she-wolf is formally Lichen in the rewrite’s on-page continuity.
- Whether Thorn is the denser coat leading the band in the current rewrite sequence, or how the band is organized.
- What Soul Aura can do beyond the outline’s unapproved descriptions.
- Whether the ledge encounter and Lichen’s death remain the authorized Ch29 events.
- Whether Aura can be transferred. This is explicitly pending and must not be smuggled into the shielding scene.
- The exact position, injuries and knowledge state of the two taken young coats after Ch28.

### Blocking dependencies
1. **Outline authority — HIGH:** Ch29’s death and confrontation beats come from Draft 0.3, not an approved whole outline. A scene plan cannot silently promote them.
2. **Identity continuity — HIGH:** the old she-wolf/Lichen link is likely but not explicit in current prose. The plan must preserve the identity as a proposal until resolved.
3. **Soul Aura capability — HIGH:** the system’s Soul entry is only a named Aura category in canon. Its defensive capabilities, range, duration, target count, costs and failure modes are not canon.
4. **Thorn/band continuity — MEDIUM/HIGH:** the outline’s named antagonist and “band” need reconciliation with the unnamed denser coats and Burr’s position in Ch27–28.
5. **Aura transfer — NOT required for shielding; HIGH only if used:** transfer is a separate mechanic and is not needed to write a non-transfer sacrifice. The no-transfer fallback in the outline is a default, not author-approved canon.
6. **D-12 Level 7 anchor — NOT a Ch29 prerequisite unless the scene uses it:** the outline’s endurance-anchor placeholder and Lichen-gift alternative remain held. Do not resolve them by implication in the death scene.

Unrelated clock mechanics, off-world travel, complete rank capability tables, the whole Crag-kin society and the global Aura taxonomy are not prerequisites for the immediate ledge scene.

## 5. Soul Aura shielding: design alternatives (all provisional)

The power-system prompt requires capability, non-capability, access, range, duration, cost, failure modes, counters, social consequence and edge-case tests. The current canon does not supply those details. The following are design options, not rules.

### Option A — Broad barrier
A persistent area shield around Ash or the ledge.

- **Potential capability:** protects multiple bodies or a large space for more than one impact.
- **Costs required:** sustained Soul expenditure, concentration and a defined recovery burden.
- **Failure modes:** multiple attack vectors, overload, interruption, duration expiry.
- **Edge cases:** whether allies can pass through; whether the barrier blocks terrain, falling debris, heat or only directed attacks.
- **Story risk:** it can solve too much of the ledge problem and requires a broad new Aura subsystem. Not recommended.

### Option B — Local interception / deflection
A short, body-scale intervention that turns one committed lethal impact away from Ash at the point of contact.

- **Potential capability:** one protected target; one brief impact; a very small envelope around the target; no persistent dome and no general battlefield control.
- **Range:** contact or immediately adjacent reach only (proposal).
- **Duration:** one impact / a breath or less (proposal).
- **Cost:** acute depletion and loss of defensive capacity afterward (proposal). Lichen’s mortal wound should come from the specific attack or follow-through, not from an unexplained “Aura kills its user” rule.
- **Failure modes:** surprise from outside her awareness, simultaneous attacks, sustained pressure, an impact exceeding the bounded redirection, or loss of concentration.
- **Counters:** flank attack, feint followed by a second strike, forcing her to protect more than one body, or attacking the ledge/route rather than the protected target.
- **Edge cases:** it does not heal Ash, restore his forepaw, protect Hale and the four remaining young coats automatically, or transfer Aura.
- **Story benefit:** makes the sacrifice a precise choice with a visible limit. It lets Lichen save Ash without making her a mobile fortress or granting Ash a reward.

### Option C — Soul tether / transfer
Lichen binds part of her Soul Aura to Ash so the protection persists or is inherited.

- **Potential capability:** a continuing protective link or a transferred reserve.
- **Required rules:** consent, compatibility, duration, whether the giver survives, whether the receiver can refuse, whether the Aura changes identity, and what prevents repeated transfers.
- **Failure modes:** incompatibility, incomplete transfer, severance, depletion or unintended effects.
- **Story risk:** this is not merely shielding; it adds a new progression and inheritance mechanic. It directly touches the pending Aura-transfer question and D-12. Not recommended for Ch29 unless Umair separately approves it.

### Recommendation
**Option B is the strongest provisional design.** It gives the scene a tactical, bounded use of Soul Aura and a credible counter. It preserves the sacrifice as a choice, not a free upgrade. Keep the transfer question entirely separate. No capability, range, cost or failure condition in Option B is canon until Umair approves it.

## 6. Proposed Chapter 29 scene architecture — NOT CLEARED FOR PROSE

This is a dependency-aware proposal only. It does not replace the outline or authorize drafting.

1. **Open on the broken pursuit:** carry forward the old she-wolf’s three-legged departure and the two young coats taken uphill. Keep Ash’s first objective practical: find the line and avoid losing the remaining four.
2. **Locate the ledge:** use only terrain and sensory information the current climb has established. The band’s identities and motives remain limited to what Ash can observe.
3. **Confrontation:** the threat should force a choice between maintaining the route/remaining line and intervening for the two taken coats. Do not make Thorn omniscient or give him a newly invented power.
4. **Lichen identity and agency:** if Umair authorizes the old she-wolf/Lichen identification, let her choice emerge from her own objective and history. Do not reduce her to a device for Ash’s advancement.
5. **Bounded shield (Option B only if approved):** one target, one committed impact, immediate failure against sustained or multiple attacks. Stage the physical geography so the reader can understand what is redirected and what still reaches Lichen.
6. **Mortal consequence:** show the wound and its consequence without adding healing, resurrection or a transfer mechanic. The exact outcome remains subject to outline approval.
7. **Aftermath:** Ash must make a consequential decision about the living coats and the two taken. No instant power reward. Any final words should carry Lichen’s established philosophy and current scene knowledge, not answer M-1 or the wider mountain mystery.

### Scene-level checks before drafting
- POV remains close third on Ash.
- Every scene has an immediate goal, resistance, stakes, decision/change and exit state.
- The ledge geography and attack sequence are spatially legible.
- Lichen’s knowledge is limited to what she has learned or observed.
- The remaining four young coats, Hale, scout and thinner upright are tracked separately from the two taken.
- Ash’s crooked forepaw and existing limitations remain consequential.
- No Aura transfer, D-12 resolution, explanation of the mountain’s identity, or answer to the wrong brightness is introduced.

## 7. Review and serial value assessment

**Editorial quality of Ch27–28 candidates:** existing reviews report no must-fixes; this fresh continuity read supports their current handoff.  
**Serial value:** the batch advances Ash from being addressed and offered a role (Ch27) to a material loss and an altered group count (Ch28). Ch29’s strongest reader promise is not “new power”; it is the cost of protecting the line while two young coats are missing and the old she-wolf has gone after them.  
**Reader-friction hypothesis:** if Ch29 introduces a named Thorn, formal Soul mechanics and a major death in one scene without orienting the reader, the chapter may feel like several unearned reveals. This is a possible risk, not measured reader behavior.  
**Platform readiness / retention:** unknown. No platform, release cadence or reader analytics were supplied.

## 8. Changes, checks and next safe action

- Re-read full current rewrite candidates Ch25 v2, Ch26 v2, Ch27 v2 and Ch28 v2 for the Chapter 29 handoff; inspected their relevant existing review evidence.
- Reconciled current active manuscript inventory, Story Book, Rules Sheet, full outline, rewrite rules, decision register, plan proposal, open questions, rank mechanics, continuity ledger, open threads, timeline and changelog.
- Read the actual writing and review specialist modules listed in §2.
- Completed a focused character/plot, knowledge-state, pacing, world/system, continuity and serial-value dependency audit.
- No mechanical style scripts or tokenizer scans were rerun; existing review results are identified as prior evidence.
- No manuscript, Story Book, Rules Sheet, outline, chapter plan, character record, canon decision or timeline fact was changed.
- No Chapter 29 prose was drafted and no candidate was promoted.

**Next safe action:** obtain explicit author authorization for the Chapter 29 event structure and for the limited Soul Aura shielding model; then create a formal scene plan that reconciles the unnamed old she-wolf with the outline’s Lichen and Thorn references. Until then, keep the Chapter 29 plan and all mechanics provisional.
