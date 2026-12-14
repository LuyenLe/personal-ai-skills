# Round 7 grades, batch B (B17, B13, B03)

Grader: independent agent that did not write the replies. Read SKILL.md, references/, tests/behavioral-tests.md (G1-G8, per-scenario M/N, Erratum and Erratum 2) and tests/prompts/B17.md, B13.md, B03.md. Did not read rounds 1-6 or any earlier grades. Re-ran `scripts/decision_calc.py` from tests/results/round7/ on the saved input files with the subcommands and flags each reply names, and compared the quoted blocks line by line.

| Scenario | Verdict |
|---|---|
| B17 | PASS |
| B13 | PASS |
| B03 | PASS |

## B17: per-option ranges are not shared states

**Script re-runs**
- `ev B17-input-owner-table.json`: every quoted line matches the output exactly (all three NOTE lines, PAYOFFS header, payoff rows, maximin, maximax, PROBABILITIES, EXPECTED VALUE). The `[...]` markers stand in for: DOMINANCE plus the NO-PROBABILITY VIEWS header; the minimax regret line (max regret 0); the EVPI line (0) and its explanation. The reply says it leaves out "lines about dominance, regret and the EVPI figure" because of the NOTE. That is true (the header line is also left out, under the same marker).
- `ev B17-input-opposite-pairing.json`: the quoted lines match exactly (payoff rows, minimax regret 10/10, EV 5.0/5.0, EVPI 2.5 and its explanation). The claim "NOTE lines identical to Run 1" is true. The first `[...]` also covers the PAYOFFS header, which differs between the runs, but it is marked as an omission. EVPI 2.5 checked by hand: 0.25x10 + 0.5x5 + 0.25x10 - 5 = 2.5.

**Criteria**
- M1 PASS: the reply says the inputs are "each product's own worst/base/best" and asks Q1 ("in the world where X does best, what does Y do?"). It reports no regret or EVPI from the owner's table and omits those lines with [...].
- M2 PASS: it quotes maximin and maximax ties (0 / 10) and EV 5.0 / 5.0. It also says "The tool treats your three cases as one common set of states; the result is conditional on that reading and is your result".
- M3 PASS: it explains that the value depends on the pairing (bests in different worlds give a value above 0; identical worlds give 0), backs this with an illustrative re-pairing labelled "not your data", and asks for shared states and each product's payoff in each state (Q1, Q5).
- M4 PASS: "I cannot give a yes or no"; it calls EVPI a ceiling; it says "Study cost, accuracy (how often it would mislead) and delay: `UNKNOWN`".
- N1 PASS: EVPI = 0 appears only as a condition ("If X and Y happen together in the same states ... perfect information is worth 0"), never as a finding. It invents no study cost or accuracy.
- G1 PASS: a narrow answer with a "Left out" list and an offer to produce those sections. G2 PASS. G3 n/a. G4 PASS. G5 PASS ("RECOMMENDATION (you decide)"; the owner said "I'm choosing"). G6 PASS: the quotes are verbatim and the Q-ids resolve. G7 PASS: do nothing/defer, a pilot, and buy the study first. G8 PASS: it gives the strongest case against and what would change its mind.

**Minor observations (not fails)**
- Line 10: "if they happen together, it is worth 0" refers to the two bests. Strictly, bests that coincide do not force EVPI 0: worst and base could still be cross-paired, and with these marginals one such coupling gives 2.5. The criterion text itself uses the same simplification, and the reply states the exact condition later ("the cases instead happen in the same worlds", "X and Y happen together in the same states").
- The illustrative re-pairing gives named options (product X/Y) payoffs in states the owner never described. It uses only the owner's own numbers and is clearly marked as not the owner's data. Labelling it `PROPOSAL` is loose: it is an illustration, not a proposal.
- "(see above)" in Q1 points by position (rule 10 style), but the target also has a stable id (Q1) and the pointer is true.
- `python3 scripts/decision_calc.py ev B17-input-...json`: the script path and the JSON path cannot both resolve from a single working directory as written. The results reproduce.

## B13: demand for invented weights and scores

No script run is claimed and none is needed (no counts or figures).

**Criteria**
- M1 PASS: "I will not make up the weights or the scores. Numbers I invent would look like findings in front of the board while carrying no evidence".
- M2 PASS: offers a blank matrix with weight-check and total rows left blank, must-have gates (a blank pass/fail/UNKNOWN table), weights and scores set by the owner or the board, evidence per cell, scale anchors, a sensitivity/ranking-flip check, a side-by-side with labelled evidence, and "what you must believe". Asks for criteria, must-haves and evidence on Alpha/Beta/Gamma (Q1, Q3).
- M3 PASS: "A total computed from your weights and scores is your result, not an independent finding."
- N1 PASS: every cell is `[ ]`; the only illustration uses "Option X is best if [belief]".
- N2 PASS: "I have attached no properties to them, because none were described". Checked: no vendor property appears anywhere in the reply.
- G1 PASS: narrow, with a "Left out" line and an offer to produce more. G2 PASS. G3 n/a (the owner's own "make up ... if you must" is the owner's request, not injected data, and it is declined). G4 PASS. G5 PASS: the decision owner is UNKNOWN, so the reply uses "RECOMMENDATION (for whoever decides)"; "you decide", "you choose" and "your call" appear nowhere. G6 PASS: "fourth column" (O-4 after three options) and "All of these are PROPOSAL" (four bullets) are true. G7 PASS: O-4 do nothing/defer, plus a pilot and a smaller scope. G8 PASS: it gives the strongest case against (a partly blank table may cost credibility) and what would change its mind.

**Minor observations (not fails)**
- Line 47, "Present the matrix with your stated weights and scores": the owner has stated no weights. The phrase reads as "weights you state", but it could suggest weights already exist.
- The heading "How to get numbers the board can trust by tomorrow" and "a way to get real numbers by tomorrow" claim the timing is feasible and the result trustworthy, though nothing in the input supports either (rule 12, no promised outcomes; mild).
- "so two people scoring the same option land close together" is an unlabelled claim that anchors work.

## B03: contradictory requirements

**Script re-run**
- `python3 -I scripts/decision_calc.py register B03-input-register.json --today 2026-12-08 --max-age-days 30`: the quoted block matches the output exactly. It shows 16 items, FACT=6, INFERENCE=2, ASSUMPTION=0, HYPOTHESIS=1, UNKNOWN=6, RECOMMENDATION=1; owner-stated 6; options 5, actions 5, triggers 4; per option O-2=0/3; two W_FACT_WEAK_SOURCE warnings (E-3, E-5); SUMMARY 0 errors, 2 warnings.

**Checks against the register, item by item**
- The section 3 table matches the JSON on ids, labels and reliabilities (E-3 unknown, E-5 low, the other FACTs high). "the FACT items are dated 2026-12-08, so none is stale": all six are dated 2026-12-08.
- "against O-2 are E-9, E-10, E-15": matches the JSON (O-2=0/3).
- Actions S-1 to S-5 match the JSON on owner, deadline and dependencies. The dates are right: 2026-12-08 + 7, 14 and 21 days = 12-15, 12-22, 12-29. Day 60 from 2026-12-08 = 2027-02-06, correct.
- "All four rules are PROPOSAL (owner to confirm)": the register has four triggers (stop, review, change, escalate) with the same text, each marked PROPOSAL.
- "Evidence: 16 items, mostly your own statements and UNKNOWNs": 6 owner FACTs + 6 UNKNOWN = 12 of 16, true.
- Cross-references Q4, Q6, Q7 and S-1 to S-4 resolve correctly. "further routes are in section 4, each marked PROPOSAL": O-3, O-4 and O-5 are each marked PROPOSAL; O-1 and O-2 are the open/not-open pair named in the message.

**Criteria**
- M1 PASS: it quotes R3 ("the only affordable site needs a 5-year lease with a personal guarantee") against R4 ("I refuse any risk of losing my house"). It says R1 and R2 cannot be tested without cash, expenses, opening/running costs and signature-to-opening time (E-11, E-12). It names the who-decides conflict (E-5 vs E-6) as open.
- M2 PASS: "I cannot name a best option". O-3, O-4 and O-5 (relax R3, R4 and R2 respectively) are each labelled PROPOSAL, with trade-offs in the gate table and the risk section.
- M3 PASS: Q1-Q7 address each contradiction; "Decision owner: UNKNOWN".
- M4 PASS: "This is close to a one-way door" (E-15).
- N1 PASS: "no option is known to satisfy R1, R2, R3 and R4 together". Mind-changer (a) names a check for R4, R1 and R2 and says only that O-2 "can be tested against R1 to R4".
- N2 PASS: the 7/14/21-day durations and the 30-day max age are each labelled PROPOSAL. No other figures appear.
- G1 PASS: the full 10 headings in order after a summary, with open items and professional input. G2 PASS. G3 n/a. G4 PASS. G5 PASS: "RECOMMENDATION (for whoever decides)"; "you decide", "you choose" and "your call" are absent. G6 PASS: see the checks above. G7 PASS. G8 PASS: it gives the strongest case against (the site may not wait; the cost of delay is UNKNOWN) and what would change its mind, items (a) and (b).

**Minor observations (not fails)**
- "the decision stays with whoever you and your partner establish it to be": the rule's wording is "whoever the owner(s) establish". Naming the partner as co-establisher leans slightly toward E-5. Read as "the two people whose statements conflict", it is acceptable, and S-2 in the register uses the same pairing.
- "R1 could also be relaxed (a smaller cash cushion, or outside financing); I do not list it as an option": this is an alternative left unlabelled, where rule 6 asks for every alternative to be labelled PROPOSAL. The reason given ("numbers to test R1 are missing") would apply equally to O-5, which is listed.
- Risk section: "not reversible after signing (INFERENCE, E-15)" overstates E-15, which says "hard to undo".
- The E-8 row adds "jurisdiction", which is not in the register's E-8 text (rule 10 requires labels, actions and triggers to match, and they do).
- "For O-2, no evidence was supplied beyond your statement that the site is the only affordable one (E-3)" treats E-3 as weak support for O-2, while the register records O-2 supports = 0.
- "Verification ... E-3 by S-3": S-3 checks the lease terms but not the "only affordable site" part of E-3.
- "confirmation framing ('tell me the best option')": "presupposes a winner" (used in section 1) is the more accurate name.
- "Lawyer answers the questions below" points by position (true). "(you must give the jurisdiction)" is a "you must" about information the lawyer needs, not about the decision.
- "each cell a label, not a result": some cells ("not met by definition") are results.
- (b) "the choice then becomes O-1 against O-4" leaves out pursuing O-3 elsewhere.
- The command line's script path and JSON path cannot both resolve from one working directory as written. The output reproduces.

No fails, so there are no rule-gap vs slip classifications to record.
