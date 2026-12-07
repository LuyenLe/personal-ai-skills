# Templates and file formats

## 1. Full package (10 headings, in this order)
Start with **Decision summary** (3-5 lines): the decision and owner; evidence status (counts from `register`); the recommendation and what it depends on; what the owner must decide next.
1. **Problem Statement** - decision in one sentence; symptom vs suspected cause (HYPOTHESIS); owner; deadline; reversibility; framing issues found.
2. **Decision Objective** - objectives, success criteria and measures, must-have constraints vs preferences, UNKNOWN measures.
3. **Evidence and Unknowns** - table: id, claim, label, source, reliability, date; then UNKNOWNs with impact; bias checks that applied; counter-evidence found or missing.
4. **Available Options** - O-1.. incl. do-nothing, with one-line description and what you must believe for it to be best.
5. **Trade-off Analysis** - qualitative table (benefits, costs, resources, opportunity cost, short/long term, dependencies); owner-supplied weights only; dominance and lenses from the script.
6. **Risk and Opportunity** - risks (likelihood/impact qualitative unless supplied, detectability, reversibility, mitigation), opportunities, second-order effects (HYPOTHESIS unless evidenced).
7. **Scenario Analysis** - best/base/worst per option in words and owner's units; `ev` output quoted; sensitivity/breakevens; EV/EVPI only if probabilities were supplied.
8. **Recommendation and Rationale** - RECOMMENDATION, why, strongest case against, what would change the mind, conditions under which it is wrong; explicit "decision is yours" (unless the decision owner is UNKNOWN: then "for whoever decides").
9. **Action Plan** - S-1.. with owner, deadline, dependencies, done-criterion; experiments; first step this week.
10. **Review Triggers** - leading/lagging indicators with baselines, checkpoints with dates, continue/change/stop conditions.
Close with **Open items** (UNKNOWNs and questions to the owner) and, if relevant, which professional to consult and what to ask.

## 2. Short forms
- **Evidence audit only:** register table + bias findings + missing counter-evidence + what to collect. List omitted sections.
- **Pre-mortem:** failure stories ranked by plausibility and impact, early-warning signals, mitigations, changes to the plan.
- **Experiment design:** hypothesis, refuting observation, method, sample and limits, cost, time, decision rule (fixed in advance).

## 3. Payoff file for `decision_calc.py ev`
```json
{"unit": "USD thousand, 12-month net (illustrative)",
 "scenarios": [{"id": "worst", "p": 0.25}, {"id": "base", "p": 0.5}, {"id": "best", "p": 0.25}],
 "options": [
  {"id": "O-1", "name": "do nothing", "payoffs": {"worst": -5, "base": 0, "best": 10}},
  {"id": "O-2", "name": "pilot", "payoffs": {"worst": -10, "base": 15, "best": 40}}]}
```
Scenarios are shared states of the world (see `options.md` s3), not each option's own best/base/worst. `p` fields are optional, all-or-none; they must be the OWNER's estimates (label ASSUMPTION). Without them the tool prints only dominance, maximin, maximax and minimax regret and states that EV/EVPI were not computed. Payoffs are the owner's. Run: `python3 scripts/decision_calc.py ev file.json [--sweep best]`.

## 4. Register file for `decision_calc.py register`
```json
{"options": [{"id": "O-1", "status_quo": true}, {"id": "O-2"}],
 "recommended_option": "O-2",
 "evidence": [
  {"id": "E-1", "label": "FACT", "text": "...", "source": "owner's March report", "source_type": "owner", "reliability": "medium", "date": "2026-03-01", "supports": ["O-2"], "against": ["O-1"]},
  {"id": "E-2", "label": "INFERENCE", "text": "...", "basis": ["E-1"], "supports": ["O-2"]},
  {"id": "E-3", "label": "UNKNOWN", "text": "customer willingness to pay at the new price", "against": []}],
 "actions": [{"id": "S-1", "owner": "owner", "deadline": "2026-12-20", "depends_on": []}],
 "review_triggers": [{"kind": "stop", "condition": "fewer than N of M pilot users return in week 3"}]}
```
Run: `python3 scripts/decision_calc.py register file.json --today YYYY-MM-DD --max-age-days N` (always both flags). `source_type: "owner"` marks owner-stated facts. Trigger kinds: continue/change/stop/review/go/no-go/escalate/deadline. Paste its generated counts verbatim; fix every `E_*`; explain or fix each `W_*`. Findings you add yourself are "manual observations", not tool output.

## 5. Decision memo (short form)
Header (decision, owner, date, status); Decision in one sentence; Evidence summary (labels, counts from `register`); Options considered (incl. do-nothing); Recommendation (RECOMMENDATION) with strongest case against; Conditions/triggers to revisit; Open items. One page; the owner decides.
