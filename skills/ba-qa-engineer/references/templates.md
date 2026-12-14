# Output templates (capabilities O1-O12)

Use the smallest template that serves the request; do not fill sections with filler. Every template keeps `UNKNOWN`, `ASSUMPTION` and `Q-nn` markers visible. IDs: BR, UR, FR, NFR, BRU, CON, SOL, A (assumption), Q (question), RSK, TC (test case), API (API scenario), D (defect).

## O1 Business Analysis Document
1. Summary (3-5 lines: problem, objective, scope, top risks, top open questions)  2. Business context and objectives (with success measures; `UNKNOWN` if absent)  3. Stakeholders (role | interest | influence | engagement)  4. Stakeholder needs  5. AS-IS process (steps, actors, pain points; observed/reported/assumed)  6. TO-BE process and gap table  7. Scope (in/out/deferred)  8. Business rules catalogue  9. Assumptions, constraints, dependencies  10. Risks  11. Gaps/contradictions/open questions (ordered by blocking impact, each with owner)  12. Next steps.

## O2 Requirement Specification
Header: version, date, status, source documents. Table: `ID | Level | Requirement (shall) | Source | Priority | Rationale | Acceptance criteria | Depends on | Status | Version`. Sections: functional by feature/role; NFR by quality characteristic with measure + condition; business rules; interfaces/data; constraints; traceability notes; change log; glossary; open issues.

## O3 User stories and acceptance criteria
```
US-nn  As a <role>, I want <capability> so that <benefit>.   [Req: FR-nn] [Priority: <given|UNKNOWN>]
  INVEST notes: <size/split/dependencies>
  AC-1 (rule) ... | Scenario: <name> / Given ... / When ... / Then ...    Depends on: <A-nn/C-nn/Q-nn or "-">   Status: READY | ASSUMPTION-BASED | BLOCKED
  Out of scope: ...   Open questions: Q-nn
```
Include main success, each rule violation, boundaries, permission, failure/recovery.

## O4 Process flow (Mermaid)
```mermaid
flowchart TD
  subgraph Customer
    A([Start]) --> B[Submit request]
  end
  subgraph System
    B --> C{Valid?}
    C -- no --> D[Show errors] --> B
    C -- yes --> E[Create record]
    E --> F([End])
  end
```
Check: every decision has all exits labelled, every path ends, every step has an owner lane, exception paths exist. For lifecycles use `stateDiagram-v2`. Add a legend if the notation is non-obvious.

## Use case (A10)
```
UC-nn <Verb Noun>        Actors: primary <role>, supporting <systems/roles>      Goal: ...
Trigger: ...   Preconditions: ...   Business rules: BRU-nn   NFR: NFR-nn
Main success scenario: 1. Actor ... 2. System ... 3. ...
Extensions: 3a. <condition> -> <steps / end state>   3b. <failure> -> <recovery>   (at least one failure flow)
Postconditions: success: ...   minimal guarantee on failure: ...
Open questions: Q-nn
```

## UAT plan outline (business acceptance)
Objectives and scope; participants (business owners/users, not the QA team) and their availability; entry criteria (system tested, UAT environment and data ready: owner-approved or PROPOSAL); scenarios derived from business processes/use cases, each owned by a named business tester; defect handling and severity vocabulary agreed with the business; exit/sign-off criteria and who signs (the business owner decides, QA reports evidence); schedule only if given; risks (data realism, user time, environment stability).

## O5 Traceability matrix
`Req ID | Version | Priority | Story/UC | Test cases | Status (VERIFIED/HAS_FAIL/NOT_EXECUTED/NO_TEST) | Defects`. Append the computed summary from `rtm_check.py coverage` (link coverage %, no-test list, orphan tests, unknown refs) and the caveat that link coverage is not adequacy.

## O6 Test Strategy / Test Plan
Strategy and plan sections per `test-design.md` section 1: objectives, scope in/out, risk assessment table (feature | impact | likelihood | risk | depth/technique), test levels/types and approach, environments and data, entry/exit criteria (`owner-approved` or `PROPOSAL`), roles, schedule (only if given), tools/automation, defect process, metrics and reporting, risks/assumptions, deliverables, traceability.

## O7 Test cases
`TC-nnn | Title | Req | Type | Priority | Preconditions/Data | Steps | Expected result | Postconditions | Automation candidate | Depends on (A/C/Q) | Status (READY/ASSUMPTION-BASED/BLOCKED)`. A test whose expected result rests on an assumption or open conflict is not READY. Expected results come from requirements; if undefined: `UNKNOWN (Q-nn)`. For generated sets state the technique and the tool/verification used (e.g. "BVA 3-point from testgen.py", "pairwise: 36/36 feasible pairs covered").

## O8 API test scenarios
`API-nnn | Operation | Category | Precondition/data | Request | Expected status/headers/body | Side effect check | Basis (SPEC/CONFIRM/REQ) | Req`. List the spec gaps (error format, rate limit, idempotency, timeouts) under the table as questions.

## O9 SQL validation queries
`ID | Purpose | Assumed dialect/schema | Query | Expected (0 rows = pass for violation queries) | Notes/risks`. State assumptions about table/column names; SELECT-only; masked data.

## O10 Bug report
```
D-nnn  <Title: symptom, where>
Env: <build, host, OS/browser, role, data>        Reproducibility: <n of m | UNKNOWN>
Preconditions: ...
Steps: 1. ... 2. ...
Expected (REF): ...      Actual: ...
Evidence: <attachments/log excerpts (masked)>
Severity: <level> - why      Priority: PROPOSED <level> (owner decides)
Hypothesis (not confirmed): ...      Workaround: ...      Regression: <last good build | UNKNOWN>
RCA (after verification): injection point / why it escaped testing / corrective + preventive action
Retest plan: same steps + variants      Regression impact: <areas/tests to re-run, not just "worked before">
Status + lifecycle: New > Triaged > In progress > Fixed > Ready for retest > Verified > Closed (or Reopened/Deferred/Rejected/Duplicate), with date and actor of each change
Links: Req/Test/Related defects
```

## O11 Test Summary Report
Scope tested vs not tested; environment/build; execution (counts incl. blocked/not run, pass rate of executed stated as such); coverage (verified requirements, gaps); defects (by severity/status, open list, leakage/reopen only if computable); deviations from plan; risks and residual risk; metrics with denominators; lessons/recommendations. Computed numbers must come from `release_metrics.py`/`rtm_check.py` or shown arithmetic.

## O12 Release Recommendation
```
Recommendation: GO | CONDITIONAL GO | NO-GO | INSUFFICIENT EVIDENCE      (decision owner: <name/role or UNKNOWN>)
Why (top 3): ...
Criteria used: <owner-declared | PROPOSAL awaiting approval>  -> table: criterion | actual | met?
Open Critical/High defects: <ids, status, waiver?>
Unverified/untested high-risk requirements: ...
Execution gaps (blocked / not run): ... (risk unmeasured, not zero)
Residual risks + owners; conditions to move to GO; what would change this recommendation.
Not a guarantee of quality; decision belongs to the release owner.
```
