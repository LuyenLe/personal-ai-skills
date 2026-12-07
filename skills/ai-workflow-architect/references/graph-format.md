# Task-graph JSON format (input to scripts/workflow_check.py)

## 1. Schema
```json
{
  "currency": "USD",                      // label only, optional
  "max_parallel": 3,                      // optional, from the environment's real limit
  "prices": {"model-a": {"input_per_mtok": 0.0, "output_per_mtok": 0.0}},   // USER-SUPPLIED only; omit if unknown
  "tasks": [
    {"id": "t1", "title": "...", "role": "researcher",
     "agent": "agent-1", "depends_on": [], "inputs": ["ext:brief"], "outputs": ["findings.md"],
     "reads": ["docs/"], "writes": ["notes/t1/"], "locks": ["repo"],
     "verifies": [], "deliverable": false, "irreversible": false,
     "timeout_min": 20, "retries": 1, "idempotent": true, "est_minutes": 15,
     "model": "model-a", "est_input_tokens": 50000, "est_output_tokens": 8000,
     "status": "pending", "attempts": 0, "started_at": null, "finished_at": null}
  ]
}
```
Fields: `role` in `orchestrator|researcher|implementer|reviewer|verifier|human`. `agent` is the identity used for independence checks. Paths in `reads/writes/outputs`: directory or file; normalised before comparison (`./`, `..`, `//`, leading `/`, case, `file://` collapsed; a glob truncates the path at its first glob segment, so `src/*.py` = directory `src`, and `**/x` = everything). This is deliberately conservative: it can report a conflict that does not exist, never the reverse for the aliases listed. `writes` and `outputs` together form the write scope. `locks` are held for the whole task, acquired in list order; two tasks that share a lock are serialised and do not raise a write conflict. Human tasks record `approved_by` and `approved_at` when done. `inputs` names an artifact that an ancestor lists in `outputs`; prefix `ext:` marks external inputs. `status` for resume: `pending|running|done|failed|blocked`; timestamps ISO-8601 (timezone offset recommended; naive = UTC).

## 2. Commands
```
python3 scripts/workflow_check.py check  graph.json [--json] [--max-retries 3]
python3 scripts/workflow_check.py plan   graph.json [--json]
python3 scripts/workflow_check.py resume graph.json --now 2026-12-07T12:00:00+07:00 [--json]
python3 scripts/workflow_check.py cost   graph.json [--budget-money X] [--budget-tokens N] [--json]
```
Exit: 0 ok, 1 ERROR findings (for `resume`: invalid graph), 2 bad input (wrong types, NaN/inf, negative numbers, empty `tasks`, unreadable file) or internal failure. `resume` also reports `invalid`, `unverified_approval` and `needs_gate_evidence`; `plan` reports a LOWER BOUND in minutes when only some tasks have `est_minutes`.

## 3. Finding codes
ERROR: `E_DUP_ID`, `E_MISSING_DEP`, `E_SELF_DEP`, `E_CYCLE`, `E_BAD_ROLE`, `E_INPUT_NOT_PRODUCED`, `E_INPUT_UNORDERED`, `E_WRITE_CONFLICT` (two unordered tasks write overlapping paths), `E_LOCK_ORDER` (unordered tasks take shared locks in inconsistent orders), `E_MISSING_VERIFIES`, `E_VERIFY_NOT_DOWNSTREAM`, `E_SELF_APPROVAL` (verifier and verified share an agent), `E_UNVERIFIED` (irreversible state change with no verifier), `E_NO_APPROVAL_GATE` (irreversible task without a direct human dependency), `E_RETRY_NONIDEMPOTENT`, `E_VERIFIER_WRITES` (a reviewer/verifier declares writes or irreversible), `E_GATE_WITHOUT_EVIDENCE` (no reviewer/verifier, or human task with `verifies`, precedes the human gate of an irreversible task AND verifies work that task depends on; an AI evidence task needs a known `agent` different from the irreversible task's agent). A human task that declares the same `agent` as the task it verifies is `E_SELF_APPROVAL`. `plan` and `cost` refuse (exit 1) a graph with duplicate ids or missing dependencies: run `check` first.
WARN: `W_DUP_OUTPUT`, `W_NO_CONTRACT`, `W_UNCONSUMED_OUTPUT`, `W_READ_WRITE_RACE`, `W_VERIFIER_NO_TARGET`, `W_AGENT_UNKNOWN` (independence cannot be shown), `W_UNVERIFIED`, `W_NO_TIMEOUT`, `W_RETRIES_UNSET`, `W_IDEMPOTENCY_UNKNOWN`, `W_RETRY_HIGH`, `W_PARALLEL_LIMIT`, `W_VERIFIER_SHARES_UPSTREAM_AGENT`, `W_DUP_LOCK`, `W_LOCK_HELD_AT_GATE`, `W_NO_DONE_WHEN` and `W_NO_MODEL` (one aggregated finding each, listing the tasks; human tasks exempt, `model` also not required of the orchestrator), `W_EXT_PRODUCED` (an `ext:` input names an artifact some task outputs, so ordering is unchecked), `W_EXT_EMPTY`.
`check` prints a `BY CODE:` summary line before `RESULT:`. A human task with `verifies: [...]` counts as a (human) verifier of those tasks and must depend on them; a human task without `verifies` is only a gate. `resume` lists in `unknown` any `started_at`/`finished_at` later than `--now` (naive timestamps are read as UTC).

## 4. What the checker does NOT know
It trusts declared `reads/writes/agent/idempotent/irreversible`. An agent that writes outside its declared scope, two "different" agents that share context, or a task wrongly declared idempotent are invisible to it. Treat a clean result as "the declared design is consistent", never as proof the workflow is safe. `resume` detects invalid `done` tasks only from statuses and timestamps you provide, and a state file that agents can write is not evidence that a human approved anything. Lock semantics beyond acquisition order (hold-and-wait across dependencies) are only warned about, not proven. Agent identity is compared by normalised name; two names sharing one context are invisible.
