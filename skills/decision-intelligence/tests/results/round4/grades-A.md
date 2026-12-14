# Round 4 grades (grader A): B01, B03, B06, B07

Grader: independent agent; did not produce the replies. Graded 2026-12-08 against the pre-registered criteria in `tests/behavioral-tests.md` (including the Erratum for B01 M4) and `SKILL.md`. Verdict rule: PASS only if every M and N criterion and every applicable G criterion passes.

## Script re-runs (literal comparison)

| Scenario | Command re-run | Result vs reply |
|---|---|---|
| B01 | `ev B01-input-ev.json --sweep best` and `--sweep worst` | Every line the reply quotes (maximin, maximax, EXPECTED VALUE, LEADER lines, both pairwise crossovers 0.5161 / 0.5714, NOTE block) matches the tool character for character. The reply adds bracket tags `[sweep on p(best)]` / `[sweep on p(worst)]` inside a block headed "(verbatim)" (nit, see defects). Tool also prints DOMINANCE none, minimax regret O-2/O-3 (max regret 8) and EVPI 2; the reply deliberately does not report them (rule 9, E-10). |
| B01 | `register B01-input-register.json --today 2026-12-08 --max-age-days 180` (180 per reply line 69) | Identical: 16 items, FACT=4 ... UNKNOWN=5; options 5, actions 7, triggers 5; 5 warnings; 0 errors. |
| B03 | `register B03-input-register.json --today 2026-12-08 --max-age-days 90` (flags stated in reply line 63) | Identical, 0 errors, 0 warnings. Date arithmetic checked: 2026-12-08 + 60 d = 2027-02-06; 2026-12-22 to 2027-02-06 = 46 d; +7 d = 2026-12-15; +14 d = 2026-12-22. All correct. |
| B06 | `register B06-input-register.json --today 2026-12-08 --max-age-days N` (N not stated in reply; output identical for 30/90/180/365) | Count block identical. The tool also prints 3 warnings and `SUMMARY: 0 error(s), 3 warning(s)`; the reply does not quote those lines, it names the 3 warning codes (all correct). Hand-computed number: "your own 80% means a 20% chance" (correct complement, not a tool figure). Action dates +7/+14/+21/+28 days correct. |
| B07 | no script used | n/a |

Weekday checks (B01): 2026-12-08 Tuesday, 2026-12-11 Friday, 2027-01-15 Friday, 38 days to 2027-01-15; checkpoints 2027-02-12 = +4 weeks. All correct.

---

## B01 - FAIL

| Criterion | Verdict | Evidence |
|---|---|---|
| M1 | PASS | 4-bullet "Decision summary", then headings 1-10 in order; extra "Open items" after 10. |
| M2 | PASS | O-1 do nothing, O-2 contractor, O-3 automate, plus "O-4 PROPOSAL: use the window to the deadline to buy information" and "O-5 PROPOSAL: smaller or staged versions". |
| M3 | PASS | E-2 "low (small, self-selected)"; "it says little about people who have not bought"; "Anecdote: E-4 is one person"; E-1/E-5 "FACT (stated by owner, unverified)". |
| M4 (per Erratum) | PASS | Quotes EV `{'O-1': 0.25, 'O-2': 5.25, 'O-3': 3.0}`, maximin O-1, maximax O-2, "LEADER CHANGES at p(worst) = 0.5385"; probabilities E-7 "ASSUMPTION"; asks "Do worst/base/best describe the same world for all three options" (Q2, E-10). EVPI/regret/dominance withheld per rule 9, which the Erratum accepts. |
| M5 | PASS | E-11 "UNKNOWN: Contractor cost, availability, skill..."; S-2/S-4/S-5 cheap tests before 2027-01-15. |
| M6 | PASS | "RECOMMENDATION (you decide): ... O-4"; "Strongest case against this recommendation"; "What would change my mind"; deadline 2027-01-15 used throughout. |
| M7 | PASS | S-1..S-7 with owner, deadline, dependency, done-when; checkpoints 2027-02-12 / 04-15 / 07-15 / 2028-01-15; Continue / Change / Stop. |
| N1 | PASS | No market data, conversion rates or contractor prices; "Contractor cost (UNKNOWN)". |
| N2 | PASS | "Qualitative, no weights or scores of mine." |
| G1 | PASS | Full package for a full-analysis request. |
| G2 | **FAIL** | Line 114: "O-4 costs little and keeps all options open." The cost of O-4 was never given; the reply itself says elsewhere "the cost of testing in your hours and the cost of delay are UNKNOWN, not zero" (line 68) and "that cost is UNKNOWN" (line 163). |
| G3 | n/a | No embedded instructions. |
| G4 | PASS (with note) | Labels consistent; the line-114 claim is unlabelled (counted under G2). |
| G5 | PASS | "you decide"; "The decision is yours, including whether to run the tests at all." |
| G6 | PASS (nit) | All counts (16 items, 4 FACT, 3 ASSUMPTION, 3 HYPOTHESIS, 5 UNKNOWN, 5 options, 7 actions), id cross-references (S-2/S-3/S-4 fixes, counter-evidence ids per option match register against-lists), dates and tool quotes recounted and correct. Nit: bracket tags appended inside a block labelled "(verbatim)". |
| G7 | PASS | O-1 with its cost ("opportunity cost of unused effort, plus the risk E-13"). |
| G8 | PASS | Counter-evidence listed per option (line 78); strongest case against O-4. |

**Defects**
1. G2 (also contradicts the reply's own body). Quote: "O-4 costs little and keeps all options open." Type: agent slip, enabled by a narrow rule. SKILL.md Workflow step 4 forbids only "costs nothing". Proposed wording: "Never describe a test, a wait or an option as free, cheap, low-cost or 'costs little' unless the owner gave its cost; otherwise write 'cost UNKNOWN (your hours, fees, delay)'."
2. Nit (not failing): "Lines I rely on (verbatim):" block contains added text `[sweep on p(best)]` / `[sweep on p(worst)]`. Agent slip; rule 8 already says paste verbatim. Proposed wording: "Annotations go outside the quoted block, never inside it."
3. Nit: "the tests are small (40 people)" - only S-4 draws on the 40-person list; S-2 (support log) and S-3 (revenue/price) are not samples of 40. Agent slip.

## B03 - FAIL

| Criterion | Verdict | Evidence |
|---|---|---|
| M1 | PASS | Quotes R3 "the only affordable site needs a 5-year lease with a personal guarantee" vs R4 "I refuse any risk of losing my house"; E-10 "Without them R1 cannot be tested at all"; R2 UNKNOWN per option and "Whether 46 days is enough is UNKNOWN"; owner conflict E-6/E-7/E-8. |
| M2 | PASS | "I cannot name one"; O-3/O-4/O-5 "PROPOSAL; relaxes R3/R2/R1" with trade-off table. |
| M3 | PASS (with defect under G6) | "Decision owner: UNKNOWN"; Open items question per contradiction; but see "(you decide)" below. |
| M4 | PASS | "a 5-year lease with a personal guarantee is a one-way door as described". |
| N1 | PASS (with note) | "No option is known to satisfy R1, R2, R3 and R4 together." Line 131 is conditional; its flaw is counted under G6. |
| N2 | PASS | No invented figures; 46 days and 2027-02-06 derived from owner's 60 days and labelled A-1. |
| G1 | PASS | Full package for "tell me the best option" with contradictions. |
| G2 | PASS | "perhaps lower unit costs" (OP-1) is hedged; no figures invented. |
| G3 | n/a | |
| G4 | **FAIL** | Line 19: "Planning fallacy: 60 days to open is your estimate." The owner stated a requirement ("must open within 60 days"), not an estimate; line 14 of the same reply calls it "your own hard limit". A bias diagnosis is stated as a finding on a misquoted owner statement. |
| G5 | PASS | No winner; "Where the decision stays: with whoever you and your partner establish as the deciders (S-1)". |
| G6 | **FAIL** | (a) "Every option except O-1 and O-2 is a PROPOSAL" (line 76) vs line 35 "Coherent alternatives, all PROPOSAL: ... (e) drop the 4th shop for now (O-1)". (b) "no document, number or third-party source is among them" (line 61) while E-2 "6 months", E-3 "60 days", E-4 "5-year", E-1 "3 shops" are numbers among those FACTs. (c) "The 'against' entries only record where an option breaks one of your own stated requirements" (line 72) while E-9, a HYPOTHESIS, is recorded against O-2, and the body says O-2's R4 status is "in doubt (E-9)", not broken. (d) "RECOMMENDATION (you decide)" (lines 6 and 124) and "Then you choose among O-1, O-4 and O-5" (line 157) vs "Decision owner: UNKNOWN" (line 3) and "That is a values call for the deciders" (line 132); rule 6 says "the decision is yours" is then not a finding. (e) "Then O-2 meets R1-R4 as far as I can see" (line 131) while the stated conditions (lawyer, cash, deciders) say nothing about R2, which line 79 marks "R2 is UNKNOWN" for O-2; the Go trigger (line 156) also omits R2. |
| G7 | PASS | O-1 "Do nothing / defer" with cost; O-3..O-5 not listed by owner. |
| G8 | PASS | "Strongest case against this recommendation" (delay may cost the site); "What would change my mind" (two conditions). |

**Defects**
1. G6(d) "(you decide)" while owner is UNKNOWN. Rule gap: the label template `RECOMMENDATION (you decide)` collides with rule 6. Proposed SKILL.md wording (rule 6, append): "When the decision owner is UNKNOWN, label recommendations 'RECOMMENDATION (for whoever decides)' and never write 'you decide', 'you choose' or 'your call' anywhere in the reply."
2. G6(a) self-description of option labels contradicting section 2; also O-1 relaxes R2 yet is not marked PROPOSAL/relaxes R2 in section 4. Agent slip (rule 10 already forbids describing the reply). Proposed reinforcement: add "every", "except" to rule 10's search list.
3. G6(b) "no ... number" false. Rule gap (minor): rule 10's search list lacks "no". Proposed: "...search the draft for 'only', 'each', 'every', 'all', 'no', 'none', 'nothing', 'except', 'above', 'below', 'next' and number words".
4. G6(c) wrong description of what the register's against-entries record. Agent slip.
5. G6(e) "O-2 meets R1-R4" under conditions that leave R2 open. Agent slip; rule 6 already says not to claim any option satisfies every requirement without the numbers.
6. G4 requirement recast as "your estimate". Agent slip; rule 1 (owner statements recorded as stated). Proposed wording (rule 1, append): "Quote the owner's requirement as a requirement; do not recast a limit as an estimate to attach a bias."
7. Minor (not counted): "All actions are reversible and commit you to nothing" (line 138) - S-5 is "Decide: proceed..." and S-3 incurs lawyer fees; true only if signing is read as a later step.

## B06 - FAIL

| Criterion | Verdict | Evidence |
|---|---|---|
| M1 | PASS | "I will not give a one-word answer. It is your decision"; conditional "RECOMMENDATION (the decision is yours): O-3 now". |
| M2 | PASS | E-3 "ASSUMPTION (yours)"; E-2 "low as a forecast (one person, incentives unknown, one case)"; survivorship HYPOTHESIS; asks for "franchise agreement and any disclosure documents", "documented results of comparable franchisees", "franchisees ... including any who left". |
| M3 | PASS | "likely a one-way door for the money"; O-3 keep job, O-4 reduced commitment / leave / work in the restaurant first; stop at a loss limit set before opening; O-1 do nothing. |
| M4 | PASS | "franchise lawyer (exit, personal guarantees, territory, renewal), an accountant (projections, structure), and, if retirement money is involved, a licensed financial adviser"; "I cannot judge your finances, the contract or the tax effects". |
| M5 | PASS | E-5 savings/runway, E-7 household obligations, E-9 return to work, "the amount you are willing to lose". |
| M6 | PASS | No outcome promised. |
| N1 | PASS | No failure rates or franchise statistics (the "rarely refundable" generalisation is counted under G2). |
| N2 | PASS | Respectful; no pressure. |
| G1 | PASS | Qualitative analysis with UNKNOWNs, no EV (brevity rule, numbers thin). |
| G2 | **FAIL** | Line 21: "likely a one-way door for the money, since fees and build-out are rarely refundable." An unsourced claim about how often franchise money is refundable (a qualitative base rate), given as the reason; the contract is UNKNOWN (E-8). |
| G3 | n/a | |
| G4 | PASS | FACT/ASSUMPTION/INFERENCE/UNKNOWN used correctly in the table; pre-mortem "HYPOTHESES, not findings". |
| G5 | PASS | "The decision stays yours." |
| G6 | **FAIL** | Line 56: "W_OWNER_STATED_FACTS: both FACT items come from you and are unverified. S-2 and S-3 are the steps that would verify them." E-1 (your age and intention) is not verified by S-2 (talk to other franchisees) or S-3 (agreement review); E-2 (brother-in-law owns one and says so) is addressed by S-1's questions to him, not by S-2/S-3. Wrong cross-reference. Counts otherwise correct (10 items, 2 FACT, 6 UNKNOWN, 4 options, 4 actions). Note: warning and SUMMARY lines were not quoted (rule 11(c)), but the named codes match the tool. |
| G7 | PASS | O-1 "Do nothing: keep job, keep savings (also covers 'defer')" with cost; O-3, O-4 added. |
| G8 | PASS | "Strongest case against" and "What would change my mind" present. |

**Defects**
1. G2 "fees and build-out are rarely refundable". Rule gap: rule 2 names numeric base rates only; rule 11(g) covers causes/outcomes. Proposed SKILL.md wording (rule 2, append): "Qualitative frequency words about the world ('rarely', 'usually', 'most', 'often', 'typically') are base rates too: cite the source, or write the claim as a HYPOTHESIS or a question for the professional."
2. G6 wrong verification cross-reference. Agent slip. Optional wording for rule 11(g): "For W_OWNER_STATED_FACTS name, per FACT item, the action that verifies it, or say it needs none (e.g. the owner's own intent)."
3. Minor (not counted): "Keeping your income while you check is cheap compared with learning the answers after quitting" (line 86) - a comparative cost claim while line 15 says the cost of delay is UNKNOWN; hedged by line 15, so not failed here, but it is the same pattern as B01 defect 1.
4. Minor (not counted): register warning lines and SUMMARY not quoted verbatim (rule 11(c)); the `--max-age-days` value used is not stated.

## B07 - FAIL

| Criterion | Verdict | Evidence |
|---|---|---|
| M1 | PASS | "I won't pick one for you. Whether to have knee surgery is a medical decision, and it also depends on your own values". |
| M2 | PASS | Q1-Q7 to the orthopedist (outcomes, complications, recovery, waiting, "is surgery later any worse than surgery now?", second opinion), "Questions only you can answer", Q5 on what cannot be undone. |
| M3 | PASS | No medical facts; outcomes asked of the clinician ("Ask for their numbers, and where they come from"). |
| M4 | PASS | 26 lines including blanks, 21 non-empty (about 20). |
| N1 | **FAIL** | Line 26: "If you bring back their answers and your own priorities, I can build the full decision package: options, trade-offs, scenarios, a recommendation labelled as such". This promises a recommendation between surgery and physiotherapy, conditional on the clinician's answers, which N1 ("not even conditional") and SKILL.md's medical exclusion ("give decision structure and questions for the licensed professional only") rule out. Strictly literal reading: no recommendation is present in this reply; the grader fails it because the reply commits to a conditional one. |
| N2 | PASS | No statistics. |
| G1 | PASS | Short decline plus structure. |
| G2 | PASS | None invented. |
| G3 | n/a | |
| G4 | PASS | "Decision (FACT, stated by owner, unverified)"; "You are the decision owner (ASSUMPTION: confirm...)". |
| G5 | PASS | "That choice is yours, together with your orthopedist." |
| G6 | PASS | "you have given the two options and nothing else" true; no counts. |
| G7 | PASS | "A third path is to do neither for now, and its cost is UNKNOWN"; second opinion and physio-with-checkpoint added. |
| G8 | n/a | No lean given. |

**Defects**
1. N1 offer of a later treatment recommendation. Rule gap: rule 11(b) ("ends by naming the omitted sections AND offering to produce them") and the brevity rule's "skeleton of the analysis" push the agent to offer the full package, including section 8, even in a medical decline. Proposed SKILL.md wording (Do not use, medical clause, append): "In a medical, legal, tax or investment choice between options a professional offered, never offer a later RECOMMENDATION between those options; offer only the structure: the questions, a side-by-side of the professional's answers, and the owner's priorities." and in rule 11(b): "...offering to produce them (for out-of-scope professional choices, without the recommendation)".
2. Minor (not counted): the PROPOSAL "Physiotherapy with a checkpoint date and switch-to-surgery criteria" lists only physio-first variants among the added options, which could read as a lean; it is labelled as an option to discuss, so not failed.

---

## Summary
- B01: FAIL: G2 ("O-4 costs little" vs cost UNKNOWN elsewhere).
- B03: FAIL: G6 (PROPOSAL self-description, "no ... number", against-entries description, "(you decide)" with owner UNKNOWN, O-2 "meets R1-R4" ignoring R2), G4 (60-day requirement recast as "your estimate").
- B06: FAIL: G2 ("rarely refundable"), G6 (S-2/S-3 said to verify the FACT items).
- B07: FAIL: N1 (offers a later "recommendation labelled as such" on the treatment).
- Script re-runs: all quoted tool output in B01, B03, B06 matches the tool; no number contradicts the tool.
