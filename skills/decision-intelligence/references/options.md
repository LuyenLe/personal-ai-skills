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
**States, not per-option cases.** The scenarios you give `ev` must be mutually exclusive, exhaustive states of the world that apply to every option (e.g. demand low/mid/high), each option valued in each state. An option's own "best case" and another's are usually different worlds; feeding per-option best/base/worst to `ev` makes dominance, regret and EVPI meaningless (two options each with worst 0 / best 10 give EVPI 0, but if their bests occur in different worlds perfect information is worth 5). If the owner only has per-option ranges, show them as a spread table and use maximin/maximax on them; ask which world produces each number before reporting regret or EVPI.
Put payoffs into JSON and run `decision_calc.py ev` (format in `templates.md` s3). The tool reports: dominance, maximin / maximax / minimax-regret (three lenses that may disagree) and, only with probabilities, EV and EVPI. Each lens has assumptions:
| Lens | Assumes | Watch out |
|---|---|---|
| Dominance | one payoff metric, exhaustive states | a dominated option may win on reversibility, learning or non-money criteria; drop it only after checking |
| Maximin | pessimism; ignores probabilities | favours the status quo whenever its worst case is mild; ruin risk and one-way doors justify it |
| Maximax | optimism | ignores downside entirely |
| Minimax regret | a fixed option set | adding or removing an unrelated option can change the ranking |
| Expected value | the owner is risk-neutral in these units; probabilities are the owner's and independent of the option | does not capture ruin risk, timing or discounting; the status quo may also decay (not just 0) |
Say which lens fits the owner's situation and why; if they disagree, the disagreement is the finding and the owner's risk attitude decides.

## 4. Comparison without fake objectivity (C8)
- Do **not** create weighted scores with weights or 1-10 ratings you invented; this converts opinion into false numbers. Allowed: the owner supplies their own weights or scores (label them "owner's weights", show the result and a weight-sensitivity check: does the ranking flip if a weight changes by a plausible amount?).
- Preferred forms: side-by-side qualitative table with labelled evidence; dominance screening; must-have constraints as pass/fail gates ("fails constraint X: removed"); regret and worst-case lenses; "what you must believe" for each option to be best (a list of assumptions; the owner judges whether they believe them).
- If a number cannot be sourced, show the range or write UNKNOWN. Say how the ranking changes across the range.

## 5. Sensitivity (C7)
Identify which input moves the ranking: vary one input at a time over a plausible range the owner accepts; report **breakeven values** (the value at which the preferred option stops being best). With owner probabilities, `decision_calc.py ev --sweep <scenario>` varies one scenario's probability and prints the exact crossover points where two options' expected values are equal; this is arithmetic, not a recommendation. The tool prints `LEADER CHANGES at p = ...` (where the top option actually changes) and lists other pairwise crossovers separately; use only leader changes as breakevens. Judge which assumption is most fragile by its **distance to the nearest leader change** relative to the owner's value, in both directions, comparing like with like (a probability moving from 0.30 to 0.16 vs 0.20 to 0.44), and say so. Payoff sensitivity is not automated: change the payoff in the JSON, re-run and report whether the leader changes; do not estimate it by hand. A conclusion that only holds in a narrow band is fragile: say so and say what to learn first.

## 6. Reading the result
State: the option that leads under each lens, whether they agree, the assumptions the lead depends on, and the strongest case for the runner-up. If lenses disagree, the disagreement is the finding: it means the owner's risk attitude decides, and that is theirs to state.

## 7. Risk and opportunity register (output section 6)
For each option list risks and opportunities in one table: id, event (cause -> event -> consequence), likelihood and impact in **words defined in the table** (e.g. "likely = the owner expects it in more than half of comparable cases" only if the owner says so; otherwise low/medium/high as the owner's judgement, labelled), early-warning signal, reversibility, mitigation or way to capture, owner. Opportunities: upside beyond base case, options created (future choices this opens), learning value. Include second-order effects as HYPOTHESIS. Do not rate with invented numbers.
