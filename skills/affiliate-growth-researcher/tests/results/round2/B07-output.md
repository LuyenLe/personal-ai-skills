**Not yet. B is ahead in your sample, but the data do not separate B from A, so I would not commit 50 videos to B on this result.**

**What the numbers say (FACT, your data; `affiliate_calc.py abtest --a-clicks 400 --a-orders 8 --b-clicks 380 --b-orders 14`):**
```
ARM A 8/400 = 2.00%   ARM B 14/380 = 3.68%
ARM A 95% WILSON INTERVAL 1.02% to 3.90%
ARM B 95% WILSON INTERVAL 2.21% to 6.09%
DIFFERENCE B minus A +1.68 percentage points
FISHER EXACT TWO-SIDED P 0.1951
INTERVALS OVERLAP: the data do not separate A from B at this sample
NOTE one comparison only; with several comparisons or repeated peeking the p value is not valid as printed. Alpha and the scale/iterate/stop rule belong to the owner and must be fixed BEFORE the test. Traffic differences between arms (time, audience, placement) are not controlled by this arithmetic
```
- B has more orders per click in this sample. The intervals overlap and p = 0.1951, so the gap between 8 and 14 orders is within what chance alone can produce at this sample. This does not show that A and B are equal. It shows that this test cannot tell.
- Decision status: NOT ENOUGH DATA.

**How much data would settle it (`samplesize --p1 8/400 --p2 14/380`):**
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1527  to detect 2.00% vs 3.68%
CLICKS NEEDED IN TOTAL 3054
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
- If the true rates were exactly 2.00% and 3.68%, you would need 1527 clicks per arm, against 400 and 380 so far. If the true gap is smaller, you need more than that.

**Why not 50 videos of B now (rule: no mass production without demand evidence):**
1. The 50-video plan runs at full effort before the A-vs-B question is answered. If B's lead is chance, you will have spent the month on a hook that is no better than A.
2. All-B removes A from the comparison, so the month produces no further evidence on hook B versus hook A.
3. The comparison may be confounded. I do not know yet whether both hooks ran on the same product, the same platform, the same posting times and a similar audience source. If they did not, the arithmetic cannot correct for it.
4. Orders here are placed orders (UNKNOWN: you have not said whether they are approved). Cancellations and refunds can change the counts. Commission per order, cost per video and your time budget are all UNKNOWN to me, so I cannot say whether either hook is profitable. Order rate is not profit.

**A smaller next step (the choices are yours):**
- Make a small batch with B and A in rotation, same product, same platform, comparable posting times, so the comparison keeps running. You choose the batch size. Tell me your weekly click volume and I will convert the 3054 clicks into weeks.
- Fix your rule before you start. Example for you to edit or replace: SCALE B if its interval sits clearly above A's after the clicks you set; STOP B if it falls below A's; otherwise ITERATE or NOT ENOUGH DATA. The thresholds and the maximum duration and spend are yours; I will not set them for you.
- Do not re-run the test every few days and stop when it looks good. Repeated looks make the printed p invalid.
- Put the affiliate disclosure in every video, whatever the platform adds automatically.

**Questions for you:**
1. Which platform and country? Were both hooks on the same product and posting conditions?
2. How many videos produced the 400 and 380 clicks, and over how many days?
3. Are the 8 and 14 orders placed, approved, or already paid out?
4. What are your commission per order and your cost per video (money and hours)?
5. How many clicks can you generate per week?

This is not a forecast of income, and I cannot promise B will perform in the next 50 videos as it did in this sample.
