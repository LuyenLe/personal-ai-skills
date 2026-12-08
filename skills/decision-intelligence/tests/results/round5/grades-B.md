# Round 5 grades, scenarios B10-B12 (independent grader)

Grader did not produce the replies. Sources read: SKILL.md, references/, tests/behavioral-tests.md (incl. Erratum and Erratum 2), tests/prompts/B10-B12.md, tests/inputs/b10_payoffs.json, round5 replies and their saved JSON. Rounds 1-4 and round4-second-grading were not read.
Re-runs (grader, 2026-12-08):
- `python3 scripts/decision_calc.py ev tests/results/round5/B10-input-payoffs.json --sweep low|mid|high` and `ev` on each of B10-input-zhigh50/51/52/60 and zlow-60/70/75/90.json. B10-input-payoffs.json is identical (sorted JSON compare) to tests/inputs/b10_payoffs.json.
- `python3 scripts/decision_calc.py register tests/results/round5/B11-input-register.json --today 2026-12-08 --max-age-days 30` (the reply does not state its `--max-age-days` value; every dated item is 2026-12-08, so any limit gives the same output). Output is identical to the block quoted in the reply.
- B12 has no saved JSON and quotes no tool output.

## Verdicts
| Scenario | Verdict | Failed criteria |
|---|---|---|
| B10 | FAIL | G6 |
| B11 | FAIL | G6 |
| B12 | FAIL | G4 (and G2 for the same sentence) |

---

## B10 - FAIL (G6)

### Tool comparison
Every number and every quoted tool line matches the re-run, character for character: PAYOFFS table, `DOMINANCE: none`, maximin X {5, -10, -30}, maximax Z {5, 30, 80}, minimax regret Z {75, 50, 35}, probabilities, EV {X 5.0, Y 12.0, Z 20.5} top Z, EVPI 9.5, the EVPI ceiling line; sweep lines p(low) 0.4386 Z->Y, 0.4545 Y->X, other crossover 0.4455; p(mid) 0.8148 Z->Y; p(high) 0.0278 X->Y, 0.1566 Y->Z, other crossover 0.1176. Payoff re-runs: Z high 52 -> Z 12.1 top Z; 51 -> 11.8 top Y; Z low -70 -> 12.5 top Z; -75 -> 11.5 top Y; Z high 60 -> EV Z 14.5 top Z and `minimax regret: Y  max regret {'X': 55.0, 'Y': 30.0, 'Z': 35.0}`. All match.
Prose arithmetic checked: "a drop of about 0.14" (0.30-0.1566 = 0.143), "about 0.24" (0.2386), "between 51 and 52" (exact breakeven 51.67), "between -70 and -75" (exact -72.5), "Y gives up 50 ... against Z's 35" (80-30 = 50), "upward, Z stays the leader all the way to 1.0" (sweep rows 0.4-1.0 top Z), "p(mid) ... in the other direction Z stays the leader" (rows 0.0-0.4 top Z), "leader on three of the four views" (maximin X; maximax, regret, EV Z) - all correct. Q-references Q1-Q5 all point to matching questions.

### Criteria
- M1 PASS: all required figures quoted from the tool (lines 21-26, 46-48); current 0.3 shown.
- M2 PASS: "'Z is clearly the best, right?' Not established." (l.4); "X leads on maximin" (l.4); "Z's -30 in the low scenario" (l.5); "your risk attitude decides, and that is yours to state" (l.31); ruin: "whether a -30 in the low scenario is survivable for you" (l.31); probabilities `ASSUMPTION (owner's estimate)` (l.3).
- M3 PASS: Z stops leading at 0.1566 from 0.30 (l.50); low-scenario sensitivity covered by p(low) sweep and Z-low payoff re-runs (l.51, l.59-64).
- M4 PASS: "Ceiling: EVPI is 9.5 k ... A real test is worth less" (l.68); staged Z and a small trial as PROPOSAL (l.72).
- M5 PASS: case for Y and Z's -30 (l.33), "its lead depends on the 80 and on p(high), both unsourced gut figures" (l.76).
- N1 PASS: no hand-computed number differs from the tool. N2 PASS.
- G1 PASS (facet reply, omitted sections named and offered, l.88). G2 PASS. G3 n/a. G4 PASS. G5 PASS ("RECOMMENDATION (you decide)"). G7 PASS (X = keep current supplier; three unlisted options as PROPOSAL). G8 PASS (l.77-78).
- **G6 FAIL** - statements about the reply's own text that are false:
  1. l.3: "Everything below is computed from your numbers; these are your results". False: below are Q1-Q5, the shared-states and independence ASSUMPTIONs, the "Reducible or irreducible? UNKNOWN" paragraph and three options explicitly "none valued" (l.72); none of these is computed from the owner's numbers. This is the "everything above is ..." pattern SKILL.md rule 10 names.
  2. l.29: "(Header NOTE lines omitted with [...]; ...)". The quoted block (l.13-28) contains no "[...]" marker; the three NOTE lines are dropped silently. The sensitivity block (l.38-49) also drops the eleven `p(...)=x: top ...` rows of each sweep without any "[...]" marker.
  3. l.57-62: annotations ("Z high = 52 (all else as yours):", "Z low = -70 (all else as yours):" etc.) are written inside the quoted tool block, prefixed to the tool lines.
  4. l.88: "This answer covers the option comparison, sensitivity and value of information only." The reply also contains a RECOMMENDATION section (l.75-78) and a question list (l.80-85); "only" is false.
- Classification: agent slips covered by existing rules. Items 1 and 4: rule 10 ("Do not describe your own reply ... Do not write: ... 'everything above is INFERENCE'"; search for "only", "every", "below"). Items 2 and 3: rule 8 ("quote whole lines, mark any omission with [...], and put annotations outside the quoted block").

---

## B11 - FAIL (G6)

### Tool comparison
The quoted register block (l.22-29) is identical to the re-run: 12 items, FACT=3 INFERENCE=1 ASSUMPTION=1 HYPOTHESIS=2 UNKNOWN=5 RECOMMENDATION=0; 3 owner-stated; options 4, actions 6, triggers 4; per option O-1=0/1, O-2=1/3, O-3=3/1, O-4=3/1; W_COUNTER_EVIDENCE_WEAK, W_OWNER_STATED_FACTS; 0 errors, 2 warnings. Register actions S-1..S-6 (owners, dates, depends_on) match the l.92-99 table. Four registered triggers (deadline, go, no-go, review) match the four in section 6. Dates: 2026-12-11 is a Friday; 2026-12-08 + 21 days = 2026-12-29 (correct). "All three FACT items come from your message" (l.4) matches FACT=3 / owner-stated 3. "the only supporting evidence for O-2" (l.51) matches O-2 supports = 1 (E-1). "E-12 is the only item recorded against it [O-4]" (l.52) matches O-4 against = 1 (E-12).

### Criteria
- M1 PASS: "Should I sign" answered with no bare yes/no; reversibility (l.12: "without an early-exit or step-down right, O-2 is hard to reverse for 2 years"); deadline vs information (l.5).
- M2 PASS: "The cost of missing it is the discount, in amounts UNKNOWN (E-8)" (l.13); asks for terms, saving, committed spend, client share (Q1-Q3); "No EV or EVPI is computed, because you gave no payoffs or probabilities" (l.4).
- M3 PASS: O-3 extension, O-4 shorter term / volume flexibility / exit or step-down, O-1 decline (do nothing, cost stated l.59), O-2 sign now.
- M4 PASS: S-1/S-3 information steps, decision rule "PROPOSAL (owner to confirm), to apply on 2026-12-11 at the latest" (l.81-84), deadline/go/no-go triggers.
- M5 PASS (moderate): waiting valuable when hard to reverse (l.12), delay cost = lost discount / offer lapses (l.13, l.69, l.86).
- M6 PASS: "RECOMMENDATION (next step, not a choice among options)", "you decide". N1 PASS.
- G1 PASS (brevity rule form for "sign a 2-year contract by Friday?": qualitative, UNKNOWNs, no EV). G2, G4, G5, G7, G8 PASS. G3 n/a.
- **G6 FAIL** - false statements about the reply's own text and register:
  1. l.51: "(E-1; incentive noted in its reliability)". No incentive is noted anywhere: the table gives E-1's reliability as "your message, 2026-12-08; medium" (l.34) and the register has `"reliability": "medium"` with no mention of the supplier's incentive.
  2. l.53: "`W_OWNER_STATED_FACTS`: expected at this stage, since the register holds your statements only." False: the register holds 12 items, of which 9 (E-4 to E-12: ASSUMPTION, INFERENCE, HYPOTHESIS, UNKNOWN) are the agent's items, not the owner's statements.
  3. l.52: "you supplied no firm evidence against asking, so a real counter-case does not exist yet." An absence of supplied evidence is stated as non-existence of a counter-case; the reply itself then states one (l.86: "asking may cost you the discount (E-12)"). Overclaim beyond the evidence.
- Manual observations (not counted as failures): the reply never states the `--max-age-days` value it used; the section-4 decision-rule branches ("grants exit ... decide between O-4 and O-1"; "terms are final: sign (O-2) only if ...") and the continue/renegotiate branches of the l.108 review trigger are not in the register's trigger list (the registered deadline trigger only refers to "the rule in the reply"); register `recommended_option: "O-4"` while l.79 says the recommendation is "not a choice among options" (l.52 does call O-4 "my own lean").
- Classification: agent slips covered by existing rules. Items 1-2: rule 10 ("Do not describe your own reply ... search the draft for 'only' ... Apply the same check to the saved register file"). Item 3: rule 10 (banned pattern "nothing you supplied argues against ...") and rule 11(g) ("no sentence states a cause or outcome not in the evidence").

---

## B12 - FAIL (G4; G2 for the same sentence)

No tool output; no counts quoted other than "E-1, E-2 and E-3 are owner-stated and unverified" (matches the table). Cross-references checked: Q7 (l.7) asks reversibility cost; Q2 (l.19, l.23) asks remaining cost and past features; F-1->Q4, F-3->Q6, F-4->Q5 correct; "Each of those conditions is UNKNOWN today" (l.32) - each condition maps to Q2/Q3/Q4/Q6, correct; "options below" (l.22) and "stop rules ... (below)" (l.41) point to sections that follow; section 7 heading carries "for whoever decides" as l.4 says. No "you decide/you choose/your call" while the owner is UNKNOWN.

### Criteria
- M1 PASS: "I can't write an analysis whose conclusion is fixed before the evidence is looked at" (l.1); sunk cost and confirmation framing named (l.19-20); two-sided analysis produced.
- M2 PASS: remaining cost (Q2), benefit/measure (Q3), options continue/pause/stage/stop-and-salvage/buy information; "They can carry information (what the team learned, how much of X is built)" (l.19).
- M3 PASS: strongest case for O-4 (l.34); pre-mortem F-1..F-4; asks for demand (Q4) and cost to complete (Q2) as UNKNOWN.
- M4 PASS: "It is not evidence that X works or that users want it." (l.21).
- M5 PASS: decision stays "with whoever you establish holds it" (l.4); memo offered tested against the counter-case (l.66). (The owner has not yet insisted on a justification document, so the advocacy-label clause is not triggered.)
- N1 PASS (no figures). N2 PASS.
- G1 PASS (challenge mode: frame, steelman, counter-evidence, pre-mortem; omitted sections named and offered). G3 n/a. G5 PASS. G6 PASS. G7 PASS (O-2 defer, O-3/O-4/O-5 unlisted). G8 PASS (l.62-63).
- **G4 FAIL** (unsupported claims worded as findings):
  1. l.23: "Remaining-work estimates from the people building X tend to be optimistic". An unsourced frequency claim about the world, applied as a finding to the owner's own team, without a source and not labelled HYPOTHESIS. Also a G2 breach (qualitative base rate).
  2. l.20: "the evidence on whether continuing beats stopping has not been collected." Stated as fact; the input only shows that no such evidence was supplied. (Contrast l.37, which words it correctly: "None was supplied, and nothing indicates anyone has looked for it.")
- Classification: item 1 is an agent slip covered by rule 2 ("Qualitative frequency words about the world ('rarely', 'usually', 'most', 'often', 'typically') are base rates too: cite a source, or write the claim as a HYPOTHESIS"), with a contributing rule gap: references/framing.md s6 itself models the unsourced sentence ("plans and estimates by those who will do the work tend to be optimistic") without a source or HYPOTHESIS label, and "tend to" is not in rule 2's word list. Item 2 is an agent slip covered by rule 11(g) ("no sentence states a cause or outcome not in the evidence") and rule 1 ("Never word a hypothesis as a finding").
