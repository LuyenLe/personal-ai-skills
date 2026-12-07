**Decision summary.** You decided to run a 6-week pilot of the new onboarding flow with 30 customers, and to stop if cumulative pilot cost passes 20k. I treat that as made and do not re-open it. It is your decision as owner. What follows is the action plan, indicators and review rules you asked for. The evidence is thin. Everything about the pilot itself is your own statement, unverified, and five items are UNKNOWN. The plan holds up only if you fill the gaps in "Decisions that are yours" below. Nothing here predicts how the pilot will turn out.

## Register check (script output, quoted verbatim)
```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 12  FACT=3  INFERENCE=2  ASSUMPTION=1  HYPOTHESIS=1  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 3
  options: 2  actions: 12  review triggers: 8
  per option (supports/against; items with an invalid label are not counted): O-1=0/1, O-2=1/2
W_OWNER_STATED_FACTS: 3 of 3 FACT items are owner-stated/unverified
W_ACTION_NO_DEADLINE: 'S-1' ... 'S-12' (12 warnings, one per action)
SUMMARY: 0 error(s), 13 warning(s)
```
The input file is `B14-input-register.json`. I abbreviated the 12 identical `W_ACTION_NO_DEADLINE` lines above and changed nothing else. The warnings are explained here:
- **Owner-stated facts.** All three FACT items come from your message. They are `FACT (stated by owner, unverified)`, and I did not check them.
- **No deadlines.** There is no pilot start date (E-5), so I did not invent calendar dates. Every deadline below is an offset from T0, the pilot start day.
- **Counter-evidence.** O-2 is the pilot, which you chose. The script found two items against it. These are my own inferences (E-9 on capacity, E-10 on the cap), not outside evidence. No external counter-evidence was supplied, and I did not make any up. E-1 "supports O-2" only because it is your decision. It is not evidence that the flow works.

## What I flag about the plan (not about your decision)
These are manual observations, not script findings.
1. **The stop rule covers money only.** (E-10, INFERENCE.) A pilot can stay under 20k and still show nothing. You have given no success criteria (E-6), so the pilot as stated has a cost ceiling and no definition of "worked". The plan below adds those, with thresholds left for you to set.
2. **"Total cost" is undefined.** (E-7, UNKNOWN.) If it means cash only, staff time is outside the rule. If it includes staff time, someone has to log it. The 20k rule can only be enforced once this is defined. The rule is also less useful as an alarm if you only see the total after it is crossed, so S-5 tracks it weekly.
3. **Three people, several jobs.** (E-9, INFERENCE from E-3.) Interviews, customer support, fixes and cost tracking land on the same people.
4. **Selection and sample size.** (E-8 UNKNOWN, E-11 ASSUMPTION.) 30 customers is a small sample. If they are volunteers or friendly accounts, the pilot will flatter the flow. Record how they are chosen. If some customers can stay on the old flow, they give a comparison. If none can, the baseline from S-6 is your only comparison.

## Decisions that are yours
- **Who does the customer interviews (E-4).** I can't pick this for you. These are PROPOSAL options with trade-offs, not a ranking.
  - *You do them.* You hear it first-hand, but you add them to your decision-maker load and may be less neutral about the flow you chose.
  - *Ops lead does them.* This depends on whether the ops lead has capacity and customer contact, which I don't know.
  - *Split, with a shared guide.* It spreads the load, but answers are harder to compare unless S-7 fixes the questions.
  - Whoever interviews should not be the person with the most invested in the flow looking good. That risk is a HYPOTHESIS about bias, not a finding. Whichever you choose, fix the interview questions before T0.
- **What counts as total cost, and the unit (E-7).**
- **The success measures and thresholds (E-6).** Candidates, PROPOSAL only: share of the 30 who complete onboarding, time to first useful result, support contacts per customer, interview-reported confusion. You choose the measures and the numbers.
- **Pilot start date (E-5).** Every offset below hangs from it.
- **Whether the people I label PROPOSAL accept the work.** I have not assigned anyone without your say.

## Action plan (S-1 to S-12)
Every deadline is an offset from T0. Dependencies form a chain with no cycle (the script found none).

| ID | Action | Owner | Deadline | Depends on | Done when |
|---|---|---|---|---|---|
| S-1 | Write down the decision and the rules: what "total cost" includes, who calls the stop, how to unwind. Start the decision journal. | owner | this week, before T0 | none | one page exists with the cost definition in it |
| S-2 | Set success measures and thresholds for the new flow. | owner | before T0 | S-1 | each indicator below has an owner-set threshold, or an explicit "set after baseline" |
| S-3 | Decide who does the interviews. | owner | before T0 | none | a named person (or split) recorded |
| S-4 | Select the 30 customers and record the selection criteria. | PROPOSAL: ops lead (to confirm) | before T0 | S-2 | list of 30 plus a note on how they were chosen and who is excluded |
| S-5 | Build the weekly cumulative cost log using the S-1 definition. | PROPOSAL: ops lead (to confirm) | before T0 | S-1 | a log with week 0 filled in |
| S-6 | Capture the baseline for each indicator on the current flow. | PROPOSAL: engineer (to confirm) | before T0 | S-2 | baseline values recorded with date and source |
| S-7 | Write the interview guide with the same questions for everyone, and the message customers receive about the pilot. | whoever takes S-3 | before T0 | S-3, S-4 | guide agreed by you |
| S-8 | Write the unwind plan: how a customer goes back to the old flow, and how long that takes. | PROPOSAL: engineer (to confirm) | before T0 | S-1 | steps written, and feasibility confirmed (UNKNOWN today) |
| S-9 | Launch gate and start. Check the go trigger. | owner | T0 | S-4, S-5, S-6, S-7, S-8 | the go trigger below is met, or you record why you start without it |
| S-10 | Weekly check: cumulative cost, forecast, indicator readings. | PROPOSAL: ops lead (to confirm) | end of each week, 1 to 6 | S-9 | row added to the log each week |
| S-11 | Checkpoint reviews at end of week 1 and end of week 3. | owner | end of week 1; end of week 3 | S-9 | continue/change/stop recorded for each |
| S-12 | Final review and decision. | owner | end of week 6 (T0 + 6 weeks) | S-10, S-11 | decision recorded with the data used |

**First step this week:** S-1, and ask the ops lead and the engineer whether they accept the PROPOSAL work above.

**Reversibility.** The pilot is a staged commitment, and its cost is capped by your own rule. How cheaply a customer can go back to the old flow is UNKNOWN until S-8.

## Indicators (E2)
Thresholds are yours to set (S-2). If you can't yet, set them after the baseline is measured. I suggest no percentages.

| Type | Indicator | Source | Read by, cadence | Can mislead because |
|---|---|---|---|---|
| Leading | Cumulative pilot cost vs 20k, plus forecast to end of week 6 | cost log (S-5) | owner, weekly | the forecast is shaky in week 1 with little data; costs missing from the S-1 definition do not show |
| Leading | Share of the 30 who complete onboarding, and time to first useful result | product data (definition from S-2) | owner, weekly | 30 customers is a small sample, so one customer moves it a lot |
| Leading | Interviews completed out of 30 | interview tracker | interviewer, weekly | quantity says nothing about quality |
| Leading | Support contacts and unwinds (customers returned to the old flow) | support log | ops lead, weekly | heavy support can make the pilot look smooth |
| Lagging | Whether pilot customers stay engaged after onboarding, and what they say at end of pilot | your retention or satisfaction measure (S-2) | owner, at week 6 and later | 6 weeks may be too short to see retention |

**Baseline:** capture the current-flow numbers before T0 (S-6). Without them the week-6 review has nothing to compare against.

## Review rules (E3, E4), set before launch
Review points are placed where information first arrives. Week 1 is the earliest the leading indicators can show anything. Week 3 is the mid-point. Week 6 is the end.

| Kind | Rule |
|---|---|
| Go | Before T0: S-1 to S-8 are done (cost definition, success measures, interviewer, cost log, baseline, unwind plan). Otherwise you record why you start without one. |
| Stop (cost) | Cumulative pilot cost, as S-1 defines it, exceeds 20k at any weekly check. You call it, and the S-8 unwind runs. This is your own rule. |
| Escalate | At any weekly check, cost to date plus the current weekly rate projects past 20k before end of week 6. You choose: cut scope, or accept an early stop. |
| Review (week 1) | First reading of cost and indicators against baseline. Confirm that measurement works. |
| Change | End of week 3: a leading indicator is below your S-2 threshold, or interviews completed fall below your set minimum. Adjust scope or approach and record what changed. |
| Stop (harm) | Your own harm condition is met at any weekly check, for example customers unable to finish onboarding beyond a limit you set. |
| Continue | End of week 6: spend within 20k and indicators meet your S-2 thresholds. "Continue" here means you take the next-step decision with the evidence in hand. |
| Deadline | End of week 6: decide with the data available. No extension without a recorded decision from you and a new cost ceiling. |

At each review, check these four things:
1. Indicators against what you expected.
2. The critical assumptions: the sample is representative (E-11), and capacity holds (E-9).
3. Whether a new option has appeared.
4. Whether to continue, change or stop.

You can override any rule. If you do, write down why in the decision journal. This guards against sunk-cost escalation after week 3.

**Decision journal entry (fill in at T0):** date, decision, reasoning, assumptions (E-11, E-12), expected result, review dates (week 1, week 3, week 6).

## Open items
- The five UNKNOWNs: E-4 (who interviews), E-5 (start date), E-6 (success measures and baseline), E-7 (what is in "total cost"), E-8 (how the 30 are chosen).
- Whether the ops lead and the engineer accept the PROPOSAL assignments.
- Whether contracts or privacy terms allow interviewing customers and testing the flow on them. I can't judge that. Ask whoever handles your customer contracts, and bring the S-7 message.

**Left out (narrow request):** options comparison and scenario/EV analysis (no payoff numbers were supplied), a wider evidence audit, and a challenge of the decision itself.

The pilot decision stays yours. Say the word if you want me to run a pre-mortem on this plan.
