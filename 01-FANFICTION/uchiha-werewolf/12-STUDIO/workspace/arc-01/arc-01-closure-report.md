# Arc 1 Closure Report: The Custody Ledger (Chapters 1 to 12)

**Status:** All twelve chapters locked in `07-CHAPTERS/`. **Release: PENDING.** Lock is separate from release approval.

## 1. Honest scope of the QA
* Every QA pass (continuity, developmental, cold read, character audit, regression, Story Book diff) was run by one operator, the drafting assistant. They are labelled passes, not independent agents. No subagents were used.
* The cold reads were not blind. **A genuinely fresh reader (ChatGPT or Gemini, with no access to these drafts' history) is still required before release.**
* Chapter 1 was written by ChatGPT. It was not redrafted. The Studio gate (written in this session) flags it for two banned-phrase hits ("Not particularly well." as a pivot, and a ", not" construction). Left as is for author decision.
* Chapter 2's beat sheet was written after its draft (disclosed in its QA report). Chapters 3 to 12 had beats first.

## 2. Gate table (final locked files, run from `12-STUDIO` with `--corpus ../07-CHAPTERS`)
| Ch | Title | Words | Longest para | Gate | SHA-256 (first 12) |
|---|---|---|---|---|---|
| 1 | (ChatGPT) | 2,446 | 70 | FAIL (2 banned-phrase hits, pre-existing) | faa5bedff086 |
| 2 | The First Moon | 2,227 | 68 | PASS | ead1278c8d0f |
| 3 | The Wrong Red | 2,216 | 68 | PASS | 470b20d980ae |
| 4 | Measured Distance | 2,203 | 66 | PASS | fe7224e11046 |
| 5 | Bitter Answer | 2,200 | 70 | PASS | 18a4cab5afa8 |
| 6 | First Subject | 2,192 | 68 | PASS | 06eb09036257 |
| 7 | A Second Account | 2,181 | 65 | PASS | eafcac57a276 |
| 8 | Yellow | 2,204 | 67 | PASS | a0e515541f65 |
| 9 | The Line | 2,190 | 70 | PASS | dee14efde8ab |
| 10 | The Price of Strength | 2,179 | 67 | PASS | ba1a557a19f5 |
| 11 | Nothing in the Ash | 2,177 | 68 | PASS | db97bbcd75c8 |
| 12 | A Grey Edge | 2,221 | 68 | PASS | d5b163d60568 |

Several chapters sit a few words under the soft 2,200 target (above the 2,000 floor). That is a warning only.

## 3. Hook variety
Ch2 quiet revelation, Ch3 complication, Ch4 complication, Ch5 dread, Ch6 dread, Ch7 clock, Ch8 quiet revelation, Ch9 irreversible choice and loss of trust, Ch10 discovery, Ch11 complication with a date, Ch12 dread-lit resolve. Adjacent chapters differ.

## 4. Content guardrails held
Killings (Muro, Genzō) are not shown. No custody-transfer, restraint, disposal, evasion or forged-record method appears on any page. No wolfsbane quantity or preparation. The Bites are brief and non-graphic. No numbers or K values in prose.

## 5. Author-review flags (not settled lore)
* AF-01 Human-form eye flash is flat crimson with no tomoe and no black sclera.
* AF-02 Shelter extended by hand digging.
* AF-03 Claws on demand on Day 20.
* AF-04 Teeth shift on demand on Day 64.
* AF-05 Genzō's scar, younger brother Kuroda Kōji, a sandal stall in the third northern town.
* AF-06 Pain Siphoning (Day 80) and Roar (Day 88) appear without prior control training.
* AF-07 Pronouns: Rei Senda rendered male, Nao Furuya female (source silent).
* AF-08 The Elder says crimson without marks is not the clan eye.
* AF-09 Kaito will not kill Muro himself because of an unknown effect on an Anchor holder.
* AF-10 The harvest mechanic and Kaito's old story as its source.
* AF-11 Masanori's twenty-six years and suspension; Sōma's three-year northern posting; acting senior officer Takase; South Gate day roster; the board and the Day 175 recommendation.

## 6. State at the end of Arc 1
Two deaths on Kaito's record (Muro, Genzō). Two living Betas, Rei Senda and Nao Furuya, unresolved, with no off-page disposal. A narrower job (South Gate day roster, review open). The Elder's sight failing, and the Elder's refusal to be healed at another's cost. Moon #7 is Day 180 (the Arc 2 fuse), and Kaito believes, wrongly, that his strength will be enough.
