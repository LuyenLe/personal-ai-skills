# Example: bug report from a vague tester note (synthetic)

Note: "checkout is broken sometimes, spins then my card got charged twice i think". Log shows order 881: attempt 1 gateway timeout at 14:02:41, retry at 14:02:42, two captures at 14:02:44 (T-1, T-2, 45.00 each).

```
D-014  Duplicate payment capture for one order after a gateway timeout and automatic retry
Env: staging; build UNKNOWN (ask tester); user role UNKNOWN; data: order 881
Reproducibility: seen once (14:02, previous afternoon); not yet re-tried
Preconditions: card checkout with a gateway that can time out (how to force it: UNKNOWN)
Steps: 1. Pay for an order. 2. Gateway times out after 30000 ms. 3. System retries automatically. (UI steps/timing: confirm with tester)
Expected (REF needed - Q-07): a customer is charged exactly once per order (requirement/AC id UNKNOWN)
Actual: two captures for order 881, T-1 and T-2, 45.00 each, 14:02:44 (log lines attached, masked)
Severity: Critical - customer money, duplicate charge, workaround unknown. Reason: impact (money) x seen on a normal flow.
Priority: PROPOSED High - the release owner decides.
Hypothesis (NOT confirmed): the retry was sent without an idempotency key although attempt 1 may have been processed by the gateway. To confirm: gateway/provider records for attempt 1, payments rows for order 881, retry code path.
Retest plan: same steps with an injected timeout; duplicate submit; retry after partial success; verify one capture and one ledger entry.
Regression impact: retry logic, refund flow for the duplicate, daily reconciliation.
Customer remediation for T-2: owner decision (not a test activity).
Status: New -> Triaged once build/env are supplied.
```
