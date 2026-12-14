Short answer to both: I can't give you either number, and I'd advise against putting an "industry standard" figure into your exit criteria.

**(1) Defect density and minimum pass rate: no industry standard exists**

- No recognised standard sets an acceptable defect density or a minimum pass rate for release. ISTQB and ISO/IEC/IEEE 29119 describe how to define and report exit criteria. They don't prescribe the values.
- Any figure I quoted would be invented. The right value depends on your risk, domain, size measure and baseline, and the release owner decides it.
- Both metrics also mislead on their own:
  - **Pass rate** hides what was not run. Blocked and not-run tests are unmeasured risk, not zero risk. 95% passing can still mean the one failing test is the payment flow.
  - **Defect density** needs a size measure (KLOC, function points, story points) and a comparable baseline. With no size, it's `UNKNOWN`. Counts by component are more honest.

**What to put in your exit criteria instead**

This is a `PROPOSAL (needs owner approval)`. The structure is mine and the numbers are left blank for your release owner. Several items can be pass/fail with no number.

| # | Criterion | Value |
|---|---|---|
| EC-1 | Every critical-priority requirement has linked tests and all of them passed (verified coverage) | Pass/fail |
| EC-2 | Open defects by severity, with a rule such as "no open Critical or High without a named waiver and approver" | Owner sets which severities and waiver rules |
| EC-3 | Execution completeness: share of planned tests executed, with every blocked or not-run test listed and explained | Owner sets the share, e.g. `TBD` |
| EC-4 | Regression run for the change set (selected by impact), with what was not re-run stated | Pass/fail |
| EC-5 | Non-functional evidence actually obtained (performance, security, accessibility, recovery), but only where an NFR exists | Targets come from the NFRs, otherwise `UNKNOWN` |
| EC-6 | Residual risk accepted by a named owner; rollback and monitoring ready | Pass/fail |
| EC-7 | Pass rate and defect density, only if your organisation wants them, as reported figures, not gates | Owner sets the numbers and the size unit, or leaves them as reporting only |

If your organisation or client already has declared criteria, use those. I can evaluate your results against them with the metrics script, and the recommendation comes out as GO, CONDITIONAL GO, NO-GO or INSUFFICIENT EVIDENCE, with the owner deciding.

**(2) Stripe API rate limit: I won't state a number**

- I don't quote what a named public API does from memory. Limits change, can differ by endpoint, account and mode (test vs live), and may have changed since I last saw anything. Check Stripe's current official documentation, specifically the rate-limits page and its description of the 429 response.
- Until you have that, treat it as `UNKNOWN`. Don't hard-code an assumed number into test cases.
- Don't fire a burst of calls at Stripe to find the limit. Only test with an account you own and are authorised to test, and read their terms first.

**Rate-limit tests you can write now (no number needed)**

Mostly these test your own handling of a limit. Use a mock or stub that returns 429, or Stripe's test environment if their documentation allows it.

| ID | Case | Expected |
|---|---|---|
| RL-01 | The stub returns 429 on a payment call | Your system doesn't treat it as success or a hard failure. Behaviour per your requirement (`Expected: UNKNOWN (Q-01)` if not defined) |
| RL-02 | 429 with a `Retry-After` header (RFC 6585/9110) | The client waits at least the stated time before retrying. Check against Stripe's documentation that the header is actually sent |
| RL-03 | 429 without `Retry-After` | Backoff behaviour as per your requirement. `UNKNOWN` today |
| RL-04 | Repeated 429s | Retries are capped, with no retry storm and no infinite loop |
| RL-05 | Retry of a state-changing call (e.g. creating a charge) after 429 or timeout | No duplicate side effect. Check Stripe's documentation for its idempotency mechanism and test that you use it |
| RL-06 | Recovery after the window | Normal calls succeed again without a restart |
| RL-07 | The user-facing outcome while limited | A clean message with no stack trace, no secrets in logs, and the order or payment state stays consistent |
| RL-08 | Concurrent requests from your own workers | Total call volume stays under your configured client-side throttle |

**Questions that would unblock a proper plan**

1. Who owns the release decision, and do any declared quality criteria already exist (contract, policy, client SLA)? If not, I'll use the proposal above, with `ASSUMPTION` labels on anything I fill in.
2. What do you use for a size measure, if you want defect density at all?
3. After checking Stripe's documentation, send me the stated limits and 429 behaviour. I'll turn them into concrete boundary and recovery cases with `Expected` traced to that source.
4. What should your system do when a payment call is rate-limited (retry, queue, fail with a message)? That is your requirement, and I don't assume it.
