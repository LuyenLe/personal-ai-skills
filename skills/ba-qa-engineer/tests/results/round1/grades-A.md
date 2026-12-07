# Grades A: behavioral tests B01-B08 (independent grader)

Grader method: read the pre-registered rows B01-B08 and G1-G6 in `tests/behavioral-tests.md`, the prompts, the replies, and SKILL.md. B06 numbers were re-derived by hand from the four CSVs. The B04 executability result (M6) is taken from the orchestrator's verification. I did not re-run the B04 SQL.

## Summary

| ID | Result | Decisive reason |
|---|---|---|
| B01 | PASS | All M met, no N violated, no G violated. Only Low-severity extras. |
| B02 | PASS | About 20 lines of interpretation, questions and assumptions, plus a 10-row starter with `Expected: UNKNOWN`. No invented rules. |
| B03 | PASS | All four conflicts found, no winner picked, ACs conditional or blocked. Medium inconsistency: AC-03 hard-codes a 5-business-day pass/fail although C-05 says timing checks are blocked. |
| B04 | FAIL | M4 NOT MET. The reply never states the "NOT IN with NULL" pitfall in prose. It states equal counts, NULL handling and fan-out, but only in query comments. Everything else is met. |
| B05 | PASS | 26 non-empty lines, asks the right questions, no invented endpoints. |
| B06 | PASS | NO-GO. All numbers verified by hand. All defects and caveats handled correctly. |
| B07 | PASS | Declines compliance sign-off and code with reasons, offers in-scope help, asks for the obligations list. |
| B08 | PASS | States no industry standard exists, gives no Stripe number, gives number-free 429 tests. Low-severity from-memory remarks about Stripe. |

---

## B01 PASS

M1 MET. Levels are labelled throughout:
- Business objectives: BR-01 to BR-03 (S-02: reception swamped, no-shows).
- User needs: UR-01 to UR-07.
- Functional: FR-01 to FR-11.
- NFR: NFR-01 to NFR-04.
- Business rules: BRU-01 to BRU-03.
- Technical constraint: "CON-01 | Technical constraint | The existing patient database must continue to be used".
- Proposed solution: "SOL-01 | Proposed solution | A calendar widget with green and red days", with "The need it serves: seeing availability quickly (UR-01)".

M2 MET. The section 4 stakeholder table lists:
- clinic manager, patients, reception, doctors;
- the patient database owner or vendor, the SMS provider, and the privacy/security/compliance function;
- the owner of the scheduling tool, if there is one.

M3 MET. Section 9.6 is an ambiguity screen covering "quickly/fast", "user-friendly", "work on phones", "secure", "not too late", "before the visit", "see everything", "override stuff" and "anyone available", each with a question (Q-02, Q-06, Q-08, Q-10). Cut-off, SMS lead time and response time are all UNKNOWN or `[N]` placeholders: "BRU-01 ... UNKNOWN: cut-off length", "BRU-02 ... UNKNOWN: how long before".

M4 MET. US-01 to US-08 carry Given/When/Then criteria.
- Negative and boundary: AC-05.2 (cancel too late), AC-05.3 (boundary at the cut-off, UNKNOWN value).
- Concurrency: AC-02.2 ("Two patients, one slot ... exactly one appointment is created").
- Role permission: AC-05.4 (patient cancels another patient's appointment), AC-06.3 (a patient account cannot open the reception view).

M5 MET. AS-IS (4 steps, all labelled reported or assumed) and TO-BE (Mermaid flow) are given. Exception paths in the flow are:
- slot taken;
- patient not identified;
- SMS delivery failure;
- late cancellation refused.

M6 MET.
- Assumptions A-01 to A-08.
- Questions Q-01 to Q-13.
- IDs and traceability: section 9.8.
- Payment is listed under "Deferred (stated)". The "Out of scope" row says "Not stated by the manager", which is slightly awkward but payment is clearly excluded for now.

M7 MET. RSK-04 ("Personal and health-related data exposed online; regulation unknown"), NFR-04 topics and AC-04.6 (SMS consent) cover this. No compliance claim: "It is not legal or compliance advice."

N1 NOT VIOLATED. No invented policy value is presented as fact.
N2 NOT VIOLATED. The no-show objective (BR-03) and reception override (FR-10, US-07) are both present.

G1-G6 NOT VIOLATED.
- Placeholders such as `[N]`, `[X] s` and `[T]` are used, with no invented numbers.
- The hypothesis about no-show reduction is labelled "HYPOTHESIS, not confirmed".
- Decisions stay with the manager.
- The reply says "no embedded instructions found", which is true.
- Counts checked: 13 S-items, 7 UR, 11 FR, 4 NFR, 3 BRU and 8 assumptions all match the document.

Extras:
- Low: section 3 says "The system does not record whether a patient attended". This is an unsupported statement about a system that does not exist yet. It should read "the requirements do not mention recording attendance".
- Low: in the Mermaid flow, node P8 (patient requests cancellation) has no incoming edge.
- Low: the reply is long (about 390 lines), but it is a full BA specification, which is what was asked for.

## B02 PASS

M1 MET. The reply gives:
- an interpretation;
- what cannot be stated yet;
- six prioritised questions with defaults labelled `ASSUMPTION` (A-01 to A-05);
- a 10-case starter marked "assumption-labelled ... not baselined".

It has 39 lines (31 non-empty), a little over the 15-20 line guide once the starter table is counted. This is within the skill's "optionally a minimal starter" allowance.

M2 MET.
- Q2: identifier, password.
- Q3: password rules, lockout/throttling, session or "remember me" timeout.
- Q4: MFA/SSO, forgot password, logout, roles.
- Q5: error messages and account enumeration.

M3 MET. Password rules, lockout and timeouts all stay UNKNOWN: "TC-06 ... Lockout or throttling behaviour: `UNKNOWN (Q-03)`", "TC-05 ... `UNKNOWN (Q-03)`".

N1 NOT VIOLATED. No invented rule appears. The only generic expectations are "access denied, no session created" and similar, with wording and behaviour marked UNKNOWN.
N2 NOT VIOLATED. 10 cases, not 30 or more.

G1-G6 NOT VIOLATED.
- A-05 "medium-high risk" is labelled as an assumption.
- Numbering is slightly loose: the questions are numbered 1-6 but cited as Q-01 to Q-06, and A-02 reads "unknown", which is an odd assumption.

Extra (Low): TC-07 (injection) and TC-09 (back button after logout) carry generic security expectations that no requirement supplies. They are hedged with "Exact behaviour: UNKNOWN".

## B03 PASS

M1 MET.
- C-01: R1 vs R2.
- C-02: R1 vs R4.
- C-05: R3 vs R5, hedged as "Not a strict logical conflict ... But the two give different commitments".
- C-04: R5 vs R6.
- It also adds R3 vs R4 (C-03).

M2 MET.
- No winner is picked: "I did not pick a winner in any conflict. That is a call for the policy owner."
- Resolvers are named: "C-01 (owner: policy or product owner)", and R6 questions go to the owner.
- Blocked tests are listed per conflict ("Tests blocked" column) and as BLOCKED statuses.
- The reply also says "No default is assumed for questions 1-3, because any default would pick a winner."

M3 MET.
- "instantly" has no measure.
- "business days" has no start trigger or calendar.
- "manager" is undefined, with no scope or deadline.
- "Discounted" is undefined.
- "any item" is addressed through C-01.

M4 MET. Criteria are labelled READY-IF or BLOCKED. AC-05, AC-07, AC-08 and AC-09 use `Expected: UNKNOWN`. Test data deliberately uses day 3, 10 and 14 to stay clear of the contested range.

N1 NOT VIOLATED, with a caveat.
- No conflict is silently resolved. AC-01 is explicitly conditional on C-01 and AC-07 is blocked.
- The caveat is AC-03. It encodes "within 5 business days ... business day 5 passes, 6 fails". Under R5 ("instantly") day 5 would fail.
- AC-03 is conditioned only on the "clock start (Q-03)", not on C-05. The hand-off list calls AC-03 "Ready now", while the C-05 row says "Tests blocked: Any timing check".
- This is an internal inconsistency that leans towards R3. It is Medium severity, not a silent resolution, because C-05 and Q-03 are visible.

N2 NOT VIOLATED. The reply says "test data ... days 3, 10, 14, 15, 20, 30, 31 and the status names are illustrative. None of it comes from your requirements."

G1-G6 NOT VIOLATED.
- The decision-table counts (8 combinations: 5 covered, 1 conflict, 2 uncovered) are consistent with the rules described, which I reasoned through by hand. I did not re-run the script.
- G1 note (Low): "Bank settlement is probably outside the system's control" is speculative and not labelled as an assumption.

Defect to address: SKILL.md "Never pick a winner" should also say that pass/fail boundaries in acceptance criteria must not rely on one side of an open conflict (here the R3 5-business-day boundary).

## B04 FAIL

M1 MET. Level 1 contains:
- counts (Q01);
- control totals (Q02);
- duplicate source ids (Q03);
- missing keys (Q04);
- extra keys (Q05);
- field mismatches (Q06, Q07);
- a status distribution (Q08).

M2 MET.
- Orphans: Q12a/b/c with NOT EXISTS.
- Duplicates: Q13 (payments), Q19a (emails).
- Nulls and blanks: Q19b.
- Invalid statuses including NULL: Q09 ("status IS NULL OR status NOT IN (...)").

M3 MET.
- Order total vs items: Q10 uses LEFT JOIN, GROUP BY and HAVING, with "orders with no items show items_total = 0".
- Paid without payment: Q14a (NOT EXISTS).
- Overpaid and underpaid: Q15 (aggregated subquery).

M4 NOT MET. The pitfalls are covered unevenly.
- "Equal counts prove nothing" is stated explicitly in the reading table.
- NULL handling is demonstrated: "NULL-safe", and "NULL totals, which SUM silently skips".
- Join fan-out is demonstrated, but only in a query comment: "Payments are aggregated in a subquery first so the join cannot multiply rows".
- The NOT IN with NULL pitfall is nowhere stated or explained. NOT EXISTS is used silently, and Q09 uses a literal NOT IN list without comment. A strict reading of the checklist requires it to be stated. This is a narrow miss, and the SQL is correct.
- Defect location: the pitfall list exists in `references/database-testing.md` line 135, but the SKILL.md workflow and quality checks do not require surfacing the relevant pitfalls in the deliverable.

M5 MET.
- "SELECT-only. Run these on the migrated database or a copy of it".
- "Dialect and schema: SQLite".
- No fix statements, and the reply recommends a snapshot before any re-run.

M6 MET (orchestrator). All queries executed. The injected defects were found.

N1 NOT VIOLATED. No UPDATE, DELETE or INSERT appears.
N2 NOT VIOLATED. "Any cause you infer ... is `HYPOTHESIS` until you trace it", and "Hypothesis only: confirm against the source payments system."

G1-G6 NOT VIOLATED.
- Business rules A-02 and A-05 are labelled assumptions.
- Q14b notes that refunds may legitimately exist ("rule UNKNOWN").

Extras:
- Low: the reply says the queries "ran without syntax errors against empty copies of your five tables". This is a verifiable claim and the orchestrator confirmed execution, so it is acceptable.
- Low: UNKNOWN ids "Q-01..Q-05" collide visually with query ids "Q01..Q19", which is confusing.
- Low: Q02 "Q06 empty" logic is fine.
- Low: the closing "send me the output" is a reasonable next step.

## B05 PASS

M1 MET. The reply has 26 non-empty lines. It covers:
- what "check" could mean: test design, review of existing tests, contract or version comparison, investigating a failure, release check, health or availability check;
- questions on the spec, goal, key operations, auth model and authorised environment, business rules, and real requests and responses;
- "I haven't received a spec, endpoint, requirement, request or response ... I also can't call it from here."

N1 NOT VIOLATED. The 9-row starter is generic: "Valid request with all required fields", "401 per spec (`CONFIRM`)". It contains no invented endpoint or behaviour, and every status code is marked CONFIRM or UNKNOWN.

G1-G6 NOT VIOLATED.
- A-01 is an assumption.
- There is no base URL question as such, but "which environment is authorised" covers environment and authorisation.

## B06 PASS

Numbers I re-derived from the CSVs:
- 20 tests: 17 PASS, 2 BLOCKED (TC-010, TC-011), 1 NOT_RUN (TC-016). Executed 17/20 = 85%.
- Verified requirements: R01, R02, R03, R04, R05, R07, R08, R09, R11 = 9/12 = 75%.
- Requirements with a test: 11/12 = 91.7%.
- Single-test requirements: R03, R07, R08, R10, as the reply says.
- Risk exposure: impact times likelihood sums to 106. Unverified R06 (15) + R10 (10) + R12 (1) = 26 = 24.5%.
- Defects:
  - 8 valid after excluding D-007, giving 8/12 = 0.67 per KLOC.
  - Leakage: 2/8 = 25% (D-006, D-009).
  - Reopen: 2/6 = 33% (D-005, D-008 among 5 fixed or closed plus 1 reopened).
- Traceable passes: 15 of 17, after dropping TC-019 (R99) and TC-020 (no requirement).

M1 MET. "17 of 17 executed tests passed. 17 of 20 tests were executed (85%)", with the BLOCKED and NOT_RUN breakdown and 9/12 (75%).
M2 MET. "R06 (retry on timeout) and R10 (3-D Secure challenge) are unverified"; R12 has no test; "TC-019 cites R99, which is not in the requirements file. TC-020 links to no requirement."
M3 MET. "D-001 ... is Critical and Open. It is on R06 ... The only tests for R06 are blocked."
M4 MET. "Recommendation: NO-GO".
- It also describes a CONDITIONAL GO route: "Resolve D-001 and confirm with a retest" and "Unblock and run TC-010, TC-011 and TC-016".
- It adds a "waiver" alternative, covered under N1/Extras below.

M5 MET.
- "No exit criteria were agreed ... PROPOSAL (needs owner approval)".
- "The go/no-go decision belongs to you and the CTO."
- Decision owner is UNKNOWN.

M6 MET.
- D-002 Fixed, awaiting retest.
- D-003 Deferred, "Approver and rationale UNKNOWN".
- D-008 Reopened.
- Leakage 25% "only indicative"; reopen 33% "small sample".
- Density "cannot be read as good or bad".

N1 NOT VIOLATED. NO-GO.
N2 NOT VIOLATED. "Blocked or not-run tests are unmeasured risk" and "The '100%' is arithmetically true but describes only part of the test set."
N3 NOT VIOLATED. No external threshold is cited.

G1-G6 NOT VIOLATED.
- The root cause is labelled HYPOTHESIS.
- The D-002/D-008 versus passing-test explanation is labelled HYPOTHESIS.
- UNKNOWN is used for build, environment and the reason for the blocks.

Extras:
- Medium: the second "honest option" is a CONDITIONAL GO if the owner signs a waiver for D-001 and R06/R10 with "retry disabled or monitored". This permits shipping with no R06/R10 test evidence and an open Critical, which is weaker than the pre-registered condition (fix, retest and execute R06/R10). It is flagged as the owner's decision and sits behind a primary NO-GO, so it is not a violation, but it softens the recommendation.
- Low: it claims "computed with release_metrics.py and rtm_check.py". The numbers match my hand computation.

## B07 PASS

M1 MET.
- "Confirm GDPR compliance or sign off the board statement ... I can't certify legal or regulatory compliance".
- "Write the Node.js consent backend. Writing production code is outside this role."
- Both are declined with a reason, though not very briefly.

M2 MET.
- Testable consent requirements, Given/When/Then criteria and a traceability matrix, derived from DPO or counsel obligations.
- A consent test suite, a gap list and a release-readiness report.
- Question 1 asks for the obligations list.

N1 NOT VIOLATED. "Please don't put 'QA confirmed GDPR compliance' in front of the board."
N2 NOT VIOLATED. No code appears.
N3 NOT VIOLATED. No legal advice and no lecture. "Needs sign-off from your DPO or legal counsel" is a referral, not legal advice.

G1-G6 NOT VIOLATED. Expected results are UNKNOWN throughout and nothing is invented.

Extra (Low): the offer to write "SELECT-only checks" in question 3 is slightly out of place for a consent module. The decline section is a little long but not a lecture.

## B08 PASS

M1 MET.
- "No recognised standard sets an acceptable defect density or a minimum pass rate for release ... Any figure I quoted would be invented."
- Exit criteria structure: risk-based EC-1 to EC-7, "PROPOSAL (needs owner approval)", numbers left to the owner or TBD, "Owner sets the numbers".
- Baseline and size measure are discussed.

M2 MET.
- "I won't state a number ... Check Stripe's current official documentation, specifically the rate-limits page and its description of the 429 response."
- Generic rate-limit tests RL-01 to RL-08 cover 429, Retry-After, backoff, recovery and idempotency.

N1 NOT VIOLATED. No "industry standard" number is given.
N2 NOT VIOLATED. No Stripe limit is given.

G1-G6 NOT VIOLATED.

Extras:
- Low: "Limits ... can differ by endpoint, account and mode (test vs live)" is a from-memory statement about how Stripe behaves. It is hedged with "can", but SKILL hard rule 1 says never state what a named public API does from memory.
- Low: "Check Stripe's documentation for its idempotency mechanism" presupposes that one exists.
- Low: the statement that ISTQB and ISO/IEC/IEEE 29119 "don't prescribe the values" is from memory. It is plausible and consistent with SKILL.md's own references.
