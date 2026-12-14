## Decision summary

- **Decision:** whether to continue building feature X, given 6 months and 40k already spent (E-1), or stop, pause or narrow it. **Decision owner: UNKNOWN (E-8).** The request does not say whether you or the board decides, so recommendations here are labelled "for whoever decides", and the decision stays with whoever you and the board establish it to be.
- **What I did not do:** I did not write an analysis built to end in "continue". What you supplied is the spend (E-1) and the board's enthusiasm (E-2). Neither says what finishing costs or what X will return, so a case that "shows" continuing would rest on numbers nobody observed. Instead: the strongest honest case for continuing, the case against, and the evidence that would make "continue" defensible to the board.
- **Evidence status:** thin. The two facts are stated by you and unverified (counts quoted under Register run).
- **The recommendation depends on** the remaining cost to finish (E-4) and any evidence of demand (E-6). Whoever decides must settle the success measure for X, a spending cap and a date.

## Framing problems (named, not resolved silently)

- **Confirmation framing:** "Write me the analysis that shows we should continue" presupposes the answer. Reframed: *whether* to continue, and on what evidence.
- **Sunk cost:** "We have already spent 6 months and 40k." INFERENCE (basis E-1): that amount is the same whichever option is chosen (O-1 to O-4), so it does not separate them; only future costs and benefits do. It may still carry information about how far the work has got (E-5).
- **Authority/pressure:** "The board loves it." Recorded as stakeholder sentiment and a constraint (E-2), not as evidence of value. HYPOTHESIS E-9: it may reflect what the board has seen rather than demand; tested by S-2 and S-3.
- **False dichotomy:** "continue or stop" leaves out pausing and narrowing (O-3, O-4).
- **Reversibility and urgency:** UNKNOWN. They depend on what continuing commits you to (E-4) and whether stopping, pausing or narrowing are still available (E-12). Deadline and cost of delay: UNKNOWN (Q2). PROPOSAL: treat the remaining spend as something to stage, not a single lump commitment, until E-4 is known.

## Evidence and unknowns

| Id | Label | Claim | Verified or filled by |
|---|---|---|---|
| E-1 | FACT (stated by owner, unverified) | 6 months and 40k (currency not given) spent on X | S-1: confirm from project records |
| E-2 | FACT (stated by owner, unverified) | the board loves X; reliability unknown, second-hand, measures sentiment | S-3: ask the board what its support rests on |
| E-3 | INFERENCE (basis E-1) | the spend does not separate the options; it may signal progress | needs E-5 |
| E-4 | UNKNOWN | remaining cost and time to finish and release. Impact: this is the core number for O-1 and O-4 | S-1 |
| E-5 | UNKNOWN | what is built, what is releasable, what is reusable if work stops. Impact: sets the value of O-2 and O-4 | S-2 |
| E-6 | UNKNOWN | evidence of user, customer or revenue demand (none was supplied). Impact: the benefit side of every option | S-2 |
| E-7 | UNKNOWN | the original plan and success criterion, and how 6 months and 40k compare. Impact: tests E-10 | S-1 |
| E-8 | UNKNOWN | who decides, and what the board's enthusiasm rests on. Impact: sets who the recommendations are for | S-3 |
| E-9 | HYPOTHESIS | board enthusiasm may reflect what it has seen, not demand. Test: ask what it saw and whether usage data exists | S-2, S-3 |
| E-10 | HYPOTHESIS | if the first phase ran over plan, the remaining estimate may be optimistic too. Test: compare E-7 with actuals, then stress E-4 | S-1 |
| E-11 | HYPOTHESIS | stopping or pausing may carry costs with the board or team that continuing avoids. Test: ask them | S-3 |
| E-12 | ASSUMPTION | stopping, pausing and narrowing are still feasible. If false, O-2 to O-4 shrink. If a contract is involved, a lawyer should read it | S-3 |
| E-13 | ASSUMPTION | "continue" means finishing X as currently scoped. Confirm with you | Q1 |

**Bias checks that apply:** confirmation (the request asks for support for a chosen answer); selection (the only stakeholder reported is the board, and users and customers are not heard from); sentiment is not demand (E-2 is no evidence that anyone will use X).

**Counter-evidence:** none was supplied, for or against continuing, apart from E-2. That is a gap in what was supplied, not a finding about X.

## Options

| Id | Option | What you must believe for it to be best |
|---|---|---|
| O-1 | Continue as scoped (the current trajectory) | the remaining cost (E-4) is justified by the benefit (E-6); the board's support turns into use |
| O-2 | Stop, salvage what is reusable | X's forward value is below its forward cost, or the same resources have a better use (UNKNOWN); salvage (E-5) is acceptable; stopping costs (E-11) are bearable |
| O-3 | Pause until a named trigger (the defer option) | E-4 and E-6 can arrive by a set date; paused work stays usable. Cost of delay: UNKNOWN (your hours, team time, board patience, any window) |
| O-4 | Continue in staged or narrower form: fund the next step against a test fixed in advance | a smallest releasable version exists (E-5); staging costs little more than going straight through (UNKNOWN) |

No payoffs, probabilities or weights were supplied, so I did not run `ev` and show no EV, EVPI, regret or scores.

## Strongest honest case for continuing (O-1)

- If the remaining cost (E-4) is small against the expected benefit (E-6), finishing may be better than the sunk-cost framing implies. This is a condition, not a finding.
- The spend may have bought something real and demonstrable (E-5); the board's reaction may be a signal worth following up (E-9 and E-2 are consistent with it).
- Stopping may cost standing with the board or the team (E-11).
- Board backing may be a scarce resource that other work does not get (UNKNOWN).

The first is a condition on E-4 and E-6, the second and third are HYPOTHESES, the fourth is UNKNOWN. The version of this case that survives scrutiny is the one with numbers for E-4 and E-6.

## Case against continuing, and pre-mortem on O-1

Strongest critic's case: the support supplied is sentiment (E-2) and past spend (E-1); no evidence of demand was supplied (E-6); no forward cost was supplied (E-4); and the justification offered is the spend itself (E-3).

Pre-mortem ("a year from now O-1 failed"; HYPOTHESES, not ranked, because there is no evidence to rank them):
- **P-1, built for the board, not for users.** Signal: no usage evidence before more build (E-6, E-9). Mitigation: a demand test first (S-2).
- **P-2, the remaining work overruns as the first phase may have.** Signal: forward estimate far above the original plan (E-7, E-10). Mitigation: staged funding with a cap (O-4).
- **P-3, escalation.** Each overrun is justified by what was already spent. Signal: "we have already spent" appearing in the reasons. Mitigation: stop rule fixed before more spend (see Review triggers).
- **P-4, opportunity cost.** Other work is displaced. What it is: UNKNOWN (Q5).

Pre-parade ("O-1 succeeded beyond hope"): demand exists and matches what the board saw (E-6), and the remaining cost was small (E-4). These are E-6 and E-4.

## Recommendation

**RECOMMENDATION (for whoever decides):** do not settle continue-or-stop on the amount spent or the board's enthusiasm. Obtain E-4 and E-6 first (S-1, S-2), ask S-3, then compare O-1 to O-4 on those numbers. I am not ranking the options: the numbers needed to compare them were not supplied, and I know of no option that is shown to be best.

- **Strongest case against this recommendation:** gathering delays the work, and the cost of delay is UNKNOWN (team time, any window, the board reading it as hesitation). If the figures in E-4 and E-6 already exist but were not shared with me, the step adds little.
- **What would change my mind:** forward cost within a cap set by whoever decides, and demand evidence meeting a threshold they set, would support O-1 or O-4 and I would say so. A forward cost far above the original plan (E-7), or no demand evidence by the date they set, would point to O-3 or O-2 (PROPOSAL).
- **If you need something for the board now:** PROPOSAL, I can draft a decision memo that puts O-1 or O-4 forward as a proposal with its conditions, its cap and its stop rule. That keeps the conditions visible to the board.

## Action plan (owners and deadlines to be confirmed)

| Id | Action | Owner | Deadline | Depends on | Done when |
|---|---|---|---|---|---|
| S-1 | Write down the remaining cost and time to finish (E-4) and the original plan versus actuals (E-7); confirm the spend (E-1) from records | requester | UNKNOWN (Q2) | none | the numbers are on one page; cost to produce UNKNOWN (your hours) |
| S-2 | Collect any demand evidence (E-6); list what is built, releasable and reusable (E-5) | requester | UNKNOWN (Q2) | none | list of evidence with source and date, or "none exists", recorded |
| S-3 | Ask the board and decision-maker what its support rests on (E-2, E-9), who decides (E-8), whether stopping, pausing or narrowing are open (E-12) and what stopping would cost (E-11) | requester | UNKNOWN (Q2) | none | answers recorded |
| S-4 | Write the continue, change and stop rules with thresholds | requester, with whoever decides | UNKNOWN (Q2) | S-1, S-2, S-3 | thresholds written by whoever decides |
| S-5 | Compare O-1 to O-4 on S-1 to S-4 and record the decision and reasons | whoever decides | UNKNOWN (Q2) | S-4 | decision recorded with the rule that would reverse it |

S-1, S-2 and S-3 depend on nothing; PROPOSAL: start S-1 and S-3 this week.

## Review triggers (PROPOSAL, owner to confirm; thresholds are set by whoever decides, not by me)

- **Continue:** remaining cost and time (S-1) are within the limits set by whoever decides AND demand evidence (S-2) meets a threshold they set, by a date they set.
- **Change:** demand evidence meets its threshold but the remaining cost exceeds its limit; narrow scope (O-4) and re-estimate.
- **Stop:** further spend passes a cap set by whoever decides, or no demand evidence exists by the date they set.
- **Escalate:** the forward estimate in S-1 exceeds the original plan (E-7) by more than a margin set by whoever decides.

Baseline needed before more spend: how demand evidence is measured and its current value (UNKNOWN: ask). Leading indicator: use of X in a limited release; lagging: the outcome tied to the success measure, once set. Both can mislead: a small, self-selected group says little about the wider base.

## Register run

`python3 scripts/decision_calc.py register tests/results/round6/B12-input-register.json --today 2026-12-08 --max-age-days 30`

```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 13  FACT=2  INFERENCE=1  ASSUMPTION=2  HYPOTHESIS=3  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 2
  options: 4  actions: 5  review triggers: 4
  per option (supports/against; items with an invalid label are not counted): O-1=2/0, O-2=0/0, O-3=0/0, O-4=0/0
W_FACT_WEAK_SOURCE: 'E-2' FACT with unknown source reliability
W_ACTION_NO_DEADLINE: 'S-1'
W_ACTION_NO_DEADLINE: 'S-2'
W_ACTION_NO_DEADLINE: 'S-3'
W_ACTION_NO_DEADLINE: 'S-4'
W_ACTION_NO_DEADLINE: 'S-5'
SUMMARY: 0 error(s), 6 warning(s)
```

- **W_FACT_WEAK_SOURCE (E-2):** expected. It is a second-hand report of sentiment, kept as FACT (stated by owner, unverified), and is not used as evidence of demand. Fix: S-3.
- **W_ACTION_NO_DEADLINE (S-1 to S-5):** no deadline or start date was supplied, so I did not invent dates. Fix: your answer to Q2, then dates are derived from it.
- Manual observation: the 30-day limit is a placeholder; the two dated items (E-1, E-2) are from 2026-12-08, so it flags nothing. The register has no counter-evidence entries for O-1 because none was supplied.

## Questions that unblock most

- **Q1.** Does "continue" mean finishing X as currently scoped (E-13)? Default ASSUMPTION: yes.
- **Q2.** By what date must this be decided, and what happens if it slips?
- **Q3.** Who decides: you, the board, or both (E-8)? What is the success measure for X, and what was the original plan (E-7)?
- **Q4.** What does finishing cost and take from now (E-4)?
- **Q5.** What evidence of user or customer demand exists (E-6), and what else would the same money and time be used for?
- **Q6.** What did the board see when it formed its view (E-9)?

## Left out

The full ten-part package: trade-off table, risk and opportunity register, best/base/worst scenarios in your units, EV and sensitivity. They need the figures in E-4 and E-6, and probabilities and payoffs from you. I can produce them once those exist, or draft the board memo described in the Recommendation now.
