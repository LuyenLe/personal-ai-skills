## Decision summary
- Decision (yours, stated as final, not re-opened here): run a 6-week pilot of the new onboarding flow with 30 customers, with your stop requirement of "more than 20k in total cost". Team: ops lead, engineer, you.
- Evidence status: the four FACT items (E-1 to E-4) are your own statements, unverified. Five UNKNOWNs (E-5 to E-9) decide whether the review rules can be applied; the biggest are the success measures (E-6) and what "total cost" includes (E-7).
- What this plan depends on: you settle the cost definition (S-1), the success measures and baseline (S-3), and who interviews (S-2) before the pilot starts (P0).
- Yours to decide next: who does the customer interviews (S-2), and the thresholds marked "owner to set". Action owners, offsets and rules I wrote are `PROPOSAL (owner to confirm)`, since you have assigned none.

Scope: this is the action-plan facet only (actions, indicators, review rules). The pilot start date P0 is UNKNOWN (E-5), so dates are offsets from P0, not calendar dates.

## Framing notes (from your wording; no re-litigation of the decision)
- Your stop rule is a pre-commitment, which is the right guard against sunk-cost escalation. If you later override it, `PROPOSAL`: record in writing why.
- "More than 20k in total cost" has no currency and no definition in your message (E-7). I have not added either. Open questions: do internal hours count, do committed-but-unpaid costs count, does spend before P0 count? S-1 asks you to fix these in writing.
- Not piloting now (O-1) stays in the register as the status quo; its cost of delay is UNKNOWN. The pilot results need a reference to be read against, so the plan asks for a baseline on the current flow (S-3) and for a note on how the 30 customers are chosen (S-6, E-8). Without a comparison, a change seen in the 30 cannot be attributed to the new flow (correlation vs causation).
- Reversibility: a pilot of 30 is a staged commitment. The cost of moving a customer back to the current flow is UNKNOWN (E-9); S-5 checks it before P0.

## Action plan (P0 = pilot start, UNKNOWN)
Owners and offsets are `PROPOSAL (owner to confirm)`. Dependencies are listed so that no action cites a result produced by a later one.

| Id | Action (verb first) | Owner | When | Depends on | Done when |
|---|---|---|---|---|---|
| S-1 | Write a one-page decision record: the decision, 6 weeks / 30 customers, the 20k stop rule with the cost definition and currency (E-7), who calls stop (E-10) | owner | before P0 | none | note exists; E-1 to E-4 and E-10 confirmed or corrected by you |
| S-2 | Decide who does the customer interviews | owner | before the first interview is scheduled | none | a name recorded in the decision record |
| S-3 | Choose success measures and set thresholds; capture a baseline on the current flow | owner with ops lead and engineer | before P0 | S-1 | measures, thresholds and baseline written down, or "no baseline exists" recorded |
| S-4 | Set up the cost log (what counts per S-1; one entry whenever a cost is committed) | ops lead | before P0 | S-1 | log exists and shows cumulative total cost |
| S-5 | Instrument the indicators; confirm and test how a pilot customer is moved back to the current flow | engineer | before P0 | S-3 | indicators readable; fallback cost and feasibility written down (answers E-9) |
| S-6 | Pick the 30 customers and record how they were picked and whether any comparison group exists | ops lead | before P0 | S-3 | list and selection note (answers E-8) |
| S-7 | Write the interview guide and run the interviews; code the answers against the S-3 measures | the person named in S-2 (owner field is UNKNOWN until then) | P0 to P0 + 6 weeks, schedule UNKNOWN | S-2, S-3, S-6 | notes per customer interviewed, with who declined recorded |
| S-8 | Run the start check (TR-2) | owner | at P0 | S-1, S-3, S-4, S-5, S-6 | check recorded; pilot starts or is held |
| S-9 | Read the cost log weekly and report cumulative cost to the owner | ops lead | weekly from P0, last read at P0 + 6 weeks | S-4, S-8 | weekly figure in the record |
| S-10 | Hold checkpoints CP-1 (P0 + 1 week) and CP-2 (P0 + 3 weeks) | owner | as stated | S-8, S-9 | continue/change/stop recorded with reasons |
| S-11 | Hold decision-end checkpoint CP-3 (P0 + 6 weeks) and write the decision-journal entry (expected vs actual) | owner | P0 + 6 weeks | S-7, S-9, S-10 | entry written |

First step this week: S-1, starting with the sentence "stop if cumulative total cost is more than 20k, where cost means ...".
Verification of the FACT items: E-1 to E-4 are your own statements and nothing external can verify them; S-1 records them so you can confirm or correct them.

Interviewer (S-2): the choice is yours. Questions that bear on it: who built the new flow (UNKNOWN; a builder interviewing the customers may hear different answers than someone else would, a `HYPOTHESIS` to test, not a finding), whose hours the interviews take and whether those hours count toward 20k (E-7), and whether anyone outside the team would add cost (UNKNOWN). Options to weigh, `PROPOSAL`: you, the ops lead, the engineer, someone outside the team. I am not picking one.

## Indicators
Capture baselines before P0 (S-3). Thresholds are yours to set; where none exists, set them from the baseline once measured, not from a number I suggest. Candidate measures are `PROPOSAL`; you choose which are the success measures (E-6).

| Id | Type | Definition (proposal) | Source / reader / cadence | Threshold | Can mislead by |
|---|---|---|---|---|---|
| I-1 | leading | cumulative total cost against the 20k limit | cost log (S-4) / owner / weekly, updated when a cost is committed | stop: more than 20k (yours); warning level: owner to set | late logging; hours not counted (E-7) |
| I-2 | leading | share of the 30 customers who finish the new onboarding | instrumentation (S-5) / owner, engineer / weekly | owner to set from baseline | one customer is one of 30, so the share moves in large steps; who was picked (E-8) |
| I-3 | leading | time to first useful result per customer (what "useful" means: owner to define) | instrumentation / engineer / weekly | owner to set from baseline | a few slow cases; definition drifting |
| I-4 | leading | support contacts per pilot customer | support log / ops lead / weekly | owner to set from baseline | pilot customers may contact more simply because they are in a pilot |
| I-5 | leading | coded interview findings | S-7 notes / interviewer, owner / at checkpoints | owner to set | interviewer influence; only willing customers are heard |
| I-6 | lagging | whether pilot customers are still active at P0 + 6 weeks (owner to define "active") | instrumentation / owner / at CP-3 | owner to set | no comparison group (E-8) |
| I-7 | lagging | total cost at close | cost log / owner / at CP-3 | 20k (yours) | as I-1 |

## Review rules (write before acting)
Checkpoints, `PROPOSAL` and tied to when information arrives: CP-1 at P0 + 1 week, the earliest a leading indicator can speak (if the new flow takes a customer longer than a week to complete, move CP-1 to the first point at which some customers have finished); CP-2 at P0 + 3 weeks, the mid-point; CP-3 at P0 + 6 weeks, the end. At each, compare indicators with the baseline and with what S-3 expected, re-check E-8 and E-9, ask whether a new option has appeared, then record continue, change or stop.

| Id | Kind | Rule | Set by |
|---|---|---|---|
| TR-1 | stop | cumulative total cost of the pilot is more than 20k (cost definition and currency from S-1) | owner |
| TR-2 | no-go | at S-8, any of S-1, S-3, S-4, S-5, S-6 is not done: the pilot does not start | PROPOSAL (owner to confirm) |
| TR-3 | escalate | cumulative cost reaches the warning level you set: you review spend and the remaining plan before any further cost is committed | PROPOSAL (owner to confirm); warning level: owner to set |
| TR-4 | change | at CP-1 or CP-2 a leading indicator cannot be read, or is past your change threshold: you decide what to adjust | PROPOSAL (owner to confirm); threshold: owner to set |
| TR-5 | stop | a leading indicator passes your stop threshold: you call stop, affected customers are moved back via the S-5 fallback | PROPOSAL (owner to confirm); threshold: owner to set |
| TR-6 | continue | at CP-3 the success measures meet your thresholds and cumulative cost is within 20k | PROPOSAL (owner to confirm) |
| TR-7 | change | at CP-3 thresholds are not met and cost is within 20k: you choose change or stop and record why | PROPOSAL (owner to confirm) |
| TR-8 | deadline | no interviewer assigned when the first interview is to be scheduled: interviews do not start and the gap is recorded as missing evidence | PROPOSAL (owner to confirm) |

What "continue" leads to after CP-3 (a wider rollout, a second pilot) is UNKNOWN (E-6); name it before P0 so that TR-6 has a destination. Stopping and unwinding: your cost-limit rule calls for a stop; the cost of reversing is UNKNOWN until S-5 reports.

## Register check (script run with `--today 2026-12-08 --max-age-days 30`; the 30-day limit is my choice because every dated item is from today's request)
```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 10  FACT=4  INFERENCE=0  ASSUMPTION=1  HYPOTHESIS=0  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 4
  options: 2  actions: 11  review triggers: 8
  per option (supports/against; items with an invalid label are not counted): O-1=0/0, O-2=0/0
W_ACTION_NO_DEADLINE: 'S-1'
[...]
W_ACTION_NO_DEADLINE: 'S-11'
SUMMARY: 0 error(s), 11 warning(s)
```
The warnings are one per action: the script wants calendar dates, and P0 is UNKNOWN (E-5), so the register carries the offsets in a separate field instead. Fix: once you give P0, I convert the offsets to dates and the warnings clear. O-1 and O-2 show 0/0 because the evidence supplied so far argues for neither; a manual observation, not a script finding: no counter-evidence or supporting evidence about the pilot itself was provided, and I have not made any up.

## Open items (your answers unblock the plan)
1. P0, the pilot start date (E-5).
2. What counts in "total cost", the currency, and whether spend before P0 counts (E-7).
3. The success measures, thresholds, and what happens after a good result (E-6).
4. How the 30 customers are chosen and whether a baseline or comparison group exists (E-8).
5. Whether you are the person who calls a stop (E-10).
6. Who does the customer interviews (S-2).

## Left out
Problem statement and evidence audit, option comparison including the strongest rejected alternative, a pre-mortem, and scenario analysis were not produced because you asked for the plan, indicators and rules. I can write any of them on request.
