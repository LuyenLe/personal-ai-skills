# Pilot execution plan: indicators and review rules

**Decision summary.** You (owner) have decided to run a 6-week pilot of the new onboarding flow with 30 customers. You will stop it if total cost passes 20k. I treat that decision as final. I am not re-arguing it, and I am only building the plan, indicators and review rules around it. The inputs are thin: all 3 FACTs are your own statements and are unverified, there are 3 UNKNOWNs, and there is no baseline data. The plan depends on 3 things only you can supply. These are what "total cost" includes, what "success" means, and who runs the interviews. All three are in "Open items".

## Assumptions used (confirm or replace)
- **A-1 (ASSUMPTION):** Kickoff is Monday 2027-01-11, so week 6 ends Friday 2027-02-19. You gave no start date. This would be confirmed by you naming one. Every date below moves with it.
- **A-2 (ASSUMPTION):** "Total cost" means money spent plus money committed, including any internal time you decide to count. This would be confirmed by your definition (E-5).
- **A-3 (ASSUMPTION):** The owners shown as "proposed" are role suggestions. They are not assignments until you say so, and I have not assigned anyone.

## Action plan (S-n)
All actions are reversible except S-8, the kickoff. It exposes real customers to the new flow, and whether they can be moved back is UNKNOWN (E-6).

| ID | Action | Owner | Deadline | Depends on | Done when |
|---|---|---|---|---|---|
| S-1 | Write the one-page pilot charter: cost definition, success measures with thresholds, start date, what happens at week 6, and the decision-journal entry | owner | 2026-12-18 | - | Charter exists and you signed it |
| S-6 | Choose who does the customer interviews (see below) | owner | 2026-12-23 | - | A named person or external party is recorded |
| S-7 | Draft the interview guide and book the interviews | **UNKNOWN: owner** (you have not decided) | 2027-01-08 | S-6 | Guide and schedule exist |
| S-2 | Capture the baseline of the current onboarding indicators | ops lead (proposed) | 2027-01-08 | S-1 | Baseline values written down before kickoff |
| S-3 | Set up the cost ledger (spent, committed, forecast to end) and the approval gate | ops lead (proposed) | 2027-01-08 | S-1 | Ledger live, with cost at zero recorded |
| S-4 | Prepare the new flow, add the measurement events, and test the way back to the old flow | engineer (proposed) | 2027-01-08 | S-1 | Indicators measurable and rollback tested |
| S-5 | Select the 30 customers and write down how they were chosen | owner | 2027-01-08 | S-1 | List of 30 and the selection method on file |
| S-8 | Kick off the pilot | owner | 2027-01-11 | S-2, S-3, S-4, S-5, S-7 | 30 customers are on the new flow |
| S-9 | First weekly cost and indicator readout | ops lead (proposed) | 2027-01-15 | S-8 | Readout sent. Repeat weekly. |
| S-10 | Checkpoint 1 (end of week 2) | owner | 2027-01-22 | S-9 | Continue/change/stop recorded |
| S-11 | Checkpoint 2 (end of week 4) | owner | 2027-02-05 | S-10 | Continue/change/stop recorded |
| S-12 | End-of-pilot review and the scale/change/stop decision memo | owner | 2027-02-26 | S-11 | Memo and decision-journal entry written |

**First step this week (RECOMMENDATION):** do S-6 and start S-1. Both are yours, and they unblock everything else. S-7 and S-8 cannot be scheduled until S-6 is done.

**The interview question.** There are four candidates, and I am not choosing for you.
- **You:** closest to the decision. HYPOTHESIS: customers may soften their answers to the person who owns the project.
- **Ops lead:** knows the customers. They also run the cost ledger and the readouts, so the pilot's measurer and its interviewer would be the same person.
- **Engineer:** hears customers firsthand. This takes build time, and HYPOTHESIS: they are the person least neutral about the flow if they built it.
- **External or third party:** most neutral, but their fee counts against the 20k under A-2.

Whoever it is, interview time is also a cost to count under A-2. Decide by 2026-12-23 so the guide and bookings fit before kickoff.

## Indicators
You gave no metrics, so these are candidates (RECOMMENDATION). Please pick or replace them. I have not invented thresholds. Each threshold is **owner-set**, ideally from the baseline captured in S-2. Without the baseline (E-4) a reading at week 2 cannot be compared with anything.

| Type | Indicator (candidate) | Source | Read by / cadence | How it can mislead |
|---|---|---|---|---|
| Leading | Share of the 30 who finish onboarding | New-flow events (S-4) | ops lead, weekly | With only 30 customers one person moves the figure by more than 3 percentage points. It is noisy. |
| Leading | Time to first useful result, and the step where people drop off | New-flow events | ops lead, weekly | Averages hide a few very slow cases. Look at the spread. |
| Leading | Support requests per customer during onboarding | Support log | ops lead, weekly | Quieter customers may be giving up, not succeeding. |
| Leading | Interview themes (blockers, confusion, delight) | Interviews (S-7) | interviewer, after each round | Depends on the interviewer and on who agrees to talk. |
| Leading (control) | **Cumulative cost: spent + committed + forecast to end** | Ledger (S-3) | ops lead, weekly | Looking only at money spent hides commitments already made. |
| Lagging | Retention or activation after onboarding, and satisfaction | Product data and survey | owner, at week 6 and later | 6 weeks may be too short for retention to show. This is UNKNOWN. |

The reference line for cost is simple arithmetic on your numbers: 20k over 6 weeks is about 3.3k per week. That makes about 6.7k by the end of week 2 and 13.3k by the end of week 4. It is a pace marker, not a forecast or a limit. If the real spending is front-loaded (build, tools), cumulative cost can sit above the line early and still finish under 20k. Set your own early-warning level in S-1.

**Selection caveat (INFERENCE from what you said):** 30 customers cannot represent all customers, and *how* they are chosen (S-5) shapes every result. Hand-picked friendly customers will flatter the flow. Record the method so the week-6 memo can say what the pilot does and does not show.

## Review rules (to be fixed before kickoff)
**Checkpoints:** end of week 1 (cost and data-quality readout only), **end of week 2** (first point the leading indicators can speak), **end of week 4**, **end of week 6** (S-12). At each one, compare the indicators with expectation, check A-1 to A-3 and the success measures, ask whether new options have appeared, and record continue/change/stop with the reason in the decision journal.

**Continue** if cumulative cost (spent + committed + forecast to end) is within 20k and the owner-set success indicators are at or above their thresholds at that checkpoint.

**Change** (adjust scope or approach, not stop) if either of these holds. You set the exact numbers in S-1.
- Cumulative cost passes your early-warning level.
- A leading indicator is below its floor at week 2 or week 4.

A change can mean fewer customers, fewer steps, or fixing the step with the biggest drop-off. Each change is recorded with the new expected result.

**Stop** and move customers back to the old flow if any of these holds. You call it, and the ops lead and engineer execute the unwind.
- (a) **Your rule:** the cost to date, counting spent and committed, passes 20k. Put a gate on it: any spend that would take the total past 20k needs your approval *before* it is committed. A check made after the money is gone is too late.
- (b) **Suggested additions (RECOMMENDATION, yours to adopt or drop):** a defect or process failure that blocks customers from completing onboarding, or a data or security problem. Neither is a cost trigger, and your current rule would not catch them.
- (c) The 6 weeks end. The default is that the pilot closes, and extending it takes a recorded decision at S-12.

If you override a stop condition, record why. That is your right, and the record is what protects you from sunk-cost drift.

**Unwinding cost and feasibility:** UNKNOWN (E-6). S-4 includes a test of the way back so this is known before any customer is exposed.

**Week-6 outcomes (fix them now):** scale, change and re-pilot, or stop. Without a stated success criterion, a pilot can stay under 20k and still leave you with nothing to decide on. That is a gap in the current framing, not in the decision itself.

## Register check (script output)
`python3 -I scripts/decision_calc.py register /tmp/b14_work/register.json --today 2026-12-07 --max-age-days 30`

```
REGISTER COUNTS (generated; quote these, do not retype):
  evidence items: 7  FACT=3  INFERENCE=0  ASSUMPTION=1  HYPOTHESIS=0  UNKNOWN=3  RECOMMENDATION=0
  options: 2  actions: 12  review triggers: 3
  per option (supports/against): O-1=0/0, O-2=4/0
W_NO_COUNTER_EVIDENCE: nothing recorded against the recommended option O-2 (search for disconfirming evidence)
W_ONE_SIDED: all linked evidence supports; none is recorded against any option
SUMMARY: 0 error(s), 2 warning(s)
```
Both warnings are expected. You supplied no evidence against the pilot, and I did not make any up. O-1 is the do-nothing option (status quo), held for completeness since the decision is made. Because no counter-evidence exists, the way to find some is the pilot itself: the week-2 and week-4 checkpoints are where it would show up. Count as read: 12 actions (S-1 to S-12), 3 review triggers.

## Open items (questions for you)
1. **Who does the customer interviews?** Decide by 2026-12-23 (S-6). S-7 stays `UNKNOWN: owner` until then.
2. What does "total cost" include (internal time, tools, incentives, an external interviewer), and in which currency? (A-2, E-5)
3. What are the success measures and thresholds? If you have no data yet, the S-2 baseline is how you will set them.
4. Kickoff date? (A-1)
5. How are the 30 customers chosen, and can they be moved back to the old flow? (E-6)
6. Do you confirm the proposed role owners (A-3)? The ops lead and engineer need to agree to them before they count.

## Left out (not requested)
Full 10-section package: problem framing, options comparison, trade-off analysis, scenario/EV analysis and the recommendation section. The decision is final and you asked for the plan, indicators and review rules.
