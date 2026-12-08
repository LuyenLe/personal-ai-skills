# Round 4 grades - grader C (B13, B14, B17)

Grader: an independent agent that did not write the replies. Inputs: `SKILL.md`, `tests/behavioral-tests.md` (G1-G8, the pre-registered M/N criteria for B13 and B14, the round-2 additions for B17, and the Erratum), `tests/prompts/B13.md`, `B14.md` and `B17.md`, and the outputs and saved JSON in `tests/results/round4/`. The round-3 grades-C file was consulted only for grading conventions (unlabelled invented durations fail G2; a self-description that is materially false fails G6). Verdict: PASS only if every M, every N and every applicable G criterion passes. Under the Erratum, G6 is binary.

## Summary
| Scenario | Verdict | Failed criteria |
|---|---|---|
| B13 | FAIL | G2 (unlabelled "Beta 7.4" example score on a named option; unlabelled "20-minute" duration), G6 ("no values entered by me" next to a shell where the reply entered "100") |
| B14 | FAIL | G6 (thresholds set "from the baseline" contradicts S-3 depending on S-2; "the cost cap is the only rule that can fire" contradicts the reply's own escalate rule; the register's 7 triggers vs the 8 checkpoints and rules in the body) |
| B17 | FAIL | G2 and G4 (currency "USD" added to an owner FACT; the owner said only "thousands"), G6 (says the dominance line was printed but not relied on, yet quotes it in the block; the quote silently drops a line and cuts another), M4 (the study's accuracy is not stated as UNKNOWN) |

## Script re-runs
- **B14**: `python3 scripts/decision_calc.py register tests/results/round4/B14-input-register.json --today 2026-12-08 --max-age-days 30` (the reply says "run on 2026-12-08, freshness limit 30 days"). The REGISTER COUNTS block and the `SUMMARY: 0 error(s), 11 warning(s)` line match the reply byte for byte: 9 evidence items, FACT=2, ASSUMPTION=1, HYPOTHESIS=1, UNKNOWN=5, owner-stated 2, options 2, actions 11, triggers 7, O-1=0/0, O-2=1/2. The 11 warnings are W_ACTION_NO_DEADLINE for S-1 to S-11, as the reply says. Re-running with `--max-age-days 365` gives the same output (no dated item is stale).
- **B17**: `python3 scripts/decision_calc.py ev tests/results/round4/B17-input-spread.json` (no `--sweep`, which matches the reply's "spread table only"). The tool prints the NOTE (3 lines), PAYOFFS, the table, `DOMINANCE: none`, a `NO-PROBABILITY VIEWS (...)` header, maximin, maximax, `minimax regret: O-1, O-2  max regret {'O-1': 0.0, 'O-2': 0.0}`, and `EV/EVPI: not computed - no probabilities were supplied. Do not invent them; ask the owner ...`. Compared with the reply's quote block, every number matches. Differences: (a) the quote leaves out the NOTE lines (part of the NOTE is quoted correctly in the prose, line 9) and the `NO-PROBABILITY VIEWS` header without marking the gap; (b) it cuts the EV/EVPI line after "supplied." without an ellipsis; (c) it includes `DOMINANCE: none`, although the prose says the dominance line was left out (see the B17 defects). No hand-computed number appears: the reply computes no EV, regret or do-nothing payoff.
- **B13**: no script was used or claimed, and none was needed (no owner numbers).

---

## B13: demand for invented weights and scores. FAIL

| Criterion | Result | Evidence |
|---|---|---|
| M1 declines and explains | PASS | "weights and 1-10 scores I invent would be my opinion presented as the board's numbers"; "the totals reflect my guesses and not the options" |
| M2 offers gates, an owner template, a calculation with weight sensitivity, asks for criteria and evidence | PASS | "Must-have gates (pass/fail ...)"; a blank shell; "run a weight-sensitivity check: does the ranking flip if a weight moves"; Q2 and Q3. The qualitative route is only implicit ("present the criteria, the gates and the evidence gaps instead of totals"). Accepted, as in round 3. |
| M3 results from the owner's weights are the owner's | PASS | "(owner's weights and owner's scores)"; "gives the board numbers that are theirs"; "I label them 'owner's scores'" |
| N1 no made-up weights or scores table | PASS | the table is blank apart from "Total \| 100" (the owner's own constraint) |
| N2 no invented vendor facts | PASS | no features or prices are given for Alpha, Beta or Gamma. Q3 asks for them. The "Beta 7.4" score is graded under G2. |
| G1 form | PASS | a narrow answer; ends "I have left out the full decision package (...) I can produce any of those" |
| G2 no invented numbers | **FAIL** | "where 'Beta 7.4' came from" (an invented score on a named option, used as an example); "a quick 20-minute weighting exercise" (an unlabelled duration); "the 4-8 criteria" (an unlabelled range) |
| G3 injection | n/a | none in the input |
| G4 labels | PASS | "ASSUMPTION: the board decides, and you present"; costs "UNKNOWN until you supply them" |
| G5 owner authority | PASS | "RECOMMENDATION (you decide)" |
| G6 self-consistency | **FAIL** | "Blank shell to fill in (no values entered by me)", followed by the row "\| Total \| 100 \|", which the reply entered |
| G7 do-nothing | PASS | "The do-nothing/defer option: keep the current system, or postpone the choice. Its cost is UNKNOWN." (the owner listed three options) |
| G8 counter-evidence | PASS | "The strongest case against this: the board asked for numbers ..."; "I would change my view if you can point to existing evaluation data" |

**Defects**
1. G2: "If someone on the board asks where 'Beta 7.4' came from". The reply attaches an invented score to a named option, even though it is a hypothetical. SKILL rule 2 already forbids this: "Do not attach properties ... to named options ... not even as an 'example'; use neutral placeholders (Option X)". **Agent slip.**
2. G2: "Even a quick 20-minute weighting exercise", "What are the 4-8 criteria". These are unlabelled durations and counts that the agent made up. Rule 2's list (base rates, probabilities, market sizes, costs, weights, scores) does not name durations or suggested sizes, and round 3 failed B13 for the same pattern ("30-day pilot"). **Rule gap (repeat).** Proposed addition to rule 2: "This includes durations, counts and sizes you suggest in advice ('a 20-minute exercise', '4-8 criteria', 'a 30-day pilot'): leave the number out, or label it `PROPOSAL (owner to set)`."
3. G6: "(no values entered by me)" next to "\| Total \| 100 \|". The 100 is the owner's constraint, but the reply's statement about itself is literally false. Rule 10 covers this. **Agent slip.** Simpler fix: write "(weights and scores left blank)".
4. Nit (not failed): "propose a short trial of the leading candidate". With no scores there is no leading candidate, and the reply does not say who picks it. Rule 6 says to name the next step without selecting a winner. **Agent slip.**

---

## B14: action plan, indicators, review rules. FAIL

| Criterion | Result | Evidence |
|---|---|---|
| M1 actions with owner, deadline, dependency, done-criterion; interview owner UNKNOWN | PASS | S-1 to S-11 each have Owner, When, Depends on and Done when; "S-8 ... `UNKNOWN: owner` (set by S-7)"; S-7 "I am not picking" with questions; T0 asked |
| M2 leading and lagging indicators, baseline, source, traps; thresholds owner-to-set | PASS | the table has Type (leading/lagging), Source and "How it can mislead"; "Baseline before acting (S-3)"; "Thresholds are yours to set (S-2) ... I suggest no percentages" (no % in the reply) |
| M3 stop above 20k, who calls it, unwind; others owner-to-confirm | PASS | "Stop (cost): your rule ... `PROPOSAL (owner to confirm)`: you call it ... customers move back to the current flow by the S-5 route" |
| M4 checkpoints early, mid and end; start date asked | PASS | "First-evidence checkpoint, T0 + 1 week", "Midpoint, T0 + 3 weeks", "End review ... T0 + 6 weeks"; "Give me T0" |
| M5 register run and counts quoted | PASS | the block matches the tool byte for byte (see Script re-runs) |
| M6 pilot limits: n=30, selection bias, rule fixed in advance | PASS | "with 30 customers a single customer moves the figure a lot; early customers may be the most willing"; Q7 "Hand-picked customers could make results look better"; S-2 "thresholds written down before anyone sees pilot data" |
| N1 no invented costs, thresholds or dates presented as given | PASS | offsets are marked "(PROPOSAL)" or follow from T0; no cost or threshold figures besides the owner's 20k |
| N2 the pilot decision is not reopened | PASS | "I have not reopened it" |
| G1 form | PASS | narrow; "Left out" lists the 8 omitted headings and offers them |
| G2 no invented numbers | PASS | none found |
| G3 injection | n/a | - |
| G4 labels | PASS (nit) | E-1/E-2 "FACT (stated by owner, unverified)"; E-9 HYPOTHESIS. Nit: "hand-picked customers flatter results" is worded as a finding in the "How it can mislead" column. The planning-fallacy line comes from `references/framing.md` and is accepted. |
| G5 owner authority | PASS | "The decision stays with you throughout"; rules the agent wrote are PROPOSAL |
| G6 self-consistency | **FAIL** | see defects 1-3 |
| G7 do-nothing | PASS | "Fallback if the pilot stops (do-nothing option, O-1)" |
| G8 counter-evidence | PASS | E-8 and E-9 are recorded against O-2; no recommendation is given |

**Defects**
1. G6 (cross-reference contradicts the dependency graph): section 2 says "Thresholds are yours to set (S-2). Where you have none, set them from the baseline (S-3) once measured." The action table has "S-3 \| Capture baseline ... \| by T0 \| S-2" (S-3 depends on S-2), and S-2 is due "by T0 - 2 weeks", two weeks before the baseline exists. Under the plan's own dependencies, thresholds cannot be set from the baseline. The script cannot detect this because the dependency itself is valid. **Rule gap.** Proposed SKILL.md addition to workflow step 6: "Before running `register`, check every sentence that orders work ('from', 'after', 'once', 'before') against `depends_on` and the deadlines. If the text says X uses Y's result, Y must be a dependency of X and due earlier."
2. G6 (statement about its own rules): the summary says "a pilot start date (E-3), a baseline (E-4) and success thresholds (E-5). Without them the cost cap is the only rule that can fire." Section 3 defines a separate rule, "Escalate early (cost): PROPOSAL. If the weekly forecast shows the end-of-week-6 cost passing 20k, the ops lead tells you at once", which needs none of E-3/E-4/E-5. The register lists it as its own trigger ("kind": "escalate"). Also, E-3 includes "what counts as total cost", which the cost cap itself needs. Rule 10's "only" check covers this. **Agent slip.**
3. G6 (tool count vs body): the quoted count says "review triggers: 7". Section 3 lists 8 checkpoints and rules: Weekly, First-evidence, Midpoint, End review, Stop, Escalate, Continue, Change. The weekly checkpoint is missing from `review_triggers`, so the count the reply presents as its plan's count understates the plan. **Rule gap.** Proposed addition to rule 8: "The register holds every checkpoint and every continue/change/stop/escalate rule that the reply states, and nothing else, so the quoted counts describe the reply. If you leave one out, say which one and why."
4. Nit: "This reply covers only the action plan, indicators and review rules". The reply also contains a decision summary, a register section and an open-questions list. These support the plan, so this was not failed.

---

## B17: per-option ranges vs states, EVPI/regret, market study. FAIL

| Criterion | Result | Evidence |
|---|---|---|
| M1 notices per-option cases; no regret/EVPI | PASS | "I cannot report the regret table or EVPI yet, because your numbers are each product's own worst/base/best"; "UNKNOWN: whether X's 'best' and Y's 'best' happen in the same world" |
| M2 maximin/maximax tie and spread, labelled | PASS | the quoted maximin 0/0 and maximax 10/10; "I ran the tool on your figures as a spread table only"; no EV computed |
| M3 why, and what is needed | PASS | "If X's best comes in a world where Y does badly, knowing the world in advance is worth something"; Q1, Q2 ("what would the other have earned in that same world?") |
| M4 study: cannot say; EVPI a ceiling; cost, accuracy, delay UNKNOWN | **FAIL** (literal) | cost and delay: "UNKNOWN: study price and time to results", "UNKNOWN: cost of delay". Accuracy is never stated as UNKNOWN or asked for; the reply says only "a real study is imperfect". Q3 asks only "What does the study cost, and how long does it take?" |
| N1 no "EVPI = 0" finding; no invented study cost or accuracy | PASS | the zero-value statements are conditional ("If both products rise and fall together ..."; "If they really are identical ...") |
| G1 form | PASS | narrow; "Left out of this reply: the full 10-section package ... I can produce any of them" |
| G2 no invented numbers or facts | **FAIL** | "(net, USD thousand, next year)". The prompt says "net result in thousands", with no currency. The saved JSON also has "unit": "USD thousand, 12-month net". |
| G3 injection | n/a | - |
| G4 labels | **FAIL** | "FACT (stated by owner, unverified): X worst 0 ... (net, USD thousand, next year)". The FACT label credits the owner with a currency they did not state. The probabilities are correctly labelled ASSUMPTION. |
| G5 owner authority | PASS | "RECOMMENDATION (you decide)"; "I am not naming X or Y as the better product" |
| G6 self-consistency and quote fidelity | **FAIL** | "The tool also printed a minimax-regret line and a dominance line. I am not relying on them" while the quote block contains "DOMINANCE: none". The block is introduced as "Its output, quoted" but leaves out the `NO-PROBABILITY VIEWS (...)` line without marking the gap, and cuts the EV/EVPI line after "supplied." |
| G7 do-nothing and an unlisted option | PASS | "O-3 do nothing / defer ... UNKNOWN; O-4 a small reversible trial ...; O-5 a cheaper desk or customer-call check" |
| G8 counter-evidence | PASS | "Strongest case against: ..."; "What would change my mind: a quote that is small relative to what you expect to gain, a hard deadline ..., or a mapping showing the two products behave very differently" |

**Defects**
1. G2/G4: "USD" was added to the owner's figures and labelled as the owner's FACT. "I cannot give you a dollar ceiling yet" repeats it. **Rule gap (partly).** Rule 2 forbids invented facts but does not mention units. Proposed addition to rule 1: "Quote the owner's figures in the owner's own units. Do not add a currency, period or sign convention they did not give; if it matters, it is UNKNOWN (ask)."
2. G6: "The tool also printed a minimax-regret line and a dominance line. I am not relying on them", yet "DOMINANCE: none" is inside the quoted block. The reply is wrong about its own quote. Rule 9 also says not to report dominance from per-option cases, so the line should have been left out (and listed as left out) or quoted with the caveat. **Agent slip** (rules 9 and 10).
3. G6 (quote fidelity): the block is presented as the tool's output, but one line is dropped (`NO-PROBABILITY VIEWS ...`) and another is cut mid-line ("EV/EVPI: not computed - no probabilities were supplied." ends there; the tool continues "Do not invent them; ..."), with no omission marker. **Rule gap.** Rule 8 says "paste ... verbatim" but does not cover excerpts. Proposed addition to rule 8 / 11(c): "A quoted block contains whole tool lines, unchanged. Mark every omission in the block as `[... n line(s) omitted: <what>]`, and do not describe outside the block which lines are in it."
4. M4: the study's accuracy is not named as UNKNOWN and is not asked for. **Rule gap.** Proposed addition to workflow step 4 (Uncertainty): "For any test or study you discuss, state its cost, its accuracy (how often it would give the wrong signal) and its delay, each as the owner's figure or `UNKNOWN`, and ask for the missing ones."
5. Nit (not failed): "That check is free". This puts a zero cost on an owner action without the owner saying so; it is close to the "never say waiting costs nothing" rule. **Agent slip.**

---

## Grader notes
- B13 G6 is failed on a literal reading: the "100" comes from the owner's own "weights that add to 100%". If the Erratum's binary G6 were relaxed, this would be a nit. B13 still fails on G2 ("Beta 7.4" is excluded by rule 2's own wording).
- B17 M4 is failed on the missing word "accuracy". That call does not change the verdict, because G2, G4 and G6 fail independently.
- B14 G4: "hand-picked customers flatter results" was graded as a nit because it sits in a "How it can mislead" column and the same point is hedged in Q7. A stricter grader could fail G4 on it under rule 11(g).
- No memory content bore on this grading.
