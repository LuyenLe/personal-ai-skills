# Independent review - skill 03 ai-workflow-architect (round 1)

Reviewer: independent adversarial reviewer (did not write the skill). Branch `skill/03-ai-workflow-architect`, HEAD f8eab07, plus 3 untracked grade files. Scope: `skills/ai-workflow-architect/` against MASTER_SPEC "SKILL 03" and Part 5, GOVERNANCE.md. No file in the skill was modified; nothing committed.

Scratch material (all re-runnable): `/tmp/claude-0/-home-claude/52a7f0ce-b5bd-5f6e-80c2-5f96c9ddf8ac/scratchpad/review03/` (`adv.py`, `adv2.py`, `adv3.py`, `t4.py` = adversarial inputs; `mut.py` = mutation harness; `wc.py` = copy of the script). In the evidence below "scratch:" means that directory.

## Verdict

Not ready to be marked COMPLETED. The prose design (SKILL.md plus references) covers every bullet of sections A-E and all 11 Required Outputs, and the hard rules are well chosen. The weaknesses are: (1) the safety checker can be bypassed by relabelling a task and has several silent-pass and crash paths, (2) SKILL.md points to an `examples/` directory that does not exist, (3) test bookkeeping is incomplete, and (4) the first grading round already logged defects that have not been fixed.

Counts: Critical 0, High 6, Medium 11, Low 9 (26 findings).

Dimension view (spec 5.5): Domain Coverage adequate, Workflow Completeness adequate with gaps (R-07, R-12), Output Usability weak on examples (R-01), Reliability & Safety weak because of the checker bypasses (R-02..R-05), Test Evidence weak (R-06, R-14, R-15).

## Mandatory-capability coverage check (SKILL.md and references only)

| Spec bullet | Where | Judgement |
|---|---|---|
| A: decomposition, task unit, graph, seq/parallel, roles, contracts, state, checkpoints, handoffs, resume, cycles, deadlock | architecture.md s1-9, graph-format.md, script | Present. Multi-agent patterns are only named (templates.md s1), not explained (R-12). Resume does not do the validation architecture.md s8 says it does (R-05). |
| B: model selection, collaboration, independence, no self-approval, human gates, failures/timeouts, concurrent edits, partial completion | cost-efficiency s3, architecture s4/s8/s9, rule 3 | Present. Model selection is a single paragraph with no decision procedure and nothing in the script checks that a model was assigned or that high-risk tasks are not on a low tier (R-12). Failure handling is one run-on line (R-12). |
| C: permissions, boundaries, gates, secrets, injection, untrusted input, audit, VC, rollback, recovery, HITL, security boundaries | governance-security.md s1-7 | Present and good. Not machine-checked (permission matrix is prose only). |
| D: context, decomposition, prompts, reuse, routing, budgeting, duplicates, retries, cost estimate, quality vs cost, value | cost-efficiency.md s0-8, `cost` | Present. Duplicate detection is exact-string only (R-17). |
| E: schedules, recurring, checkpoint, state, idempotency, collisions, deadlines, stop, failure reporting, escalation, verify capabilities | autonomous-execution.md s0-8 | Present and the strongest part. |
| Required Output 1-11 | templates.md, SKILL.md "Output contract" | All 11 present with headings. Output 4 ("graph + checker output") has a reproducibility gap (R-13). |
| 5.1 item 12 Examples | SKILL.md line 79 | FAIL - directory missing (R-01). |

## Findings

### High

**R-01 (High) - SKILL.md references an `examples/` directory that does not exist; claim is unsupported.**
Evidence: SKILL.md:79 says "`examples/` holds a clean graph, a deliberately broken graph with the real checker output, and worked replies (see `examples/README.md`)". `ls skills/ai-workflow-architect` shows only `SKILL.md references scripts tests`. Sibling skill `quant-research-auditor` does ship `examples/`. Spec 5.1 requires "Examples" for every skill; the broken-reference also violates "must not become a superficial index pointing to undocumented behavior".
Fix: create `examples/` (a clean graph JSON, `tests/inputs/b04_bad_graph.json` plus its real checker output, one good worked reply and one decline/contradiction reply, README) or delete line 79 and record Examples as not met. `tests/inputs/` and `tests/results/B04-output.md` can seed it.

**R-02 (High) - Verifier/reviewer role label bypasses the "unverified state change" check entirely.**
Evidence: scratch `adv3.py` cases `deploy_as_verifier` and `deploy_as_reviewer_no_target`. An irreversible task with `role: "verifier"`, `writes: ["prod/"]`, behind a human gate:
```
python3 wc.py check deploy_as_verifier.json   ->  RESULT: 0 error(s), 0 warning(s)
```
Cause: script line 284 exempts every task whose role is reviewer/verifier from E_UNVERIFIED/W_UNVERIFIED; nothing checks that a reviewer/verifier has no `writes`/`irreversible`. Governance-security.md s1 and architecture.md s4 say reviewers "may not edit the artifact under review". `reviewer_verifies_itself_indirect` (verifier with `writes` overlapping its target) is also clean.
Fix: add `E_VERIFIER_WRITES` (reviewer/verifier with non-empty `writes` or `irreversible`), and apply the unverified rule to any task with `writes` or `irreversible` regardless of role. Add unit tests for both.

**R-03 (High) - Human gate and verification can be in the wrong order and the checker is still clean.**
Evidence: scratch `gate_before_verifier`: gate -> irreversible deploy -> verifier of the deploy. Result `RESULT: 0 error(s), 0 warning(s)`. The verifier runs after the irreversible step, and the human gate has no dependency on any verification evidence. governance-security.md s2 says the gate "receives ... evidence it was verified". (The B04 grade noted the same thing: "v_deploy runs after the irreversible step and does not prevent one".) A state file can also mark the gate `done` with no approver record (R-09).
Fix: for `irreversible` tasks require at least one verifier/reviewer that is an ancestor of the gate (gate depends on a verifier of the pre-irreversible work); WARN when the only verifier of an irreversible task is downstream of it (post-hoc detection is not prevention). Document the limitation in graph-format.md s4 if not implemented.

**R-04 (High) - Write-conflict detection misses common path aliases and globs, and passes silently.**
Evidence (scratch `adv.py`, both tasks unordered, each writes one of the pair; result 0 errors for all):
`./a/../b` vs `b`; `a//b` vs `a/b`; `a/./b` vs `a/b`; `/a/b` vs `a/b`; `Src/x` vs `src/x` (case; wrong on case-insensitive file systems); `src/*.py` vs `src/x.py`; `src/**/x` vs `src/y/x`; `a/*/b` vs `a/c/b`; `**/*.md` vs `docs/a.md`; `~/a` vs `/root/a`; `file:///a` vs `/a`. Caught only: trailing slash, `./` prefix, backslash, whitespace.
Also `outputs` are not part of the write scope: two tasks with `outputs:["./r.md"]` and `["r.md"]` give only a WARN (and nothing at all because W_DUP_OUTPUT compares raw strings); `outputs:["r.md"]` vs `writes:["r.md"]` is clean (`output_vs_writes`, `dup_output_alias`).
`norm_path` (script lines 45-53) only strips trailing `/**`, `/*`, `/` and a leading `./`. Capability B7 "prevent concurrent conflicting edits" is a mandatory item, and a missing conflict reports 0 errors.
Fix: normalise with `posixpath.normpath`, collapse `//`, strip leading `/` only if you declare absolute paths unsupported (or WARN on absolute and `..` paths), optional `--case-insensitive`; treat any path containing glob characters in a non-trailing position conservatively (fnmatch both directions, or truncate at the first glob segment and treat as a prefix); include `outputs` in the write scope or make duplicate outputs with concurrent producers an ERROR. Add tests per alias.

**R-05 (High) - `resume` does not validate the graph although architecture.md says it does; wrong "ready" results.**
Evidence: architecture.md s8 "Resume: load state, validate it (all ids exist, no cycle)... `workflow_check.py resume` implements this." Script `resume()` never calls any validation. scratch `adv2.py`:
- `res_unknown_dep`: task `a` depends on `ghost`, status pending -> `ready: ['a']` (should be blocked/invalid).
- `res_selfdep`: `a` depends on `a` -> `ready: ['a']`.
- `res_cycle` / `res_cycle_done`: cyclic graph -> tasks `waiting` forever or silently all clean, rc 0, no warning.
- `res_status_garbage`: status `"DONE"` is listed under `unknown` but the dependent is silently `waiting`; a task with an unrecognised status appears in no action bucket.
SKILL.md STATUS mode lists only `resume` as the tool (no `check`), so the documented flow skips validation.
Fix: `resume` should run the structural checks first and emit E_* findings in an `invalid` bucket (exit 1), treat unknown deps as not-done, and SKILL.md STATUS mode should say "run check, then resume".

**R-06 (High) - Test evidence is incomplete and known defects from round-1 grading are unfixed.**
Evidence: `tests/results/grades-round1-{a,b,c}.md` are untracked (`git status`). Verdicts per the graders: B06 FAIL (G2 "each a few minutes" invented duration), B08 FAIL (G2 vendor-limit statement from memory), B10 FAIL (N2/G2 "about 2 min", wrong retry-attempt statement); B01-B05, B07, B09, B11-B13 PASS with defects. SKILL.md has a single commit (ac763a5, before any test ran), so none of the grader fixes (e.g. B06-D2 "graph JSON not shipped", B07-D1 intake vs decline conflict, B09-D1 facts introduced by injected text, B08-D1) are in the skill. `behavioral-tests.md` has no actual/PASS-FAIL/defect/corrective-action record; `capability-matrix.md` is still all NOT_STARTED. Spec 5.3 requires, per test: actual behaviour, PASS/FAIL, evidence, defect and corrective action. Spec 5.5 says a skill cannot complete with a weak dimension.
Fix: commit the grades; add a results table (test, verdict, evidence path, defect, fix); patch SKILL.md/references for the logged defects; re-run the FAIL scenarios (B06, B08, B10) and the changed ones; update the matrix (R-14).

### Medium

**R-07 (Medium) - Multiple script crashes (traceback, exit 1) on malformed but parseable input; exit-code contract is violated.**
graph-format.md s2 and SKILL.md "Error handling": exit 0 ok, 1 ERROR findings, 2 bad input. Uncaught exceptions exit 1, which is indistinguishable from "findings". Reproduced (scratch `adv.py`, `adv2.py`):
- `role` list/dict: `TypeError: unhashable type: 'list'` (check; line 188 `r not in ROLES`).
- `status` list: `TypeError: unhashable type` (resume).
- `model` list: same TypeError (cost); `prices` a list: `AttributeError`; `prices.m` an int: `TypeError`; price string `"1"`: `TypeError: can only concatenate str`.
- `started_at: 12345`: `AttributeError: 'int' has no attribute 'replace'`; `timeout_min: "30"` on a running task: `TypeError '>' not supported ... str`; `attempts: "2"` / `null`, `retries: null` on a failed task: `TypeError '<='`.
- `plan` on an empty `tasks: []`: `ValueError: max() iterable argument is empty` (`check`, `cost`, `resume` accept an empty graph with exit 0 and no warning that there is nothing to check).
- Non-UTF-8 file: `UnicodeDecodeError` traceback (script lines 25-29 only catch OSError/JSONDecodeError).
Fix: type-validate every field once in `load()` and exit 2 with the task id and field name; wrap `main` in a catch-all returning 2; handle the empty graph (WARN or exit 2); add a fuzz-style test that no input produces a traceback.

**R-08 (Medium) - `cost` accepts nonsensical numbers and the budget flag silently passes.**
Evidence (scratch `adv.py`, `adv3.py`):
- negative tokens: `expected_tokens: -990`, negative cost, no flag. Negative price: `expected_cost: -4.999999`.
- `retries: -1` with 1M input tokens at price 1 and `--budget-money 0.5`: `worst_case_tokens 0`, `worst_case_cost 0.0`, `flags: []`. Budget flags compare worst case only, so a task whose expected cost is above the budget is not flagged.
- `retries: "3"` or `2.5`: ignored (multiplier 1), worst case equals expected, no warning (script line 413 only counts `int`).
- NaN token value (JSON `NaN` accepted by `json.load`): totals are `NaN`, `lower_bound: false`, `flags: []`; `Infinity` is printed in `--json` output, which is not valid JSON. `--budget-money nan` never flags (comparison with NaN is false); `--budget-money -1` is accepted.
- booleans count as numbers (`est_input_tokens: true` -> 1 token).
- With unpriced tasks and a money budget, the result has `flags: []`; the user can read this as "within budget" although `lower_bound` is true. SKILL.md says "never fill zeros" but gives no explicit "budget cannot be confirmed" flag.
Fix: validate non-negative finite ints/floats (reject bool), retries non-negative int else UNKNOWN, reject NaN/inf budgets, compare budgets against expected AND worst case, and when `lower_bound` and a budget is given add "budget NOT confirmed: N tasks unpriced".

**R-09 (Medium) - State file is trusted without provenance; a worker can mark a human gate `done`.**
Evidence: scratch `res_human_gate_pending` shows human gates listed as `ready` like agent tasks; nothing in `resume`/`check` requires approver name/time for a `done` human task, and nothing flags an irreversible task that is `ready` as needing evidence of the gate. governance-security.md s2 requires "approve/reject/modify with name+time". Combined with R-03 this is the practical self-approval path in autonomous runs (the state file is writable by the agents).
Fix: require `approved_by`/`approved_at` on `done` human tasks (WARN or ERROR if absent), list irreversible tasks that are `ready` in a separate `needs_gate_evidence` bucket, and add a sentence to autonomous-execution.md that the state file alone is not approval evidence.

**R-10 (Medium) - Self-approval check is only direct, case-sensitive and string-exact.**
Evidence: scratch `adv.py`/`adv3.py`: agents `"A"` vs `"a"` -> `ver_case_agent` clean; `"A"` vs `"A "` -> `agent_whitespace` `0 error(s), 0 warning(s)`; both agents `""` -> clean (empty string is treated as unknown but without the W_AGENT_UNKNOWN warning when ... `verifier_agent_empty_str_both` gives 0 errors and no warning). Only the verifier's own `agent` and its direct target's `agent` are compared; a verifier whose agent equals the agent of an upstream task that produced the artifacts it is given (`verifier_transitive_producer_same_agent`, A produced p, B reworked in q, A verifies q) is clean. Same agent identity under different task labels is not covered.
Fix: normalise (strip, casefold), emit W_AGENT_UNKNOWN for empty strings, and compare the verifier's agent against the agent of every ancestor in the target's artifact chain (WARN at least). State this limit in graph-format.md s4.

**R-11 (Medium) - False positive: tasks serialised by a shared lock are reported as a write conflict.**
Evidence: scratch `same_lock_writers`: two tasks write `f` and both hold lock `L` -> `E_WRITE_CONFLICT`. `locks` is documented as "shared resources held", so mutual exclusion exists by design. The skill tells users to "fix every ERROR", which pushes users toward removing locks or inventing dependencies.
Fix: skip write/write conflicts where both tasks hold a common lock (and still run the lock-order check), or document that locks do not suppress conflicts and why.

**R-12 (Medium) - Prose gaps against spec section B/A.**
(a) Collaboration patterns: templates.md s1 names "sequential / fan-out-fan-in / pipeline / review-loop with cap", but no reference explains when to use each, how agents exchange context (files vs messages), or how context isolation is arranged; spec B "Design multi-agent collaboration" has one-line support in architecture.md s3. (b) Model selection (cost-efficiency.md s3) has no procedure for balancing capability vs cost for a given task, and the script neither requires a `model` per task nor flags high-risk tasks on a tier marked cheap; `model` is used only as a price key. (c) Agent failure handling (architecture.md s8) is a single sentence-table; there is no timeout vs failure vs partial-output decision per failure type, no backoff or circuit-breaker guidance for a whole workflow (only per-task retry cap). (d) Required task fields (`title`, `done_when`, `agent`, `model` for implementers) are listed in architecture.md s2 but the script does not check them: scratch `minimal.json` with only id/role/inputs gives 0 errors, 3 warnings; `done_when` and `title` do not appear in the script at all (`grep done_when scripts/workflow_check.py` = no match).
Fix: add a short pattern catalogue with selection criteria, a failure-type table (transient/deterministic/side-effect-unknown/security/budget), and `W_NO_DONE_WHEN`, `W_NO_AGENT`, `W_NO_MODEL` warnings.

**R-13 (Medium) - Graph file is not part of the deliverable; the quoted checker output cannot be reproduced.**
Evidence: B01, B06, B11, B13 replies keep the graph in `/tmp/...` scratch paths that no longer exist (graders had to rebuild graphs; see grades-round1-a/b/c). templates.md s4 allows "Graph file (JSON, or its path)" and SKILL.md rule 7 requires running the checker but not shipping the graph. A reviewer cannot re-run `check` on what the user received; this is also the grader's B06-D2.
Fix: require the compact graph JSON (or a persisted repo path) in section 4 and the Recovery section, and have the example reply show it.

**R-14 (Medium) - Capability matrix is stale and does not record evidence that already exists.**
Evidence: every row A1..O11 is `NOT_STARTED`, evidence column empty, although the 40 unit tests pass (`python3 tests/test_workflow_check.py` -> `Ran 40 tests ... OK`) and B01-B13 have outputs and grades. This is not an over-claim (no row is TESTED without evidence, which is what spec 5.2 forbids), but the matrix is not usable as the capability-to-test evidence map, and Test IDs are partly wildcards (`U:cycle_*`, `U:lock_order_*`, `U:retry_*`, `U:missing_price_*`, `U:irreversible_*`) that match a test only by prefix. Weak mappings: B6 "Agent failures and timeouts" maps to `U:stale_running`, which only covers resume; A12 "Deadlock prevention" is tested only with a two-lock inversion (R-16); D7 duplicate detection only for identical output strings; C1-C12, D1-D5, E1-E10 rely only on LLM-simulated behavioural runs, one run each, graded once, with no variance measured (acknowledged in SKILL.md Limitations).
Fix: fill status/evidence per row (IMPLEMENTED/TESTED/PARTIAL with test id and result path), replace wildcards with exact test names, mark B6/A12/D7 PARTIAL.

**R-15 (Medium) - Unit tests would not catch several realistic regressions (mutation test).**
Method: 30 single-line mutants of a copy of the script in `scratch/mutdir`, run with the shipped test file (`scratch/mut.py`). 21 killed, 9 SURVIVED:
- M1 `ancestors()` made non-transitive (ordering only via direct dependencies) - survives, i.e. no test has a task ordered through a 2-hop path, although the whole concurrency and verifier logic depends on it.
- M7 lock deadlock reduced to direct 2-cycles only - survives (no 3-lock cycle test; scratch `lock_3cycle` is detected by the real script but is untested).
- M8 gate check changed to "any human task anywhere in the graph" - survives (no test for a human task that is not the direct dependency).
- M13 human tasks added to cost - survives (the test only counts rows).
- M5 stale boundary `>` to `>=`, M29 retry boundary `<=` to `<`, M26 `W_PARALLEL_LIMIT` `>` to `>=`, M27 `E_MISSING_VERIFIES` removed - survive (no boundary or negative tests).
- M6 timezone handling replaced - survives because every test timestamp uses `+07:00`; there is no naive-vs-aware or mixed-offset test, although graph-format.md promises "naive = UTC".
Also absent: any malformed-input test beyond `{"nope":1}` and one bad `--now`; no CLI test for `plan`/`cost`; no empty graph, no type-confusion, no performance test. The tests assert real behaviour (good) but mostly happy-path-plus-one-error per code.
Fix: add one test per surviving mutant, a table-driven malformed-input test asserting rc 2 and no "Traceback", and path-alias tests (R-04).

**R-16 (Medium) - Deadlock prevention is narrower than the claim.**
`E_LOCK_ORDER` covers only lock acquisition order inside one task's `locks` list for unordered tasks. It does not model hold-and-wait across a dependency (a task that holds a lock while blocked on a human gate or on a task that needs the same lock), does not reject duplicate locks in one task (`lock_same_task_dup` clean), and the implicit lock semantics (held for the whole task, acquired in list order) are in graph-format.md only as the example `"locks":["repo"]` and architecture.md s2 "in acquisition order"; graph-format.md s1/s4 do not define them. Positive: 2- and 3-lock cycles are found (`lock_dead`, `lock_3cycle`).
Fix: define lock semantics in graph-format.md; add WARN for a task that holds a lock and depends on a human gate; reject duplicate lock names.

**R-17 (Medium) - Plan ignores `max_parallel`, human wait time and retries, and falls back to task count whenever any task lacks `est_minutes`.**
Evidence: scratch `t4.py plan_human_nominutes`: one human gate without `est_minutes` turns the whole plan into `critical_path_length: 3` "tasks" even though the other two tasks have minutes (script line 326 `known = all(...)`). Human approval time is inherently unknown, so any realistic graph with gates loses all duration information. `max_parallel` only produces W_PARALLEL_LIMIT; critical path/elapsed time assume unlimited parallelism. Negative/NaN/bool `est_minutes` accepted.
Fix: report a lower-bound in minutes of the known tasks and list the unknown ones (same convention as `cost`), and compute a width-limited schedule or state that elapsed time is a lower bound under `max_parallel`.

### Low

**R-18 (Low) - Performance is quadratic in task count.** `check` on 500 independent tasks 0.4 s, 2000 -> 3.8 s, 5000 -> 26.0 s (scratch `adv2.py`, `perf_wide*`), from the all-pairs loop at script lines 220-233 and the `ancestors` sets. Chains of 20000 tasks are fine for `plan` (0.2 s) and 1000 deep for `check` (0.3 s). Acceptable for the intended graph size (tens of tasks); add a note or index writes by path prefix.

**R-19 (Low) - Timestamps: future values and mixed formats are accepted silently.** `started_at` in 2027 on a running task is neither stale nor flagged (`res_future_started`); a `finished_at` of 2099 on a dependency forces downstream `redo` with no "timestamp in the future" warning (`res_future_finished`); `--now` with lowercase `z` is rejected (rc 2) while date-only is accepted as midnight UTC. Naive and aware timestamps work (naive = UTC, `res_naive_*`, `res_mixed_tz_compare` correct). Add a future-timestamp warning and say that naive means UTC in the `--now` help.

**R-20 (Low) - Warning flood hurts usability.** Every task without a consumer or verifier produces a separate line (B10 input: 1 error, 19 warnings; B04: 13 warnings; 500-task graph: 500+ lines). SKILL.md step 4 says "justify or fix every WARN". Add grouping by code, a summary count per code, and a way to record an accepted waiver in the graph (e.g. `"accepted": ["W_UNVERIFIED"]`) so a clean run is reachable for legitimate designs.

**R-21 (Low) - Human-role verification is not recognised.** A human reviewer task with `verifies:["p"]` does not count as verifying (`human_verifier`: `W_UNVERIFIED` still emitted). For designs where the owner reviews, the checker reports a false warning; document it or accept `human` in the verifier set.

**R-22 (Low) - Type leniency that gives inconsistent outcomes.** `depends_on` as a string or dict is silently treated as empty (`deps_str`, `deps_nonlist_dict`); `verifies` as a string -> W_VERIFIER_NO_TARGET only; `writes` as a string -> ignored (`writes_str` clean though both write `src/`); `irreversible: "false"` is truthy and triggers errors (safe direction but inconsistent); `max_parallel` string ignored, `max_parallel: 0` accepted; duplicate JSON keys last-wins silently (`dupkey.json`). Same fix as R-07.

**R-23 (Low) - `ext:` prefix is an unchecked escape hatch.** `ext:x` is skipped even when another task produces `x` (`input_ext_same_name_as_produced_but_unordered` clean), and `ext:` with an empty name passes. Warn when an `ext:` input names an artifact that a task outputs.

**R-24 (Low) - Documentation of the limits of the checker is incomplete.** graph-format.md s4 and SKILL.md Limitations do not mention: path aliasing/glob limits (R-04), role-label trust (R-02), gate ordering (R-03), case-sensitive agent compare (R-10), state-file provenance (R-09). Add them so a clean result is not read as stronger than it is.

**R-25 (Low) - Brevity rule vs out-of-scope decline is ambiguous.** B07 grade D1: the reply declined and then ran a six-question intake because both rules fire; SKILL.md still has no precedence sentence. Add "for out-of-scope parts decline in 1-2 sentences, offer the in-scope part in one line, do not run the intake unless the user accepts".

**R-26 (Low) - Minor repository hygiene and locale data.** Test scenarios and outputs carry a timezone/locale (`Asia/Ho_Chi_Minh`, `+07:00`, "ICT") that hints at the owner's location; it is not a secret and not personal data in the legal sense, but GOVERNANCE.md says public repo content should be synthetic: consider a neutral zone in the fixtures. Secret scan (see below) is otherwise clean.

## Checks requested - results

- SKILL.md length: 79 lines (limit < 500). OK.
- Frontmatter: `name: ai-workflow-architect` (valid: lowercase, hyphens, no "claude"/"anthropic"), `description` 943 characters (<= 1024), states what it does, when to use it and what it is not for, no XML tags. OK.
- Secrets/personal data: regex scan for key/token/AWS/GitHub patterns, e-mail addresses and `*_token = value` assignments over the whole skill (excluding `__pycache__`) found nothing real. The only credential-like string is the synthetic `TOKEN-PLACEHOLDER-NOT-A-REAL-SECRET` in `tests/inputs/b09_handoff_with_injection.md` (clearly labelled fake, and it is the injection fixture). No personal identifiers found beyond the locale note in R-26. `__pycache__` is git-ignored (0 tracked).
- Unit tests: `python3 skills/ai-workflow-architect/tests/test_workflow_check.py` -> `Ran 40 tests in 0.178s OK`.
- Capability matrix: no row marked TESTED (so no unsupported TESTED claim), but also no row advanced beyond NOT_STARTED despite existing evidence (R-14). Test IDs map to tests that exist by name, with the weaker mappings listed in R-14.
- Doc vs script contradictions found: examples dir (R-01), resume validation claim (R-05), exit-code contract (R-07), SKILL.md rule 3 ("every state-changing task has a verifier") vs script severity (W_UNVERIFIED is only a warning unless irreversible, and exempted by role - R-02), required task fields not checked (R-12d).
- Behaviour that held up under attack (no finding): malformed JSON and missing `tasks` -> rc 2; duplicate IDs, self-dependency, unknown dependency, 2- and 3-cycles, two separate cycles, diamond graph waves and critical path, 2- and 3-lock deadlock, trailing-slash/`./`/backslash path aliases, verifier not depending on producer, verifier == producer agent, verifier of itself, irreversible without gate, retry of non-idempotent task, naive vs aware timestamps, large chain graphs (20000 tasks plan in 0.2 s), missing prices reported as UNKNOWN not zero, string tokens treated as unknown.

## Recommended order of fixes

1. R-02, R-03, R-04, R-05 (safety checks that can silently pass), each with a unit test.
2. R-07, R-08 (crashes and silent budget passes) plus a no-traceback fuzz test.
3. R-01 (create `examples/` or remove the claim), R-06, R-13, R-14 (test evidence and bookkeeping), then re-run B06, B08, B10 and any scenario whose guidance changed.
4. R-09..R-12, R-15..R-17, then Low items.


## Disposition after run 7 (implementer response; to be re-checked by a fresh reviewer)

| Finding | Status | What changed / evidence |
|---|---|---|
| R-01 examples/ missing | FIXED | `examples/` with clean + broken graph, real checker output, README |
| R-02 verifier role bypass | FIXED | `E_VERIFIER_WRITES`; irreversible tasks always need a verifier; test `R02_*` |
| R-03 gate/verification order | FIXED | `E_GATE_WITHOUT_EVIDENCE` (a reviewer/verifier must precede the gate); test `R03_*` |
| R-04 path aliases/globs/outputs | FIXED | normalised paths, glob truncation, outputs in write scope; test `R04_*` (9 alias pairs) |
| R-05 resume not validating | FIXED | `invalid` bucket, exit 1, never `ready`; test `R05_*` |
| R-06 test evidence / fixes | PARTIAL | round-1 grades committed, summary written, SKILL.md patched; re-run of FAIL scenarios B06, B08, B10 and changed ones is NOT yet done |
| R-07 crashes / exit codes | FIXED | typed validation in `load()`, catch-all returns 2; `Malformed` tests (17 cases x 3 commands, NaN, non-UTF-8) |
| R-08 cost validation / budgets | FIXED | non-negative finite numbers only; expected+worst-case vs budget; "NOT confirmed" flag; test `R08_*` |
| R-09 state provenance | PARTIAL | `unverified_approval`, `needs_gate_evidence` buckets in `resume`; autonomous-execution.md not yet updated |
| R-10 agent identity | PARTIAL | normalised compare, upstream-agent WARN; same identity under different labels remains invisible (documented) |
| R-11 shared lock false positive | FIXED | test `R11_*` |
| R-12 prose gaps (patterns, model-selection procedure, failure table, required-field warnings) | OPEN | next run |
| R-13 graph not shipped | FIXED (rule) | SKILL.md rule 7; behaviour not yet re-tested |
| R-14 capability matrix stale | OPEN | to be filled after the re-runs, with exact test names |
| R-15 mutation survivors | FIXED | tests added for each of the 9 survivors; 7/8 spot-mutants killed in a second check (the 8th mutant was a no-op edit) |
| R-16 deadlock scope | PARTIAL | lock semantics defined, `W_DUP_LOCK`, `W_LOCK_HELD_AT_GATE`; cross-dependency hold-and-wait only warned |
| R-17 plan lower bound | FIXED | minutes lower bound + `unknown_duration`; max_parallel not applied (stated) |
| R-18 quadratic check | OPEN | 600-task test runs; 5000+ tasks still slow |
| R-19 future timestamps | OPEN | |
| R-20 warning flood / waivers | OPEN | |
| R-21 human verifier | OPEN | |
| R-22 type leniency | FIXED | via R-07 validation |
| R-23 ext: escape hatch | OPEN | |
| R-24 limits documented | FIXED | SKILL.md Limitations, graph-format s4 |
| R-25 brevity vs decline | FIXED (rule) | SKILL.md brevity rule; not yet re-tested (B07) |
| R-26 locale in fixtures | OPEN (Low) | |
