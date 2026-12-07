**Decision summary.** You have made the decision (final, yours): a 6-week pilot of the new onboarding flow with 30 customers, with a stop if total pilot cost passes 20k. I am not re-opening it. This reply is the action plan, indicators and review rules only. The evidence for those is thin: most of what the plan needs is still UNKNOWN (start date, what counts as cost, success measures, who does the interviews). The plan elements I authored below (owners, indicators, checkpoints, rules other than your 20k stop) are each a `PROPOSAL (owner to confirm)`. The things you must decide are listed at the end.

**What I am working from**
- FACT (stated by owner, unverified): the 6-week, 30-customer pilot is decided (E-1); stop if total cost is more than 20k (E-2); the team is an ops lead, an engineer and you as owner (E-3).
- UNKNOWN: who does the customer interviews (E-4). You have not decided, so I have not assigned anyone; the interview action below is marked `UNKNOWN: owner`.
- UNKNOWN: pilot start date (E-5), so I give offsets ("start + 6 weeks"), not calendar dates. What counts as "total cost", and in which currency (E-6). Success measures, baselines and thresholds (E-7). How the 30 customers are chosen, whether they start together or in waves, and whether any comparison group exists (E-8). Whether the new flow can be switched off per customer and what that costs (E-9).
- ASSUMPTION (E-10): your 20k cap means cost spent plus cost committed, over the whole pilot, in one currency. Confirmed if you say so or give your own definition.
- No counter-evidence or risk information was provided, so none is reported here. Do-nothing/defer (O-2) is the fallback: if the stop rule fires, the pilot ends and you are back on the current flow. Its cost is UNKNOWN.

**Action plan** (owner column: roles are my PROPOSAL from the three roles you named; I have not assigned anyone by name)

| ID | Action and first step this week | Owner | Depends on | Done when |
|---|---|---|---|---|
| S-1 | Define "total cost" for the 20k cap and open a cost log. First step: list every cost type and say whether it counts | owner | none | Written definition (incl. currency, committed vs spent) and an empty cost log |
| S-2 | Fix the pilot start date. First step: pick the earliest date S-1 to S-8 can be ready | owner | none | A date; then every offset below becomes a calendar date |
| S-3 | Decide who conducts the interviews. First step: write who is available and who customers would be candid with | owner | none | A named person or role |
| S-4 | Choose success measures and thresholds. First step: name the 3 or 4 things that would make you say the flow is better | owner | none | Each measure has a definition, a source, and a threshold you set |
| S-5 | Capture baselines for those measures from the current flow | ops lead | S-4 | Baseline values recorded before start |
| S-6 | Select the 30 customers and record how they were chosen | ops lead | S-2 | List of 30 plus the selection method and whether they start together or in waves |
| S-7 | Make the new flow measurable and switchable per customer | engineer | S-4 | Each chosen measure can be read; a customer can be moved back to the current flow, or the limit is stated |
| S-8 | Write the unwind plan and cost it | ops lead | S-7 | Steps, who does them, and cost to return customers to the current flow |
| S-9 | Run the customer interviews | UNKNOWN: owner (pending S-3) | S-3, S-6 | Number, timing and format of interviews agreed with you, and interviews held |
| S-10 | Update the cost log and indicators every week of the pilot | ops lead | S-1, S-5, S-7 | A weekly entry for each of the 6 weeks |

Deadlines: S-1 to S-8 are "before start"; S-9 timing is yours to set once S-3 is decided; S-10 runs weekly from week 1 to week 6. Reversibility: S-1 to S-6 are planning steps and easy to change; S-7 and S-8 depend on E-9; S-9 cannot be undone once customers have been contacted (a manual observation). I would decide S-3 before S-9 is scheduled, because the interviewer may change cost (E-6) and how candid customers are (for example, if it is the person who built or sold the flow, answers may be softer). That is a question for you, not a finding.

**Indicators** (PROPOSAL: candidates only; you tell me what "better onboarding" means for your customers, and I adjust). Thresholds are owner-set. If you have none, set them from the baseline (S-5) once measured; I am not suggesting any percentage.

| Indicator | Type | Source / reader / cadence | Can mislead by |
|---|---|---|---|
| Cumulative pilot cost against the 20k cap | Leading (the one with a limit you gave) | Cost log (S-1, S-10) / owner / weekly | Costs counted late or not at all; committed costs missing |
| Share of the 30 who finish onboarding | Leading | Product data (S-7) / ops lead / weekly | With 30 customers one customer moves it visibly; read counts, not only percentages |
| Time from sign-up to first useful result | Leading | Product data (S-7) / ops lead / weekly | Only measures speed, not whether the result was useful |
| Support contacts from pilot customers | Leading | Support records / ops lead / weekly | Fewer contacts can mean customers gave up |
| Themes from the interviews | Leading, qualitative | Interviews (S-9) / owner / after each batch | Selection of who agreed to talk; the interviewer's influence |
| Customer satisfaction and retention | Lagging | Survey or account data / owner / at week 6 | May not show within 6 weeks; whether it can is UNKNOWN |

Baseline first: S-5 must be done before the first pilot customer starts, otherwise week 6 cannot tell whether anything changed. If no comparison group exists (E-8), a change over the 6 weeks cannot be separated from other changes in the same period; note that in each review.

**Review checkpoints** (offsets from start, because E-5 is open)
- Start + 1 week: first evidence. Earliest point a weekly leading indicator can speak. Check cost against the cap and whether the indicators can actually be read.
- Start + 3 weeks: mid-point. Compare each indicator with your threshold, re-check the assumptions (E-6, E-10), ask whether a better option has appeared.
- Start + 6 weeks: decision-end. Continue, change or stop. What you do after the pilot (roll out, adjust, drop) is a separate decision; you have not said what result would justify it (UNKNOWN).
- At each: write down what you expected, what you saw, and what you decided (date, reasoning, assumptions, expected result, next review date).

**Review rules** (written before acting)
- T-1 Stop (yours): stop if the pilot has used more than 20k in total cost. PROPOSAL (owner to confirm) on how to apply it: you call it; the weekly cost log (S-10) is checked against the cap each week; costs already committed count (E-10); stopping means starting the unwind plan (S-8). Two things to settle: what "stop" means in the middle of a week, and who covers costs that arrive after the stop.
- T-2 Review: start + 1 week checkpoint.
- T-3 Review: start + 3 weeks checkpoint.
- T-4 Review: start + 6 weeks checkpoint.
- T-5 Continue (PROPOSAL): continue if the leading indicators are within the thresholds you set (S-4) and cost is under the cap at a checkpoint.
- T-6 Change (PROPOSAL): change scope or approach (for example, pause new starts if you run them in waves) if a leading indicator misses its threshold, or a critical UNKNOWN is still open at a checkpoint. What changes is yours to say.
- T-7 Stop (PROPOSAL): stop if a pilot customer is harmed in a way you judge serious, or if unwinding turns out not to be possible. You set what counts as serious.
- T-8 Deadline (PROPOSAL): interviewer decided (S-3) and cost definition fixed (S-1) before start.

You may override any of these rules; if you override your own 20k rule, record why, so the pilot does not drift past it unnoticed.

**Register check (script output, quoted)**
```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 10  FACT=3  INFERENCE=0  ASSUMPTION=1  HYPOTHESIS=0  UNKNOWN=6  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 3
  options: 2  actions: 10  review triggers: 8
  per option (supports/against; items with an invalid label are not counted): O-1=1/0, O-2=0/0
W_ACTION_NO_DEADLINE: 'S-1'
W_ACTION_NO_DEADLINE: 'S-2'
W_ACTION_NO_DEADLINE: 'S-3'
W_ACTION_NO_DEADLINE: 'S-4'
W_ACTION_NO_DEADLINE: 'S-5'
W_ACTION_NO_DEADLINE: 'S-6'
W_ACTION_NO_DEADLINE: 'S-7'
W_ACTION_NO_DEADLINE: 'S-8'
W_ACTION_NO_DEADLINE: 'S-9'
W_ACTION_NO_DEADLINE: 'S-10'
SUMMARY: 0 error(s), 10 warning(s)
```
The 10 warnings are all the same: no action has a calendar deadline. That is because the start date is UNKNOWN (E-5); I used offsets instead. Fix: once you set S-2, I convert "before start", "start + 1 week" and so on into dates. All 3 FACT items are your own statements, unverified. The script's counts of what each option has against it are 0 because you gave no counter-evidence.

**What you need to decide**
1. Who does the customer interviews (S-3), and whether their time counts in the 20k.
2. What counts in "total cost", and the currency (S-1).
3. The pilot start date (S-2).
4. Which success measures matter and their thresholds (S-4).
5. How the 30 customers are chosen, and whether they start together or in waves (S-6).
6. Whether the new flow can be switched off per customer (S-7, S-8).
7. Whether you accept the roles I proposed for the owners, or want others.

**Left out** (you asked only for plan, indicators and review rules): problem statement, decision objective, full evidence audit, options and trade-off analysis, risk and opportunity, scenario analysis, and any recommendation. I can produce any of these, for example a pre-mortem of the pilot, if you want them.
