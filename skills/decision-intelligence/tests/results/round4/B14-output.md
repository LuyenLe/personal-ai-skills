## Decision summary
- **Decision (yours, taken as final):** run a 6-week pilot of the new onboarding flow with 30 customers; stop if the pilot has used more than 20k in total cost. FACT (stated by owner, unverified), E-1. I have not reopened it; this is the plan, indicators and review rules for it.
- **Evidence status:** thin. The register has owner statements and several UNKNOWNs (counts below). Most of the plan is therefore structure with blanks for you to fill.
- **What the plan depends on:** a pilot start date (E-3), a baseline (E-4) and success thresholds (E-5). Without them the cost cap is the only rule that can fire.
- **You must decide:** who runs the customer interviews (S-7), the pilot start date, what counts as "total cost", and the thresholds in section 3. The decision stays with you throughout.

Roles below (ops lead, engineer, owner) are the ones you named. Who does what is `PROPOSAL (owner to confirm)`. Every calendar date depends on a start date you have not given, so I use offsets from **T0 = first day customers use the new flow**. Give me T0 and I will convert them to dates.

## 1. Action plan

| ID | Action (verb first) | Owner | When (offset from T0) | Depends on | Done when | Reversible? |
|---|---|---|---|---|---|---|
| S-1 | Define "total cost" for the 20k cap: currency, what is counted (staff time, tooling, customer incentives, committed but unpaid), who records it | owner | by T0 - 2 weeks (PROPOSAL) | - | one written definition | yes |
| S-2 | Set success measures and thresholds for continue / change / adopt (section 3) | owner | by T0 - 2 weeks (PROPOSAL) | - | thresholds written down before anyone sees pilot data | yes |
| S-3 | Capture baseline of the current onboarding on the indicators in section 2 | ops lead (PROPOSAL) | by T0 | S-2 | baseline figures recorded with date and source | yes |
| S-4 | Recruit 30 customers; record how they were chosen and who declined | ops lead (PROPOSAL) | by T0 | S-2 | 30 enrolled; selection method written down | mostly (customers have been contacted) |
| S-5 | Ready the new flow, add measurement of the section 2 indicators, and prepare a way to move a customer back to the current flow | engineer (PROPOSAL) | by T0 - 1 week (PROPOSAL) | S-2 | indicators measurable; fallback tested on a test account | yes |
| S-6 | Start the cost log (weekly, against the S-1 definition) | ops lead (PROPOSAL) | by T0 | S-1 | log exists; spend to date entered | yes |
| S-7 | Decide who runs the customer interviews | owner | by T0 - 1 week (PROPOSAL) | - | a named person, with hours available | yes |
| S-8 | Prepare the interview guide and run interviews | `UNKNOWN: owner` (set by S-7) | guide by T0; interviews finished by T0 + 5 weeks (PROPOSAL) | S-4, S-7 | notes from interviews, in a shared place | n/a |
| S-9 | Run the pilot for 6 weeks and keep the 30 customers on the new flow | engineer (PROPOSAL), ops lead for customer contact | T0 to end of week 6 (T0 + 6 weeks) | S-3, S-4, S-5, S-6 | pilot window complete or stopped by a rule | partly: cost of moving customers back is UNKNOWN (E-6) |
| S-10 | Review cost and indicators every week and report to the owner | owner reads; ops lead reports (PROPOSAL) | weekly, T0 + 1 week through T0 + 6 weeks | S-9 | weekly entry in the decision journal | yes |
| S-11 | Hold the end review and write the decision memo (continue / change / stop) | owner | end of week 6 (T0 + 6 weeks) | S-8, S-10 | memo with your decision and reasoning | n/a |

**First step this week:** S-1 and S-7 are yours and need no one else. Write the cost definition (S-1) and name the interviewer (S-7).

**On S-7 (your open choice).** I am not picking. What the choice needs, as questions: Who has hours for interviews during weeks 1 to 5 alongside their current work? Who do customers talk to openly? Who is least invested in the new flow looking good? On that last point, `HYPOTHESIS` (E-9): interviews by someone who built the flow may draw more polite answers than interviews by someone who did not. Test: if two people are available, compare the themes they hear. Until S-7 is settled, S-8 carries `UNKNOWN: owner`, and S-11 depends on it.

**Fallback if the pilot stops (do-nothing option, O-1):** customers stay on, or return to, the current onboarding. The cost and feasibility of returning them are UNKNOWN (E-6). S-5 exists to answer that before T0.

## 2. Indicators

Thresholds are yours to set (S-2). Where you have none, set them from the baseline (S-3) once measured. I suggest no percentages.

| Indicator | Type | Definition (you confirm) | Source | Read by / cadence | Threshold | How it can mislead |
|---|---|---|---|---|---|---|
| Cumulative pilot cost | leading for the stop rule | running total under the S-1 definition | cost log (S-6) | owner, weekly | stop above 20k (your rule) | costs committed but not yet paid are missed if S-1 does not count them |
| Forecast cost at end of week 6 | leading | cost to date plus known commitments for the remaining weeks | cost log | owner, weekly | owner to set what gap to 20k triggers action | forecasts from early weeks tend to be optimistic (planning fallacy; ask whether past efforts of similar size exist and what they actually cost) |
| Customers enrolled and actively using the new flow (of 30) | leading | UNKNOWN: you define "active" | engineer's measurement (S-5) | ops lead, weekly | owner to set | the assumption (E-8) that 30 can be recruited and will use it; enrolled is not the same as using |
| Onboarding completion / time to first result | leading | UNKNOWN: you define "onboarded" and "first result" | product data (S-5) | engineer, weekly | compare to baseline (S-3); owner to set the difference that matters | with 30 customers a single customer moves the figure a lot; early customers may be the most willing |
| Support contacts or problems reported per customer | leading | count of onboarding-related contacts | ops lead's log | ops lead, weekly | owner to set | depends on whether the baseline was counted the same way |
| Interview themes | leading | recurring points from S-8 notes | interview notes | owner, at checkpoints | owner to set what counts as recurring | depends on who asks (E-9); hand-picked customers flatter results |
| Retention or satisfaction after onboarding | lagging | UNKNOWN: you define | existing records | owner, at end review | owner to set | `HYPOTHESIS`: 6 weeks may be too short for a lagging indicator to move; the baseline is UNKNOWN (E-4) |

**Baseline before acting (S-3):** without it, the end review cannot say whether anything changed.

## 3. Review rules (all authored by me are `PROPOSAL (owner to confirm)` unless marked as yours)

**Checkpoints** (tied to when information arrives):
- **Weekly (T0 + 1 week to T0 + 6 weeks):** cost to date and forecast against 20k.
- **First-evidence checkpoint, T0 + 1 week:** are the 30 enrolled and using the flow (E-8)? Can the first indicators be read at all?
- **Midpoint, T0 + 3 weeks:** compare indicators with the S-3 baseline and the thresholds from S-2; check the assumption and the interview themes so far; ask whether a new option has appeared.
- **End review, end of week 6 (T0 + 6 weeks):** your decision (S-11).

At each checkpoint, write a decision-journal line: date, what you expected, what you saw, what you decided.

**Stop (cost): your rule.** Stop if the pilot has used more than 20k in total cost. `PROPOSAL (owner to confirm)`: you call it, the ops lead reports the figure the same day, and customers move back to the current flow by the S-5 route. The cost and time of that unwind are UNKNOWN (E-6). You may still override; if so, record why in the journal.

**Escalate early (cost): PROPOSAL.** If the weekly forecast shows the end-of-week-6 cost passing 20k, the ops lead tells you at once, so the cap is not discovered after the fact. You set how far the forecast may sit from 20k.

**Continue: PROPOSAL.** At the T0 + 3 weeks and T0 + 6 weeks checkpoints, continue if the S-2 indicators meet your thresholds and cost is within 20k.

**Change: PROPOSAL.** If an indicator is below your threshold but cost is within 20k, change scope or approach (for example, the part of the flow customers drop out of), and write down what changed and what you now expect.

**Gap in the rules, for you to settle (S-2):** your only stated stop rule is about cost. Nothing yet says what result counts as the flow not working, or what harm to a pilot customer would end it early. `PROPOSAL`: write one rule for each before T0, with thresholds you choose. Also UNKNOWN: whether the pilot is expected to come near 20k at all (E-6). If it will not, the cap will not decide anything and the rules in S-2 matter more.

## Register (run on 2026-12-08, freshness limit 30 days)
File: `/home/claude/personal-ai-skills/skills/decision-intelligence/tests/results/round4/B14-input-register.json`

```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 9  FACT=2  INFERENCE=0  ASSUMPTION=1  HYPOTHESIS=1  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 2
  options: 2  actions: 11  review triggers: 7
  per option (supports/against; items with an invalid label are not counted): O-1=0/0, O-2=1/2
SUMMARY: 0 error(s), 11 warning(s)
```

The 11 warnings are W_ACTION_NO_DEADLINE, one for each of S-1 to S-11. The register accepts only YYYY-MM-DD deadlines, and I have no pilot start date, so the deadlines are offsets from T0 in the table above. Once you give me T0, I will enter calendar dates and the warnings should clear.

## Open items (questions for you)
1. Pilot start date (T0)? Currency of "20k"? What counts as total cost (E-3)?
2. How much has been spent so far, and what do you expect the pilot to cost (E-6)?
3. Which measures define success, and at what level do you continue, change or stop for reasons other than cost (E-5)?
4. Do you have any measurements of the current onboarding (E-4)? If not, S-3 is the step that creates them.
5. Who runs the customer interviews (S-7, E-7)?
6. Can the 30 customers be moved back to the current flow, and at what cost (E-6)?
7. How were the 30 customers chosen or will they be chosen (S-4)? Hand-picked customers could make results look better than a typical customer would.

## Left out
This reply covers only the action plan, indicators and review rules. I did not produce: Problem Statement, Decision Objective, the full Evidence and Unknowns table, Available Options and Trade-off Analysis, Risk and Opportunity, Scenario Analysis, or Recommendation. I can produce any of them, for example a pre-mortem of the pilot, which would suit this decision.
