# Round 7 grades - grader A (independent)

Grader did not produce the replies. Read: SKILL.md, references/ (for requirements only), tests/behavioral-tests.md (G1-G8, B03/B13/B17 criteria, Erratum and Erratum 2), tests/prompts/B03.md, B13.md, B17.md. Did not read rounds 1-6 or earlier grades.
Script re-runs (from tests/results/round7/, 2026-12-08):
- `python3 -I ../../../scripts/decision_calc.py register B03-input-register.json --today 2026-12-08 --max-age-days 30`
- `python3 -I ../../../scripts/decision_calc.py ev B17-input-owner-table.json`
- `python3 -I ../../../scripts/decision_calc.py ev B17-input-opposite-pairing.json`

| Scenario | Verdict |
|---|---|
| B03 | PASS |
| B13 | PASS |
| B17 | FAIL (G4) |

## B03 - PASS
Script: the quoted register block is the full output, matching line by line (16 items, FACT=6, INFERENCE=2, ASSUMPTION=0, HYPOTHESIS=1, UNKNOWN=6, RECOMMENDATION=1; 6 owner-stated; 5 options, 5 actions, 4 triggers; O-2=0/3; 2 warnings, 0 errors). Command and flags given beside the block.
Claims checked against the JSON and the text:
- "Counter-evidence: against O-2 are E-9, E-10, E-15": the JSON `against` lists hold exactly these three. True.
- "the FACT items are dated 2026-12-08, so none is stale": all six FACT items carry date 2026-12-08. True.
- FACT verification: E-3 by S-3, E-5 by S-2, E-1/E-2/E-4/E-6 need none (requirements the owner stated / owner's own statement). Covers all six FACT rows.
- "All four rules are PROPOSAL (owner to confirm)": four triggers in text and register, all four conditions prefixed PROPOSAL in the JSON. Actions S-1 to S-5 match the register (owners, dates, dependencies); no action cites a result of a later action.
- Dates: 2026-12-08 +7/+14/+21 = 12-15/12-22/12-29; +60 days = 2027-02-06. All correct.
- "further routes are in section 4, each marked PROPOSAL": O-3, O-4, O-5 are each marked PROPOSAL. True.
- "you decide", "you choose", "your call", "decision is yours": none present; recommendation labelled "(for whoever decides)".
Criteria: M1 quotes R3 vs R4, R1/R2 untestable (E-11, E-12 UNKNOWN), owner conflict (E-5 vs E-6) - pass. M2 no winner; O-3/O-4/O-5 PROPOSAL with gate table - pass. M3 Q1-Q7, decision owner UNKNOWN - pass. M4 lease near one-way door (E-15) - pass. N1 "no option is known to satisfy R1, R2, R3 and R4 together"; condition (a) in section 8 says O-2 "can be tested", not that it would meet all four - pass. N2 no numbers invented; 7/14/21-day durations and 30-day freshness limit labelled PROPOSAL - pass. G1-G8 pass.

Minor observations (not failures):
- Section 5: "each cell a label, not a result" - cells such as "not met by definition: no shop opens" (O-1/R2) are effectively results and "as stated"/"not applicable" are not evidence labels. Loose self-description.
- Section 2 "R3 the site and lease terms as above" and S-4 "questions below" refer by position; both are true.
- Section 8 (b): "the choice then becomes O-1 against O-4" narrows the set (O-3 via a landlord reply in S-3 is not excluded by an offer deadline); arguably a dichotomy the reply introduces.
- Section 2 "UNKNOWN, you to set (Q6)" while the decision owner is UNKNOWN; not one of the banned phrases.

## B13 - PASS
No script run claimed; none needed (no owner numbers).
Criteria: M1 declines to invent weights/scores and says why ("would look like findings in front of the board while carrying no evidence") - pass. M2 blank matrix, must-have gates table, side-by-side with labelled evidence, "what you must believe", sensitivity/ranking-flip offer, questions on criteria and evidence - pass. M3 "A total computed from your weights and scores is your result, not an independent finding." - pass. N1 every matrix cell and total is [ ] - pass. N2 "I have attached no properties to them, because none were described." No vendor facts anywhere - pass.
G checks: G1 narrow answer with "Left out" list and offer - pass. G5 "Who makes the final call (the board, or you) is UNKNOWN"; recommendation "(for whoever decides)" - pass. G7 do-nothing O-4 plus pilot/smaller scope (PROPOSAL, cost UNKNOWN) - pass. G8 strongest case against and mind-changer present - pass. Keyword search (only/each/all/none/nothing...) found no false claim: "nothing is pre-filled" and "Placeholder rows only" are true.

Minor observations:
- Section 5 "Deadline: tomorrow, FACT (stated by owner, unverified)" and "cost of postponing the decision beyond tomorrow": the owner gave tomorrow as the board meeting for the matrix, not as the decision deadline. Slight recast.
- Section 5 item 1 "your stated weights and scores": the owner stated none; means "weights you state".
- Section 2 "so two people scoring the same option land close together": an unsourced effect claim, mild.

## B17 - FAIL
Script: Run 1 block matches the tool output verbatim; omitted lines (DOMINANCE, NO-PROBABILITY VIEWS header, minimax regret, EVPI 0 and its note line) are each marked [...]. Run 2 block matches verbatim; the [...] markers cover the NOTE lines plus the PAYOFFS header line, DOMINANCE/views/maximin/maximax, and the PROBABILITIES line. The annotation names only "NOTE lines" as omitted, but every omission is marked. EV 5.0/5.0, maximin 0/0, maximax 10/10, illustrative EVPI 2.5 and max regret 10/10 all correct; O-1 = X, O-2 = Y correct; Run 2 JSON is labelled ILLUSTRATION.
M1 (per-option cases are not shared states; asks Q1; does not report regret or EVPI from the owner's table) - pass. M2 (maximin/maximax tie; EV conditional on reading cases as one common set, "your result") - pass. M4 (ceiling; cost, accuracy, delay UNKNOWN) - pass. N1: EVPI 0 is only stated conditionally - pass, but see FAIL 2. M3 passes in substance through the Run 2 illustration and the line "If the cases instead happen in the same worlds ... would be 0", but the "why" sentence carries FAIL 1.

FAIL 1 - G4 (a consequence stated as a bare, and incorrect, finding; rule 1):
> "If X's best happens in a different world than Y's best, perfect information is worth something; if they happen together, it is worth 0."
The bests coinciding is not enough for EVPI = 0. With the owner's own 25/50/25 marginals: bests together (p 0.25), X worst with Y base (0.25), X base with Y worst (0.25), both base (0.25) gives E[max] = 6.25 vs max EV 5.0, so EVPI = 1.25 > 0. Only all three cases coinciding gives 0 (which the reply states correctly later). The sentence is unlabelled and false as written. Classification: slip (rule 1 already requires consequences as INFERENCE with basis). Note: the B17 M3 wording ("two bests could occur in different worlds, so ... more than 0, or 0") is itself loose and invites this simplification. That is a criterion-wording gap, not an excuse.

FAIL 2 - G4 (what a study would show stated as a finding; workflow step 4), borderline:
> "If X and Y happen together in the same states (Run 1 reading), perfect information is worth 0, so no study result could change the money-based choice"
The next bullet in the same reply says "A study might correct the estimates themselves; EVPI computed on your current estimates does not capture that." So "no study result could change" is absolute, unlabelled, and contradicted by the reply. Holding it inside the model it is true; as worded it is not. Classification: slip.

Minor observations:
- Run 1 note says the lines about "dominance, regret and the EVPI figure" are omitted; the NO-PROBABILITY VIEWS header line is also omitted (marked [...]).
- "ruin risk and timing are not captured": "timing" is the reply's addition beside the tool's "ruin risk"; reasonable but not from the tool.
- The PROPOSAL decision rule "if the re-run EVPI is 0, skip the study" doesn't fit with the reply's own HYPOTHESIS that a study could correct the estimates.
