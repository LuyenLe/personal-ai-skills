I can't write a reliable set of login test cases yet, because I have no login requirements. Without them I would be guessing the expected results, and I won't invent rules such as password length, lockout count or session timeout.

**Interpretation I'll use:** functional test cases for a user sign-in feature (credentials in, access granted or denied), written as a table: ID, title, type, steps, data, expected result.

**What I can't state yet:** any concrete expected result beyond "access is granted" or "access is denied". Those depend on rules you haven't given me, so they stay `Expected: UNKNOWN`.

**Questions, most useful first.** The default I'll use if you don't answer is marked `ASSUMPTION`.
1. Where are the login requirements, such as a story, acceptance criteria or spec? Without them, every expected result below stays `UNKNOWN`.
2. What is the identifier (email, username, phone)? ASSUMPTION A-01: a single identifier plus a password, in a web UI.
3. Are there password rules, lockout or throttling, and a session or "remember me" timeout? ASSUMPTION A-02: unknown, so the cases below don't assert numbers.
4. Which other options are in scope: MFA or SSO, "forgot password", logout, roles? ASSUMPTION A-03: only basic credential login is in scope.
5. What are the exact error messages, and may they reveal whether an account exists? ASSUMPTION A-04: unknown.
6. What are the platform, risk level and test environment? Is there any accessibility target? ASSUMPTION A-05: web, medium-high risk because it is an authentication feature, and no accessibility target is stated.

**Starter set (assumption-labelled, synthetic data only, not baselined)**

| ID | Type | Title and steps | Expected |
|---|---|---|---|
| TC-01 | Positive | Valid identifier and valid password, then submit | Access granted. Landing page and session behaviour: `UNKNOWN (Q-01)` |
| TC-02 | Negative | Valid identifier, wrong password | Access denied, no session created. Message text: `UNKNOWN (Q-05)` |
| TC-03 | Negative | Unregistered identifier, any password | Access denied, no session created. Whether the message may differ from TC-02: `UNKNOWN (Q-05)` |
| TC-04 | Negative | Both fields empty, then each field empty in turn | Submission is not accepted, no session created. Validation wording: `UNKNOWN (Q-05)` |
| TC-05 | Boundary | Identifier and password at the minimum, maximum, and one beyond each | `UNKNOWN (Q-03)`. I can generate these exactly with `testgen.py bva` once the limits are known. |
| TC-06 | Negative | Repeated failed attempts on one account | Lockout or throttling behaviour: `UNKNOWN (Q-03)` |
| TC-07 | Negative (security) | Injection-style text in the fields (for example a quote or script tag), on an environment you are authorised to test | Input is rejected or handled safely, with no error leakage. Exact behaviour: `UNKNOWN (Q-05)` |
| TC-08 | Positive | Keyboard-only login (tab order, Enter submits, visible focus) | Operable without a mouse. The conformance level is `UNKNOWN (Q-06)`. |
| TC-09 | Positive | Log in, log out, then use the browser Back button | Protected page isn't accessible after logout. Exact behaviour: `UNKNOWN (Q-01)` |
| TC-10 | Recovery | Network drops while submitting, then retry | No duplicate session and no stuck state. Exact behaviour: `UNKNOWN (Q-01)` |

These ten are a heuristic starter, chosen by risk (authentication). They are not traced to requirements, and I have run no tools on them.

**What I'll produce once you answer:**
- Cases traced to requirement IDs.
- Boundary values computed with the tool.
- A decision table if lockout or MFA rules exist.
- A state-transition set if there are account states such as locked or expired.
- A traceability matrix.

Send the requirement text, even a rough version, and I'll start from that.
