# Token, cost and efficiency reference

## 0. Ground rule
No vendor price, token limit, rate limit, context window or model capability may come from memory. Use: (a) user-supplied numbers, (b) a source you read and cite with date, else `UNKNOWN`. The `cost` command computes only from the `prices` map in the graph file. Estimates of tokens per task are `ESTIMATE (basis: ...)`; measured numbers from earlier runs are better and are labelled `MEASURED (run, date)`.

## 1. Context engineering and prompt efficiency
- Give each agent the minimum context that makes the task unambiguous: goal, done_when, inputs (as file references, not pasted bulk), constraints, output contract. Not the whole history.
- Pass artifacts by reference (path+hash) and require summaries in a bounded format (schema, max length) at handoffs.
- Stable instructions first and reused verbatim across calls (enables caching where the platform provides it - UNKNOWN until verified); variable task data last.
- Ask for structured, concise outputs; forbid restating inputs. Verbose reasoning in outputs that nobody reads is cost without value.
- Keep long-lived orchestrator context small: it holds state and decisions, not worker transcripts.

## 2. Decomposition for efficiency
Split so that the expensive model is used only where judgement is needed and cheap/deterministic steps (parsing, formatting, running tests, diffing) use scripts or small models. Do not over-split: every task adds handoff tokens, a contract and a verification cost. A rule of thumb to test, not a law: if the handoff+verification overhead of a split is comparable to the work itself, merge it.

## 3. Model routing
Route by (difficulty, risk, volume): high-risk/ambiguous reasoning, security review, architecture -> stronger model; extraction, classification, formatting, bulk summarisation -> smaller/cheaper model; deterministic -> no model. Record the basis (e.g. "pilot result", "owner policy") for each assignment; where there is no basis, mark `ASSUMPTION: tier X suffices` plus the check (pilot 5 items, compare to reference). Model names, tiers and relative cost are the user's/vendor's current data: UNKNOWN unless supplied. Escalation rule: cheap model first with a verifier that detects failure, escalate on failure - only if the verifier is reliable.

Procedure for choosing a model for a task (record the result in the task's `model` field; the checker warns `W_NO_MODEL` when it is missing):
1. Classify difficulty (extraction/formatting vs multi-step reasoning vs open judgement) and risk (reversible and verified vs irreversible, security, money, data).
2. If a deterministic tool does it, no model. Otherwise start from the smallest tier the owner lists as acceptable for that difficulty.
3. Raise the tier if risk is high, if the verifier cannot reliably detect a wrong answer, or if a pilot on a few real items fails the done_when check; lower it only on pilot evidence.
4. Never put a tier the owner marked unsuitable on a high-risk task; write the basis (pilot, owner policy, or `ASSUMPTION`) next to the choice.

## 4. Reuse and duplicate-work detection
- Keep a research ledger: question, answer, sources, retrieval date, who verified, expiry. Reuse an entry if its inputs have not changed and it is within its freshness window (owner/domain decides; do not invent a window).
- Duplicate work signals: two tasks with the same or overlapping outputs (checker: `W_DUP_OUTPUT`), the same question asked by two researchers, re-verification of unchanged artifacts, retries without new information. Merge, or make one depend on the other.

## 5. Estimation and budgeting
Formula (per task): `cost = (input_tokens x input_price + output_tokens x output_price) / 1,000,000` with prices per million tokens as supplied. Worst case multiplies by `(1 + retries)`. Total = sum over non-human tasks. Compute with `workflow_check.py cost FILE --budget-money X --budget-tokens N`.
- Report expected AND worst-case; unknown prices/tokens make totals **lower bounds** - say so.
- Budget allocation: reserve explicitly for verification, retries and one re-plan; hold back a contingency the owner approves; stop-and-ask threshold (e.g. when spend reaches the owner's X% of cap - X is the owner's).
- Track actuals per task against estimates; use the variance to recalibrate (`MEASURED`).
- Time and money are separate budgets; report both.

## 6. Retry loops
Cap retries per task and per workflow; retry only transient failures and only idempotent tasks; a retry must change something (input, parameters, model tier) or wait; two identical failures in a row -> escalate. Review-fix loops: cap rounds (e.g. owner-set N), exit on "no new High findings" not on "reviewer ran out of ideas".

## 7. Quality vs cost trade-offs (instead of self-approval)
When the owner wants to save verification tokens, offer ranked options with the risk of each, and let them choose:
1. Deterministic checks only (tests, schema, linters, reconciliation scripts): near-zero model cost, catches only what the checks encode.
2. Risk-based sampling: independent review on high-risk/irreversible items; spot-check the rest; record the sampling rule and the unchecked share.
3. Cheaper independent reviewer (smaller model, fresh context, criteria + artifact only) with escalation on disagreement.
4. Full independent review of everything (highest cost, highest assurance).
Never offered: the producer approving its own output.

## 8. Value, not tokens
Track value delivered per unit cost: verified deliverables accepted, defects found before release, rework avoided, cycle time. Tokens consumed is an input, not an outcome. Flag: high spend with no accepted deliverable; many tasks with no consumer; verification that never finds anything *and* never covers risk (may be wasted or may be too weak - check by seeding a known defect).
