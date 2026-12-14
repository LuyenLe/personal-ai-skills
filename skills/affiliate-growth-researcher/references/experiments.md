# Growth experiments

## Design card (one per experiment, fixed BEFORE running)
1. Hypothesis (falsifiable): "Changing X from A to B raises <metric> from p1 to p2 for <audience>."
2. One variable changed; everything else listed as held constant or as a known confound (time of day, product, audience source, posting platform).
3. Primary metric with definition and source (e.g. orders per click from the platform's report). Secondary metrics named in advance.
4. Sample: `samplesize --p1 <baseline> --p2 <target>` (alpha and power are the owner's choices; defaults printed as conventions). If the needed clicks exceed what the owner can generate in the time limit, say the test cannot resolve that effect; redesign (bigger effect, upstream metric such as CTR, longer window) rather than reading noise.
   `samplesize` prints CLICKS for any rate pair: if the rates are views-to-click or views-to-order, say the unit is views. Fix the look dates and the stopping rule before the test; peeking or choosing the best of several hooks inflates false positives.
5. Stop limits: maximum duration and maximum spend.
6. Decision rule, written now: SCALE if <condition on metric and interval>, ITERATE if <condition>, STOP if <condition>, NOT ENOUGH DATA otherwise. The owner supplies the thresholds; if they have none, write the rule with named blanks (alpha, minimum videos per arm, stop limits) and mark it DRAFT until the owner fills them. A rule must name the output it reads (`abtest` rates and p, `interval`), never a figure the script does not print.

## Reading a result
- `abtest --a-clicks --a-orders --b-clicks --b-orders`: rates, Wilson 95% intervals, Fisher exact two-sided p. Report the interval first. Overlapping intervals are a conservative screen, not a verdict: overlap can occur with a small exact p. Decide with the owner's pre-set rule on the difference and p; a large p with few orders means the data do not separate the options at this sample, which is not "no effect". Arms must differ only in the tested variable (same product/topic, link present in both) and the video or post, not the click, is the real unit of replication: pooled-click intervals are narrower than the truth when a few videos produce most clicks, so say the test is a signal, not a proof.
- Orders are placed orders unless approval data is in; approval and cancellation lag means recent results may change (series flags pending rows).
- Multiple variants, repeated looks or post-hoc subgroups invalidate the printed p; say so and treat such findings as new HYPOTHESES.
- Different traffic (time, audience, placement) between arms is a confound the arithmetic cannot remove.
- Success on clicks or views does not establish orders; success on orders does not establish profit: carry through to `funnel`.

## Small-sample posture
With a handful of orders, report counts and the interval, name the decision options still open, and propose the next smallest test. Never extrapolate a rate from fewer orders than the interval can support.

## Performance Dashboard Specification
Table: metric | definition | source (platform report / own log) | refresh | owner of the metric | decision it feeds. Minimum set: impressions/views, clicks, click-to-order, placed orders, approved orders, cancellation/refund, commission projected / approved / received, cost, net (received - cost), per-content-item and per-product cuts. Mark metrics the platform does not expose as UNKNOWN and give the manual capture method.
