# Worked example (synthetic): is a small pilot worth it?

Owner (synthetic): Shopee-style pilot, 50,000 impressions planned, CTR 2%, click-to-order 3%, cancel/refund 15%, average order 250,000 VND at 6% commission, content cost 400,000 VND + other 100,000 VND. All rates are the owner estimates (HYPOTHESIS), not measured.

## Economics model (`affiliate_calc.py funnel examples/pilot.json`, all lines)
```
CURRENCY VND
ASSUMPTION CLICKS = impressions x ctr (projected, not measured)
ASSUMPTION ORDERS = clicks x click_to_order (projected, not measured)
ASSUMPTION COMMISSION PER ORDER = avg_order_value x commission_rate (assumes the whole order value earns that rate; category caps, exclusions and fees UNKNOWN unless owner gives them)
IMPRESSIONS 50,000  REACH UNKNOWN
CLICKS 1,000.0
ORDERS (placed) 30.00
CANCEL/REFUND RATE 15.00%
APPROVED ORDERS 25.50
COMMISSION PER ORDER 15,000.00
COMMISSION BEFORE CANCELLATION (projected) 450,000.00
COMMISSION AFTER CANCELLATION (projected) 382,500.00
COMMISSION APPROVED (owner-reported) UNKNOWN
COMMISSION RECEIVED (owner-reported) UNKNOWN
UNKNOWN commission_received: projected commission is NOT income; payout date, minimum payout and clawbacks UNKNOWN unless owner gives them
PROJECTED COMMISSION PER CLICK (after cancellation) 382.5000
TOTAL COST (content_cost + other_cost) 500,000.00
NET CONTRIBUTION (projected, after cancellation) -117,500.00
BREAK-EVEN APPROVED ORDERS (cost / (commission per order x (1 - cancel/refund rate))) 39.22
NOTE all projected lines inherit the rates given; they are not forecasts of results
```

## Break-even (`breakeven examples/pilot.json`, all lines)
```
ASSUMPTION CLICKS = impressions x ctr (projected, not measured)
ASSUMPTION ORDERS = clicks x click_to_order (projected, not measured)
ASSUMPTION COMMISSION PER ORDER = avg_order_value x commission_rate (assumes the whole order value earns that rate; category caps, exclusions and fees UNKNOWN unless owner gives them)
COST 500,000.00  COMMISSION PER ORDER 15,000.00  CANCEL/REFUND 15.00%  CLICK-TO-ORDER 3.00%
BREAK-EVEN APPROVED ORDERS 39.22  (cost / (commission per order x (1 - cancel/refund rate)))
BREAK-EVEN PLACED ORDERS 46.14
BREAK-EVEN CLICKS 1,537.9  (placed orders / click-to-order)
BREAK-EVEN IMPRESSIONS 76,894  (clicks / ctr)
NOTE rates come from the owner (or a pilot); a small pilot gives wide uncertainty: run the interval subcommand for one rate, abtest for two
```

## Reading
- At these owner estimates the projected net is negative (NET CONTRIBUTION line). The break-even lines state the volume this plan needs; they are requirements, not predictions.
- COMMISSION RECEIVED is UNKNOWN: nothing above is income.
- The three rates are untested HYPOTHESES. Next: a small test batch, then re-run `funnel` with measured clicks and orders (`series`) and read the conversion with an interval (`interval --clicks N --orders N`; two arms: `abtest`).
- Platform eligibility, attribution window and payout terms: UNVERIFIED until the official programme page is read (platforms.md).
