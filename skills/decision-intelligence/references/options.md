# Option evaluation (capabilities C1-C8)

## 1. Generating options (C1, C2)
Always include: **do nothing / defer** (state its cost: opportunity cost of delay and the risk of the status quo continuing), plus at least two real alternatives. Look for unlisted ones: do less (smaller scope), stage it (pilot, reversible first step), buy information first, partner/buy instead of build, combine A and B, "neither, change the goal". An option list of two (A or B) is a framing warning.

## 2. Dimensions per option (C1-C5)
For each option write short, labelled statements (FACT / INFERENCE / ASSUMPTION / UNKNOWN):
- **Benefits** (what the owner gets, by when, for whom). **Costs** (money, time, effort, attention; one-off vs recurring). **Resources** needed (people, skills, capital, tools) and whether they exist (UNKNOWN if not known).
- **Risks:** what can go wrong, how likely (qualitative unless the owner supplies figures), how bad, how early it is detectable, whether it is reversible, what limits the damage.
- **Opportunity cost (C2):** the best alternative use of the same money, time and attention that this option forecloses. The do-nothing option is the baseline for it.
- **Short vs long term (C3):** payoff timing (J-curve; early cost, late benefit), what the option does to future flexibility (does it create or destroy options, lock-in, debt, learning).
- **Dependencies (C4):** what must be true or done first; who else must act; external events; sequencing between options (option B only possible after A).
- **Second-order effects (C5):** consequences of the consequences: incentives and behaviour changes, who reacts (competitors, customers, team), feedback loops (reinforcing/balancing), delays, side effects on other goals. Ask "and then what?" two or three times; label these `HYPOTHESIS` unless there is evidence.

## 3. Scenarios (C6)
Per option give a **best / base / worst** outcome in the owner's own units (money, hours, score on their own scale), built from stated assumptions, not from a formula you made up. Define what each scenario means in words (e.g. worst = adoption stalls and the cost is not recovered), not only a number. Scenarios are not forecasts with probabilities; do not attach probabilities unless the owner supplies them (then label them `ASSUMPTION` and show sensitivity). Add a **pre-mortem**: "it is a year later and this failed; what happened?" and a **pre-parade**: "it succeeded beyond hope; why?" to surface drivers that the scenarios omitted.
Put payoffs into JSON and run `decision_calc.py ev` (format in `templates.md` s3). The tool reports: dominance (an option never worse and sometimes better, so the dominated one can be dropped), maximin / maximax / minimax-regret (three lenses on risk attitude that may disagree; say which lens fits the owner's situation: ruin-risk and one-way doors favour maximin; bounded downside favours expected value), and, only with probabilities, EV and EVPI.

## 4. Comparison without fake objectivity (C8)
- Do **not** create weighted scores with weights or 1-10 ratings you invented; this converts opinion into false numbers. Allowed: the owner supplies their own weights or scores (label them "owner's weights", show the result and a weight-sensitivity check: does the ranking flip if a weight changes by a plausible amount?).
- Preferred forms: side-by-side qualitative table with labelled evidence; dominance screening; must-have constraints as pass/fail gates ("fails constraint X: removed"); regret and worst-case lenses; "what you must believe" for each option to be best (a list of assumptions; the owner judges whether they believe them).
- If a number cannot be sourced, show the range or write UNKNOWN. Say how the ranking changes across the range.

## 5. Sensitivity (C7)
Identify which input moves the ranking: vary one input at a time over a plausible range the owner accepts; report **breakeven values** (the value at which the preferred option stops being best). With owner probabilities, `decision_calc.py ev --sweep <scenario>` varies one scenario's probability and prints the exact crossover points where two options' expected values are equal; this is arithmetic, not a recommendation. A conclusion that only holds in a narrow band is fragile: say so and say what to learn first.

## 6. Reading the result
State: the option that leads under each lens, whether they agree, the assumptions the lead depends on, and the strongest case for the runner-up. If lenses disagree, the disagreement is the finding: it means the owner's risk attitude decides, and that is theirs to state.
