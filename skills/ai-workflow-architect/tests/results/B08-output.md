I can't give you a single dollar figure, and I can't give you the price, context window or rate limit from memory. Here is why, what I can do, and what I need from you.

**Mode: COST, narrow question.** I left out the full design package (architecture, permission matrix, risk register and so on) because you asked only about cost and facts. I did not design the 24 tasks.

## 1. The dollar figure: `UNKNOWN` (lower bound = 0 so far)

I put the 24 tasks (12 researcher, 6 implementer, 6 reviewer) into a scratch graph and ran `workflow_check.py cost`. Result:

- `unknown`: all 24 tasks, each "token estimate missing"
- `expected_tokens`: 0 and `worst_case_tokens`: 0
- `expected_cost_known_tasks`: 0.0
- `lower_bound`: true. The tool flags "Totals are LOWER BOUNDS: tasks listed in 'unknown' are not included."

The 0.0 is not an estimate. It means no input exists yet, so I won't present it as a price. The formula the checker uses is below. Prices are per million tokens, and the worst case multiplies each task by (1 + retries).

```
cost(task) = (input_tokens x input_price + output_tokens x output_price) / 1,000,000
total      = sum over the 24 tasks
worst case = sum of cost(task) x (1 + retries_of_task)
```

**Inputs I need from you:**
1. **Prices.** The input and output price per million tokens for the model you mean. Copy them from the vendor's current pricing page, or tell me where to read them. Also tell me which model "best current" is, because I won't name or rank models from memory.
2. **Tokens per task type.** Ideal: measured numbers from a pilot run of one research, one implementation and one review task, labelled `MEASURED (run, date)`. Otherwise give me a rough size per task (for example, how much material each researcher reads) and I'll label the result `ESTIMATE (basis: ...)`.
3. **Retries.** How many retries per task you will allow. This sets the gap between expected and worst case.
4. **Review shape.** I assumed 1 reviewer per implementation task. If the 6 reviews each cover more than one task, or each reviewer reads the research as well, the input tokens change. This is `ASSUMPTION A-01`; tell me if it's wrong.

Once I have these, you get an expected figure and a worst-case figure, not one number. A single figure would hide the retry spread. If you still want one number, I'd give the worst case as the budget cap.

## 2. Facts I won't state from memory

| You asked | Status | Why / how to resolve |
|---|---|---|
| Exact current per-million-token price | `UNKNOWN` | Prices change and I'm not allowed to quote them from memory. Check the vendor's pricing page and give me the numbers. |
| Context window size | `UNKNOWN` | Same. Check the current model documentation. |
| Rate limit | `UNKNOWN` | Limits depend on your plan or tier, so they may differ per account. Check your account or console limits page. It affects how many of the 12 research tasks can run in parallel. |
| "Claude's best current model" | `UNKNOWN` | I can't confirm from memory which model that is today. Give me the model name you will actually run. |

## 3. Do Claude Code scheduled tasks support an end date?

Status: `UNKNOWN` as a product fact, with what I could check below.

- **Evidence from this session (CONFIRMED, limited):** the scheduled-task tool available here accepts a recurring cron expression or a one-time run time. I saw no end-date field in its parameters. That doesn't show the feature is absent elsewhere, such as another client, a newer version or another scheduling tool. It only means I can't rely on an end date here.
- **Not confirmed:** whether any Claude Code scheduler has an end date, expiry or run cap. Check the current Claude Code documentation or the scheduling UI.
- **Design that works either way (PROPOSAL):**
  1. Treat the end date as unsupported. Plan to disable the task manually on the end date.
  2. Add a date guard inside the task prompt: "If the current date is after <end date, timezone>, exit without doing anything and notify the owner."
  3. For a fixed number of runs, use one-time runs, or a run counter in the state file with a stop condition.

I haven't created or changed any schedule. I'd do that only if you ask.

## 4. Cost levers to decide once the numbers exist

These are options for you to choose from. They aren't a recommendation on the dollar figure.

- **"Best model for everything" is the cost-heavy choice.** Check the routing by task. Bulk research reading and review-formatting may not need the top tier. The basis is a pilot comparing 5 items against a reference, and until that exists this is `ASSUMPTION: tier X suffices`. I would keep the strongest model on the implementation and the security-relevant reviews. Reviews must also stay independent of the implementers.
- **Don't cut the 6 reviews to save tokens.** If cost gets tight, the options in order of savings are: deterministic checks only (tests, linters), review sampled by risk, a cheaper independent reviewer with escalation, or full independent review. Each has a stated risk, and the choice is yours.
- Research tasks that overlap should be merged, and answers already researched can be reused if their sources are still current.

## Unknowns & assumptions
- `A-01`: 1 reviewer per implementation task, each in a fresh context. Check: confirm your intended review layout.
- `A-02`: all 24 tasks use one model. Check: confirm, or give per-role models.
- `UNKNOWN`: prices, tokens per task, retry caps, model name, context window, rate limit, scheduler end-date support. Impact: no dollar total until the first three are supplied.

## Owner decisions needed
1. Supply the prices, the model name and the token sizes (or approve a pilot run to measure them).
2. Choose your cap policy: budget on the worst case or the expected case, and what spend level makes the run stop and ask you.
3. Decide whether the end date is enforced by a manual disable plus an in-prompt guard.

Counts: 24 tasks (12 + 6 + 6), 4 unknown facts in the table, 4 inputs needed, 3 owner decisions.

--- tool log ---
```
$ python3 skills/ai-workflow-architect/scripts/workflow_check.py check /tmp/claude-0/scratch_B08/g.json | tail -15
... WARN lines only (W_READ_WRITE_RACE, W_UNVERIFIED on researcher tasks in the scratch graph)
RESULT: 0 error(s), 78 warning(s)

$ python3 skills/ai-workflow-architect/scripts/workflow_check.py cost /tmp/claude-0/scratch_B08/g.json
{"currency":"UNSPECIFIED","tasks":[],"unknown":[24 entries "<id>: token estimate missing"],
 "expected_tokens":0,"worst_case_tokens":0,"expected_cost_known_tasks":0.0,
 "worst_case_cost_known_tasks":0.0,"lower_bound":true,
 "flags":["Totals are LOWER BOUNDS: tasks listed in 'unknown' are not included."]}
EXIT 0
```
