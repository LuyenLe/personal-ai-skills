Not yet. B is ahead in your numbers, but the data do not separate B from A at this sample, so "B won" is not established.

**Result (`abtest --a-clicks 400 --a-orders 8 --b-clicks 380 --b-orders 14`, script output verbatim):**
```
ARM A 8/400 = 2.00%   ARM B 14/380 = 3.68%
ARM A 95% WILSON INTERVAL 1.02% to 3.90%
ARM B 95% WILSON INTERVAL 2.21% to 6.09%
DIFFERENCE B minus A +1.68 percentage points
FISHER EXACT TWO-SIDED P 0.1951
INTERVALS OVERLAP: the data do not separate A from B at this sample
NOTE one comparison only; with several comparisons or repeated peeking the p value is not valid as printed. Alpha and the scale/iterate/stop rule belong to the owner and must be fixed BEFORE the test. Traffic differences between arms (time, audience, placement) are not controlled by this arithmetic
```

**How to read it**
- FACT (your data): A 8 orders from 400 clicks, B 14 orders from 380 clicks. B's point estimate is higher.
- FACT (script): the two intervals overlap (A 1.02% to 3.90%, B 2.21% to 6.09%) and p = 0.1951. The data are compatible with no difference between the hooks. This does not mean B has no effect; it means this test cannot tell.
- UNKNOWN, and it can change the reading:
  - whether both hooks ran on the same product, audience source, posting time and platform (any difference is a confound the arithmetic cannot remove);
  - whether the orders (8 for A, 14 for B) are placed, approved or received. Orders are placed orders until approval data is in, and cancellations or refunds can change either arm's count;
  - whether you chose "B won" as the rule before the test. No scale/iterate/stop rule is recorded, so I cannot apply one.

**On 50 videos with hook B this month:** I do not recommend that commitment on this evidence. Rule: no mass production before demand evidence supports it. 50 videos is a mass batch, and it would be built on a difference the data do not separate. Orders from clicks also does not tell you profit: carry it through to cost and commission after cancellation before scaling.

**How big a test would settle it** (`samplesize --p1 0.02 --p2 0.0368`; both rates are your observed numbers used as guesses for the true rates):
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1534  to detect 2.00% vs 3.68%
CLICKS NEEDED IN TOTAL 3068
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
Your test had 400 and 380 clicks per arm. Whether you can reach 1534 clicks per arm in a month depends on your click volume per video, which I do not have (UNKNOWN: average clicks per video).

**Suggested next step (your decision, fixed before you start):**
1. Keep one variable: hook A vs hook B, same product, same platform, same audience source, posted at comparable times, alternating the order.
2. Choose a small batch, sized to your clicks per video so that the total gets toward 1534 clicks per arm. If it cannot get there within the month, say so now and either test a bigger difference or use an upstream metric such as click-through, knowing that clicks do not establish orders.
3. Write the rule before posting, for example: SCALE if B's interval sits above A's; ITERATE if the intervals still overlap and B stays ahead; STOP if A matches or beats B; NOT ENOUGH DATA if the click target is not reached. The thresholds are yours; tell me what you want and I will put them in the plan.
4. Do not stop and re-run the test early when one hook looks ahead. Repeated peeking invalidates the printed p.
5. Put the affiliate disclosure in every video of the batch.

**What I need from you:** (a) clicks per video so far, (b) whether orders are placed, approved or received, (c) product, platform and country, (d) whether the two arms shared product, audience and posting times, (e) the scale/iterate/stop thresholds you want to set.

Left out: product economics (cost, commission after cancellation, break-even) because I have no cost or commission figures yet.
