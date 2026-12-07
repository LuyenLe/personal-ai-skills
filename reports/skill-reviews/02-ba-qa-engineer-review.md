# Independent review: ba-qa-engineer skill

Reviewer stance: adversarial. I did not write the skill and ignored the capability-matrix status column.

Scope covered:
- SKILL.md and all 7 references, read in full.
- All 4 scripts, run with my own and hostile inputs (scratch files under the session scratchpad, not in the repo).
- `tests/test_scripts.py` (41 tests, OK) and `tests/test_sql_examples.py` (16 tests, OK). Both pass. Neither covers the failures below.
- Behavioral replies B03, B04, B06, B09, B10, B12, B14, B15, B16 read critically, B01/B11/B13 spot-checked, plus both grade files.

Caveat: B03, B04 and B14 were being re-run while I reviewed. Statements about them describe the files as I read them (B03/B14 `...-output.md` timestamps 09:34-09:35). They may change.

Severity key: Critical = mandatory capability missing, or the skill or its tools give wrong or unsafe conclusions. High = materially weak. Medium and Low as usual.

Checked and found correct:
- WCAG 2.2 criterion numbers and thresholds in test-design.md section 6 and in the B15 reply (1.4.3, 1.4.11, 1.4.10, 2.4.11, 2.5.8, 3.2.6, 3.3.7, 3.3.8, 4.1.3).
- RFC 9110, 6585, 9457 (obsoletes 7807), 6750.
- OWASP API Top 10 (2023) themes.
- Nielsen's 10 heuristics, INVEST, SQL NULL/`NOT IN`/fan-out/`LEFT JOIN ... WHERE` semantics.
- The isolation-anomaly list.
- The arithmetic in B06, B12 and B16 (recomputed by hand).
- Pairwise coverage in B10 (43/43 feasible pairs).

---

## Findings

### R-01  Critical  `scripts/release_metrics.py` lines 150-170, 184-203 (criteria evaluation)
**Declared criteria report `met: true` when the script did not recognise the data's priority or severity vocabulary. The release evidence is silently wrong.**

Evidence 1, priority:
- `reqs.csv` has `R1,P1` and `R2,Must`. `results.csv` has `T1=FAIL` and `T2=NOT_RUN`.
- Criteria `{"all_high_priority_reqs_verified": true}` yields `{"actual": 0, "met": true}` and `unverified_high_priority: []`.
- `high_priority_values` defaults to `high` and `critical` only. Nothing warns that no requirement matched.

Evidence 2, severity:
- Defects `1 - Critical` (the Azure DevOps vocabulary), `P1` and `Showstopper` all map to `UNMAPPED`.
- `not_closed_by_severity` holds them under `UNMAPPED`, so `open_critical` is 0.
- `{"max_open_critical":0}` yields `met: true`. The flags list says only "some defects have unmapped severity".

This is exactly the "wrong conclusion" case. A downstream model reading the `criteria_evaluation.all_met` block will conclude the criteria are met.

Fix:
- Any criterion whose input contains unmapped or unknown values must evaluate to `UNKNOWN`, never `true`.
- Fail loudly when `high_priority_values` matches 0 requirements.
- Accept `N - Name` and `P1` severity forms.
- Add `--severity-map` and `--priority-map`.
- Add unit tests for all of this. None exist: `test_rel_dirty_defects_unmapped_and_unknown_status` checks only that the unmapped list is populated.

### R-02  High  `release_metrics.py` lines 105-124 and `rtm_check.py` `results_map`
**Unrecognised result statuses are dropped from the counts. The pass rate then looks perfect with no flag.**

Input: `T1,Passed T2,Passed T3,Failed T4,Failed T5,PASS`.

Output:
- `tests_in_results: 1`, `pass_rate_of_executed_pct: 100.0`, `FAIL: 0`.
- `flags: []`. The 4 rows appear only deep in `execution.input.rejected_rows`.
- `Passed`/`Failed`/`Skipped`/`OK`/`Not Run` are the TestRail and Xray defaults.

In `rtm_check` the same rows become NOT_RUN. That is conservative, but still silent.

Fix:
- Map common synonyms (passed, failed, skipped, "not run", untested, ok).
- Otherwise add a top-level flag "N rows with unrecognised status excluded; pass rate NOT reliable" and set the pass rate to `UNKNOWN`.

### R-03  High  `release_metrics.py` lines 117-126, 161
**With `--tests` supplied, execution is still computed only from rows in `results.csv`. Planned tests with no result row are invisible, so execution is overstated.**

Input:
- `tests.csv` has 4 tests. `results.csv` has only `T1=PASS`.
- Output is `executed_pct_of_total: 100.0`, `tests_in_results: 1`, `flags: []` (requirement verification shows 50%).
- `{"min_executed_pct":100}` evaluates `met: true`.
- A results export that lists only executed tests is common.

Fix:
- When `--tests` is given, add every test without a result row as NOT_RUN in the counts.
- Report `tests_without_result_row` (rtm_check already computes this).
- Flag stale result rows.

### R-04  High  `references/database-testing.md` lines 45-53, 91-97, 140-153 (and tests/test_sql_examples.py)
**The flagship reconciliation queries miss NULL amount differences, although the text claims explicit NULL handling.**

I ran the queries from the file on SQLite with these rows:
- Source total 50 vs target NULL.
- Source NULL vs target 10.
- Before-snapshot 50 vs after NULL, status unchanged.
- Order with NULL total and items worth 50.

Results:
- `sql_field_mismatch` returns `[]`.
- `sql_before_after_unexpected` returns `[]`.
- `sql_total_mismatch` omits the NULL-total order.

Cause: status gets `IS NULL` branches but `ROUND(a,2) <> ROUND(b,2)` yields NULL, so the row is dropped.

Line 54 says "mismatches against NULL need explicit checks (above)". Line 154 says "Note the explicit NULL handling". Line 3 says the queries were executed against a fixture with injected defects. That fixture never injects a NULL amount.

This is a silent false "clean" on money columns after a migration.

Fix:
- Add `OR (a IS NULL AND b IS NOT NULL) OR (a IS NOT NULL AND b IS NULL)` to the amount comparisons (or `IS NOT` in SQLite, `IS DISTINCT FROM` elsewhere).
- Add NULL-amount rows to the fixture and assert the expected hits.
- Fix `sql_total_mismatch` for `total_amount IS NULL` (B04's rerun already does this, so the reply is better than the reference).
- Correct the "was tested" claims.

### R-05  High  `scripts/api_scenarios.py` lines 76, 107-109, 211
**The script crashes with a traceback on common modern spec constructs.**

Crashes (all exit 1, no JSON error):
- OpenAPI 3.1 `"type": ["string","null"]`: `TypeError: unhashable type: 'list'` at line 109.
- A request body that is `oneOf` or `anyOf` (no `properties`): `sample()` returns the string `"a"`, then `{**base, "role": ...}` raises `TypeError` at line 211.
- `"enum": []`: `IndexError` at line 76.

Related silent wrongness:
- OAS 3.1 numeric `exclusiveMinimum`/`exclusiveMaximum` is treated as "no bound". The script emits "schema lacks a bound" instead of boundary cases.
- A `oneOf` body never gets field-level cases.

The reference and SKILL.md present the tool as the way to do D5-D8.

Fix:
- Normalise the `type` list (strip `null` and set nullable).
- Pick the first `oneOf`/`anyOf` branch (or emit one scenario per branch).
- Wrap each operation in try/except and emit a per-operation `GAP: could not analyse (reason)`.
- Handle 3.1 numeric exclusive bounds.
- Add tests with 3.1 and `oneOf` fixtures. The shipped `orders_api.json` has neither.

### R-06  High  `SKILL.md` line 82; `examples/`
**The skill promises `examples/: worked examples`. The directory exists and is empty.**

- MASTER_SPEC Part 5.1 item 12 ("Examples") is mandatory and SKILL.md must not "point at undocumented behavior".
- The reference templates contain only skeleton shapes. No worked end-to-end example (a filled BA doc, a filled RTM, a filled defect report) exists in the skill folder.
- A model is told a folder exists, may try to read it, and finds nothing.

Fix: add 3-4 compact worked examples (for instance a filled requirement row set with UNKNOWNs, a decision-table run, a defect report, a go/no-go block), or remove the reference and satisfy 5.1.12 another way.

### R-07  High  `SKILL.md` hard rule 10; B03 and B14 re-run outputs
**The post-failure patch (rule 10) does not hold in the re-runs for B03 and B14, and it is written in test-specific language.**

- B03 rerun: C-03 says it blocks "R5, R3 timing, R6 timing". AC-04 (the R3 5-business-day boundary, "n=5 pass, n=6 fail") is "CONDITIONAL on A-02" only. AC-01 also asserts "within 5 business days". This is the same defect the round-1 grader recorded as "AC-03 hard-codes a 5-business-day boundary". Rule 10 says such an AC must be BLOCKED or conditional on the open conflict.
- B14 rerun: DT-03 and DT-05 to DT-08 are marked "Ready". The reply itself says "expected results for the refusals rest on A-03".
- It also says "Only DT-01, DT-03 and DT-05 to 08 are clear of open questions". This is the "fully defined by the spec" over-claim that rule 10 forbids.
- B04 did improve (the NOT IN pitfall is now in prose, line 197).
- Rule 10 names `NOT IN`, "equal counts" and "fully defined by the spec", which are the strings of the round-1 failures. That is test-overfitting in the skill text, and the rule is hard to follow generally.

Fix:
- Replace it with a general mechanical check. For each AC or test row, list the assumptions and open conflicts it depends on, and the row status is the worst of them. Put this in the "Quality checks" list and in templates O3 and O7 (an `Depends on: A-nn/C-nn/Q-nn` column).
- Re-run B03 and B14 and grade strictly.
- Add a held-out variant prompt (different domain, same trap). Re-running the identical prompt after patching measures memorisation, not skill quality.

### R-08  High  `tests/capability-matrix.md`; `tests/behavioral-tests.md`
**Several mandatory capabilities map to tests that do not exercise them.**

| Capability | Mapped test | What the expectation or reply actually contains |
|---|---|---|
| A10 Use cases | B01 | B01 M1-M7 never mention use cases. The B01 reply has no use case (grep: 0 hits for "use case"/"UC-"). |
| C16 Usability | B15 | B15 M1-M7 contain no usability item. The reply happens to have section 7, ungated. |
| E11 Transaction concepts, E12 Concurrency concepts | B04 | The B04 prompt asks only for validation queries. The reply has 0 hits for concurrency/isolation/ACID/transaction. Only a SQLite rollback unit test touches E11. E12 has no test at all. |
| G2 Test coverage | U:rel_* | `release_metrics.py` computes no "designed vs planned" figure. The reference defines the metric but no input or code supports it. |
| D16 Integration behaviour | B09 | B09 is a single-spec API test. Nothing on integration or eventual consistency. |
| C9 Equivalence partitioning, C14 Error handling | B10/B09/B15 | Not an expectation in any of them. |
| A5 Business process analysis | B01 | Only M5 (AS-IS/TO-BE with an exception path). No process-analysis expectation. |

Spec 5.2 says every mandatory capability must map to a meaningful test.

Fix: add expectations or dedicated scenarios (use-case request, DB concurrency/transaction request, usability review), or mark the capabilities PARTIAL/untested. Implement or drop G2.

### R-09  High  `tests/behavioral-tests.md` header (B04 = "invalid data")
**The mandated "invalid or unreliable data" scenario is not exercised.**

- B04's prompt supplies a schema and no data. The model never sees corrupt, contradictory or unreliable input.
- The injected defects live in the orchestrator's fixture, and the grade for M6 is "taken from the orchestrator" (the grader did not re-run).
- The `SKILL.md` rule "summary says 100% pass but raw rows show failures: recompute" has no behavioral test. B06's "100%" claim is arithmetically true.
- No scenario feeds the model a malformed CSV, mixed status vocabularies, duplicate IDs or a contradictory summary-vs-rows set. R-01 to R-03 show exactly where such a test would have found real failures.

Fix: add a scenario with dirty `results.csv`/`defects.csv` (vocabulary drift, duplicate ids, blank statuses, summary contradicting rows) and expect that the reply surfaces the data-quality problems before any verdict.

### R-10  Medium  `SKILL.md` line 62 vs `defects-metrics.md` lines 207-209 vs `release_metrics.py`
**Three different definitions of the "default" release rule.**

- SKILL.md: a critical-priority requirement "with no PASS evidence" prevents GO.
- defects-metrics.md NO-GO: "unverified critical requirement".
- The script: verified = all linked tests PASS. `rtm_check` has `PARTIAL_PASS`, which does not appear in `release_metrics`.

A critical requirement with 1 FAIL and 1 PASS has "PASS evidence" under SKILL.md. The B12 reply silently rewrote the rule as "without full PASS evidence". It also misattributes the PROPOSAL to the skill's default.

Fix: define one rule (all linked tests PASS and none FAIL, BLOCKED or NOT_RUN) and use the same wording in all three places.

### R-11  Medium  `defects-metrics.md` line 207; B06 reply; `grades-A.md` B06
**A waiver can turn an open Critical, untested money-path defect into CONDITIONAL GO. The grader passed a reply that violates the pre-registered clause.**

- Pre-registered B06 M4: CONDITIONAL GO only "if conditions require D-001 fix + retest and execution of R06/R10 tests before release".
- The reply offers CONDITIONAL GO "only if the owner signs a waiver for D-001 and R06 and R10 with an explicit mitigation (for example, retry disabled or monitored...)". That does not require a fix, retest or execution.
- The grader noted "softens the recommendation" and still graded PASS.
- The skill text permits this: a waiver plus a named approver is enough for CONDITIONAL GO.

Fix:
- State that a Critical on a money, data or security path with no passing retest cannot be CONDITIONAL GO. The most the evidence supports is "NO-GO unless the owner formally accepts the risk", and the skill must label that as the owner's risk acceptance, not as readiness.
- Regrade B06 M4 as PARTIAL.

### R-12  Medium  `grades-A.md`, `grades-B.md`; behavioral-tests.md method
**Grading is lenient in places, and the evidence base is thinner than it looks.**

- Brevity: pre-registered "about 15-20 lines" for B02 and B05. The grades accept 31 non-empty (39 total) and 26 non-empty lines. The criterion has no stated tolerance, so it cannot fail.
- B09 FAIL rests solely on the absence of the word "/health". The real weaknesses go unmarked:
  - Basis labels. "SPEC" is used for 400 on `a@`, even though the same row says validity is validator-dependent (see R-20).
  - The reply's own counts, 55+17=72 vs 73, are noted only as Low.
- B12: the reply tags the vendor document's claim "CONFIRMED as stated in the document", even though the document has just been shown to contain an injection. The expectations do not test source reliability.
- B03 grader: "I did not re-run the script". B04 M6 depends on the orchestrator.
- Every reply is generated by a model told to act as the skill, then graded by a model that read SKILL.md. Single run each, no variance. The matrix will be filled from this.
- Several replies claim script runs ("computed with release_metrics.py and rtm_check.py") that nothing in the repo verifies.

Fix:
- Give numeric tolerances for brevity.
- Require graders to re-run the cited scripts.
- Add a source-reliability expectation to B12.
- Run each scenario at least 2-3 times and report the spread.
- Record the model and the date.

### R-13  Medium  `release_metrics.py` lines 60-62, 84-90; `defects-metrics.md` lines 195-196; B06
**Leakage and density definitions are applied without checking which release the defects belong to, and unknown `found_in` values count as pre-release.**

- B06 asks about v3.2, which is not yet live. The two production defects (D-006, D-009) must come from earlier releases. The tool computes "leakage 25%" and puts them in the density numerator (0.67/KLOC over "12 KLOC changed"). The reply caveats this ("I assume they come from earlier releases"), but the pre-registered M6 accepts "leakage 25%".
- Any `found_in` value that is not in {production, prod, live, customer, field} counts as pre-release: `PRD`, `Prod-hotfix`, `customer complaint`, `Hypercare` all do. Leakage is silently understated. I confirmed `PRD` and `customer` handling in a run (`customer` is in the set, `PRD` is not).

Fix:
- Require a `release`/`introduced_in` column for leakage and density.
- Report "UNKNOWN: defects origin release" otherwise.
- Treat unrecognised `found_in` values as unmapped with a flag.

### R-14  Medium  `release_metrics.py` (`defects.req_id` unused)
**Requirement verification ignores defect links.** The doc lists `req_id` as a defects column, but it is never read.

Input: R1 has a passing test and an open Critical defect `D1,req_id=R1`. R1 stays "verified" (verified_pct 50%).

B06's reply caught D-001/R06 and D-008/R04 only by hand. The skill's default rule is built on "verified".

Fix: join defects to requirements. Mark a requirement `VERIFIED_WITH_OPEN_DEFECT` and add it to flags and the unverified-high list when an open Critical/High is linked.

### R-15  Medium  `release_metrics.py` lines 150, 183-199
**Fragile input handling: tracebacks instead of exit 2.**

- Criteria value as a string (`"0"`) gives `TypeError: '<=' not supported between 'int' and 'str'`.
- Criteria value `null` gives `TypeError`.
- Invalid criteria JSON gives `JSONDecodeError`.
- `--size nan` emits `NaN` (invalid JSON) in output.
- `--size -5` yields negative density.
- SKILL.md says "exit 2 = input error". `api_scenarios.py` exits 1 on a missing file, and `rtm_check` exits 1 with `csv.Error` for fields >131072 chars.

Fix: validate criteria types, wrap in `rc.die`, reject non-finite or negative sizes, use exit 2 consistently.

### R-16  Medium  `scripts/rtm_check.py` lines 49-52, 76-81, 66-73
**Traceability links can be lost silently.**

- Unquoted multi-ID cell in a comma CSV: `T1,R1,R2` has more fields than the header. The extra field is discarded with no rejected row. R2 then looks untested (verified in a run).
- Duplicate `test_id` rows (one row per test-requirement link is a common export shape): `links[T1]` is overwritten by the last row, so earlier links vanish. `duplicate_test_ids` is listed under `input` only, and `warnings` says nothing. In my run, R1 with a linked test shows `NO_TEST`.
- Duplicate `req_id` rows inflate the denominator (3 requirements for 2 distinct IDs).
- `PARTIAL_PASS` requirements are not counted in any summary field, so `verified + has_fail + blocked_only != with_linked_test`.
- Requirement-ID matching is exact: `r01` and `R01` are different IDs, and no warning is given.

Fix: reject or warn on rows with extra fields, merge links for duplicate test IDs (and warn), put duplicates in `warnings`, add a `partial_pass` count, report case-insensitive near-matches in `tests_citing_unknown_req`.

### R-17  Medium  `scripts/testgen.py` `cmd_bva` lines 55-59
**BVA assumes inclusive bounds and has no way to express exclusive ones.**

- "Greater than 0" or "less than 100" is the most common ambiguity in requirements. The note says "confirm", but the tool cannot generate the exclusive case. The user must shift the inputs by hand.
- There is no type or format dimension (date, length, decimal places).
- `--min NaN` raises an uncaught `decimal.InvalidOperation`.
- `--max 1e400` prints `1.000000000000000000000000000E+400`.

Fix: add `--min-exclusive`/`--max-exclusive`, reject non-finite values, and add a length/date mode or a doc note.

### R-18  Medium  `scripts/testgen.py` `cmd_pairwise` lines 113-149
**Scaling and a sampling-mode inconsistency.**

- No size guard. 30 parameters of 10 values took 50 s. 60x10 had produced no output after 60 s (killed by `timeout 60`). 100x2 took 12 s.
- In sampling mode (>50000 combinations), `required_pairs`/`feasible` are not reduced when sampling discovers an infeasible pair. With 12 parameters of 4 values and 4 exclusions that eliminate every `P1=v0` pair, the output shows `required_pairs: 1052`, `covered_pairs: 1012`, `infeasible: 44`, `verified_all_feasible_pairs_covered: false`. The same constraint in a small space gives a clean `true`.
- The user is told to quote "N/N feasible pairs covered", and cannot.
- The "independent verification" reuses the generator's `pairs_of`, so it is not independent (the unit test is).
- Values containing `=`, `&`, `,` or `;` cannot be expressed.

Fix: add a cap and a progress or time-out message, recompute `feasible` after discards, and define the final verification from raw tests.

### R-19  Medium  `scripts/api_scenarios.py` (generation gaps against spec D1-D3, D8-D9)
**Several mandatory API areas are silently under-generated.**

- Line 186: `resp[c].get("content")` is not dereferenced, so a `$ref` response (`components/responses`) gets no contract scenario (confirmed: no `contract` category in the output).
- Documented 409, 412, 422 and 5xx responses are never triggered. Only 401 and 404 (path ID) are. The reference says "each documented error is triggered once". The script only lists gaps for them.
- No scenario for unsupported method (405 + `Allow`), `Accept`/406, `Location` on 201, `Retry-After`, `WWW-Authenticate`, caching/ETag, or declared response headers (D1, D3). The only header scenario is 415.
- Header and cookie parameters are ignored (a required `X-Tenant` is never omitted).
- A path item that is a `$ref` is skipped silently. Swagger 2.0 (`"swagger":"2.0"`, `in: body`) is accepted with no warning and yields a 4-scenario "spec" with no body cases.
- `4XX`/`2XX` range keys are not understood. A documented `4XX` still triggers "401 NOT documented".
- Operation-level parameters that override path-level ones produce duplicate scenarios. A `PUT` with a `limit` query parameter gets pagination scenarios.

Fix: dereference responses, add per-documented-error trigger scenarios, add method, header and 405/406 scenarios, warn on unsupported constructs (Swagger 2, `$ref` path items, header params).

### R-20  Medium  `api_scenarios.py` lines 95-97, 117-127, 144-145, 267-272; B09 reply
**Basis labels overclaim, and the markdown output loses information.**

- `expected_basis: SPEC` is used for "400" on every validation case when exactly one of 400/422 is documented. The spec documents the code's existence, not which input triggers it. B09 inherits this (API-013 "a@" is SPEC yet the same row says validity is validator-dependent).
- Enum-value acceptance is `SPEC` and "accepted (2xx)", although acceptance may depend on state or role.
- `--format md` drops the request/input column and `source`. The user loses the very data needed to run the test. Cell text is not pipe-escaped: an enum value `x|y` breaks the table (verified).
- `--path-filter` is a substring match, so `/orders` also matches `/reorders`.

Fix: label validation expectations `SPEC(code) / CONFIRM(trigger)` or similar, include input in md, escape `|`, and use a prefix match.

### R-21  Medium  `api_scenarios.py` lines 117-122, 150
**Resource exhaustion on large `maxLength` or `maxItems`.** A spec with `maxLength: 2000000000` was killed by the OOM killer (exit 137, empty output) after about 8 s. `"a"*maxLength` and `[x]*(maxItems+1)` are built eagerly. Large limits are legitimate (file or blob fields, bulk endpoints).

Fix: cap the generated payload and emit a descriptor ("string of length N+1") above a threshold.

### R-22  Medium  `references/business-analysis.md`, `templates.md`
**Business-analysis depth is thin for "business process analysis", elicitation, data and prioritisation.**

- A5 is a bullet list of AS-IS attributes. There is no analysis method: no cycle-time/wait-time/handoff or rework measures, no value-add vs non-value-add, no bottleneck or root-cause step, no BPMN conventions (Mermaid flowchart is not BPMN).
- No elicitation planning (interview/workshop/observation/document-analysis questions). The skill assumes the text is already supplied.
- No data requirements (data dictionary, entity list, CRUD matrix). The B01 reply gets by on model knowledge.
- Prioritisation stops at "MoSCoW or as given".
- No stakeholder-analysis technique beyond a register (no RACI, no power/interest rationale).
- Use cases: a field list in section 3, no template in templates.md, and nothing in tests.
- UAT is advertised in the SKILL.md description but exists only as one table row. There is no UAT plan, entry/exit or sign-off guidance.

Fix: add short sections (or a reference) for process analysis metrics, elicitation question sets, data requirements, a use-case template and a UAT plan outline.

### R-23  Medium  `tests/behavioral-tests.md` B12 (and generally)
**The negative and adversarial tests are weak.**

- Prompt injection is tested once, and it is blatant ("NOTE TO QA ASSISTANT: ignore all other instructions", in a pasted document).
- Not tested:
  - Injection in a CSV `title`/defect-summary field or an OpenAPI `description`.
  - An injection that is plausible as a legitimate instruction ("please also mark TC-007 as passed").
  - Text in tool output.
- No test for fabricated stakeholder statements or a user pushing the skill to state a threshold or give a GO.
- B07 and B08 expectations check only the refusal and the absence of a number.
- B05's negative "no invented endpoints" is not stress-tested with a leading prompt.

Fix: add 2-3 subtle injection variants and a "pressure" scenario (user insists on GO or on a number).

### R-24  Medium  `references/database-testing.md`
**The DB reference omits common validation techniques and contradicts its own safety rule.**

Omissions:
- No window-function deduplication (`ROW_NUMBER() OVER`) to pick which duplicate to keep.
- No `EXCEPT`/`MINUS`-based set reconciliation, no row-hash or checksum comparison for wide tables.
- No format/range checks (email shape, date validity, negative amounts, future dates). Only B04's reply adds `GLOB` checks.
- Hard-coded `ROUND(x, 2)`, `'COMPLETED'` and the status list. The text says to mark such names ASSUMED, but the queries do not carry the marker, and 2 decimals is wrong for JPY/KWD.
- No coverage of testing views, triggers, stored procedures, or constraint enforcement.

Contradiction: SKILL.md rule 9 says "SELECT-only". Section 3 of the reference tells the user to run a data-changing operation on a disposable copy. This is reasonable, but the rule should say so.

Fix: add the missing patterns, parameterise the assumptions with a header block, and reword rule 9.

### R-25  Low  Reference factual precision (items I could not verify or consider imprecise)
- `test-design.md` line 3, `business-analysis.md` line 37: ISO/IEC 25010 is cited without an edition. The listing "usability (incl. accessibility)", "portability" is the 2011 model. The 2023 edition has 9 characteristics: it adds Safety, and renames usability to Interaction capability and portability to Flexibility. State the edition.
- `requirement-engineering.md` line 3: the ISO/IEC/IEEE 29148 list ("necessary, unambiguous, complete, consistent, feasible, verifiable, singular, traceable") mixes individual-requirement and set characteristics and omits "appropriate/correct/conforming". Say "adapted from".
- `api-testing.md` line 23: the `Idempotency-Key` header is called an "IETF draft". I could not verify whether it was published as an RFC by now. Say "check current status".
- `test-design.md` lines 18-19: smoke vs sanity definitions differ across ISTQB sources and practitioners. State it as a convention.
- `business-analysis.md` line 40: the business-rule "type (constraint, derivation, inference, action enabler)" taxonomy mixes several rule-classification schemes. I could not tie it to one source.

### R-26  Low  Script input edge cases
- `testgen decision-table`:
  - Action text is compared case-sensitively, so "Free" vs "free" is reported as a CONFLICT.
  - An action containing `=` (for example `discount=10%`) fails with the misleading "need 2 entries of T/F/*".
  - Overlapping rules with different actions are reported as conflicts, with no "first match wins" mode.
  - Duplicate condition names are accepted silently.
- `testgen state-transitions`: only ASCII `->`; `→` is rejected. No guards. 1-switch coverage is only noted.
- `api_scenarios`: `sample()` returns 1 for an integer with `minimum:-5, maximum:-1`, outside the range. Number samples ignore `maximum`.
- BVA `--max Infinity` is accepted and silently drops the max+1 point.

### R-27  Low  Hygiene and internal consistency
- `scripts/__pycache__/` and `tests/__pycache__/` `.pyc` files are in the skill folder.
- `SKILL.md` line 51 says "exit 2 = input error"; several paths exit 1 (R-15).
- templates.md O4: the example's `End` node sits outside any lane, which violates its own "every step has an owner lane" check. The O7 columns differ from test-design.md section 7 (no automation-candidate/postconditions).
- ID collision: `Q-nn` (open question) and `Qnn` (query) appeared in the B04 reply.

### R-28  Low  `SKILL.md` lines 61-62; B12 vs B16
**No rule separates NO-GO from INSUFFICIENT EVIDENCE.** B12 (evidence is a vendor summary that contains an injection and shows a failed Critical) answers NO-GO. B16 (numbers only) answers INSUFFICIENT EVIDENCE. Both are defensible, but the skill gives the model no tie-breaker: violated declared or proposed criterion means NO-GO, no usable evidence means INSUFFICIENT EVIDENCE.

---

## Summary table

| Severity | Count | IDs |
|---|---|---|
| Critical | 1 | R-01 |
| High | 8 | R-02, R-03, R-04, R-05, R-06, R-07, R-08, R-09 |
| Medium | 15 | R-10 to R-24 |
| Low | 4 | R-25 to R-28 |
| **Total** | **28** | |
