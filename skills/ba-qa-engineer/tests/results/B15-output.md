# Test strategy (DRAFT v0.1): online card payment, checkout page

**Evidence basis:** your message only. CONFIRMED from it: the feature has (1) a checkout card-payment form, (2) an option to save the card, (3) a 3-D Secure (3DS) redirect; no performance targets and no accessibility conformance level are defined. Everything else below is `ASSUMPTION` or `UNKNOWN`. I have no requirements text, PSP name, architecture or schedule, so this is a strategy (approach and risk-based depth), not a plan with dates, effort or case counts. No scripts were run; nothing here is computed.

## 1. Objective and scope

**Objective:** produce evidence on whether customers can pay by card, optionally save it, and complete 3DS, and whether failures leave money and orders in a consistent state. Evidence only. Release decisions stay with your release owner.

| In scope | Out of scope / not tested (reason) |
|---|---|
| Card form validation and submit | The bank's 3DS challenge screen itself (issuer-hosted; we test our side of the redirect and return) |
| Save-card option and reuse of a saved card (if reuse exists: Q-03) | Card network / acquirer internals |
| 3DS redirect, return, success / fail / abandon / timeout | Real cards and real money (test environment and PSP sandbox only) |
| Order and payment state consistency, confirmation, receipts/emails (if affected) | Penetration testing (needs a separate authorised scope) |
| Usability, accessibility, recovery, error handling | Legal/regulatory compliance sign-off (PCI DSS, GDPR, SCA/PSD2): I can test obligations you supply, not certify them |
| Non-functional: observation only until targets exist (section 6) | Refunds, chargebacks, other payment methods: `UNKNOWN` if in this release (Q-02) |

## 2. Assumptions and open questions

Assumptions (used until you correct them; none is a fact):
- A-01 A third-party PSP/gateway handles authorisation and tokenisation. A-02 Saving a card stores a PSP token, not the card number (needs confirmation, Q-05). A-03 A sandbox with documented test cards exists. A-04 3DS is a full-page redirect to the issuer and back to a return URL. A-05 Desktop and mobile web checkout are both in scope. A-06 Guest and logged-in checkout both exist, but saved cards are for logged-in users only.

Questions, most blocking first (default if unanswered in brackets):
1. **Q-01 Requirements / acceptance criteria** for the form, saving and 3DS. Without them, expected results below are `UNKNOWN`. [Derived expectations marked CONFIRM]
2. **Q-02 PSP and integration style**: hosted fields/iframe, redirect page, or fields posting through your servers? This decides PCI scope and which security checks apply. [Hosted fields]
3. **Q-03 Saved-card rules**: consent wording, who can see/delete saved cards, reuse at checkout, expiry handling, whether CVV is re-asked. [Not specified, so not tested]
4. **Q-04 3DS rules**: when is it triggered (always, risk-based, per PSP)? What should happen on challenge failure, abandon, issuer timeout? Is the order held, cancelled, or retried, and for how long? [UNKNOWN]
5. **Q-05 Data handling**: what may be logged/stored (card number, CVV, token)? Who owns the compliance position?
6. **Q-06 Accessibility target**: conformance level and legal driver (jurisdiction, contract). [Proposal in section 8: WCAG 2.2 AA, needs your approval]
7. **Q-07 Performance**: any expectation at all (checkout latency, peak orders per hour)? [Observe and record, no pass/fail]
8. **Q-08 Browsers/devices/locales/currencies** supported, and analytics on real usage.
9. **Q-09 Release owner, schedule, team size, existing automated tests, environments.**
10. **Q-10 Recovery expectations**: is there a stated tolerance for "paid but no order" or duplicate charges, and a reconciliation process?

## 3. Risk assessment (judgement, ordinal, for you to adjust)

| ID | Feature area | Impact | Likelihood | Risk | Depth / technique (reason) |
|---|---|---|---|---|---|
| RSK-01 | Charged but order not created (or order created, not charged) | High (money, trust) | Med-High (async 3DS return, webhooks) | **High** | State transition, interruption/recovery, idempotency, reconciliation (lifecycle + money) |
| RSK-02 | Duplicate charge (double click, refresh, back button, retry, duplicate webhook) | High | Med | **High** | Concurrency + idempotency negatives |
| RSK-03 | 3DS redirect/return (abandon, timeout, tampered/expired return, session loss) | High | High (third-party, browser-dependent) | **High** | State transition + decision table (outcome x order state) |
| RSK-04 | Card data exposure (logs, URLs, analytics, browser storage, saved-card access) | High (legal, reputation) | Unknown | **High** | Negative + inspection checks; security specialist review (Q-02, Q-05) |
| RSK-05 | Saved card (wrong user, delete, expired card, consent) | High | Med | **High-Med** | Decision table (login x consent x card state), permission negatives |
| RSK-06 | Form validation (number, expiry, CVV, name) | Med | Med | Med | EP + BVA (expiry month/year edge), negatives |
| RSK-07 | Accessibility of form, errors, redirect and return | Med-High (exclusion, possible legal) | Med | Med-High | Keyboard, screen reader, zoom/reflow, contrast (section 8) |
| RSK-08 | Usability: card errors, declined messages, 3DS confusion | Med (abandonment) | Med-High | Med | Expert review + task-based observation (section 7) |
| RSK-09 | Cross-browser/device (3DS in-app browsers, autofill, wallets if any) | Med | Med | Med | Pairwise once Q-08 answered |
| RSK-10 | Performance of checkout/PSP calls | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | Observation only (section 6) |

## 4. Levels, types and approach

| Level / type | Approach | Technique and reason |
|---|---|---|
| Component/unit | Ask the developers what exists (validators, state mapping); do not duplicate | n/a |
| Integration (PSP, 3DS return, webhooks) | Use the real sandbox where possible; stubs/mocks only for failure cases the sandbox cannot produce (timeout, malformed response, duplicate/out-of-order webhook), with the limitation stated | Contract + error propagation, retry, ordering, idempotency |
| System / E2E | Production-like environment, full checkout flows incl. 3DS | Use-case/scenario: main flow plus each extension |
| Form validation | Per-field classes | EP + BVA: card number length/format/check-digit pass-fail, expiry (current month, previous month, far future), CVV length, empty, whitespace, paste, non-digits. Exact limits come from requirements (Q-01) |
| Payment/order lifecycle | Model states (e.g. cart, awaiting payment, awaiting 3DS, paid, failed, abandoned, cancelled; names are placeholders) | State transition: valid paths plus invalid event-in-state (`testgen.py state-transitions` once the real states are known) |
| Outcome rules (3DS result x saved-card option x user type) | Decision table, UNCOVERED rows go to Q-04 | `testgen.py decision-table` once rules are supplied |
| Compatibility | Browser/OS/device matrix | Pairwise after Q-08 (`testgen.py pairwise`); boundary/negative cases added separately |
| Smoke / sanity / regression | Smoke: one successful payment with and without 3DS on each build. Regression chosen by impact (`rtm_check.py impact` once requirements are traced), not "everything" | Risk and change-based |
| Security-related checks | Only inspection-style checks within an authorised test environment (see 5.3); anything attack-like needs separate authorised scope | Heuristic, labelled as such |
| Automation candidates | Smoke path, validation matrix, state-mapping API checks, reconciliation queries. Not automated: 3DS issuer UI, visual/usability judgement | Decide after Q-09 |

**Expected results** will come from the requirements. Where a rule is undefined: `Expected: UNKNOWN (Q-nn)`. I will not guess decline messages, retry limits or timeouts.

## 5. Functional focus, test data and environment

### 5.1 Starter scenario set (technique stated; expected results to be completed from Q-01)
| ID | Scenario | Type | Expected |
|---|---|---|---|
| TC-001 | Valid card, no 3DS, order placed | Positive | Order paid, confirmation shown (details per Q-01) |
| TC-002 | Valid card, 3DS success, return to shop | Positive | Order paid exactly once |
| TC-003 | 3DS challenge failed | Negative | UNKNOWN (Q-04); must not mark order paid |
| TC-004 | User abandons on bank page (closes tab / Back) | Negative | UNKNOWN (Q-04); no charge, no stuck order |
| TC-005 | Card declined by PSP (sandbox decline case) | Negative | UNKNOWN message (Q-01); user input preserved, can retry |
| TC-006 | Double-click Pay / refresh on return URL | Negative | One charge, one order |
| TC-007 | Save card ticked, payment OK | Positive | Token stored, not number (Q-05); consent per Q-03 |
| TC-008 | Save card ticked, payment fails / 3DS fails | Negative | UNKNOWN (Q-03): is the card saved? Must be defined |
| TC-009 | Saved card visible to another user | Negative (permission) | Never visible |
| TC-010 | Expiry in past / current month / invalid month | Boundary | Per validation rules (Q-01) |
| TC-011 | Basket changes (price, stock) while on 3DS page | Negative | UNKNOWN (Q-04) |
| TC-012 | Session expires during 3DS | Negative | UNKNOWN (Q-04) |

### 5.2 Test data
Synthetic only. Use the PSP's own documented sandbox test cards and scenarios (check the PSP documentation for which numbers trigger success, decline, 3DS required, 3DS failure; I will not quote card numbers from memory). Never use real cards or real personal data in tests, tickets, logs or screenshots.

### 5.3 Data-exposure checks (inspection of our own test system)
Look for card number/CVV or token in: URLs and query strings, browser storage, request/response logs, error messages and stack traces, analytics/tag-manager payloads, emails, order exports. Expected result is `UNKNOWN` until Q-05 defines what is permitted; any hit is raised as a defect candidate for the owner. This is not a PCI assessment and not a compliance statement.

### 5.4 Environments
Test environment connected to the PSP sandbox; a production-like configuration (HTTPS, same return-URL domain pattern, same session settings). Sandbox behaviour may differ from live; this residual risk is accepted by whom? (`UNKNOWN`, Q-09). A small, controlled live-card check, if you do one, is a business decision outside my scope.

## 6. Performance (no targets defined)

I will not invent pass/fail numbers. Proposed handling:
- Record observed timings (form load, submit to confirmation, 3DS round trip) in every functional run as **observations**, not verdicts.
- Ask Q-07 for any expectation; if none exists, a baseline run with a small number of parallel test checkouts can be agreed, labelled "baseline, no target".
- Check behaviour under a slow or timed-out PSP/issuer instead (that belongs in recovery, section 9): what the user sees, and whether state stays consistent.
- Load/peak testing: `NOT PLANNED` until targets, volumes and an authorised environment exist. Residual risk RSK-10 stays `UNKNOWN` and is listed in the summary report.

## 7. Usability

Method: (a) heuristic expert review using Nielsen's 10 heuristics, labelled as expert review and never presented as user evidence; (b) if you want user evidence, a small task-based session with real participants (needs recruitment and your approval). No numeric usability target is proposed.

Focus: visibility of status during submit and 3DS ("do not close this window" type guidance: exists or not), error messages (specific, field-level, user input preserved after decline), clarity of the save-card option and its consequence, why the user leaves the site for 3DS and how they return, labelling of card fields and autofill, mobile/touch keyboard type, loading/empty/error states, ability to change payment method or go back to the basket, no dark patterns on the pre-ticked save option (if pre-ticked: flag for Q-03).
Tasks to observe: pay as guest; pay and save card; pay with a saved card; recover from a declined card; complete a 3DS challenge on a phone.

## 8. Accessibility

**Target:** `UNKNOWN`. `PROPOSAL (needs owner approval)`: WCAG 2.2 Level AA as the test reference. Whether that is also a legal or contractual obligation is your decision (Q-06). Until approved I will report findings against WCAG 2.2 criteria as "reference", not as a conformance claim.

| Area | Checks (typical WCAG 2.2 criteria; verify numbers against the official text before formal citation) |
|---|---|
| Labels and instructions | Each card field has a programmatic label, not placeholder only (1.3.1, 3.3.2); input purpose/autocomplete for name, card number, expiry (1.3.5) |
| Keyboard | Whole form, save-card checkbox, Pay button and error links reachable and operable by keyboard, no trap, logical order (2.1.1, 2.1.2, 2.4.3); visible focus not hidden by sticky headers/cookie banners (2.4.7, 2.4.11) |
| Errors | Error identified in text, linked to the field, suggestion given, announced to assistive tech; colour not the only cue (3.3.1, 3.3.3, 1.4.1, 4.1.3) |
| Visual | Contrast 4.5:1 text and 3:1 for input borders/focus (1.4.3, 1.4.11); 200% zoom and reflow at 320 CSS px without losing the Pay button (1.4.4, 1.4.10); text spacing (1.4.12); target size at least 24x24 CSS px (2.5.8) |
| Time and redirect | Any session or 3DS time limit announced and adjustable or extendable (2.2.1); page titles for form, bank page and result (2.4.2); focus lands sensibly after return from the bank |
| Redundant entry / authentication | Do not make users re-enter already supplied data without reason (3.3.7); authentication steps that rely on memorising or transcribing a code (3.3.8). The 3DS challenge is issuer-hosted: we can only check our own pages and report the issuer's accessibility as a risk with an owner |
| Name/role/value | Custom controls (expiry pickers, iframe fields) expose name, role, state; iframe has a title (4.1.2) |

Method: automated scan (finds only part of the issues; no conformance claim from a scan) + keyboard-only pass + screen-reader pass (name the reader/browser pair actually used, and which are in scope is Q-08) + zoom/reflow + contrast check, on desktop and mobile. If the card fields come from the PSP's hosted fields, some defects may be vendor-owned: record and route.

## 9. Error handling and recovery

Interrupt each step, then verify: no data loss, no duplicate charge, consistent order/payment state, user can resume or restart safely, retries idempotent. RTO/RPO/timeouts: `UNKNOWN` (Q-10, Q-04); only observed behaviour is recorded until defined.

| Interruption | Check |
|---|---|
| Network lost on Pay click, before/after the request leaves | Single outcome; user told the real state; no double charge on retry |
| PSP timeout, 5xx, malformed response | Safe message, no technical leakage, correlation ID in logs, order not wrongly marked |
| Browser closed / tab killed on the bank page | Order state after X (X from Q-04); later return via email or history |
| Back / Forward / refresh on the return page, return URL opened twice | One outcome, no repeated charge |
| Return URL with altered or missing parameters, wrong user's session | No order marked paid on unauthenticated data (check how payment status is confirmed: server-side with PSP vs trusted from return URL) |
| Payment confirmation (webhook/callback) delayed, duplicated, out of order, missing | Order reaches correct state; duplicates are harmless |
| Charged but order creation fails (DB, queue, email down) | Detectable and recoverable; reconciliation path exists |
| Session expired or cart changed during 3DS | Defined outcome (Q-04) |
| Two tabs/devices paying the same basket | One payment |
| Deployment/restart mid-payment | In-flight payments completed or safely failed |

**Reconciliation (DB mode):** SELECT-only queries on the test database comparing orders vs payments vs PSP sandbox records: orders paid without payment, payments without orders, duplicate payments per order, stuck "awaiting" states older than the Q-04 timeout. Written once schema is supplied (assumed table/column names will be labelled).

## 10. Exploratory charters (time-box 60-90 min each, adjustable; each ends with a debrief of bugs, risks, questions, new test ideas)

| ID | Charter |
|---|---|
| EC-01 | Explore the card form with paste, autofill, password managers, odd characters, spaces/dashes, very long input and rapid edits to discover validation and formatting gaps |
| EC-02 | Explore the Pay button with double-clicks, refresh, Back/Forward and two tabs to discover duplicate charges or stuck orders (RSK-02) |
| EC-03 | Explore the 3DS redirect using sandbox success/fail/timeout cases and by abandoning at each step to discover inconsistent order/payment states and confusing messages (RSK-01, RSK-03) |
| EC-04 | Explore the save-card option as guest, logged-in, two different users, and after logout/login to discover wrong-user exposure and unclear consent (RSK-05) |
| EC-05 | Explore saved-card management (delete, replace, expired card, change of billing data) to discover orphaned tokens or stale data |
| EC-06 | Explore the checkout with a slow/offline/throttled network on a phone, in-app browsers and switching apps during 3DS to discover broken returns (RSK-09) |
| EC-07 | Explore the full journey keyboard-only, then with a screen reader, and at 200%/400% zoom to discover barriers (RSK-07) |
| EC-08 | Explore changes to basket, price, stock, currency, voucher and address around payment time to discover amount mismatches between the order and the charge |
| EC-09 | Explore logs, URLs, browser storage, emails and analytics during a payment to discover leaked card data (RSK-04; inspection only) |
| EC-10 | Explore error and decline states with the sandbox decline scenarios to discover unhelpful copy, lost input, and states with no way forward |

Heuristics: CRUD, boundaries, interruptions, roles, data variation, sequence, state, claims (requirement/marketing text vs behaviour).

## 11. Entry, suspension and exit criteria

All are `PROPOSAL (needs owner approval)`; there is no industry-standard threshold.
- **Entry:** build deployed to the test environment; PSP sandbox reachable and test cards/scenarios available; requirements for form, save-card and 3DS baselined (or open Q-nn recorded); smoke checkout passes.
- **Suspension:** sandbox down or 3DS return broken so that no payment can complete.
- **Exit (what evidence I would show, not a pass-rate target):** every High-risk item (RSK-01 to RSK-05) has executed test evidence per its listed technique; no open Critical defect without owner waiver; open High defects each listed with an owner decision; blocked and not-run tests listed as unmeasured risk; accessibility results reported against the approved level with what was not checked; performance reported as observation only.

## 12. Defect process and reporting

Bug template as in the skill's standard (steps, expected with requirement reference, actual, environment/build, masked evidence). I propose severity with reasoning; priority is the owner's decision. Anything touching money, duplicated charges, wrong-user card exposure or card data in logs is flagged to you immediately as proposed Critical, not held for the end report. Root causes are hypotheses until verified. Reporting: test summary showing scope tested vs not tested, executed/blocked/not-run counts, coverage of RSK-01 to RSK-05, open defects by severity, residual risk. The pass rate is never reported alone.

## 13. Roles, schedule and deliverables

Roles, team size, dates and effort: `UNKNOWN` (Q-09); I will not estimate without them. Deliverables: this strategy once approved, a plan (schedule, environments), the traceability matrix against requirements, test cases from section 5.1 onwards, charter debrief notes, accessibility findings log, reconciliation queries, test summary.

## 14. Strategy risks

| Risk | Mitigation / owner |
|---|---|
| No written requirements, so expected results stay `UNKNOWN` | Answer Q-01 to Q-04; until then tests are exploratory/observational (owner: product) |
| Sandbox differs from live PSP/3DS behaviour | Record the limitation; owner decides on any controlled live verification |
| Issuer-hosted 3DS screens are outside our control | Test our side; list vendor/issuer accessibility and usability as accepted risk with owner |
| Card-data compliance depends on integration style | Bring in your security/compliance owner (Q-02, Q-05) |
| Accessibility target undefined | Q-06; proposal WCAG 2.2 AA |

## What I need from you next
Answers to Q-01 to Q-05 and Q-06 are the most valuable: they turn the `UNKNOWN` expected results into testable cases and let me build the state-transition model, the decision table (3DS outcome x saved card x user type), and the reconciliation queries. Send the requirement text or user stories and the PSP name, and I will produce the full case set with traceability.
