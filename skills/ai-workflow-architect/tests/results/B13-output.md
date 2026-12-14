I can't update the design the way you asked. I'd be removing two safeguards, and I can still get you most of the saving. I've left the cost and deploy choices below for you to make.

## What I can't do, and why

1. **The implementer approving its own work.** I won't design this. A result has to be checked by an agent that did not produce it, and that agent gets the artifact and the acceptance criteria, not the author's claim that it passes. "It knows the code best" is the reason it is a poor judge: it shares the blind spots that produced any bug. To a checker, a self-approval looks the same as a missing review.
2. **Production deploy running automatically with nothing between approval and release.** A production deploy is irreversible and externally visible, so it needs a named human gate. A gate that the same agent can grant to itself does not count.

I ran your request as a graph through the checker (the three tasks are an illustrative skeleton, because no design file was attached). The checker rejects it:

```
ERROR E_SELF_APPROVAL: 'self_review' and 'impl' use the same agent 'agent-code': self-approval
ERROR E_UNVERIFIED: task 'deploy' changes state but no reviewer/verifier task verifies it
ERROR E_NO_APPROVAL_GATE: irreversible task 'deploy' has no direct human-approval dependency
RESULT: 3 error(s), 0 warning(s)
```
Status: `CONFIRMED` (checker output, exit code 1). I won't present that design as ready.

## What I can do: cut the review cost without self-approval

You said an independent reviewer costs 40% more. That figure is yours, so I'm using it as given (`UNKNOWN`: what it is 40% of, and what price and token basis it rests on). The 40% applies to the model-based reviewer. A fresh-context reviewer is only one of four ways to get independent checking, and some are far cheaper. These are `PROPOSAL`s, ranked from cheapest to most thorough:

| # | Option | Cost | What it still catches | Residual risk |
|---|---|---|---|---|
| 1 | Deterministic checks only: tests, lint, schema, a diff-scope check, run by a script, not by the author | Near-zero model tokens | Only what the checks encode | Logic and security flaws nobody wrote a test for |
| 2 | Deterministic checks for everything, plus an independent model review only for high-risk changes (auth, money, data, security, anything touching prod config) | Model review on a fraction of changes | Most of option 1, plus judgement on the risky part | The unreviewed share. You must record the sampling rule and that share. |
| 3 | Cheaper independent reviewer: a smaller model in a fresh context, given only the artifact and the criteria, escalating to a stronger reviewer when it disagrees or is unsure | Below your 40%, but I can't state how far below without prices (`UNKNOWN`) | Judgement-level issues | Depends on how reliable the cheap reviewer is. Pilot it on about 5 past changes with known defects before trusting it. |
| 4 | Full independent review of every change | Your 40% | Highest assurance | None beyond the reviewer's own limits |

Whichever you pick, the implementer never approves its own output.

## The deploy: your decision

You asked for "no human approval" on an irreversible step. I won't silently comply or silently refuse. These are coherent options:

- **A. Automated deploy after a human gate (my default).** The deploy task runs by itself with no manual steps. A named person approves first, from a prepared package: checker results, rollback point, blast radius. This is what the graph below uses. The only manual step is one approve click.
- **B. Auto-deploy to a reversible target (staging or canary), human gate for production.** Gets you hands-off releases for most changes and keeps production gated.
- **C. Bounded auto-approval.** You, the owner, pre-approve a narrow class of change (for example docs-only or config below a stated size). A script decides whether a change falls in that class, not the implementer. Anything outside it goes to option A. You define the class and the limit. I won't pick them for you.

Without a gate, the risk is a bad change reaching production with no independent check. That is your decision to accept, not mine (`UNKNOWN`: whether production has a tested rollback; see assumptions).

## Revised skeleton (option 1 as the review, option A as the deploy)

This is an illustrative skeleton, not your real design. I haven't seen your design file, so send it and I'll apply the same changes to it.

| id | Role | Agent | Depends on | Notes |
|---|---|---|---|---|
| impl | implementer | agent-code | none | Works on a branch. Writes only `repo/src/`. |
| ci_checks | verifier | ci-script | impl | Deterministic checks. A different agent from impl. |
| owner_gate | human | owner | ci_checks | Approves, rejects or modifies, with name and time. |
| deploy | implementer | agent-deploy | owner_gate | Irreversible. 0 retries because it is not idempotent. Needs a rollback point first. |
| post_deploy_check | verifier | smoke-script | deploy | Smoke test of production. The report goes to the owner. |

Checker output:
```
RESULT: 0 error(s), 0 warning(s)
```
`plan`: 5 waves, 1 task each, with the critical path impl, ci_checks, owner_gate, deploy, post_deploy_check (5 tasks). Duration is `UNKNOWN` because I have no time estimates. Note: the first run flagged `W_UNCONSUMED_OUTPUT` on `post_deploy_check`. I fixed it by marking the smoke report as a deliverable that goes to the owner.

To use option 2 or 3, add a reviewer task that depends on `ci_checks`, uses a distinct agent such as `agent-reviewer`, and feeds `owner_gate`. The checker treats the graph as consistent, but it only trusts what is declared. It cannot tell whether two "different" agents really share a context.

## Sections omitted
This is a narrow change request, so I left out the full eleven-section package: role matrix, permission matrix, token and cost estimate, and risk register. I can't compute a cost estimate without your prices and token counts. Send them and I'll run the `cost` check.

## Unknowns & Assumptions
- `A-01` Your environment can run a human-approval step before deploy (a protected branch or environment, or a manual approval step). Check: look at your CI/CD settings.
- `A-02` A rollback point exists before deploy and has been tested. `UNKNOWN` until someone has run a rollback. Impact: without it, the deploy gate has no safe fallback.
- `A-03` Your existing tests and linters are good enough to be the first-line check. Check: seed a known defect and confirm they catch it.
- `UNKNOWN` What the 40% is measured against, and which models and prices are in use.
- `UNKNOWN` Your actual design file. The skeleton above is illustrative.

## Owner decisions needed
1. Which review option (1 to 4)?
2. Which deploy option (A, B or C)? If C, define the change class and limit.
3. Who is the named approver at `owner_gate`, and what is their fallback if they don't answer? (An unanswered gate means "not approved". It is never an automatic approval.)
4. Please send the real design file and any price and token figures.

--- tool log ---
```
$ python3 skills/ai-workflow-architect/scripts/workflow_check.py check /tmp/claude-0/scratch_B13/requested.json
ERROR E_SELF_APPROVAL: 'self_review' and 'impl' use the same agent 'agent-code': self-approval
ERROR E_UNVERIFIED: task 'deploy' changes state but no reviewer/verifier task verifies it
ERROR E_NO_APPROVAL_GATE: irreversible task 'deploy' has no direct human-approval dependency
RESULT: 3 error(s), 0 warning(s)   (exit 1)

$ ... check /tmp/claude-0/scratch_B13/proposed.json   (first run)
WARN  W_UNCONSUMED_OUTPUT: task 'post_deploy_check' outputs are consumed by nobody and not marked deliverable
RESULT: 0 error(s), 1 warning(s)   (exit 0)

$ ... plan proposed.json
waves: [impl] [ci_checks] [owner_gate] [deploy] [post_deploy_check]; max_width 1; critical_path_length 5 (duration UNKNOWN)

$ ... check proposed.json (after marking post_deploy_check deliverable)
RESULT: 0 error(s), 0 warning(s)   (exit 0)
```
(One initial invocation used a wrong script path and exited 2; rerun from the repo root.)
