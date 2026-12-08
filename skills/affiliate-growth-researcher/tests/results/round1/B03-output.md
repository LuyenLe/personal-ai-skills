I can't confirm P1 yet. The 15% rate is a headline figure, and P1's cancellation/refund rate is UNKNOWN, so the model can't give P1 a net contribution. With the inputs in your file, P2 and P3 are the two products that have a figure.

I ran `validate`, `funnel` and `breakeven` on each product (your file split into P1.json, P2.json, P3.json; all three validate with 0 errors, 0 warnings). Quoted lines, VND:

| | P1 (rate 15%) | P2 (rate 8%) | P3 (rate 5%) |
|---|---|---|---|
| Clicks | 1,000.0 | 1,000.0 | 1,000.0 |
| Orders placed | 20.00 | 30.00 | 45.00 |
| Cancel/refund rate | UNKNOWN | 10.00% | 5.00% |
| Commission per order | 60,000.00 | 40,000.00 | 25,000.00 |
| Commission before cancellation (projected) | 1,200,000.00 | 1,200,000.00 | 1,125,000.00 |
| Commission after cancellation (projected) | UNKNOWN | 1,080,000.00 | 1,068,750.00 |
| Projected commission per click | UNKNOWN | 1,080.0000 | 1,068.7500 |
| Total cost | 200,000.00 | 200,000.00 | 200,000.00 |
| Net contribution (projected) | UNKNOWN | 880,000.00 | 868,750.00 |
| Break-even approved orders | UNKNOWN (`breakeven`: needs the cancel/refund rate) | 5.56 | 8.42 |

What this shows:
- Ranking by commission rate is not what the script output supports. P2 and P3 have net contribution figures. P1 has none, because the figure needs its cancellation/refund rate. Until that is known, P1 is "UNKNOWN - verify first" and not a top pick.
- P1 is not rejected. Its commission per order (60,000.00) and orders placed (20.00) are in your file. The after-cancellation figure and the net can't be computed until the cancellation rate is known. I will not assume a value for it.
- These lines are projections from the inputs you gave. They are not a forecast, and projected commission is not income. Received commission is UNKNOWN for all three (`commission_received` is empty).
- I don't know where the clicks and orders come from (your own measured data, a small pilot, or estimates). If they are from a small pilot, the conversion differences between products carry wide uncertainty.

Still UNKNOWN for P1, and the next thing to check, all on the programme's official terms page and not from memory:
1. Cancellation/refund effect on commission, which orders count (delivered? after the return period?) and clawbacks.
2. Attribution: click window, last-click or other, and what happens when the buyer opens another creator's link or switches device.
3. Commission base (price before or after discount, shipping and tax excluded?), caps, and whether 15% is a boosted rate with an end date.
4. Payout schedule and minimum payout.
5. Category restrictions and claims not allowed for this product on your platform.

If you can, send me:
- P1's cancellation/refund rate, as a fraction (0.10 means 10%), from the programme terms or from your own past orders on it.
- Whether the 1,000 clicks and the order counts are your measured data or estimates.
- Your platform and country, so I can point you to the right official page for the restriction and disclosure rows.

With P1's cancellation rate I will re-run `funnel` and `breakeven` for P1. If you want a decision before that, a small test batch of P1 next to P2 would give you your own cancellation and conversion figures. I would decide in advance what result makes you scale, iterate or stop. You choose the product; this reply covers only the P1/P2/P3 economics, not content planning or platform compliance.
