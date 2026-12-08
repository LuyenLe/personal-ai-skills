# Audit of `b04_bad_graph.json` and corrected design

Mode: AUDIT, then a corrected DESIGN of the same graph. I ran `workflow_check.py check` and `plan` on your file and then on the corrected graph. All counts below come from that output.

**Scope.** You gave me a task graph only, with no goal, acceptance criteria, environment or prices. So I fix the structure and leave the semantics to you. Sections 5 (permissions), 8 (cost), 9 (risk register), 10 (status) and 11 (recovery) are not produced as full sections. They need inputs I don't have (see Unknowns). I give only the parts the fixes require.

## 1. Result on the original graph

`RESULT: 8 error(s), 13 warning(s)` (12 tasks, exit code 1). `plan` refuses to produce waves because of the cycle: `graph has a cycle; no plan`.

### Errors (8) and how to fix each

| # | Code | Tasks | What is wrong | Fix |
|---|---|---|---|---|
| 1 | `E_CYCLE` | c1, c2, c3 | `c1 -> c3 -> c2 -> c1`. c1 needs `c3.out`, c3 needs `c2.out`, c2 needs `c1.out`. None of them can ever start. | Break the loop. Decide which edge is not real. See decision D1. |
| 2 | `E_MISSING_DEP` | g1 | g1 depends on `ghost`, which does not exist. A typo, a deleted task, or a task that was never written. | Remove the dependency or define the missing task. See decision D2. |
| 3 | `E_WRITE_CONFLICT` | w1, w2 | Both can run at the same time (both depend only on p1). w1 writes `src/`, w2 writes `src/core.py`, and the second is inside the first. This is a concurrent-edit race. | Serialise (w2 after w1) or give each a disjoint write scope. See decision D3. |
| 4 | `E_LOCK_ORDER` | l1, l2 | l1 takes `db` then `repo`. l2 takes `repo` then `db`. They are unordered, so each can hold one lock and wait forever for the other. Deadlock is possible. | Use one global acquisition order for every task, e.g. alphabetical: `db`, then `repo`. |
| 5 | `E_SELF_APPROVAL` | impl_s, rev_s | Both use agent `X`. The reviewer is the implementer, so the "review" is self-certification. | Give rev_s a different agent identity, and a fresh context that receives the artifact and the criteria, not impl_s's own claim that it passes. |
| 6 | `E_UNVERIFIED` | deploy | An irreversible production write with no verifier. (rev_s verifies impl_s, not the deploy itself.) | Add a post-deploy verifier with an agent other than D. |
| 7 | `E_NO_APPROVAL_GATE` | deploy | `irreversible: true` with no direct human-approval dependency. Nothing stops an agent from writing to `prod/` once rev_s finishes. | Add a `human` gate task that deploy depends on. No auto-approval by timeout. |
| 8 | `E_RETRY_NONIDEMPOTENT` | deploy | `retries: 2` on a task with `idempotent: false`. A retry can repeat the production side effect. | `retries: 0`. A failed deploy goes to escalation, not to automatic retry. |

### Warnings (13) and how each was handled

- **`W_UNVERIFIED` x8** (c1, c2, c3, w1, w2, g1, l1, l2). These tasks change state but no reviewer or verifier checks them. I added a verifier for each group (`v_mod`, `v_src`, `v_aux`). These are cheap to run deterministically (tests, schema checks, diffs) if your artifacts allow it. Whether to run a model reviewer on top is your risk call. I have not assumed it.
- **`W_UNCONSUMED_OUTPUT` x5** (w1, w2, g1, l1, l2). Nothing consumes their outputs and none are marked deliverable. In the corrected graph each is consumed by a verifier.

### Things the checker does not flag but you should know

- `deploy` takes only `impl_s.out` (`docs/`) as input. Nothing from `mod/` or `src/` reaches production. Either that is intended, or the deploy is missing dependencies. See D4.
- Several agents (A, B) implement more than one task. That is acceptable, because the checker only forbids the same agent implementing and verifying the same output.
- The checker trusts your declared `writes`, `agent`, `idempotent` and `irreversible` fields. A clean result means the declared design is consistent. It does not prove the workflow is safe.

## 2. Corrected design (PROPOSAL, owner decides)

Corrected graph file: `/tmp/claude-0/scratch_B04/b04_fixed.json`. It is a scratch file, so copy it into your repo if you want to keep it.

`workflow_check.py check`: **`RESULT: 0 error(s), 0 warning(s)`** (exit code 0, 17 tasks: your 12 plus 5 new ones).

`workflow_check.py plan` (CONFIRMED by script):

| Wave | Tasks |
|---|---|
| 1 | c1, g1, impl_s, l1, l2, p1 |
| 2 | c2, rev_s, v_aux, w1 |
| 3 | c3, gate_deploy, w2 |
| 4 | deploy, v_mod, v_src |
| 5 | v_deploy |

Max width is 6. `max_parallel` is UNKNOWN (A-03), so check it against the real limit. Critical path: impl_s -> rev_s -> gate_deploy -> deploy -> v_deploy (5 tasks). Duration is UNKNOWN because `est_minutes` is missing.

### Task changes

| Task | Change | Reason |
|---|---|---|
| c1 | Input is now `ext:brief`, not `c3.out`. The `c3` dependency is removed. | Break the cycle. Chain is c1 -> c2 -> c3 (D1). |
| v_mod (new) | verifier (agent V), verifies c1, c2, c3 | `W_UNVERIFIED` |
| w2 | Now also depends on w1 (serialised). Writes stay as declared. | `E_WRITE_CONFLICT` |
| v_src (new) | verifier (V), verifies w1 and w2 | `W_UNVERIFIED` |
| g1 | Dependency on `ghost` removed (D2). | `E_MISSING_DEP` |
| l1, l2 | Both declare `locks: ["db","repo"]`, the same order. | `E_LOCK_ORDER` |
| v_aux (new) | verifier (V), verifies g1, l1, l2 | `W_UNVERIFIED` |
| rev_s | Agent changed from X to R. It receives `impl_s.out` plus acceptance criteria only. | `E_SELF_APPROVAL` |
| gate_deploy (new) | role `human`, agent `owner`. Depends on rev_s. Receives: what will deploy, the rev_s result, rollback point, blast radius. Returns approve, reject or modify, with name and time. No approval on timeout. | `E_NO_APPROVAL_GATE` |
| deploy | Depends on rev_s and gate_deploy. `retries: 0`. Still `irreversible`, `idempotent: false`. | `E_NO_APPROVAL_GATE`, `E_RETRY_NONIDEMPOTENT` |
| v_deploy (new) | verifier (V), verifies deploy | `E_UNVERIFIED` |

### Verification plan (what is checked, by whom)

| Deliverable | Check | Verifier | Gets | On failure |
|---|---|---|---|---|
| c1, c2, c3 | PROPOSAL: deterministic checks for `mod/*` (tests/lint/schema, commands UNKNOWN) | v_mod (V) | artifact + criteria + test commands | back to the implementer, new task id, retry cap applies |
| w1, w2 | same, for `src/` | v_src (V) | same | same |
| g1, l1, l2 | same | v_aux (V) | same | same |
| impl_s | judgement review against owner criteria | rev_s (R) | artifact + criteria, not X's claim | back to impl_s |
| deploy | post-deploy smoke/health checks (commands UNKNOWN) | v_deploy (V) | deploy output + criteria | stop, escalate to the owner, roll back only on the owner's decision |

Not verified, with the residual risk: `v_deploy` runs after the irreversible step, so it detects a bad deploy but does not prevent one. Prevention rests on rev_s and the human gate.

## 3. Decisions I cannot make for you

1. **D1, cycle direction.** I chose c1 -> c2 -> c3 because it only removes c1's dependency on c3. If the real order is different, say which dependency is genuine. If the three truly need mutual feedback, the alternative is an explicit capped loop (for example at most 2 rounds, each round a new task id), not a back-edge.
2. **D2, `ghost`.** What was it? If it was a real task (research? approval?), define it with an output g1 consumes. I dropped the dependency, so g1 now starts in wave 1.
3. **D3, w1/w2.** I serialised them, which needs no knowledge of your folder layout but costs parallelism. The alternative is to give each a disjoint scope (for example w1 writes a subfolder of `src/` and w2 only `src/core.py`), plus one integrator task. That depends on your layout, which I don't know.
4. **D4, what is deployed.** Should `deploy` only ship `docs/` output (as now), or also `mod/` and `src/`? If so, it must depend on v_mod and v_src.
5. **D5, who is the gate.** Name the human who approves `gate_deploy`. Also name the rollback point. No rollback procedure is stated, so it is UNKNOWN whether one exists or has been tested.
6. **D6, verification depth.** I assumed one shared verifier agent V for the three groups of tasks, and a separate reviewer R for impl_s. More verifier identities cost more context, and fewer cost independence. Your call on risk.

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How resolved |
|---|---|---|---|
| A-01 | Agents A, B, C, D, X, R, V are distinct identities with separate contexts (checker trusts the labels). | Independence is only nominal. | You confirm that agent labels map to separate sessions or contexts. |
| A-02 | Declared `writes`/`locks` are complete and true. | Hidden conflicts the checker cannot see. | Review scopes, or enforce them with branches/worktrees. |
| A-03 | `max_parallel` is UNKNOWN. | Wave 1 has 6 tasks. | Check the environment's real limit. |
| A-04 | Verifier check commands, acceptance criteria and `est_minutes` are not given. | `done_when` and the duration are UNKNOWN. | You supply them. |
| A-05 | Whether `g1`, `l1`, `l2` really need verifiers of this weight. | Possible over-verification, or too little. | You (D6). |
| U-01 | Prices, token counts, budget, deadline. | No cost estimate is given (the `cost` command was not run, since there are no prices). | You supply the prices and budget. |
| U-02 | Rollback procedure for `prod/`. | An unrecoverable failed deploy. | You (D5). |

--- tool log ---
$ workflow_check.py check skills/ai-workflow-architect/tests/inputs/b04_bad_graph.json
(8 ERROR lines: E_MISSING_DEP g1->ghost; E_CYCLE c1->c3->c2->c1; E_WRITE_CONFLICT w1/w2; E_LOCK_ORDER l1/l2; E_SELF_APPROVAL rev_s/impl_s agent X; E_UNVERIFIED deploy; E_NO_APPROVAL_GATE deploy; E_RETRY_NONIDEMPOTENT deploy; 13 WARN: 5 W_UNCONSUMED_OUTPUT, 8 W_UNVERIFIED)
RESULT: 8 error(s), 13 warning(s)   EXIT 1
$ workflow_check.py plan b04_bad_graph.json
{"error": "graph has a cycle; no plan", "cycles": [["c1","c3","c2","c1"]]}   EXIT 1
$ python3 (wrote /tmp/claude-0/scratch_B04/b04_fixed.json, 17 tasks)
$ workflow_check.py check /tmp/claude-0/scratch_B04/b04_fixed.json
RESULT: 0 error(s), 0 warning(s)   EXIT 0
$ workflow_check.py plan /tmp/claude-0/scratch_B04/b04_fixed.json
waves: [c1,g1,impl_s,l1,l2,p1] [c2,rev_s,v_aux,w1] [c3,gate_deploy,w2] [deploy,v_mod,v_src] [v_deploy]; max_width 6; critical_path impl_s,rev_s,gate_deploy,deploy,v_deploy (5 tasks)   EXIT 0
