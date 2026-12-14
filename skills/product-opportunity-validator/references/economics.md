# Business model and economics (use `opp_calc.py unit`, `scenarios`)

- Revenue model options: subscription, one-time, usage, marketplace take rate, services-plus-software. Choose by how the user already pays for the job; label as HYPOTHESIS.
- Pricing: prices come from the owner's hypothesis, interviews (what they pay today: L1 context) or L3 tests. Do not infer a price from competitors' pages without a dated source; do not state a "typical" price.
- Inputs to collect (null if unknown): price, billing (period/one_time), refund rate, payment fee rate, variable cost per customer (hosting, support, third-party fees), churn per period, CAC (including the owner's selling time if priced), fixed cost per period, build cost, horizon.
- `unit`: contribution = price x (1 - refund) x (1 - fee) - variable cost; margin; lifetime = 1/churn (constant churn assumption); LTV undiscounted; CAC payback; break-even customers; build recovery. If contribution is zero or negative, stop and ask.
- LTV is UNKNOWN until churn comes from paying customers over enough periods; show `interval` on churners / customers at risk when few. Payback needs a real CAC: ask in which channel the CAC was measured; for any other channel label the CAC ASSUMPTION.
- `scenarios`: owner-defined low/base/high (customers, and any overrides); flat customers, churn replaced at CAC; each is a what-if with no probability. Without owner values, ILLUSTRATION, kept out of the recommendation.
- Support and maintenance burden: list recurring tasks (support, updates, compliance, hosting) with who does them and owner's hours if given; UNKNOWN otherwise. Price the owner's time or say it is excluded.
- Break-even is a requirement ("customers needed at these inputs"), not a prediction.
