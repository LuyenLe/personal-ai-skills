## Decision summary

- **Decision:** which CRM to adopt: keep spreadsheets (O-1), buy Alpha (O-2) or buy Beta (O-3). Your register leans to O-2. You decide; I am only auditing the evidence.
- **Evidence status (INFERENCE, from the register check below):** not good enough to decide on yet. The checker found 6 errors and 6 warnings, and none of the three items that carry O-2 is both sourced and current. This is a finding about the register, not a finding that Alpha is a bad choice. The register does not show Alpha is the right choice either.
- **The recommendation depends on:** fixing the register, then filling the gaps listed in section 3.
- **You must decide:** the deadline and how reversible this purchase is (neither is in the file), and which of the fixes below you accept.

This is an evidence audit only. Section 6 lists what I left out.

## 1. Register check (script output, verbatim)

I ran the register check with `--today 2026-12-07 --max-age-days 365` (your date and your 365-day staleness limit). The first lines are the generated counts.

```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 5  FACT=3  INFERENCE=1  ASSUMPTION=0  HYPOTHESIS=0  UNKNOWN=0  RECOMMENDATION=0  INVALID_LABEL=1
  of which FACT owner-stated/unverified: 0
  options: 3  actions: 3  review triggers: 0
  per option (supports/against; items with an invalid label are not counted): O-1=0/0, O-2=3/0, O-3=0/1
E_FACT_NO_SOURCE: 'E-1' is labelled FACT but has no source (relabel ASSUMPTION/HYPOTHESIS or cite)
E_FUTURE_DATE: 'E-3' dated 2027-03-01 is after today 2026-12-07
E_LABEL: 'E-4' label 'OPINION' not one of ['FACT', 'INFERENCE', 'ASSUMPTION', 'HYPOTHESIS', 'UNKNOWN', 'RECOMMENDATION']
E_ACTION_NO_OWNER: 'S-3'
E_ACTION_DEP_MISSING: 'S-3' depends on unknown 'S-9'
E_ACTION_CYCLE: S-1 -> S-2 -> S-1
W_FACT_WEAK_SOURCE: 'E-2' FACT with low source reliability
W_STALE: 'E-2' dated 2021-01-05 is 2162 days old (limit 365)
W_INFERENCE_NO_BASIS: 'E-5' INFERENCE does not name the evidence ids it is drawn from (field basis)
W_NO_COUNTER_EVIDENCE: nothing recorded against the recommended option O-2 (search for disconfirming evidence)
W_NO_UNKNOWNS: a recommendation with zero listed UNKNOWNs is unusual; state what is not known
W_NO_TRIGGERS: actions exist but no review triggers (continue/change/stop) are defined
SUMMARY: 6 error(s), 6 warning(s)
```

Two points the counts alone do not show (manual observation):
- O-2 is shown as 3/0 because E-4 has an invalid label and is not counted. With E-4 in, four items in your file point towards O-2 and none points against it.
- Every item in the file is your own entry. None is marked as owner-stated (the count of owner-stated/unverified FACTs is 0), so the counts do not separate what you checked from what you were told.

## 2. Item by item: problem and proposed fix

Everything in this table is a PROPOSAL for you to accept or reject.

| Item | What is wrong | Proposed fix |
|---|---|---|
| E-1 "Alpha closes deals 30% faster" (FACT, reliability high, 2026-09-01) | No source (E_FACT_NO_SOURCE). The "high" reliability has nothing behind it. The text also leaves out the comparison, the sample and who measured it. It is 97 days old, inside your 365-day limit (manual observation). | Cite who measured it, against what, over what sample. If you cannot, relabel it ASSUMPTION or HYPOTHESIS and set reliability to `unknown`. Test it with a pilot or reference calls. |
| E-2 "4.8 stars from 20 reviews" (FACT, low, 2021-01-05) | Low-reliability source (W_FACT_WEAK_SOURCE). It is 2162 days old against your 365-day limit (W_STALE). The source is the vendor's own website, so the vendor chose what to display. Twenty reviews is a small sample, and no denominator or selection method is given (selection bias risk). | Reword it as "STATED IN vendor website: ..." with the capture date, or drop it. Replace it with a recent independent source if you can find one. Keep its weight low either way. |
| E-3 "Beta will raise prices next quarter" (FACT, medium, dated 2027-03-01, against O-3) | The date is after today (E_FUTURE_DATE). A future price rise is a forecast, not a FACT. I cannot tell from the file whether 2027-03-01 is the email date, the date the rise takes effect, or a typo. The only thing against O-3 is one rep's email, and which vendor's rep wrote it is not recorded. | Tell me what the date means. Record the email's own date as the date. Relabel the claim as "STATED IN sales rep email" or ASSUMPTION. Note the sender's incentive. Ask for the price change in writing. |
| E-4 "Everyone on the team prefers Alpha" (label OPINION) | Not a valid label (E_LABEL). A preference is not evidence about outcomes, and "everyone" has no count or method behind it. It could reflect confirmation bias if the team was asked after a lean already formed. | Relabel it `FACT (stated by owner, unverified)` with `"source_type": "owner"`. Record how many people, who and how they were asked. Treat it as evidence about adoption and morale, not about results. |
| E-5 "Alpha will save 10 hours a week" (INFERENCE, supports O-2) | It does not name what it is drawn from (W_INFERENCE_NO_BASIS). Manual observation: E-1 is about deal speed, and the register has no link from deal speed to hours saved. | Add `basis` naming the evidence ids and the reasoning. If it is your own estimate, relabel it ASSUMPTION with what would confirm it, for example a time log of current manual work. |
| O-1, the do-nothing option | It has no evidence at all (0/0 in the counts), so the cost of keeping spreadsheets is unrecorded. | Add what the spreadsheets cost today (time, errors, lost deals), each labelled, or mark it UNKNOWN. |

## 3. What the register is missing

- **No counter-evidence for O-2 (W_NO_COUNTER_EVIDENCE).** I did not invent any. A missing side is an UNKNOWN, not a blank to fill. Things to look for: customers who left Alpha, independent reviews, the experience of teams like yours, and total cost.
- **No UNKNOWNs listed (W_NO_UNKNOWNS).** Proposed UNKNOWNs for you to confirm or correct, each with the impact on the decision:
  1. The price and total cost of each of O-2 and O-3, including set-up and moving your data. Without them no option can be compared.
  2. The cost of doing nothing (O-1).
  3. Who measured the 30% in E-1, and how it applies to your team.
  4. Whether the 10 hours in E-5 is a measurement or a hope.
  5. Your deadline and whether the purchase can be undone (contract length, exit terms). This decides how much more evidence is worth gathering.
- **Bias checks (manual observation):**
  - Confirmation: every item with a direction favours O-2, except the one item against O-3. Ask "would I accept E-1, E-2 and E-4 if they pointed at Beta?"
  - Selection: E-2 comes from the vendor's page and E-4 from the people who were asked.
  - Causation: "closes deals faster" could be a property of the customers who use Alpha rather than of Alpha. This is a HYPOTHESIS until there is a comparison group.
- **Option you did not list (PROPOSAL):** buy the information first, with a trial or pilot, or reference calls, if the vendors allow it. I do not know whether either vendor offers one.

## 4. Actions (the register also contained these)

- **E_ACTION_CYCLE (S-1 -> S-2 -> S-1):** each waits for the other, so neither can start. Manual observation: S-2's deadline (2026-12-18) is earlier than S-1's (2026-12-20). That hints that S-2 should come first and S-2's dependency on S-1 should go, but I cannot tell from the file. PROPOSAL: you confirm which one comes first and delete the other dependency.
- **E_ACTION_NO_OWNER (S-3):** assign a named owner. Only you or the team can do that.
- **E_ACTION_DEP_MISSING (S-3 depends on S-9):** S-9 is not in the register. Either S-9 is a missing action to add, or it is a typo for an existing id. Tell me which.
- **W_NO_TRIGGERS (no review triggers):** add continue, change and stop conditions. Any rule I write is a PROPOSAL (owner to confirm). The thresholds must come from your numbers, for example from the 30% and 10 hours claims once they are verified.

## 5. Recommendation

**RECOMMENDATION (you decide):** do not treat the register as sufficient yet. Next step: fix the errors in section 2 and section 4, then fill the gaps in section 3. If an option is judged now, no option is shown to be best by this evidence.

- **Strongest case against waiting:** delay has a cost, and I do not know the deadline. If E-3 turns out to be a real price rise and you are at a deadline, waiting could cost money. If the purchase is cheap or easy to undo, deciding now with a review trigger may be better than more analysis.
- **What would change my mind:** a sourced, current, independent result for Alpha, such as the E-1 measurement or a trial, plus the cost of each option. Also, your telling me the decision is easily reversible.

Whichever way you go, the decision stays yours.

## 6. Left out

This was an evidence audit. I left out the framing of the real problem and objectives, the options comparison, scenario and uncertainty analysis, the recommendation among options and the action plan beyond the checks above. I can produce any of these, or the full package, once you send corrected evidence. I can also re-run the register check on your corrected file.
