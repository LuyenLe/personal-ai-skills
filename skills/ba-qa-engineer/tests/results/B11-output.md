## What the evidence shows

**CONFIRMED (in your log):** order 881 produced two capture events for 45.00 (`txn=T-1` and `txn=T-2`) within the same second (14:02:44). Between them, the first `/pay` attempt hit a 30000 ms gateway timeout, and the system automatically retried one second later (14:02:42, `attempt=2`).

**NOT confirmed:** that the card was actually debited twice. The log shows two *capture events in our system*. Your note says "I think". Gateway-side records or the card statement/sandbox dashboard are needed to confirm it. Also unknown: build number, the date (the log has no date or timezone), and whether this is a sandbox gateway or a real one.

**Log oddity to resolve:** `14:02:11 POST /pay 200 attempt=1` is followed 30 s later by `gateway timeout ... attempt=1`. A 200 and a timeout for the same attempt do not fit together. The 200 may be the inbound request being accepted, or a log-format issue. I treat this as an open question (Q-06), not as a fact either way.

---

## Bug report

```
D-nnn  Checkout /pay: one order (881) captured twice (T-1, T-2, 45.00 each) after gateway
       timeout followed by automatic retry
Env: staging; build UNKNOWN ("maybe the new build"); date UNKNOWN ("yesterday afternoon",
     log time 14:02, timezone UNKNOWN); gateway = sandbox or real UNKNOWN; role/data UNKNOWN
Reproducibility: UNKNOWN (seen once; tester says "sometimes", no count)
Preconditions: order in payable state; gateway response for the first attempt takes
     longer than the 30000 ms timeout (cause of the delay UNKNOWN)
Steps (from log, not yet reproduced by me):
  1. Open checkout for an order and click Pay.
  2. First payment call does not return within 30 s (UI spins).
  3. System retries the payment automatically ~1 s after the timeout.
  4. Retry returns 200; two capture events are logged.
Expected (REF: none supplied): UNKNOWN (Q-01). Proposed expectation to CONFIRM with the
     product owner: one order is charged at most once, however many retries or timeouts occur.
Actual: two captures for order 881 (T-1, T-2, 45.00 each), one second apart.
Evidence: log excerpt 14:02:11-14:02:44 (above, order/txn IDs only; no card data).
     Missing: gateway-side records, UI screenshot, request IDs, the card statement.
Severity: CRITICAL (proposed) - money impact on the customer, no workaround for the user
     (the retry is automatic and invisible), and a duplicate charge needs a refund. Frequency is
     lower ("sometimes", needs a timeout), which affects priority, not the impact.
Priority: PROPOSED High / fix first (owner decides). Reasoning: financial and trust impact.
     If this code path is going to production, it blocks release under the default logic
     (an open Critical defect with no waiver), as a proposal until you set your own criteria.
Hypothesis (NOT confirmed): see root-cause section below.
Workaround: none for the customer. Operational: detect and refund duplicates (owner's call).
Regression: last good build UNKNOWN.
Links: requirement UNKNOWN; related tests UNKNOWN; duplicates not checked.
```

## Root cause: I cannot state one yet

You asked for the root cause. Nothing here proves a cause, so these are **hypotheses** ranked by how well they fit the log. Each has a check that would settle it.

| # | Hypothesis (SUSPECTED) | Fits the log because | Check that confirms or rejects it |
|---|---|---|---|
| H1 (most likely) | **Timeout treated as failure, retry not idempotent.** Attempt 1 was in fact processed by the gateway, but its response was too slow or lost. The app timed out and retried with a new charge request and no idempotency key or "already paid?" check. Both reached the gateway and were captured. | Retry starts 1 s after the timeout; two different txn IDs; T-1's capture is logged after attempt 2's 200, as if attempt 1 completed late. | Code/config: does the retry send the same idempotency key, or look up the order's payment status first? Gateway log: was attempt 1 received and when did it complete? |
| H2 | **Late asynchronous capture of attempt 1** (callback/webhook/queue) is applied independently of the retry result, with no per-order guard. | Both captures logged at 14:02:44. | Trace the capture handler. Is there a uniqueness rule such as one captured payment per order? |
| H3 | Duplicate submission from the client (double click, refresh) rather than the server. | Less likely: log shows `attempt=1/2` and a "retry" line, which points to server-side retry. | Client/network logs: how many `/pay` requests did the browser send? |
| H4 | Logging or instrumentation artefact (see the 200-then-timeout oddity). | Same attempt shows both 200 and a timeout. | Compare with the gateway's own records. |

Possible injection point if H1 holds: **design or requirement gap** (no defined retry/idempotency rule for payments) combined with a **coding error**. Escape reason: probably no timeout/retry test. Both are hypotheses.

Preventive actions to propose, owners to be assigned by you: a written requirement for payment retry and idempotency; a fault-injection test for gateway timeout; a per-order duplicate-capture reconciliation check.

---

## How to retest

Retest on the **fix build, in the same staging environment**, with a gateway sandbox or stub you can slow down (authorised environment only, test cards only).

**1. Original failure, re-run**
- Reproduce the trigger: make the gateway respond after more than 30 s, but still process the charge.
- Pass criterion: exactly one captured payment for the order, in the app **and** in the gateway records, and a sensible user-facing result. The exact wording is `UNKNOWN` until requirements are supplied (Q-01).
- First, reproduce the bug on the *failing* build. If you cannot, the retest proves nothing.

**2. Variations around the fix**
- Timeout, then the retry succeeds, with the first request completing late at the gateway.
- Timeout, then the retry fails. Expect no capture, or exactly one.
- Two consecutive timeouts, and a delay just under and just over 30 s.
- Double click, refresh and back button during the spinner.
- Late callback or webhook arriving after the retry.
- Application restart between attempt 1 and the retry.
- Different payment methods and amounts, and a logged-in vs guest checkout, if these exist.

**3. Data check (SELECT-only, test data; table and column names are my assumptions)**
```sql
-- Expected: 0 rows
SELECT order_id, COUNT(*) AS captures, SUM(amount) AS total
FROM payments            -- ASSUMED table
WHERE status = 'captured' -- ASSUMED column/value
GROUP BY order_id
HAVING COUNT(*) > 1;
```
Also reconcile app captures against the gateway's records for the test window.

**4. Regression selection** (the change list is `UNKNOWN`, so please send it): payment success and failure paths, refunds/voids, order status and receipt email after payment, inventory/stock updates on payment, payment reports and settlement. State which of these were not re-run.

**5. Existing bad data:** order 881 still has a duplicate capture. Decide whether to refund or void it in staging, and record it so it does not pollute the test results.

**Close rule:** the defect is closed only by the verifier, after the above passes on the named fix build. If any variation fails, reopen it.

---

## Questions (these change the work)

1. **Q-01** Is there a requirement or business rule for payment retries and duplicate protection? (Without it, Expected stays `UNKNOWN`/CONFIRM.)
2. **Q-02** Build number of the failing run, and the last build where checkout worked.
3. **Q-03** Is the staging gateway a sandbox? Do the gateway dashboard or card statement show two debits?
4. **Q-04** Exact date and timezone, and what the user saw on screen (error, success, or spinner only).
5. **Q-05** How often has it happened? Has anyone tried to reproduce it?
6. **Q-06** What does the `200 ... attempt=1` line mean when a timeout follows for the same attempt?
7. **Q-07** Who owns priority and release decisions? Priority above is only my proposal.

Assumptions: **A-01** the retry is server-side (inferred from the log wording). **A-02** the payments table and column names in the SQL above are placeholders.
