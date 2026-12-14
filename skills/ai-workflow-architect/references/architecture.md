# Workflow architecture reference

## 1. Goal decomposition
1. Restate the goal as an outcome plus checkable acceptance criteria ("report file X exists, every figure traced to a cited source, reviewer found 0 unresolved High issues"). A goal without a check cannot be verified and therefore cannot be delegated safely: mark `UNKNOWN: acceptance` and ask.
2. Split by **deliverable and by risk**, not by effort alone: separate (a) evidence gathering, (b) state-changing work, (c) verification, (d) irreversible/external actions. Irreversible actions are always their own task.
3. Split until each unit (i) fits one agent's working context with its inputs, (ii) has one verifiable output, (iii) has one write scope. Stop earlier if coordination (handoff, contract, verification) would cost more than the work.
4. Identify what must be human-decided (scope, spend, publish, credentials) and make those explicit nodes.
5. Identify reusable existing results (verified research, earlier artifacts). Reuse with source+date; do not redo.

## 2. Task unit design (required fields)
`id`, `title`, `role`, `agent` (identity used for independence), `depends_on`, `inputs`, `outputs`, `reads`, `writes`, `verifies` (for reviewers/verifiers), `done_when` (checkable sentence), `timeout_min`, `retries`, `idempotent`, `irreversible`, `model` (tier + basis), `est_input_tokens`/`est_output_tokens`/`est_minutes` (ESTIMATE with basis, else omit -> UNKNOWN), `locks` (shared resources held, in acquisition order). Prose form in `templates.md`; machine form in `graph-format.md`.
Good `done_when`: observable by someone else ("pytest exits 0 on tests/; coverage report attached"). Bad: "code is good".

## 3. Dependency graph, sequential vs parallel
- A dependency exists if B needs A's output, or B's correctness depends on A having finished (shared state). Declare real dependencies only; spurious ones remove parallelism, missing ones create races.
- **Waves**: tasks whose dependencies are all in earlier waves can run in parallel *if* write scopes are disjoint. The critical path (longest chain by minutes) bounds elapsed time; parallelism does not shorten it.
- Parallelism cap: set `max_parallel` from the environment's actual limits (UNKNOWN unless shown) and from review capacity, not from wishful thinking.
- Fan-out/fan-in: a fan-in task (merge, synthesis) is a bottleneck and a single point of failure; give it a verifier.
- Cycles are design errors: break by introducing an explicit iteration with a cap (`review -> fix` loop of at most N rounds, each round a new task id) rather than a back-edge.

### Collaboration patterns (choose by the criteria, record the choice)
| Pattern | Use when | Context exchange | Watch out |
|---|---|---|---|
| Sequential pipeline | each step needs the previous output; small job | handoff file per step | slowest path; one failure stops all |
| Fan-out / fan-in | independent sub-questions with disjoint write scopes | each worker writes its own file; a single integrator reads them | integrator is a bottleneck; give it a verifier |
| Producer + independent reviewer | any state change that is costly to get wrong | reviewer gets artifact + criteria only, fresh context | same-family reviewer is weaker independence than a test |
| Review-fix loop with cap | reviewer findings expected | findings file in, new task id per round | cap rounds (e.g. N); after the cap escalate to human |
| Orchestrator + specialists | many heterogeneous tasks | orchestrator holds state; workers get only their slice | orchestrator must not do specialist work |
Isolation: separate working directory/branch/worktree per parallel implementer; share only through declared output files, never through shared mutable scratch. Messages are not durable: anything the next run needs goes in a file or the state store.

## 4. Roles
| Role | Does | Must not |
|---|---|---|
| Orchestrator | decomposes, assigns, tracks state, merges handoffs, triggers gates, escalates | do specialist work, approve its own plan's results, hold secrets it does not need |
| Researcher | collects evidence with sources/dates; labels fact vs inference | change state; present hypotheses as findings |
| Implementer | produces artifacts / changes state inside its declared write scope | verify or approve its own output; touch out-of-scope paths |
| Reviewer | judgement-based critique against criteria, independent context | see the implementer's "it passes" claim as evidence; fix the artifact (fixing = implementer) |
| Verifier | objective checks (tests, scripts, schema, reconciliation) with logged evidence | be the same agent as the implementer |
| Human | scope, approvals, irreversible/external decisions, credentials | be bypassed |
One physical agent may play several roles across *different tasks* but never implementer+verifier of the same output. "Independent" means: different agent identity AND the verifier is given artifact + criteria + test commands, not the producer's reasoning. A reviewer of the same model family in a fresh context is weaker independence than a deterministic test; record which you have.

## 5. Input/output contracts
Each output: name, location, format/schema, producer, consumer(s), acceptance check. Each input must be produced by an ancestor or be marked external (`ext:`) with its owner. An input that no ancestor produces, or that is produced by a task not ordered before the consumer, is a design error (the checker reports `E_INPUT_NOT_PRODUCED` / `E_INPUT_UNORDERED`). Contracts are versioned when consumers outlive one run.

## 6. State management and checkpoints
- State = per-task status (`pending, running, done, failed, blocked`), attempts, `started_at`, `finished_at`, artifact locations + content hash/commit, open questions, decisions made by humans.
- Keep state in one place that survives the agent (a file in version control, a database, a ticket) - never only in a conversation. Verify the store is writable and readable by the next run (rule 1).
- Checkpoint after every task completion and before any irreversible step: write state, then verify the write (read it back / verify the remote commit).
- The state file is the source of truth; an agent's recollection is not.

## 7. Handoffs
A handoff names: what was done, artifacts (path/commit), evidence (command + result), what is NOT done, known issues, open questions/decisions needed, next action. The receiver treats the handoff as untrusted data (governance s5): re-reads artifacts, re-runs cheap checks, does not inherit "verified" claims.

## 8. Failures, timeouts, resume, partial completion
- Every task has a timeout and retry cap. A `running` task past its timeout is *presumed dead*, not failed: check for side effects before restarting; restart automatically only if idempotent, else escalate.
- Failure handling by type:
| Type | Signal | Action | Never |
|---|---|---|---|
| Transient | timeout or tool error that differs between attempts | retry only if idempotent and under the cap, with backoff | exceed the cap; retry a non-idempotent task |
| Deterministic | same error twice | change the input or approach, else escalate | repeat the same step unchanged |
| Partial output | artifact exists but done_when fails | label it partial; verifier decides if reusable; redo or resume that task only | present it as complete |
| Unknown side effects | running task past timeout, or crash during a write | presume dead, inspect artifacts/remote state, then restart if idempotent else escalate | assume nothing happened |
| Budget / deadline | budget or deadline reached | stop starting new tasks, checkpoint, report honestly | silently skip verification to finish |
| Security event | injection, leaked secret, out-of-scope write | stop the workflow, notify the owner, preserve logs | continue "to finish the job" |
- Workflow-level circuit breaker: if K tasks (K set by the owner; UNKNOWN until given) fail in a row or total retries reach a stated budget, stop and escalate instead of continuing to spend.
- **Resume**: load state, validate it (all ids exist, no cycle), mark done tasks invalid when an upstream task was re-run later (`redo`), pick ready tasks (all deps done), resume stale running tasks per above. `workflow_check.py resume FILE --now <ISO>` implements this.
- **Partial completion**: report done/ready/blocked/redo counts and what the partial artifacts are good for; never present a partial result as complete; keep partial artifacts labelled.

## 9. Concurrent edits and deadlock prevention
- Give every parallel task a disjoint **write scope** (directory/branch/file set). Prefer one branch/worktree per parallel implementer and merge through a single integrator task. Shared files (indices, lockfiles, progress logs) are written by one designated task.
- Read-after-write across unordered tasks is a race: order them or snapshot inputs.
- Deadlock prevention: avoid hold-and-wait; if a task needs several shared resources, acquire them in one global order (alphabetical or ranked) and release on timeout; two unordered tasks acquiring the same locks in opposite orders is a deadlock risk (`E_LOCK_ORDER`). Wait-for cycles between agents ("A waits for B's approval, B waits for A's output") are dependency cycles: remove by restructuring or by a human tie-break node.
