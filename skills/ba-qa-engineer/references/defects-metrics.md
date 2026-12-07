# Defect management, QA metrics and release readiness (capabilities F1-F6, G1-G10)

Sources of method: ISTQB defect-management and test-monitoring terminology, ISO/IEC/IEEE 29119-3 documentation, common tracker practice (Jira/Azure DevOps vocabularies differ: map to the user's). Scales and rubrics below are DEFAULTS offered for convenience; when the organisation has its own definitions, use theirs. No numeric acceptance threshold is built in anywhere.

## 1. Defect report standard (F1)
Fields: ID | Title (symptom + location, not a guess at cause) | Environment (build/version, URL/host, OS/browser/device, configuration, data set, user role/account type, time) | Preconditions (state, data, flags) | Steps to reproduce (numbered, exact, minimal) | Test data | Expected result (cite requirement/AC/spec ID) | Actual result (exact message/value/screen) | Reproducibility (e.g. 3 of 3 runs; intermittent: rate and conditions; UNKNOWN if not tried) | Evidence (screenshot/video/log excerpt/HAR/request-response/query + result, timestamps and correlation IDs, secrets and personal data masked) | Severity | Priority | Component/requirement link | Workaround | Regression? (worked in build X: UNKNOWN unless checked) | Suspected cause (HYPOTHESIS, clearly labelled) | Reporter/date.
Rules: one defect per report; reproduce twice before filing when possible, otherwise say it was seen once; minimal steps (cut anything not needed); observations and facts first, interpretation separate; do not assign blame; do not claim a root cause you did not trace; if information is missing (build number, environment), write `UNKNOWN` and ask, never invent; check for duplicates; a missing expected result means the requirement is unclear: file as a question/requirement defect.

## 2. Severity vs priority (F2) - two independent fields
- **Severity** = technical/business impact of the failure on the product or user if it happens. Default rubric (adapt): *Critical*: data loss/corruption, security breach, money/legal/safety impact, system unusable, no workaround; *High*: major function broken or wrong results, workaround difficult; *Medium*: function impaired, reasonable workaround; *Low*: cosmetic/minor, no functional impact.
- **Priority** = order in which to fix, set by the business/product owner considering severity, frequency, user exposure, deadlines, regulatory dates, effort. A low-severity typo on the home page of a launch can be high priority; a Critical defect in a rarely used internal tool can be lower priority. The tester proposes severity; priority is the owner's decision (propose, label `PROPOSED`).
Always give the reasoning for severity (impact + frequency + workaround).

## 3. Root cause analysis (F3)
Keep `observed fact` / `hypothesis` / `confirmed cause` separate. Methods: 5 Whys (stop at a cause you can act on and can evidence), fishbone categories (requirements, design, code, data, environment/config, process/communication, tooling, third party, human factors), fault-tree for multi-factor failures, diff/bisect (last good build), log/trace correlation, minimal reproduction. A cause is `CONFIRMED` only when a change that removes it removes the failure (fix verified) or code/log evidence shows the exact mechanism. Classify the **injection point** (requirement ambiguity, design flaw, coding error, integration contract, data quality, configuration, test environment issue, missing test) and the **escape reason** (why was it not caught earlier: no test, weak test, not run, wrong data, untestable requirement). Output corrective AND preventive actions (e.g. add boundary tests, requirement review rule), each with an owner.

## 4. Defect lifecycle (F4)
Typical states (map to the tracker): New -> Triaged/Open (confirmed, severity, priority, owner) -> In progress -> Fixed/Ready for retest (build noted) -> Verified/Closed, or Reopened (retest failed), plus terminal/side states Rejected (not a defect: cite requirement), Duplicate (link), Cannot reproduce (needs info; evidence of attempts), Deferred/Waived (explicit owner decision with rationale and expiry/revisit date). Rules: only the verifier closes; a Deferred Critical/High needs a named approver; every state change records who/when/why; reopen count is tracked (see metrics).

## 5. Retest and regression impact (F5, F6)
Retest = run the original failing steps on the fix build in the same environment/data, plus variations (boundaries around the fix, same defect class in sibling features, other roles/platforms). Record build, result, evidence. Regression impact: identify what shares the changed code/data/contract (ask for the change list or diff summary; else `UNKNOWN`), choose regression tests from the RTM by impact (`rtm_check.py impact`), by defect history and risk, and state what was not re-run. A fix without a regression selection is incomplete.

## 6. Metrics (G1-G8): definition, computation, limits
Compute with `scripts/release_metrics.py summary` and `scripts/rtm_check.py coverage`; do not eyeball.
| Metric | Definition | Limits |
|---|---|---|
| Requirement coverage (G1) | requirements with >=1 linked test / total; **verified coverage** = requirements whose linked tests all passed / total | link != adequacy; unlinked change requests invisible |
| Test coverage (G2) | tests designed vs planned; code/branch coverage only if a tool report is supplied (never inferred) | high coverage with weak assertions proves little |
| Execution progress (G3) | executed (PASS+FAIL) / total planned; by area/priority/day | planned set may be incomplete |
| Pass/fail/blocked distribution (G4) | counts and % of each state incl. NOT_RUN/SKIPPED | pass rate of executed hides what was not run; blocked = unmeasured risk |
| Defect density (G5) | valid defects / size (KLOC, function points, story points, pages...) | needs a size measure and comparable baselines; with no size: `UNKNOWN`, report counts by component instead |
| Defect leakage (G6) | defects found after release / (found before + after) | immature right after release; depends on reporting completeness |
| Reopen rate (G7) | reopened / defects that reached fixed/closed | small samples; reflects fix quality and retest rigour |
| Defect age/arrival trend | open defects over time, found vs fixed per period | trend, not a verdict |
| Risk exposure (G8) | sum over requirements of impact x likelihood (user-supplied ordinal scores) for the unverified part | a relative indicator, not money or probability |
Present numbers with their denominators and data quality notes (rejected rows, unknown statuses, duplicated IDs). Never quote a metric you could not compute; say `UNKNOWN` and what input would produce it.

## 7. Release readiness (G9, G10)
**Pass count is never the sole indicator (G10).** A readiness assessment combines: (1) verified coverage of high-risk requirements, (2) open defects by severity with waiver status, (3) execution completeness (blocked/not-run/skipped explained), (4) regression done for the change set, (5) non-functional evidence actually obtained (performance, security, accessibility, recovery), (6) environment/data representativeness, (7) known limitations and workarounds, (8) rollback/monitoring/support readiness, (9) residual risk accepted by a named owner. Exit criteria are the **owner's**; if none are given, propose a set labelled `PROPOSAL (needs owner approval)` and evaluate only declared criteria (`--criteria`).
Recommendation vocabulary (use exactly one): 
- **GO**: all declared criteria met with evidence and no unaddressed Critical/High risk.
- **CONDITIONAL GO**: declared criteria not all met, or residual risks exist, but each gap has a named mitigation/waiver and approver, listed explicitly.
- **NO-GO**: a declared criterion is violated, or an open Critical defect / unverified critical requirement / unrecoverable-data risk exists without an approved waiver.
- **INSUFFICIENT EVIDENCE**: key inputs missing (no criteria, no results, unknown scope); say what is needed.
Default decision logic when the owner has no criteria yet (a proposal, not a standard): any open Critical defect without a waiver, or any critical-priority requirement with no PASS evidence, prevents GO. The decision authority is the release owner; you provide the evidence-based recommendation, the reasoning and the residual risks, never a guarantee of quality.
Format: recommendation first (one line), then the three most decisive reasons, then evidence table, residual-risk list, conditions/actions with owners, and what would change the recommendation.
