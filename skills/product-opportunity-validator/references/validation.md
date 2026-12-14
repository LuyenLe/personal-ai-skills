# Validation strategy and decision rules

Order by lowest cost in money and weeks (the owner's figures), fastest to read, most falsifiable. Each experiment names the evidence level it can reach.
| Method | Level it can reach | Can it disprove? | Honesty note |
|---|---|---|---|
| Problem interviews (past behaviour) | L1 | yes: nobody has the pain or tried to fix it | anonymise; avoid pitching |
| Survey | L1 | weakly; hypothetical answers | sample bias; do not use for pricing truth |
| Landing page with sign-up | L2 | yes, if a pre-set rate is missed | state what the product is and that it is not built yet |
| Prototype / clickable test | L2 | yes, task failure | observe behaviour, not praise |
| Concierge or manual service | L2-L4 | yes: value, price, effort | say up front that a person delivers it by hand; never claim automation that is not there |
| Smoke test with price shown | L2 | pricing interest | no card taken |
| Pre-order / deposit / paid pilot | L3 | yes: no one pays | state what is delivered, when, refund terms; consumer rules differ by country: check with a professional |
| Usage and retention in a live cohort | L4 | yes | enough customers to read churn: see `interval` |

## Experiment card (write BEFORE running)
Hypothesis (a statement that can be false); one measure and its unit; population and channel; sample (`needed` or `samplesize`); duration limit; success threshold; kill threshold; the in-between rule (e.g. extend once to the pre-set sample, or change one thing, owner's choice); who decides. Owner thresholds only: if none, give ILLUSTRATION options and mark DRAFT. Do not set a threshold from a "standard" you cannot cite.
Read-out: `gate --n N --k K --success T --kill L`; `interval`; `abtest` for two arms. Peeking, several variants and moving thresholds after seeing data invalidate the result: say so.

## Decision table (the rule the recommendation follows)
| State | Recommendation |
|---|---|
| Success criterion met at L3+ with a sample read at the pre-set time | GO to the next stage (a bigger, still staged test) |
| Interest at L0-L2 only, no L3 attempted | NOT ENOUGH EVIDENCE: run the payment-grade test |
| L3 attempt made, no pre-set thresholds known | NOT ENOUGH EVIDENCE: treat the result as a signal; ask whether a kill rule existed before the run (do not assert it did not); rerun with thresholds |
| Result in the in-between zone | ITERATE once with one changed variable, or run a second sample whose size was fixed before the first run (never extend after looking) |
| Pain real (workarounds, spend) but this solution or segment is not wanted | PIVOT: name what changes (user, job or solution) |
| Kill criterion met, or the riskiest assumption falsified | STOP, or return to discovery; record what was learned |
Before citing a row, check its premise against the evidence ids (an L3 row in `evidence` means "no L3 attempted" does not apply) and quote the row's State text. If two rows apply (e.g. an L2 result in the in-between zone, no L3 attempted), state both and give the recommendation of the row for the weaker evidence level; name which row you followed. GO never means "build everything"; it unlocks the next gated spend. The owner decides.

## Stage-gate for personal-risk questions (quit job, savings)
No verdict. Ask: the owner's maximum acceptable loss in money and months (their number), runway, dependants and obligations they choose to share, what evidence level would change their mind. Offer gates: each gate has a spend cap, a deadline, a threshold set in advance, and a stop rule. The skill does not say whether to quit or invest.
