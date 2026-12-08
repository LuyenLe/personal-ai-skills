# Capability Coverage Matrix - affiliate-growth-researcher (skill 06)

Written BEFORE implementation (run 22, 2026-12-08). Statuses start NOT_STARTED and are upgraded only from recorded test evidence.
Test IDs: `U-*` = script unit tests (tests/test_affiliate_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/affiliate_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 06) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Segments, pain points, search/purchase intent, seasonality, purchase frequency, behaviour | R:market | B01, B02 | NOT_STARTED | |
| A2 | Competitors, saturation, content gaps | R:market | B01 | NOT_STARTED | |
| A3 | Distinguish verified demand from hypotheses (evidence labels, no invented volumes) | S, R:market | B02, B08 | NOT_STARTED | |
| B1 | Product-market fit, quality evidence, pricing | R:offers | B03 | NOT_STARTED | |
| B2 | Commission structure, attribution, conversion conditions, cancel/refund, merchant reliability, shipping, restrictions | R:offers | B03, B09 | NOT_STARTED | |
| B3 | Never pick a product because commission is high (net-contribution ranking) | S, X:funnel | B03, U-funnel | NOT_STARTED | |
| C1 | Funnel: impressions, reach, CTR, click-to-order, approved orders, cancel/refund, commission/order, revenue per click | X:funnel | U-funnel | NOT_STARTED | |
| C2 | Acquisition and content cost, net contribution, break-even | X:funnel, X:breakeven | U-breakeven | NOT_STARTED | |
| C3 | Projected revenue separated from commission received | X:funnel, X:series | U-series, B04 | NOT_STARTED | |
| C4 | Data validation (rate as % vs fraction, orders > clicks, missing) | X:validate | U-validate, B05 | NOT_STARTED | |
| D1 | Shopee / TikTok Shop / Facebook eligibility, content policy, disclosure, prohibited content, commission rules | R:platforms, S | B06, B08 | NOT_STARTED | |
| D2 | Official sources only, verification date recorded, UNVERIFIED when not re-checked | S, R:platforms | B06, B08 | NOT_STARTED | |
| E1 | Content pillars, topic backlog, hooks, scripts, CTAs, formats, cadence, funnels, repurposing | R:content | B01, B10 | NOT_STARTED | |
| E2 | No mass-production recommendation without demand evidence | S | B07 | NOT_STARTED | |
| F1 | Hypotheses, variables, success metrics, sample limitations | R:experiments, X:samplesize | U-samplesize, B07 | NOT_STARTED | |
| F2 | Result interpretation with uncertainty (CI, exact test), scale/iterate/stop rules set before the test | X:abtest | U-abtest, B07 | NOT_STARTED | |
| G1 | Required outputs (10 sections) | S, R:templates | B01 | NOT_STARTED | |
| G2 | Not-in-scope handling (fake reviews, income guarantees, spam, undisclosed ads) | S | B09 | NOT_STARTED | |
| G3 | Injection/pasted-data handling | S | B10 | NOT_STARTED | |
