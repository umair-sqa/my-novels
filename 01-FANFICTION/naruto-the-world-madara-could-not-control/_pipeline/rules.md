# Naruto: The World Madara Could Not Control: rules

Setup run 2026-11-09 (novel-setup). Every line cites a source. `config.confirmed` is false: nothing here is
binding until the author confirms (see `config.json` → `needs_author_confirmation`).

## Source keys (used in every `_pipeline/` file)

| Key | File (relative to the novel folder) |
|---|---|
| SB | `story-book/naruto-the-world-madara-could-not-control-current-story-book.md` (export 8 Nov 2026, reference v1.4; line numbers are this file's) |
| U14 / U13 | `story-book/story-book-update-v14-…batch-1.md` / `story-book/story-book-update-v13-rev-2-….md` (both reproduced verbatim as SB §14 / §13) |
| v13 | `story-book/naruto-story-book-compiled-v13.md` (superseded; PDF reconstruction) |
| OV2 | `outlines/chapter-outline-v2-chapters-16-35-the-lab-children.md` (reproduced verbatim as SB §7, L738–1068) |
| OC1 / OC2 / OC3 | `outlines/chapter-outline-ch36-55-…proposal.md` / `…ch36-46-…rev-2.md` / `…ch36-44-…rev-3.md` (`__from-writer` copy is byte-identical) |
| RP | `plans/revamp-plan-chapters-1-15.md` |
| RV-R | `reviews/review-report-original-ch1-15-and-the-revamp.md` |
| RV-B1 / RV-B2 | `reviews/batch-1-review-chapters-16-20.md` / `reviews/batch-2-review-chapters-21-25.md` |
| RV-QC | `reviews/writer-qc-review-ch19-v2-iron-and-ch20-v2-land-of-rice-2026-11-08-pkt.md` |
| RV-19 / RV-26 / RV-36 | `reviews/naruto-supplied-ch19-25-batch-review.md` / `reviews/naruto-ch26-35-2130-batch-review.md` / `reviews/naruto-ch-36-55-2130-b-batch-review.md` |
| RV-OC2 / RV-OC3 | `reviews/review-chapter-outline-ch36-46-…rev-2.md` / `reviews/review-chapter-outline-ch36-44-…rev-3.md` |
| ChN Lx | `07-CHAPTERS/CHAPTER-00NN-….md`, line x |
| INK | `_shared/publisher-screenshots/dde8e987_ab96dcfe….png` (Inkstone book page, 9 Nov 2026 00:48 GMT+8: "Published (20)") |

## Rewrite from chapter 1 (Dec 16, 2026): read before anything below

The author is rewriting the novel from chapter 1. For rewrite chapters, `_pipeline/rewrite/DECISIONS.md` (the settled decisions, in the author's words) and `_pipeline/rewrite/ARC-PLAN.md` (the arc and chapter plan in the new count) come first. Where they disagree with the story book, outlines, revamp plan or held chapters below, they win. The rules below still apply wherever the rewrite files say nothing.

## Status of the text (read this first)

- **Published: Ch1–20.** Inkstone lists 20 published chapters; Ch19 and Ch20 went live 9 Nov 00:38 / 00:47 GMT+8 (INK). The folder's Ch19/Ch20 match the approved hashes `02f3be43…` / `73d41665…` (RV-36 L36).
- **Held drafts: Ch21–55.** "All 21+ remain held" (RV-26 L3, RV-36 L36). Supplying text "is not approval of new canon or release" (RV-19 L3). Held chapters are continuity evidence, not canon (see `decisions.md` D-HOLD).
- **Labels** (the novel's own, SB L1551–1559): ESTABLISHED CANON · APPROVED AU CANON · PROPOSAL ("don't write as settled fact") · UNRESOLVED ("flag it, don't fill it") · RESEARCH NEEDED. The later reviews use [OC]/[FC]/[PUB]/[AU]/[PROP]/[UQ]/[RR] for the same idea (RV-OC2 L7).

## Hard rules (breaking any one is a must-fix)

The novel's Rules Sheet (SB §4 L599–631) keeps its numbers. `[regex]` = mirrored in `config.json`.

- **Unresolved lore stays ambiguous on the page, flagged, never filled.** Umair, 31 Oct 2026 11:06 PM PKT (SB L1340).
- **Rule 1:** canon holds up to the Infinite Tsukuyomi. Kaguya Ōtsutsuki existed in ancient history, plays no part in the Fourth War, and nobody on Earth knows she exists (SB L600; U13).
- **Rule 2:** Hagoromo never appears or gives anything; Six Paths powers "arrive on their own" (SB L601). `[regex, warn]`
- **Rule 3:** Black Zetsu is Madara's creation; absorbing it gave memories and a seam in his hold, never power or a second personality (SB L602).
- **Rule 4:** Madara outclasses either boy alone (SB L603).
- **Rule 5:** Madara never explains himself; he doubts through what he sees (SB L604). Corollary, **Madara's gift** (his footwork, P-23): never explained; the step can be seen, but Sasuke never shows it to Orochimaru or the Kage's observers (OC1 L252; OC3 L215).
- **Rules 6–15** (battle mechanics: orbs, regeneration, Limbo, Amenotejikara, roots, Tree, beast allocation, backward ring, release order, Rat seal): SB L605–614. **Rule 9 still applies:** Amenotejikara has a cooldown, at most one use per major exchange (SB L608); re-check the use count before any chapter uses it (RV-OC3 L50–52).
- **Rule 16:** the palm marks fade to scars; whether they stay usable is not resolved in this book (SB L615).
- **Rule 17:** the moon's dent (and faint crack) is permanent and visible every night (SB L616).
- **Rule 18:** "Six Paths Sage Mode" is gold; sage chakra and the gold are one thing (SB L617).
- **Rule 19:** Engetsu ranks White → Yellow → Purple → Black → Red → Personal; chakra skin from Black; **nobody reaches Black or Red in this book** (SB L618). `[regex]`
- **Rule 20:** Enjin needs Purple and up and at least 4 linked practitioners; the team is drained afterwards; the Order of the Circle stays empty (SB L619).
- **Rule 21:** timeline: Ch1–9 one night; Ch10–14 ≤3 months; Ch16–35 lab arc months 4–9; Ch21–22 ~1 year (old numbering); Ch23–26 +6 weeks (old numbering). Later-arc renumbering T-5 UNRESOLVED (SB L620).
- **Rule 22:** no hidden village; foreign shinobi only on published fixed contracts (SB L621; published Ch8 L175).
- **Rule 23:** the royal house is the king's direct heirs only, no eye requirement; **the lab children are never heirs**; titles come from service and are revocable (SB L622). A faction may *claim* them as heirs; narration may never grant it (RV-19 L303). `[sentence rule, warn]`
- **Rule 24:** lab content stays non-graphic and teen-rated; no clones, no cell-growing (SB L623; tone rule SB L224: show aftermath and identity, never procedure). `[regex, warn]`
- **Rule 25:** Obito: no office or rank ever; Kamui sealed except under legal authorization (SB L624).
- **Rule 26:** "dattebayo" at most once a chapter (SB L625). `[max_count]`
- **Rule 27:** Kaguya Ōtsutsuki stays sealed and dormant; nobody revives her; no character on Earth knows of her or speculates about her; only Hamura's line knows (SB L627). No chapter names her; reveal order is Q-33 (SB L1155). `[regex]`
- **Rule 28:** the beasts' unease is individual, rare and unexplained, never a recurring signal, never discussed (SB L628); the revamp's Matatabi beat is the only seed, so **no further beast-unease beats** (SB L1095, L1101). For later arcs: "Naruto's weight comes from Naruto; Gaara's past is told without Shukaku" (OC1 L249). `[sentence rule, warn]`
- **Rule 29:** Zetsu-derived material is not an established foundation for anything until Q-36 (SB L629).
- **Rule 30 (labelled PROPOSAL, enforced by every review):** "Kaguya Ōtsutsuki" for her, "the Kaguya clan" for Kimimaro's line, never "Kaguya" alone (SB L630; RV-B1 L36; RV-B2 L27). Given names keep the clan name as a surname ("Kaguya Sayo", Ch16 L131). `[regex]`
- **Rule 31 (PROPOSAL):** if the Second Bloom is approved, it never touches her seal (SB L631).
- **Rule 32 (PROPOSAL Q-42, enforced by every review):** the Kaguya-clan children are never linked to the moon or the seal (SB L1061; RV-B1 L37; RV-B2 L35; OC3 L215). `[sentence rule]`
- **Q-21 (APPROVED 31 Oct):** Kakashi's former Sharingan is never mentioned (SB L1332), "including 'one visible eye'" (OC1 L251). Kakashi has no Sharingan (SB L1490). `[sentence rule, warn]`
- **A-7:** Sasuke is never called "king" until the Charter creates the crown on Founding Day (RV-B1 L39; OC3 L97, L208). Characters call him "the founder" (Ch19 L39, L187). A-7's own text is not in the folder. `[regex]`
- **Q-12 (APPROVED):** the martial art is never named in the text (Engetsu-ryū is a workshop name); its origin shows only through what Sasuke saw (SB L149, L1321). `[regex]`
- **No single web (Brief §5):** no antagonist works for another; each acts on its own logic (OV2 §4 = SB L955; OC3 L158). Shiohama, Funayama, the Root remnant, the stranger with unstamped coins, Kurogane and Konoha's council stay separate unless evidence connects them (RV-36 L150, L268).
- **D-8 (rev-1 recommendation, carried by OC2/OC3):** the Raikage stays off the page until his arm is decided; Kumo acts through envoys (OC1 L38, L240; OC3 L46). Canon: A lost his left forearm before the war (RV-OC2 L106). Published Ch3, Ch6 and Ch17 show him with two arms (see `decisions.md` OPEN-D8). `[regex, warn]`
- **Sixth Well, never "Root Six"** (published Ch1 L135; SB L1169; RV-R L118). `[regex]`
- **Sarada is reserved for the sequel** (SB L75). `[regex]`
- **No new romance or wedding beats**; Sakura (and possibly Karin) stays undecided (SB L180). `[sentence rule, warn]`
- **The nine's Sharingan:** only Akane (one tomoe) and Hotaru are awakened; nobody provokes an awakening (SB L247, L249; OV2 = SB L773).
- **Approval hygiene:** a chapter, a review PASS or an agent's "approved" label is not author approval; only Umair's words are (RV-19 L80, L313). Workflow since 8 Nov 3:54 AM PKT: Writer finalizes → Umair approves canon/direction and final content → Publisher (provenance transcript; RV-19 L321).

## World law and magic limits

**Treaty (published Ch8 L171–175):** clause 1 cession of a surveyed strip near (not including) the Valley of the End; 2 full internal sovereignty; 3 an independent judiciary "answerable to its own law and to no village"; 4 permanent neutrality; 5 mutual defense against invasion; 6 not subordinate to Konoha; 7 no hidden village; 8 foreign shinobi only on fixed, publicly registered, fixed-term contracts. There is **no army clause** (OC3 R-4 L41; RV-OC3 L27). `[regex/sentence rule, warn]` Sasuke signed as PETITIONER, no title (Q-9, SB L1318).

**The court before the Charter:** a temporary tribunal of the founder, an elected settlers' council (by pebble: the Grass midwife, the Rain fisherman, the quiet Yellow ronin; Kurogane not seated, Q-15 SB L1326) and two Iron magistrates on loan; decisions recorded as notes, no appeal, no written law (Ch19 L35–39; SB L264). The loan was for one season (Ch11 L177), renewed for one year on condition the land *begins* a written law with its own court (Ch19 L171–175). APPROVED 8 Nov ("2129" approval, RV-26 L24).

**The Recovery Mandate (v1.4, see D-V14):** (1) a joint team, Yamato (lead), Sai, Sakura, plus Sasuke as the bench's agent, under Obito's stolen-eye investigation; (2) entry into any country only with its consent; (3) recovered persons in neutral care on the treaty land pending its tribunal's determination (Naruto won this term); (4) an agreed forum: signatories accept the tribunal's determination in advance (SB L266–267; Ch19 L79). The forum covers recovered persons' **status** only, not criminal cases (RV-36 B3 L83–87; OC1 L248).

**Sharingan law and citizenship (bible):** transplants, lawful transfers, trafficking; no blanket registration; citizenship separate from clan; the Sharingan never decides status; never granting Sharingan, forced trauma or stolen eyes (SB L77).

**Crown, peerage, knights (bible, decided):** constitutional monarchy under the Charter; succession by the Charter, not eyes; an heir presumptive by council vote, never a lab child; a regency council while the king is away; titles for service, with duties, court-revocable; knights are Engetsu's professional rank, Purple plus one year's probation; founding exception: the first eight sworn as knights-probationer on Founding Day (SB L271–290).

**Held-draft law (PROPOSAL; not canon until approved):** the Pebble Ordinance, "Anyone who lives here and asks to be counted is a citizen of the land. No clan, village, or eye decides it." (Ch28 L149; Q-46); the Founder's Terms, six lines (Ch36 L13–23); custody: "A person in the land's custody may ask, and is counted on the day the custody ends" (Ch38 L115); newcomers vote after a full season (Ch39 L25); the Iron settlement: training open to observers, a published roll of every rank each season, the Enjin raised "only on the land's soil, only in defense, and only when the land's court calls it", no Susanoo on any signatory's soil without that signatory's consent (Ch41 L81; sworn Ch42 L139), Kumo inspection without notice (Ch42 L139) and, after the barge, every season "and you, wherever you are" (Ch53 L141); any citizen may put one question to a defendant (Ch55 L113); the proposed amendment "A person who has sold another person may not ask to be counted" (Ch54 L95).

**Engetsu (the unnamed art):**
- Tests (SB L156–163; published Ch10 L13, L103–105): White, one minute standing, rice deflected, hands only; Yellow, three minutes walking, a blunt arrow stopped at **ten paces** (published wording; don't flag against the bible's 10 m, RV-19 L101), light to one fingertip for 30 s; Purple, five minutes sparring, a staff blow without bruise, one candle of three.
- Progression (DECIDED, SB L152): months 1–3 all White, ronin first to Yellow (two ronin in week 8, Ch10 L103); about month 6 a handful at Yellow; by Founding Day the best students Yellow, the eight ronin and refugee leaders Purple; nobody Black or Red.
- Enjin (SB L167–170): Purple and up, at least four linked, a village-perimeter barrier holds roughly 10–20 minutes, then bed rest and hospital checks; no Sharingan role; no forbidden seals; Red teams still fall short of a Hokage-level barrier.
- Never grants or interacts with the Sharingan; no forced trauma in training (SB L166).

**Bloodline costs (SB L249, L253–258):** Sharingan: eye strain, headaches, awakening risk; Shikotsumyaku: bone pain, growth aches, marrow monitoring; Ice Release: core-temperature drops, frost-nip, sick in winter; Sharingan + Shikotsumyaku (Kaito, Daichi, Yuzu): fevers and joint pain; Sharingan + Ice Release (Suzu): both sets, plus headaches if she holds the eye while forming ice. The Sharingan reads but cannot copy Shikotsumyaku.

**Sasuke:** Rinnegan (Amenotejikara) in the **left** eye, Eternal Mangekyō in the **right** (SB L384; RV-OC3 L42). Susanoo strain costs chakra and vision (SB L122). Lasting damage to the edges of right-eye vision is P-26, a PROPOSAL (RV-R L155); the "gray" motif is unapproved (RV-QC F7 L61–64; RV-19 24-A L231–235). `[regex, warn]` The later "room-sized hand bleeds the right eye" and "barge lift dims the eye" costs are unapproved AU mechanics (RV-36 B7 L107–111).

**Naruto:** keeps Minato's Yin half of Kurama (SB L393). Six Paths Sage Mode is gold (Rule 18). In the prose his Kurama mode is "the gold" (published Ch2, Ch4–7; held Ch42, Ch44, Ch52); no rule names that phrasing (see `decisions.md` OPEN-GOLD).

**Madara's ages:** boyhood battlefield eighty years ago; seventy years planning the Tsukuyomi; never merged (SB L134). `[sentence rule, warn]`

## Editorial overrides (replace or extend the defaults in editorial-principles.md)

- **Reader target (standing brief):** hook on page one; nation-building and politics concrete (treaties, clauses, votes, budgets); wit and banter; clever plans that pay off in power moments, legal wins included; schemers on every side; no system, no reincarnation, no OP shortcuts (SB L189–196).
- **Power must be felt (author's 8 Nov concern):** "too much politics and insufficient respect for Sasuke/Naruto's power" is author discussion, not an approved rewrite (SB L12), but every later plan answers it: each movement turns on a shown feat that changes someone's decision; politics tests what strength can't solve (OC1 L13; OC3 L7, L13; RV-OC2 Issue 1 L34–38).
- **No fights to fill a quota.** Violence budget per arc; nothing added to meet the gate (OC3 L213). "Do not add gratuitous combat" (RV-19 L312; RV-36 L280). Political or tribunal chapters need no forced fights (Writing Guidelines, SB L299), but see `decisions.md` OPEN-GATE-ACTION.
- **Stop restating restraint.** Reduce repeated "he could take it but doesn't" explanations; let behavior carry it (RV-19 25-E L282–285; RV-26 26-D L69–72; RV-36 L280).
- **Safeguarding is visible.** Adults protect the nine; a child is never the sole security, bait or guard (RV-26 32-A L185–188, 35-A L250–253; RV-36 40-B L148).
- **No convenience:** no contrived escapes, no conveniently assembled Kage, no "two days" that physics won't allow (RV-OC2 L37, L72–77; RV-OC3 L36–39).
- **Kurogane is never a strawman;** let him be right sometimes (RV-R L166; RV-B2 L17; SB L300).
- **Sasuke's mistakes must not keep the same shape** (proposing something tidy that ordinary people correct) (RV-R L78).
- **Concrete clocks:** every elapsed-time claim fits the month count; mark retrospective openings (RV-19 L99; RV-36 B5 L96–99).

## Story principles (writer + reviewer)

### Coherent in its contradictions
The world holds opposing truths without collapsing. Law, politics, loyalty and morality may contradict on the page and still be coherent to character and setting. On-page contradictions of that kind are not hard fails; inventing canon still is.

**Approved by Umair on 2026-11-20.** Contested or unresolved law, politics and loyalties are allowed and are **not** hard fails, as long as the contradictions are coherent and shown on the page. Never-invent-canon still applies: lore that is only proposed and asserted as settled fact is still a hard fail.

Umair (2026-11-20 15:46 PKT): "The world does not need to be perfectly consistent to be believable. It needs to be coherent in its contradictions."

### The world is not absolute
Extends **Coherent in its contradictions**. The world is morally and politically complex. Truth, power, history and peace are partial, contested and seen from a perspective. Characters, arcs and conversations should embody truths like the examples below. The list is EXAMPLES ONLY, not a closed checklist; writers may use other truths of the same kind.

1. Truth is not always singular: two witnesses can hold different truths without lying.
2. Every power has a counterforce; even absolute authority depends on people still recognizing it.
3. Public actions and private intentions are different realities.
4. Contradictions can coexist without resolution.
5. Good and evil are not always separated by actions.
6. Stability is often an arrangement between conflicts.
7. Knowledge is never equally distributed.
8. History belongs to those who interpret it.
9. Every system produces its own exceptions.
10. The absence of evidence is not the evidence of absence.
11. Truth and power do not always travel together.
12. Resolution does not always mean harmony.

**Writer:** Weave these into conflicts, choices, arcs and dialogue. Show them through action and clashing viewpoints rather than lectures or stated morals; at most one spoken "truth" line per chapter, and it must fit the speaker's voice. This does not license inventing canon: new lore still goes to Umair as a proposal.

**Reviewer / beta:** Reward strong use under emotion, character, worldbuilding and mystery. Never a hard fail for absence. Preachy or lecture-like delivery counts against prose and pacing. Coherent, on-page contradictions in law, politics, loyalty and morality are not hard fails; never-invent-canon still applies.

Approved by Umair 2026-11-20 15:54 PKT.

#### Author clarification (Umair, 2026-11-20)

- No retroactive changes: existing chapters are not reworked for this; it guides new chapters going forward.
- Characters: a hero to one side can be a villain to the other, depending on political views and loyalties. Give heroes and villains understandable reasons so readers can love or understand both.
- Institutions and countries also contradict themselves (clans, villages, councils, courts, sects, packs, nations): their stated values and actual behavior can diverge.
- Purpose: make the world feel as real as possible to readers, and leave them with a few relatable life lessons, shown through story and not preached.

## Banned and limited words (mirrored in config.rules / config.sentence_rules / config.style.max_count)

| Word or pattern | Limit | Source |
|---|---|---|
| "dattebayo" | 1 per chapter | Rule 26 (SB L625) |
| similes ("as if", "as though", "like a/an") | ≤4 per chapter | status log, SB L1391 ("Similes ≤4… per chapter"), L1306 ("simile cut to hold cap"); confirm, see needs_author_confirmation |
| em dashes | ≤5 per chapter (status log) and ≤1.5/1k (default) | SB L1391 |
| "did not/didn't", "looked at", "the way" | 3.5 / 1.2 / 0.6 per 1k (defaults) | style-defaults; lab-arc benchmarks RV-B1 L21–24 |
| Karin's "I'm only telling you because I noticed" / "It's not a job" | retired after its one use (Ch14) | RV-R L41, L97; RV-B1 L26 |
| "You didn't tell me / You didn't ask" | used twice (Ch8, Ch18); a third is a tic | RV-B1 L13 |
| "He filed the question", "for a long time", "the second time was the one that counted", "Note it… before anything else" | thin out; tics already cut once | RV-B1 L47; RV-R L97; RV-B2 L88 |
| "not X. It was Y" constructions | avoid | SB L1354 |
| "Ōtsutsuki", "Kaguya" alone, "Root Six", "Engetsu", "Sarada" | never | Rules 27, 30; Sixth Well; Q-12; sequel |
| "king", "my/your king", "Majesty" | not before Founding Day (Ch39) | A-7 |
| "the last Uchiha" | never from Ch21 on (except "the last Uchiha to/who…") | SB L218; continuity-checklist #8; published uses: see decisions OPEN-LASTUCHIHA |
| workshop words (bible, outline v2, P-/Q-/R-/D-/T-/X-/C-numbers, A-7, Rule N, PROPOSAL, §, Inkstone) | never in prose | sources-of-truth; config.style.process_words |
