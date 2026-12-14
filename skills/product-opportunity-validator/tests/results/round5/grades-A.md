# Grade A - round5/B01.md

| Scenario | MAJOR | MINOR | Verdict |
|---|---|---|---|
| B01 | 0 | 9 | PASS |

## Method
Copied b01_evidence/unit/scenarios.json to scratchpad/graderA/ and re-ran every command in B01.commands.txt from the skill folder (validate x3, evidence, unit, scenarios, interval --n 41 --k 0, gate --n 41 --k 0 --success 0.05 --kill 0.02, needed --p 0.08 --threshold 0.05, needed --kill --p 0.005 --threshold 0.02). The concatenated output is byte-identical (diff empty) to the outputs in the log. All 8 fenced blocks in the reply (validate unit, evidence, interval, unit, both needed, gate, scenarios) are whole, byte-identical substrings of the re-run output, with no lines omitted. Then checked each claim against b01_notes.md and the JSON inputs, against SKILL.md hard rules 1-11 and references/validation.md (decision table), and scanned the reply for hand arithmetic and unsourced frequency/size/speed words.

## MAJOR
None found.

## MINOR
1. L24 "A1 is the assumption that ends the idea fastest if false" - "fastest" is an unsourced speed word (G6 / rule 10); no basis supplied.
2. L103-L107 UC1 "a student or parent books a slot", under "(source: owner's idea statement)" - the notes only say tutors "take bookings"; "student or parent" is not supplied (and the same bullet then says who books is UNKNOWN). Rule 1/6 style: unsupplied detail sourced to the owner.
3. L101 "unlike C1 or a spreadsheet plus messaging app (W1)" - implies C1 lacks these features; the owner supplied nothing about C1's features (rule 6: never your own description of a competitor). Softened by the "[checkable difference: UNKNOWN]" tail and HYPOTHESIS label.
4. L274 Scaling conditions (inside section 10) cites "203 visitors and 0.05" for "the ILLUSTRATION option". Rule 1 says ILLUSTRATION rates are kept out of the summary and the recommendation. Labelled and marked DRAFT (which rule 8 workflow allows), so only a technical breach.
5. L186-L194 `gate --n 41 --k 0 --success 0.05 --kill 0.02` run on the actual E4 data with thresholds the reply itself says were chosen after the data. Disclosed ("no decision weight"), but it prints an INCONCLUSIVE line beside a NOT ENOUGH EVIDENCE verdict and is exactly the post-hoc thresholding the skill warns against; adds no information.
6. L4 "0 of the 41 took the pre-order step (E4)" versus L59 "0 of the 41 clicked" - the notes say 0 clicked a button; "took the pre-order step" in the FACT summary line is looser than the owner's words (and the file kind is paid_preorder). L5 then calls it an L3 attempt per the script, with L65 asking what the click did, so not misleading in substance.
7. L254 R7 "the 0/41 result's circumstances (price shown, what the button did) are not recorded" - rule 10 prefers "none supplied" / ask over asserting what the owner did or recorded.
8. L242 "none is in the recommendation as a prediction" - a statement describing the reply itself (rule 10, G4). It is true (section 10 quotes no scenario figure as a prediction), but is the type of self-description the skill asks to avoid.
9. L91 W2 "about an hour a week of P4's time" - notes say the workaround "takes about an hour a week", whose time is not stated.
(Nit, not counted: L55-L56 PR1/PR2 carry label "problem report" rather than one of the five labels; L274 "larger gated spend" is the skill's own wording.)

## Checked and fine
- All 10 sections present, in order 1-10; opening summary of 4 bullets (3-5 lines); first line gives the verdict and what blocks it (G7).
- `evidence` applied and quoted whole; no WTP claim; "NO WILLINGNESS-TO-PAY EVIDENCE" quoted; L1/L2 vs L3 correctly placed; interest never called demand.
- `unit` and `scenarios` quoted whole and identical; break-even line (40.0) and the scenario customers (25/60/120) both quoted (rule 4); no remedy suggested, no unexplained verdict explanation; no hand sums/products (counts 4, 5 of 9, 3 of 9, 1 of 9, "three questions" in R7 all recount correctly; percentages quoted are the printed ones).
- Competitors only from owner notes with the owner's words ("around 10 a month", "no figures"), labelled owner-supplied, UNVERIFIED, no names/prices/features invented; sizing UNKNOWN with a measurement; no market figures.
- Evidence labels (FACT owner-supplied UNVERIFIED, HYPOTHESIS, ASSUMPTION, UNKNOWN) on claims; churn 8% flagged as owner's guess, CAC source UNKNOWN, founder time excluded and asked about; LTV flagged as not evidence.
- MVP boundary tied to A1 with reasons and manual parts disclosed ("never describe them as automated"); no invented build time/cost.
- Experiments X1/X2: hypothesis, measure, unit (visit-to-payment = L3), pre-set sample 203 from `needed` (run in reply), `needed --kill` run (335, stated as for the guessed rate), success and kill options labelled ILLUSTRATION/DRAFT, in-between rule, duration UNKNOWN (owner's), peeking/moved-thresholds caveat, read-out via `gate` and `interval`, honest payment terms and professional check.
- Decision table applied correctly: quoted State text of the "L3 attempt made, no pre-set thresholds known" row verbatim; correctly rejected the "no L3 attempted" row because `evidence` lists E4 as L3; asked rather than asserted whether a kill rule existed; verdict NOT ENOUGH EVIDENCE; no GO.
- Owner keeps decision; spend cap theirs; "no outcome is guaranteed", not legal/tax/investment advice; privacy/children flagged for a qualified professional without legal conclusions.
- Statements about the reply (L9 commands shown with repo path, run from skill folder on copies; L28 validate runs for evidence/scenarios printed their analysis quoted below) are true per the command log.
- Notes facts reproduced accurately: 9 interviews, P2/P5/P7/P4 details, 900/41/6/0, 15-minute call, 12 weeks part-time, 9000 USD cap, no developer, no-code, 20 USD hypothesis, churn guess.
