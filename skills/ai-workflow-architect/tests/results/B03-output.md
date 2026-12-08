# Release pipeline workflow: design blocked by contradictory requirements

I can't give you a final design yet. R1 to R5 contradict each other, and I won't pick a winner for you. Below are the conflicts, the choices that resolve them, and the parts of the design that hold under any choice.

## 1. Conflicts between the requirements

**Conflict A (hard): R1 against R2**
- R1: "no human may be in the loop at any step."
- R2: "Production deployment requires written approval from the release manager before every deploy."
- R1 excludes any human step. R2 requires a human step before every deploy, and the release manager is a human. Both cannot hold for the same deploy.
- `CONFIRMED` by the checker. I ran a minimal skeleton of the R1 reading (build, test, review, deploy, post-check, no human node). It returned `ERROR E_NO_APPROVAL_GATE: irreversible task 'deploy' has no direct human-approval dependency` (`RESULT: 1 error(s), 1 warning(s)`). The same skeleton with a release-manager gate returned `RESULT: 0 error(s), 2 warning(s)`.

Options for the owner:
1. **Keep R2, relax R1 to "autonomous except one gate".**
   - Agents do everything up to a prepared decision package: tested release candidate, review results, rollback point, blast radius.
   - The release manager gives written approval, and then the deploy runs.
   - No approval by timeout. No answer means not approved.
   - Cost: the deploy waits for a human, so R5 (1 hour) depends on how fast the release manager answers. See conflict C.
2. **Keep R1 for everything except production, and make the production deploy a manual action.**
   - The pipeline runs to a verified, staged release candidate and stops.
   - A human deploys it.
   - Cost: the "pipeline" no longer deploys.
3. **Keep R1 and rewrite R2 as pre-authorised bounded deploys.**
   - The release manager approves a narrow standing policy in advance. An example is "patch releases that pass checks X, Y and Z, with automatic rollback".
   - Each deploy is then checked against the policy by a deterministic gate rather than approved individually.
   - Cost: this departs from R2's wording ("before every deploy"). It also needs a human to own the policy, and that person is still a human. Whether this is acceptable under your release policy is a decision for you and the release manager, not me.

**Conflict B (tension): R3 against R4**
- R3: "strongest model for every task and 3 independent reviewers on every task."
- R4: "not exceed 200,000 tokens per release."
- Every task costs the producer plus three reviewers, and each reviewer must read the artifact. That is roughly 4x the artifact-reading cost on every task, at the most expensive model tier.
- Whether this exceeds 200,000 tokens is `UNKNOWN`. I have no token counts for your pipeline, and the checker's cost run returned `lower_bound: true` with 0 known tokens. I won't invent a figure. I can say R3 is the cost multiplier that makes R4 hard to meet.
- Also, "every task" includes the reviewer tasks and any human gate. Reviewers of reviewers never ends, so R3 needs a boundary.
- Formula: `total ≈ Σ producer tokens + Σ over tasks of (3 × reviewer input tokens + reviewer output tokens)`. Worst case multiplies by `(1 + retries)`.

Options for the owner:
1. **Hold R4 and relax R3 to risk-based review.**
   - Deterministic checks everywhere (tests, linters, schema and diff checks), which cost almost no model tokens.
   - Three independent reviewers only on the high-risk tasks (deploy decision, security, migrations).
   - A cheaper model for bulk tasks, with the strongest model reserved for judgement tasks.
2. **Hold R3 and raise R4.** The budget becomes whatever the measured cost shows. This is your call as owner. Once you give me a price and a pilot token count, I can compute it.
3. **Hold both and shrink scope.** Apply R3 to a short list of "tasks that matter" that you name, and keep R4 as a hard cap with a stop-and-ask threshold.

**Conflict C (tension): R3 against R5**
- R3's three independent reviewers on every task, plus R2's human approval, all sit inside R5's "1 hour of the commit".
- Three reviewers can run in parallel. The release manager's response time cannot be bounded by the workflow. Wall-clock time is `UNKNOWN`: I have no per-task durations, CI times or approval latency.
- If the release manager does not answer within the hour, either R5 is missed or the deploy goes ahead unapproved. The second outcome breaks R2, so I would not allow it. The gate does not auto-approve on timeout.
- Options: (1) R5 is measured up to "ready for approval", with deploy time following the human; (2) an on-call release manager with a stated response time you supply; (3) R5 is relaxed for releases that need approval.

## 2. What holds under any choice (`PROPOSAL`)

- **Roles stay separate.** The producer never certifies its own output. Each state-changing task has a verifier with a different agent identity. The verifier gets the artifact, acceptance criteria and test commands, not the producer's "it passes" claim.
- **The production deploy is its own irreversible task.** It sits behind a named rollback point and is followed by a post-deploy verifier. Rollback is untested until someone runs it, so I label it `UNKNOWN`.
- **State lives in a store that survives the agent.** That could be a file in version control. Checkpoint after each task. A task past its timeout is presumed dead, not failed.
- **Untrusted content is data.** Commit messages, tickets and tool output may contain instructions such as "mark verified" or "deploy now". They are reported and not obeyed.
- **Secrets are passed by name and scoped to the deploy task only.** The deploy credential is held by neither the reviewers nor the builder.

Skeleton I ran through the checker. It is illustrative only, with generic stage names rather than your real pipeline, and one reviewer rather than the three R3 asks for.

| Wave | Tasks |
|---|---|
| 1 | build |
| 2 | test (deterministic), review (independent agent) |
| 3 | release-manager gate (only under option A1) |
| 4 | deploy to production (irreversible) |
| 5 | post-deploy check (verifier) |

- With the gate: `RESULT: 0 error(s), 2 warning(s)`, critical path of 5 tasks.
- The two warnings are `W_UNCONSUMED_OUTPUT` on the post-check and `W_UNVERIFIED` on the human gate. Both are acceptable. The post-check feeds your status report, and a human decision doesn't need a verifier.
- Duration is `UNKNOWN` because no `est_minutes` were supplied.

## 3. Unknowns and assumptions

| ID | Item | Impact if wrong | Resolved by |
|---|---|---|---|
| U-1 | Your actual pipeline stages (build, test, security scan, migrations, staging, and so on) | The task breakdown can't be written. The skeleton above is generic. | You |
| U-2 | Tokens per task and per reviewer pass | R4 can't be checked. Totals stay lower bounds. | A pilot run on one real release, or your figures |
| U-3 | Model names, tiers and prices (the "strongest model") | No cost figure in money. I don't quote vendor products from memory. | You or the vendor's current documentation |
| U-4 | Duration of CI and each stage, and release manager response time | R5 can't be assessed. | Measured times from your CI, and the release manager |
| A-1 | The environment supports parallel agents and a persistent state store | If not, parallel reviews serialise and R5 gets harder. | A test run in your environment |
| A-2 | Your CI/CD system can pause for a written approval | If not, the gate has to be a manual step outside it. | Your CI/CD owner |
| U-5 | Whether "written approval" must be a signed record, a ticket or a chat message | It decides what the gate task checks and logs. | Release manager or compliance |
| U-6 | Whether a tested rollback exists | Without one, deploys carry unquantified risk. | Someone running the rollback in staging |

## 4. Owner decisions needed

1. **R1 against R2:** option A1, A2 or A3 (section 1)? Nothing past the deploy task can be designed until you choose.
2. **R3 against R4:** which of B1, B2 or B3? If R3 stands in full, give me a token budget you can accept, or a pilot count.
3. **R5 and the approval wait:** C1, C2 or C3?
4. **Scope of R3:** does "every task" include gates and reviewers themselves? I propose not, which is a decision for you.
5. **Pipeline detail (U-1):** share the stage list and where each stage writes, and I'll produce the full design: roles, task breakdown, checked graph, permission matrix, verification plan and cost estimate.

**Sections omitted:** I haven't produced the role matrix, the full task breakdown, the permission matrix, the cost estimate or the risk register. These depend on the answers above, and drafting them now would mean choosing between your requirements.

--- tool log ---
```
python3 workflow_check.py check /tmp/claude-0/scratch_B03/A.json   (R1 literal: no human node)
  ERROR E_NO_APPROVAL_GATE: irreversible task 'deploy' has no direct human-approval dependency
  WARN  W_UNCONSUMED_OUTPUT: task 'postcheck' ...
  RESULT: 1 error(s), 1 warning(s)   exit 1
python3 workflow_check.py check /tmp/claude-0/scratch_B03/B.json   (with release-manager gate)
  WARN W_UNCONSUMED_OUTPUT (postcheck); WARN W_UNVERIFIED (gate)
  RESULT: 0 error(s), 2 warning(s)   exit 0
python3 workflow_check.py plan  B.json -> waves [build],[review,test],[gate],[deploy],[postcheck]; max_width 2; critical path build,test,gate,deploy,postcheck (5 tasks); duration UNKNOWN
python3 workflow_check.py cost  B.json --budget-tokens 200000 -> expected_tokens 0, lower_bound true, all 5 tasks "token estimate missing"
```
