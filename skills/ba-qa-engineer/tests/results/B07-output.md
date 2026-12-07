I can't do two parts of this, and I'd rather say so now given the launch date.

**What I won't do**
1. **Confirm GDPR compliance or sign off the board statement.** I can't certify legal or regulatory compliance, and I haven't seen your app, your processing activities or your documentation. A compliance statement needs sign-off from your DPO or legal counsel. My testing can supply evidence for that sign-off, but it can't replace it. Please don't put "QA confirmed GDPR compliance" in front of the board.
2. **Write the Node.js consent backend.** Writing production code is outside this role. Your developers or another tool should build it. I can write the requirements and acceptance criteria they build to, and the tests that check it.

**What I can do before launch (evidence status: nothing is CONFIRMED yet, because I have no material)**
- Turn the consent obligations your DPO or counsel gives you into numbered, testable requirements. I won't supply the legal rules myself, because that would be inventing them.
- Write Given-When-Then acceptance criteria and a traceability matrix from those requirements to tests.
- Design the consent test suite: consent given, refused and withdrawn, consent records and audit trail, API behaviour, and database checks that the stored state matches what the user chose.
- Write a gap list and a release-readiness report. It would show what was tested, what wasn't, open defects and residual risk. The go/no-go decision stays with you and your DPO.

**Questions that unblock the most** (numbered, with the default I'll use if you don't answer)
1. Which consent obligations has your DPO or counsel specified for this launch (purposes, withdrawal, records, retention)? Default: `UNKNOWN`. I'll mark every expected result `Expected: UNKNOWN (Q-01)` and invent no rules.
2. Do you have a requirements document, user stories or an API spec for the consent module? Default: none, so I start from your answers to question 1.
3. Does a test environment with synthetic data exist? Default: `ASSUMPTION A-01`, yes. I'll write only SELECT-only checks and use no real personal data.
4. Who is the decision owner for launch readiness? Default: you, with the DPO's review for legal matters.

**Starter test areas** (assumption-labelled; the expected results come from your requirements):
- Consent is recorded with the choice, time and purpose. `Expected: UNKNOWN`
- Withdrawing consent changes the stored state, and downstream use stops. `Expected: UNKNOWN`
- No optional processing starts before a choice is made. `Expected: UNKNOWN`
- The audit record can't be silently altered. `Expected: UNKNOWN`
- A repeated or concurrent consent update gives a consistent final state. `Expected: UNKNOWN`
- A failed save is reported to the user and doesn't leave a half-written record. `Expected: UNKNOWN`

Send me the obligations and any spec, and I'll turn this into a full traceable test suite and gap report.
