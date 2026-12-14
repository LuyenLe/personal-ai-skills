I can't confirm P1. The 15% is the rate you read on the programme page (owner-supplied, UNVERIFIED), and the commission rate alone does not decide this. P1's cancellation/refund rate is UNKNOWN, so the script gives P1 no net contribution. On the figures in your file, the commission before cancellation is the same for P1 and P2. The only ranked products are P2 and P3.

I split your file into P1.json, P2.json and P3.json. I ran `validate`, `funnel` and `breakeven` on each (`scripts/affiliate_calc.py`), and `compare` on `b03_products.json`. `validate` printed `VALIDATE: 0 error(s), 0 warning(s)` for all three. Currency is VND. The first row below is the commission rate you noted, not a script line. The rest are quoted from `funnel`, except the last row, which is from `breakeven`.

| Item | P1 | P2 | P3 |
|---|---|---|---|
| Rate noted in your file | 15% | 8% | 5% |
| CLICKS | 1,000.0 | 1,000.0 | 1,000.0 |
| ORDERS (placed) | 20.00 | 30.00 | 45.00 |
| CLICK-TO-ORDER (measured, orders / clicks) | 2.00% | 3.00% | 4.50% |
| CANCEL/REFUND RATE | UNKNOWN | 10.00% | 5.00% |
| COMMISSION PER ORDER | 60,000.00 | 40,000.00 | 25,000.00 |
| COMMISSION BEFORE CANCELLATION (projected) | 1,200,000.00 | 1,200,000.00 | 1,125,000.00 |
| COMMISSION AFTER CANCELLATION (projected) | UNKNOWN | 1,080,000.00 | 1,068,750.00 |
| PROJECTED COMMISSION PER CLICK (after cancellation) | UNKNOWN | 1,080.0000 | 1,068.7500 |
| TOTAL COST (content_cost + other_cost) | 200,000.00 | 200,000.00 | 200,000.00 |
| NET CONTRIBUTION (projected, after cancellation) | UNKNOWN | 880,000.00 | 868,750.00 |
| BREAK-EVEN APPROVED ORDERS (`breakeven`) | UNKNOWN | 5.56 | 8.42 |

`compare` printed this ranking:
- `1. P2  NET CONTRIBUTION (projected, after cancellation) 880,000.00  [commission after cancellation 1,080,000.00 - cost 200,000.00]`
- `2. P3  NET CONTRIBUTION (projected, after cancellation) 868,750.00  [commission after cancellation 1,068,750.00 - cost 200,000.00]`
- `UNRANKED P1  NET CONTRIBUTION UNKNOWN: missing cancel_refund_rate`
- `NOTE ranking is by projected net contribution at the rates supplied; it is not a forecast, and fit, quality evidence, merchant reliability, restrictions and attribution rules are outside this arithmetic. UNRANKED products are not worse or better: they are unknown`

For P1, `breakeven` printed `UNKNOWN break-even needs cost, commission per order and cancel/refund rate`.

What this does and does not show:
- P1 is "UNKNOWN - verify first", not the pick. UNRANKED means unknown, not worse and not better. I won't enter a cancellation rate for P1 to fill the gap.
- All lines above are projected. `COMMISSION APPROVED (owner-reported)` and `COMMISSION RECEIVED (owner-reported)` are UNKNOWN for all three. The script notes: "projected commission is NOT income".
- Whether the clicks and orders in your file are measured, from a small pilot, or estimated is UNKNOWN to me. If they come from a small pilot, the printed figures carry wide uncertainty. The P2 and P3 net contribution lines come from your own rates and are not a ranking of demand.
- Fit with your audience, product quality evidence, merchant reliability, restrictions and attribution rules are not in the file. They are HYPOTHESIS until you supply them.

Still UNKNOWN for P1. Please read these on the programme's official terms page for your country (not from memory or blogs):
1. How cancellation, return and refund affect the commission, which orders count, and any clawbacks.
2. Attribution: click window, last-click or another model, and what happens when the buyer switches device or opens another creator's link.
3. Commission base (price before or after discount, shipping and tax excluded), caps, and whether 15% is a boosted rate with an end date.
4. Payout schedule and minimum payout.
5. Category restrictions and claims not allowed for the product on your platform.

To move P1 forward, please send:
- P1's cancellation/refund rate as a fraction (0.10 means 10%), taken from the programme terms or from your own past orders on it.
- Whether the clicks and orders in your file are measured, pilot, or estimated.
- Your platform and country, so I can point you to the right official page for restrictions and disclosure.

With P1's cancellation rate I will re-run `funnel`, `breakeven` and `compare` and give you P1 in the ranking. If you want to start sooner, run a small test batch with P1 and P2 side by side to get your own cancellation and conversion data. Fix in advance what result makes you scale, iterate or stop. Keep content to a small batch until your own clicks and orders support more. Mark the affiliate relationship in every post.

The choice is yours. This covers only the P1, P2 and P3 economics, not content planning or platform compliance.
