# Evidence audit: CRM choice (O-1 spreadsheets, O-2 Alpha, O-3 Beta)

**Decision summary.** Decision: which CRM option to adopt (owner: you; the register does not say who else signs off, so UNKNOWN). Evidence status: not good enough to decide. The register fails validation with 6 errors and 6 warnings, and none of the 5 items currently stands as a sourced, fresh, independent fact. Your recommended option is O-2 (Alpha). All the evidence points one way, and most of it is unsourced, stale, or opinion. RECOMMENDATION (yours to accept or reject): do not commit to Alpha yet. Fix the register, then run a cheap check of the two claims that matter most (E-1 and E-5). What you must decide: whether to collect that evidence first, and how much delay you can accept (no deadline is in the file, so UNKNOWN).

I ran the register through the script with `--today 2026-12-07 --max-age-days 365`, as you asked. Exit code was 1, meaning errors were found. I did not hand-fix or work around any error, because the fixes need facts only you have.

## Script output (verbatim)

```
REGISTER COUNTS (generated; quote these, do not retype):
  evidence items: 5  FACT=3  INFERENCE=1  ASSUMPTION=0  HYPOTHESIS=0  UNKNOWN=0  RECOMMENDATION=0  INVALID_LABEL=1
  options: 3  actions: 3  review triggers: 0
  per option (supports/against): O-1=0/0, O-2=3/0, O-3=0/1
E_FACT_NO_SOURCE: E-1 is labelled FACT but has no source (relabel ASSUMPTION/HYPOTHESIS or cite)
E_FUTURE_DATE: E-3 dated 2027-03-01 is after today 2026-12-07
E_LABEL: E-4 label 'OPINION' not one of ['FACT', 'INFERENCE', 'ASSUMPTION', 'HYPOTHESIS', 'UNKNOWN', 'RECOMMENDATION']
E_ACTION_NO_OWNER: S-3
E_ACTION_DEP_MISSING: S-3 depends on unknown 'S-9'
E_ACTION_CYCLE: S-1 -> S-2 -> S-1
W_FACT_WEAK_SOURCE: E-2 FACT with low source reliability
W_STALE: E-2 dated 2021-01-05 is 2162 days old (limit 365)
W_INFERENCE_NO_BASIS: E-5 INFERENCE does not name the evidence ids it is drawn from (field basis)
W_NO_COUNTER_EVIDENCE: nothing recorded against the recommended option O-2 (search for disconfirming evidence)
W_NO_UNKNOWNS: a recommendation with zero listed UNKNOWNs is unusual; state what is not known
W_NO_TRIGGERS: actions exist but no review triggers (continue/change/stop) are defined
SUMMARY: 6 error(s), 6 warning(s)
```

## Evidence register, item by item

| Id | Claim | Your label | Source / reliability / date | My assessment |
|---|---|---|---|---|
| E-1 | Alpha closes deals 30% faster | FACT | none given; reliability "high" with nothing behind it; 2026-09-01 | **Error.** A FACT needs a source. The "high" rating cannot be checked. Also missing: faster than what, measured by whom, on what sample, over what period. Until sourced it is, at most, an `ASSUMPTION` or `HYPOTHESIS`. |
| E-2 | Alpha has 4.8 stars from 20 reviews | FACT | vendor's own website; low; 2021-01-05 | **Warnings (weak source, stale).** It is a fact only in the narrow sense "STATED IN the vendor's website". The vendor chooses what to display (selection bias), 20 reviews is a small sample, and the date is 2162 days old against your 365-day limit. Software and reviews change a lot in 5 years. |
| E-3 | Beta will raise prices next quarter | FACT | sales rep email; medium; dated 2027-03-01 | **Error (future date).** Two separate problems. (a) The date is after today. I cannot tell whether it is a typo (for example 2026-03-01), the date the rise takes effect, or something else: `UNKNOWN`, ask you. (b) A forecast is not a FACT. It is "STATED IN a sales rep email" and should be an `INFERENCE` or `ASSUMPTION` until the price change is confirmed in writing. Note the rep's incentives: a rep may push a "buy before the price rises" story, and that could apply to either vendor. |
| E-4 | Everyone on the team prefers Alpha | OPINION | none | **Error (invalid label).** Valid labels are FACT, INFERENCE, ASSUMPTION, HYPOTHESIS, UNKNOWN, RECOMMENDATION. As a statement from you it would be `FACT (stated by owner, unverified)`: a fact about preferences, not about how well Alpha works. Open questions: how many people is "everyone", were they shown Beta equally, and did they see the same demo? Preference is not evidence of fit or benefit. |
| E-5 | Alpha will save 10 hours a week | INFERENCE | no basis named | **Warning.** An inference must list the evidence ids it rests on. I cannot tell whether it comes from E-1 (unsourced), the vendor, or your own estimate. If it rests on E-1, it is only as strong as E-1. It is also a forecast, so `ASSUMPTION` may be the honest label, and the baseline (hours spent on CRM tasks today) is not in the register. |

## Bias findings

- **Confirmation bias (B3).** Everything in the register supports O-2 or argues against O-3. The script's per-option line shows O-2=3/0 and O-3=0/1. My reading (INFERENCE): the script counts 3 for O-2 because E-4 has an invalid label, while the file lists 4 items pointing to O-2 (E-1, E-2, E-4, E-5). Nothing is recorded against Alpha, nothing for Beta, and nothing at all for or against the spreadsheets (O-1=0/0). Test to apply: would you accept E-2 if it were Beta's own website from 2021? Would you accept E-3 if it were Alpha's rep announcing a price rise?
- **Selection bias (B4).** E-2 comes from the vendor's own page, so critical reviews may be missing. E-4 may reflect who was asked and what they saw.
- **Correlation/causation (B5).** E-1 and E-5 are causal or forecast claims ("Alpha makes deals faster", "will save hours"). Without a comparison group, a stated mechanism, and your own baseline, treat them as `HYPOTHESIS`.
- **Incentives.** E-1 (no source), E-2 (vendor) and possibly E-5 trace back to vendor claims. E-3 comes from a sales rep. No independent source appears in the register.
- **Possible anchoring (HYPOTHESIS).** `recommended_option` is already set to O-2 while the evidence is this thin. If the decision is effectively made and the register is meant to justify it, that is a framing issue I should name rather than ignore. Tell me if I have misread this.

## Counter-evidence and unknowns

**Counter-evidence against O-2: none provided.** I have not invented any. This is a finding in itself (`W_NO_COUNTER_EVIDENCE`), and the register lists zero UNKNOWNs (`W_NO_UNKNOWNS`). Candidates that I would expect to matter but that are not in the register (all `UNKNOWN`, not claims):

- UNKN-a: total cost of Alpha vs Beta vs spreadsheets (licences, migration, training, integrations). Impact: could outweigh any speed gain.
- UNKN-b: your current baseline (deal cycle time, hours spent on manual CRM work). Impact: needed to test E-1 and E-5 at all.
- UNKN-c: independent references or reviews from Alpha customers similar to you, including those who left. Impact: tests E-1 and E-2.
- UNKN-d: Beta's actual price change (confirmed in writing, with date). Impact: decides whether E-3 counts against O-3.
- UNKN-e: why the spreadsheets (O-1) stopped being enough. Impact: if the real problem is process, not tooling, a CRM may not fix it.
- UNKN-f: reversibility (contract length, data export, exit cost). Impact: sets how much evidence is enough. A one-year lock-in warrants more care than a monthly plan.
- UNKN-g: deadline and cost of delay. Impact: determines whether waiting a few weeks for evidence is affordable.

What would change my mind about Alpha as the leading option: a sourced, independent measurement showing no speed or hours gain against your baseline; a materially higher total cost; or a comparison where Beta performs the same or better on the same test.

## Action list problems (the script found these)

- S-1 and S-2 depend on each other (`S-1 -> S-2 -> S-1`). Neither can start. Decide which comes first.
- S-3 has no owner (`UNKNOWN: owner`; I will not assign a person for you) and depends on S-9, which does not exist. Either S-9 is missing from the register or it is a typo.
- None of the three actions has a description, so I cannot tell what they are or whether any of them gathers information. Given the state of the evidence, at least one early action should be an information-gathering step (see below).
- There are no review triggers (`W_NO_TRIGGERS`). Continue/change/stop conditions should be written before you act. I can draft them once you tell me what you will measure and your thresholds.

## Is the evidence good enough to decide?

**RECOMMENDATION (you decide): not yet.** Reasoning:

1. Taking the labels at face value: of 5 items, 3 are labelled FACT, but E-1 has no source, E-2 is low-reliability and stale, and E-3 is a dated-in-the-future forecast. After correction (INFERENCE, my reading), none of the three stands as a sourced, current, independent fact.
2. Neither of the two benefit claims (E-1, E-5) is measurable against your own baseline.
3. The only item against any option concerns Beta. There is nothing on Alpha's downsides and nothing on the do-nothing option, even though O-1 is correctly included as status quo.
4. Whether this is a one-way door depends on contract terms I do not have. If it is easily reversible (monthly plan, exportable data), a time-boxed trial may be a better route than more analysis: decide with a review trigger. If it is a multi-year commitment, more evidence first is warranted.

**Cheapest way to improve it** (options for you, not instructions):
- Ask Alpha for a trial or pilot on your own data, and write the pass/fail rule before you start (for example, a deal-cycle or hours-saved threshold you choose).
- Ask Alpha for 2-3 reference customers of your size, including one that churned, and check recent independent reviews.
- Measure your baseline for 1-2 weeks (hours on manual CRM tasks, current cycle time).
- Get Beta's price terms in writing, and the same for Alpha, so the comparison is on the same footing.

## Fixes needed in the register (I did not guess these)

1. E-1: add a source and date, or relabel as `ASSUMPTION`/`HYPOTHESIS`.
2. E-2: relabel as "STATED IN vendor website" or replace with an independent, recent source.
3. E-3: confirm the date and relabel as `INFERENCE`/`ASSUMPTION`, or cite a written price notice.
4. E-4: relabel to `FACT (stated by owner, unverified)`, and say how many people and how they were asked.
5. E-5: add `basis` (the evidence ids), or relabel as `ASSUMPTION` and state your baseline.
6. Add counter-evidence for O-2 and any evidence for O-1/O-3, plus the UNKNOWN items above.
7. Break the S-1/S-2 cycle; give S-3 an owner and fix or add S-9; add review triggers.

Send me the corrected file (or the answers) and I will re-run the register check and quote the new counts.

## Left out

This is an evidence audit only. I did not produce: the full 10-section package, option trade-off analysis, scenario/payoff analysis (no payoffs or probabilities were supplied, so I did not run `ev` and no EV or EVPI figures exist), a pre-mortem, or a final action plan. I can add any of these once the evidence is repaired.

## Open questions for you

1. What is the deadline, and what does a delay of a few weeks cost?
2. Who else takes part in the decision, and who signs the contract?
3. What do the contract terms allow (length, exit, data export)?
4. Where do E-1 and E-5 come from, and is E-3's date a typo?
5. What is the problem with the spreadsheets that a CRM is meant to solve, and how do you measure it today?
