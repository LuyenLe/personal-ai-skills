I can't confirm P1 yet. The 15% rate is the figure you read on the programme page (owner-supplied, UNVERIFIED), and P1's cancellation/refund rate is UNKNOWN. Without it the model gives P1 no net contribution. P2 and P3 do have one. Commission rate alone doesn't decide this, so P1 is "UNKNOWN - verify first", not the pick.

I split your file into P1.json, P2.json and P3.json and ran `validate`, `funnel` and `breakeven` on each (`scripts/affiliate_calc.py`). `validate` printed `VALIDATE: 0 error(s), 0 warning(s)` for P1, P2 and P3. Lines below are quoted from the script, in VND.

| Script line | P1 (note: 15%) | P2 (note: 8%) | P3 (note: 5%) |
|---|---|---|---|
| CLICKS | 1,000.0 | 1,000.0 | 1,000.0 |
| ORDERS (placed) | 20.00 | 30.00 | 45.00 |
| CANCEL/REFUND RATE | UNKNOWN | 10.00% | 5.00% |
| APPROVED ORDERS | UNKNOWN | 27.00 | 42.75 |
| COMMISSION PER ORDER | 60,000.00 | 40,000.00 | 25,000.00 |
| COMMISSION BEFORE CANCELLATION (projected) | 1,200,000.00 | 1,200,000.00 | 1,125,000.00 |
| COMMISSION AFTER CANCELLATION (projected) | UNKNOWN | 1,080,000.00 | 1,068,750.00 |
| PROJECTED COMMISSION PER CLICK (after cancellation) | UNKNOWN | 1,080.0000 | 1,068.7500 |
| TOTAL COST | 200,000.00 | 200,000.00 | 200,000.00 |
| NET CONTRIBUTION (projected, after cancellation) | UNKNOWN | 880,000.00 | 868,750.00 |
| BREAK-EVEN APPROVED ORDERS (`breakeven`) | UNKNOWN (needs the cancel/refund rate) | 5.56 | 8.42 |

What the output supports:
- The script's own P1 lines are `COMMISSION AFTER CANCELLATION (projected) UNKNOWN` and `NET CONTRIBUTION (projected, after cancellation) UNKNOWN`. I won't put in a cancellation rate for P1 to fill the gap.
- Everything here is projected. `COMMISSION RECEIVED (owner-reported)` is UNKNOWN for P1, P2 and P3, and projected commission is not income. The script notes that the projected lines inherit the rates given and are not forecasts.
- I don't know whether the 1,000 clicks and the order counts per product are your measured data, a small pilot or estimates. If they come from a small pilot, the differences between products carry wide uncertainty.
- P2 and P3 can be tested next to each other on these figures. The net contribution lines are the projected figures above, not a ranking of demand.

Still UNKNOWN for P1. Read these on the programme's official terms page for your country, not from memory or from blogs:
1. How cancellation, return and refund affect the commission, which orders count (delivered? after the return period?), and clawbacks.
2. Attribution: click window, last-click or other, and what happens when the buyer switches device or opens another creator's link.
3. Commission base (price before or after discount, shipping and tax excluded?), caps, and whether 15% is a boosted rate with an end date.
4. Payout schedule and minimum payout.
5. Category restrictions and claims not allowed for this product on your platform.

To move P1 forward, please send:
- P1's cancellation/refund rate as a fraction (0.10 means 10%), from the programme terms or from your own past orders on it.
- Whether the clicks and orders in your file are measured, pilot or estimated.
- Your platform and country, so I can point you to the right official page for the restriction and disclosure rows.

With P1's cancellation rate I will re-run `funnel` and `breakeven` for P1 and give you a figure to compare. If you want to start before that, run a small test batch of P1 together with P2 so you get your own cancellation and conversion data. Set in advance what result makes you scale, iterate or stop. Don't produce more content than a small batch until your own clicks and orders support it.

The choice of product is yours. This reply covers only the P1, P2 and P3 economics, not content planning or platform compliance.
