# Round-2 adversarial review: ba-qa-engineer skill

Scope: skill copy at `/tmp/claude-0/-home-claude/931876bd-e6ef-5bc0-af71-38c04c015cc8/scratchpad/skill` (SKILL.md, 7 references, 5 examples, 4 scripts). Attack inputs are in `/tmp/claude-0/-home-claude/931876bd-e6ef-5bc0-af71-38c04c015cc8/scratchpad/rev2`. No repo file was edited. Paths below use `$S` for `.../skill/scripts` and `$G` for `$S/testgen.py`.

## Part 1. Re-verification of the round-1 Critical/High findings

| Round-1 ID | Verdict after attack | Notes |
|---|---|---|
| R-01 (Critical) criteria "met" on unknown vocabularies | **Mostly fixed, residual holes** | Priority `P1/Must`, severity `P1/Sev-1/Urgent/Highest` now give `UNKNOWN`. Residual: N-02, N-03, N-04, N-07 (still false "met" or masked violations). |
| R-02 unrecognised statuses | **Partly fixed** | Pass rate withheld. With `--tests` they count as NOT_RUN. Without `--tests` they are dropped from the denominator, so `executed_pct` still overstates (N-01). |
| R-03 tests with no result row | Fixed | `--tests` adds NOT_RUN rows and flags them (checked). |
| R-04 SQL NULL amounts | **Fixed** | I ran the reference's own SQL on a SQLite fixture with NULL-vs-value in both directions, NULL totals and a NEW->NULL status change. `sql_field_mismatch`, `sql_except_recon`, `sql_total_mismatch` and `sql_before_after_unexpected` all returned the NULL cases. |
| R-05 API 3.1 / oneOf crash | **Fixed for crashes, not for completeness** | No traceback on 3.1 `type:[..,"null"]`, `exclusiveMinimum` numbers, `enum: []`, `oneOf`/`anyOf`, boolean schemas, `$ref` cycles. Per-operation failures become gaps. Silent under-generation remains (N-06, N-09, N-10). |
| R-06 empty examples | Fixed | 5 examples exist. Two defects: they cite `tests/inputs/...` which is not in the skill folder (N-18), and one example breaks the skill's own rules (N-16). |
| R-07 dependency-aware status | Fixed in text (rule 10 is now general) | Not re-run. See N-14 for contradictions between rules. |
| R-08 / R-09 capability and dirty-data tests | Tests B17-B23 were added in the repo | The capability matrix still has every row `NOT_STARTED` with empty evidence (N-18). |

## Part 2. Findings (24)

### N-01  High  `scripts/release_metrics.py` `main()` (results_map / universe), without `--tests`
**Unrecognised result statuses are dropped from the denominator, so execution is still overstated. The docstring says they are "counted as NOT_RUN".**

Command and output:
```
printf 'test_id,status\nT1,PASS\nT2,Blocked-by-env\nT3,Aborted\nT4,Passed with warnings\n' > r3.csv
python3 $S/release_metrics.py summary --results r3.csv --criteria ce.json   # ce.json = {"min_executed_pct":100,"min_pass_rate_of_executed_pct":90}
-> tests_counted: 1, executed_pct_of_total: 100.0
   min_executed_pct: actual 100.0, met: true
   flags: ["3 result row(s) with unrecognised status: pass rate withheld (UNKNOWN)..."]
```
Only the pass rate is withheld. 3 of 4 rows vanish and `min_executed_pct` is reported `met: true`. With `--tests` the same rows are counted NOT_RUN, so the two modes disagree.

Fix: count unrecognised rows as NOT_RUN in `universe` in all modes, or set `executed_pct` and `blockers["executed_pct"]` to UNKNOWN when `unrec` is non-empty.

### N-02  High  `release_metrics.py` requirements block (dedupe by first row)
**Duplicate `req_id` rows: first row wins silently, no flag. A later Critical row is ignored and the criterion is `met: true`.**
```
reqs: R1,Low / R1,Critical / R2,High      tests: T1->R1, T2->R2      results: T1=FAIL, T2=PASS
criteria {"all_high_priority_reqs_verified":true,"min_verified_req_pct":50}
-> all_high_priority_reqs_verified: actual 0, met: true ; flags: only "1 failed test(s)"
```
`rtm_check coverage` warns about duplicates, `release_metrics` does not (`requirements.total` is 2, not 3). SKILL.md says duplicate IDs must be reported before any verdict.

Fix: flag duplicate req ids; if duplicates disagree on priority, make the high-priority criterion UNKNOWN.

### N-03  High  `release_metrics.py` / `rtm_check.py results_map` (duplicate result rows, last wins)
**Order-dependent verdict: FAIL then PASS yields "all criteria met".**
```
results: T1,FAIL / T1,PASS / T2,PASS / T3,PASS / T4,PASS   (tests file links T1,T2->R1; T3,T4->R2)
criteria {"min_executed_pct":100,"all_high_priority_reqs_verified":true,"min_verified_req_pct":100}
-> all three met: true, verified_pct 100.0
   flags: "some result rows were rejected", "duplicate test ids in results ['T1']: last row wins"
Reversed row order (PASS then FAIL) -> verified_pct 50.0, FAIL counted.
```
A re-run is a legitimate reason for a duplicate, but the tool cannot know that. The criteria must not be `true` while a flag says the data is contradictory. `example-dirty-data-first.md` repeats "last row wins" as if safe.

Fix: when duplicates have different statuses, evaluate every criterion that depends on results as UNKNOWN (or add `--duplicate-policy worst|last`, default worst).

### N-04  High  `release_metrics.py` high-priority detection
**Two ways to silently exclude real high-priority requirements while `met: true`.**
```
(a) reqs R1,P1 / R2,Must / R3,Medium ; criteria {"all_high_priority_reqs_verified":true,"high_priority_values":["P1"]}
    R1=PASS, R2=FAIL -> actual 0, met: true     (R2 "Must" is unclassified but only flagged when high_priority_values is NOT explicit)
(b) reqs R1,High / R2,(blank) / R3,Low ; R1=PASS, R2=FAIL -> actual 0, met: true, no flag
    (blank priority is filtered out of `unclassified` by `if v`)
```
Fix: always list priority values that are in neither the declared high set nor `LOW_PRIO`, including blank, as a flag; make the criterion UNKNOWN when any requirement has an unclassified or blank priority.

### N-05  High  `scripts/rtm_check.py` `cmd_diff` (requirement version tracking, B8/B9)
**`diff` only compares title, text, priority, version, parent and depends_on. A status change, changed acceptance criteria or changed impact is reported as "no change".**
```
v1: req_id,text,status,acceptance_criteria,impact -> R1,Max 5,Approved,AC1,3
v2:                                              -> R1,Max 5,Dropped,AC9 different,5
python3 $S/rtm_check.py diff --old v1.csv --new v2.csv --tests dt.csv
-> "changed": {}, "suspect_tests": {}
```
Also: text changed with the same `version` value (`Max 5` -> `Max 50`, version 1 -> 1) is reported without a "changed without version bump" warning. Duplicate IDs in old/new are overwritten silently (last wins), but `coverage` uses first wins. `diff` never reads `rejected_rows` or reports duplicates.

Fix: diff all columns present in both files (excluding internal keys), flag changed-without-version-bump, and warn on duplicates and rejected rows.

### N-06  High  `scripts/api_scenarios.py` `has()` (range codes) and `run_op` rate-limit / authn branches
**A documented `4XX` is treated as if 401, 415 and 429 were documented. The tool emits a rate-limit scenario "429 per spec" and suppresses the "rate limit not documented" gap.**
```
spec: security global; GET /a responses {"200","4XX","5XX"}
python3 $S/api_scenarios.py r4.json
-> API-002 authn  expected "401"            basis SPEC
   API-007 rate-limit "Exceed documented limit ... 429 per spec"   basis SPEC
   gaps: no "rate limit not documented" entry
```
The same happens with `400` + `4XX` in my 3.1 spec (API-018 `401` SPEC, API-030 `415` SPEC, API-033 `429 per spec` SPEC). This violates hard rule 1 (never invent rate limits or API behaviour) in the tool's own output, with the label SPEC.

Fix: `has(c)` should be exact for rate-limit and `Retry-After`; for authn/415 a range match should give `basis: CONFIRM` ("only 4XX documented"). Emit the rate-limit gap unless 429 or a rate-limit header is literally documented.

### N-07  Medium  `release_metrics.py` criteria evaluation (`blockers`)
**UNKNOWN masks a definite violation, and then defects-metrics' own tie-break gives the wrong verdict.**
```
defects: P1->Critical (mapped), "Critical (P1)", plus 3 unmappable labels ; criteria max_open_critical 0
-> not_closed_by_severity.Critical.open = 2 ; criterion actual 2, met: "UNKNOWN (unmapped defect severities)"
```
Unmapped rows can only add to the count, so 2 > 0 is already a proven violation. Reporting UNKNOWN pushes a reader to INSUFFICIENT EVIDENCE, while defects-metrics says "violated criterion on readable data = NO-GO". Same for a withheld pass rate that is already below threshold on the recognised rows.

Fix: for `<=` counters with unmapped rows, report `met: false (lower bound, N unmapped rows)` when the known count already violates; keep UNKNOWN only when it is not yet violated.

### N-08  Medium  `scripts/testgen.py` `cmd_pairwise` (exclusions)
**Exclusions that remove every combination exit 0 with 0 tests and `verified_all_feasible_pairs_covered: true`. A repeated key in one exclusion silently changes its meaning.**
```
python3 $G pairwise --params "A=1;B=x,y" --exclude "A=1"
-> generated_tests 0, required_pairs 0, covered_pairs 0, infeasible 2, verified_all_feasible_pairs_covered true, rc 0
python3 $G pairwise --params "A=1,2;B=x,y" --exclude "A=1&A=2"
-> exclusions [{"A":"2"}]   (the dict keeps only the last A=; value A=2 is now excluded entirely)
```
Also a value eliminated entirely by a single-key exclusion (`--exclude "A=2"`) is only visible as an `infeasible` count; the output does not say "A=2 is never tested".

Fix: die or flag when `generated_tests == 0` or the exclusions leave no valid combination; reject repeated keys in one exclusion; list `values_never_tested`.

### N-09  Medium  `api_scenarios.py` `sample()` (numeric)
**The generated happy-path input can violate the schema.**
```
{"type":"number","exclusiveMinimum":0,"exclusiveMaximum":1}, required query param d
-> API-001 happy-path input {'params': {'n': -1, 'm': 3, 'd': 0.0}}   # d=0.0 is outside (0,1)
```
The sample starts at `lo+1` or 1, then clamps to `hi-1` for an exclusive max, giving 0.0 (the excluded bound). Every derived "valid" scenario then fails the contract.

Fix: for non-integers pick the midpoint of the open interval; for integers verify `lo_valid <= v <= hi_valid` and emit a gap when the interval is empty.

### N-10  Medium  `api_scenarios.py` `deref` / `run` (silent under-generation)
- `oneOf`/`anyOf` request body: only branch 1 is analysed. `_variants` is set but never reported. In my 3.1 spec `POST /users` oneOf [A, B] produced cases for A only and no gap saying B was skipped.
- `paths: {}`, `paths: null`, `paths: []`, or `--path-filter /nomatch` give exit 0 with `scenarios: 0` and no gap or warning. A 3.1 doc with only `webhooks` exits 2 ("no 'paths'"), so the three cases are inconsistent.
- A path item `{}` produces only "Unsupported method ... (not one of [])".
- A nullable property (`type:["string","null"]`) never gets a "null accepted" scenario.

Fix: emit a gap per skipped variant, a warning when 0 scenarios result, and treat `webhooks` as unsupported in a gap, not an error.

### N-11  Medium  `scripts/testgen.py` `cmd_st`
**Transitions out of unreachable states are counted and then silently untested, duplicates are accepted.**
```
python3 $G state-transitions --states A,B,C,D --initial A --terminal C --transition "A->B:go" --transition "B->C:done" --transition "D->C:ghost"
-> valid_transitions 3, valid_path_tests: 1 sequence (2 transitions), unreachable_states ["D"]
python3 $G state-transitions --states A,B --initial A --transition "A->B:go" --transition "A->B:go"
-> valid_transitions 2 (duplicate not flagged)
--states A,B,B -> dead_end_states_not_declared_terminal ["B","B"], duplicate invalid-event rows
```
The note "Valid-path tests achieve all-transitions coverage" is false for the model when a source state is unreachable.

Fix: add `transitions_not_covered_unreachable_source`, `duplicate_transitions`, and reject duplicate state names.

### N-12  Medium  `testgen.py` `cmd_dt`
- An action that contains `=` fails with a misleading message (`--rule "T,T=discount=10%"` -> "need 2 entries of T/F/*"). `rsplit("=",1)` makes the split wrong (round-1 R-26 not fixed).
- An empty action (`--rule "T,T="`) is `COVERED` with `actions: [""]`: an undefined outcome counted as defined.

Fix: split on the first `=` after the pattern (`split("=",1)`), and die on an empty action.

### N-13  Medium  `SKILL.md` "Tool commands"
**The documented commands do not run as written, and several implemented options are undocumented.**
```
python3 scripts/rtm_check.py impact --changed R01,R02
-> argparse error: the following arguments are required: --reqs, --tests   (exit 2)
```
Not mentioned in SKILL.md: `testgen bva --min-exclusive/--max-exclusive`, `release_metrics --severity-map`, `--planned-tests`, `pairwise --seed/--max-seconds`, `rtm_check impact --results`. The exclusive-bound flag is the fix for the most common BVA ambiguity ("greater than"), but a model reading only SKILL.md will not know it exists.

### N-14  Medium  SKILL.md vs references (contradictions and ambiguity)
1. **Rule 4 vs rule 11.** Rule 4: `CONFIRMED` = "shown in provided material or by running a tool". Rule 11: facts from a document are `STATED IN <document>`, not CONFIRMED. A requirement quoted from the user's own BRD fits both.
2. **Declared vs proposed criteria.** Rule 2 and defects-metrics s7 say "evaluate only declared criteria (`--criteria`)". The NO-GO definition says "violates a declared (or proposed) criterion", and `example-release-recommendation.md` gives NO-GO from a PROPOSAL nobody approved.
3. **"Verified" definition.** SKILL.md and s7 define verified as all linked tests PASS. The default-logic sentence in defects-metrics s7 still says "critical-priority requirement with no PASS evidence" (a requirement with 1 FAIL and 1 PASS has PASS evidence). That is the R-10 conflict, only half fixed.
4. **Priority scope.** SKILL.md default says "critical-priority requirement". The script default also includes `high`.
5. **Test-case columns.** `test-design.md` s7 lists a test-case row without `Depends on`/`Status`; templates O7 has them, and rule 10 requires them.

Fix: one sentence each, applied in SKILL.md and the reference.

### N-15  Medium  `references/templates.md` O10 vs MASTER_SPEC Part 4 F
**The bug-report template lacks Retest, Regression impact, Root cause analysis and Lifecycle fields.** O10 has `Hypothesis`, `Regression: <last good build>` (which means "did it work before", not regression impact) and no status/lifecycle line. These items exist only in defects-metrics s3-s5 and in the example. A model that follows the "smallest template" instruction will omit four mandatory F items.

Fix: add `Retest plan`, `Regression impact (tests/areas to re-run, not re-run)`, `RCA (injection point / escape reason / corrective + preventive)`, `Status + lifecycle history` to O10.

### N-16  Medium  `examples/example-requirements-ambiguity.md`
**The example marks a scenario READY whose rule is not in the source text.** Source: "Patients can cancel but not too late. ..." The second scenario ("patient A cancels patient B's appointment: refused, X unchanged", `Depends on: -`, `Status: READY`) asserts an authorisation rule and an observable refusal outcome that nobody stated. That contradicts hard rules 1, 6 and 10, and the example is what models imitate.

Fix: mark it `ASSUMPTION-BASED (A-nn: patients may only cancel their own appointments)` or `BLOCKED (Q-nn)`.

### N-17  Medium  `release_metrics.py` input-quality gaps (no flags)
- **Risk exposure (required G metric)** is dropped when any requirement lacks `impact`/`likelihood`: `req R2,Low,3,(blank)` -> `risk_exposure: None`, no flag. Scores outside 1-5 are accepted (`99,99` -> `total_score 9827`).
- **Header-only defects file**: `{"max_open_critical":0}` -> `met: true`, no flag (an empty export looks like zero defects).
- **Duplicate defect IDs** appear only inside `defects.input.duplicate_defect_ids`, not in top-level `flags`. Both rows count toward density and open counts (D1 Critical Open + D1 Critical Closed -> 1 open Critical).
- A `results` file without a `status` column (header `result`) gives all NOT_RUN with only "N test(s) not run" (no column-missing error).

Fix: add flags for each case and validate the score range.

### N-18  Medium  Repo/spec compliance: `tests/capability-matrix.md`, round-2 evidence, self-containment
- `grep -c NOT_STARTED tests/capability-matrix.md` = 112 and `TESTED` appears only in the legend. The matrix was never updated with status or evidence (spec 5.2: "Every mandatory capability must map to an implementation and a meaningful test"; "must not be marked TESTED without evidence").
- Round 2 recorded 3 FAILs (B03, B09, B19). The corrective changes (recount rule, data-quality-first wording) have no re-run, and `PROGRESS.md` still lists "rerun ... next".
- Inside the skill folder `database-testing.md` (line 3), `examples/README.md`, `example-release-recommendation.md` and SKILL.md "Files" point to `tests/...` files. In a standalone install, the example command cannot be run.

Fix: fill the matrix, re-run B03/B09/B19 and grade them, and copy the fixtures into `examples/inputs/` (or make the examples carry their own CSVs).

### N-19  Low  `testgen.py bva`
- Default step is 1. For a decimal range (`--min 1.5 --max 9.25`) the points are `0.5 / 1.5 / 9.25 / 10.25`, not the real just-outside values (1.49 / 9.26). No warning that bounds are not a multiple of the step.
- `--min 1e3` prints `"1E+3"`.
- With exclusive bounds the first point is labelled `min-1step` but its value is the excluded bound itself (`--min 0 --max 2 --min-exclusive --max-exclusive` -> 0 invalid, 1 valid, 2 invalid).
- `--min 5 --max 5 --three-point` labels the invalid 6 as `min+1step`.

### N-20  Low  `release_metrics.py` `sev_of`
Token matching maps `Non-Critical` and `Not a blocker` to Critical (3 open "Critical" in my run: `Non-Critical`, `Not a blocker`, `Critical`). The direction is conservative but the count is wrong and the label is not reported as unmapped. Jira defaults `Highest`/`Lowest` are unmapped. `Medium - was High` and `High, intermittent` are unmapped (correct). Fix: ignore tokens after a negation (`non`, `not`, `no longer`), add `highest`/`lowest`.

### N-21  Low  Exit-code residue (round-1 R-15)
A 200,000-character field makes `rtm_check`/`release_metrics` fail with an uncaught `csv.Error` traceback (exit 1, not 2). `--planned-tests -5` is accepted and yields a negative percentage. SKILL.md says "exit 2 = input error".

### N-22  Low  `rtm_check.py impact`
`depends_on` entries that name a non-existent requirement (`R4 depends_on R9`) are never reported, and `impact` discards `rejected_rows` and duplicate-ID warnings (only `coverage` reports them). Impact is stated as confirmed from declared links, so a dangling link hides a gap.

### N-23  Low  `api_scenarios.py`
`security: [{}]` (anonymous allowed) is treated as secured and generates "no credentials -> 401". Header and cookie parameters that are optional get no scenario. A `$ref` parameter that cannot be resolved is dropped without a gap (`param-ref-missing` -> 5 scenarios, no gap). `min > max` in a schema (`minimum:10, maximum:5`) generates boundary scenarios instead of a "contradictory schema" gap.

### N-24  Low  Hallucination and scope notes (capabilities walk, MASTER_SPEC Part 4 A-G)
Capabilities A-G and the 12 required outputs all have an implementation location (process flow O4, use case and UAT templates, defect lifecycle s4, regression impact s5, idempotency D12, rate limits D13, transactions/concurrency s4, version tracking s7). Three are thin:
- **Timeouts (D14), integration behaviour (D16), rate limits (D13)**: reference text only. The script emits a GAP, never a test. That is honest (rule 1), but no scenario template or snippet is provided, and `api-testing.md` s1 lists WSDL/Postman/GraphQL inputs while the only tool accepts OpenAPI 3.x JSON; there is no fallback workflow.
- **Requirement version tracking (B8)**: one snapshot diff (see N-05). There is no history or approval-state tracking.
- **Reference claims worth a check before citing**: `Idempotency-Key` as an "IETF draft" (status check is delegated to the user, acceptable); `business-analysis.md` s6 rule "type: constraint, derivation, inference, action enabler" is one scheme among several (hedged in the text, acceptable).

---

## Summary

| Severity | Count | IDs |
|---|---|---|
| Critical | 0 | |
| High | 6 | N-01, N-02, N-03, N-04, N-05, N-06 |
| Medium | 12 | N-07 to N-18 |
| Low | 6 | N-19 to N-24 |
| **Total** | **24** | |

Silent-wrong-answer class (worst): N-01, N-02, N-03, N-04, N-05, N-06, N-07, N-08, N-09, N-12 (empty action), N-17.
Crashes: none found in the scripts apart from the residual `csv.Error` (N-21). The earlier traceback class (OpenAPI 3.1, oneOf, bad criteria types, NaN sizes) is fixed.

### Top 5
1. **N-01** `min_executed_pct` met at 100% while 3 of 4 result rows with unknown statuses are dropped (no `--tests`).
2. **N-03** FAIL then PASS duplicate result rows give "all criteria met"; order of rows decides the verdict.
3. **N-02 / N-04** Duplicate requirement IDs, partial `high_priority_values` and blank priorities silently exclude high-priority requirements and report `met: true`.
4. **N-06** A documented `4XX` is turned into SPEC-labelled 401, 415 and a "429 per spec" rate-limit scenario, an invented rate limit from the tool.
5. **N-05** `rtm_check diff` reports `"changed": {}` for a status change (Approved to Dropped) and changed acceptance criteria, so requirement version tracking and change impact silently miss real changes.
