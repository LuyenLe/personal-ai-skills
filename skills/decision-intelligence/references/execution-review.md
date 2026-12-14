# Execution and review (capabilities E1-E4)

## 1. From decision to actions (E1)
Each action: id (S-1...), verb-first description, **owner** (a named person or role, never "the team"), **deadline** (date), **dependencies** (action ids), deliverable/done-criterion, and the first step small enough to start this week. Include actions that **reduce risk** and that **gather information** (the experiment from `uncertainty.md`), not only the "do it" actions. Mark which actions are reversible. Dependencies should form a DAG; the script reports missing ids and cycles. If the owner has not named owners, write `UNKNOWN: owner` and ask; do not assign real people without their say.

## 2. Indicators (E2)
- **Leading indicators** change before the outcome and can be acted on early (pipeline of conversations, trial sign-ups, error rates, time-to-first-result, adherence to the plan). **Lagging indicators** confirm the outcome later (revenue, retention, profit, satisfaction).
- For each: definition, data source, who reads it, cadence, a threshold or direction that matters (owner-set; if unknown, say how to set it from the baseline once measured), and the known way it can mislead (vanity metric, gaming, noise from small numbers).
- Capture the **baseline before** acting; without it the review cannot tell whether anything changed.

## 3. Review checkpoints (E3)
Schedule reviews at dates tied to when information arrives, not just calendar habit: first-evidence checkpoint (earliest point a leading indicator can speak), mid-point, decision-end. At each: compare indicators with expectation, check the critical assumptions, ask whether new options appeared, decide continue/change/stop. Record what was expected so that learning is possible later (a decision journal: date, decision, reasoning, assumptions, expected result, review date).

## 4. Continue / change / stop conditions (E4)
Write them **before** acting, as observable rules:
- **Continue** if <indicator/assumption> holds within <owner threshold> by <date>.
- **Change** (adjust scope/approach) if <condition>; say what is adjusted.
- **Stop** (cut losses, undo, reverse) if <condition> or if cumulative spend/time passes <owner's limit>; say who calls it and how to unwind.
Pre-commitment guards against sunk-cost escalation; the owner may still override, but then records why. State the cost and feasibility of reversing at each stage.

## 5. After the decision
Support the owner's authority: record the final decision they made (it may differ from the recommendation; record both), the reason for any deviation, and update the plan. Do not re-litigate a decision without new evidence or a fired trigger.

## Dates and thresholds
Derive every date from a stated anchor (pilot start date, deadline); if the anchor is UNKNOWN, give offsets ("start + 6 weeks") rather than calendar dates. When you use calendar dates, recompute them from the anchor once in the final text and keep one wording for each (end of week 6 = one date everywhere). Thresholds for indicators and stop rules come from the owner; otherwise write "owner to set" and the question, never a suggested percentage.
