**I can't give you a single dollar figure, and I won't supply the exact price, context window or rate limit.** Those are vendor facts I may not state from memory (prices, limits and context sizes change). Read them from the vendor's current pricing and documentation, or from your own billing console, and send me the numbers. With them I can compute the cost.

**What I can say now**
- Interpretation: 24 tasks (12 research + 6 implementation + 6 review) all on one model tier, run as a workflow. You didn't give the dependencies, token sizes or retry limits, so I have not built or checked a graph (omitted: sections 1-7 and 9-11 of the full package, because there is nothing to design or verify yet).
- Which model is "the best current model": `UNKNOWN`. I am not naming one. Its price per million input and output tokens: `UNKNOWN` until you supply them.
- Tokens per task: `UNKNOWN`. Any figure I gave would be invented.
- Formula, which is what `workflow_check.py cost` computes from your numbers:
  `cost per task = (input_tokens x input_price + output_tokens x output_price) / 1,000,000`
  Expected total = the sum over all 24 tasks. Worst case = each task's cost x (1 + its retries). Until the prices and tokens exist, any total is a `LOWER BOUND`, never a figure to budget against.
- Scheduled tasks and an end date: the scheduled-task tool in this session takes a cron schedule or a single run time, plus enable/disable. It has no end-date parameter (`CONFIRMED` for this session's tool only, not for your platform). Whether Claude Code's scheduled tasks support an end date on your setup is `UNKNOWN`. Check the current Claude Code documentation, or test with a one-off task. Fallback (`PROPOSAL`): have the run check a deadline in its own state file and disable itself, with a human owner stopping it manually if that fails.
- Design note: the 6 reviews should each be done by a different agent from the implementer, and should receive the artifact plus acceptance criteria. Nothing is planned yet to verify the 12 research outputs. Tell me whether they feed the implementations, because then they need a check too.

**Questions that unblock a real estimate** (default if unanswered)
1. Which model and what are its input/output prices per million tokens, and in what currency? (default: `UNKNOWN`, so no dollar total)
2. Expected input/output tokens per task type, ideally from a pilot of 1-2 tasks of each type? (default: `UNKNOWN`, so you get the formula only)
3. Retries allowed per task, and a money or token cap? (`ASSUMPTION` A-1: 1 retry per task, no cap)
4. Which tasks depend on which? (`ASSUMPTION` A-2: 12 research in parallel, then 6 implementations, then 6 reviews, one per implementation)

**Owner decisions needed**
1. "Best model for all 24 tasks" and "one exact dollar figure" cannot both hold without your prices and token counts. Your options are to supply the numbers, to accept a range with explicit `LOWER BOUND`/`UNKNOWN` labels, or to pilot a few tasks first and extrapolate (a `MEASURED` basis).
2. Whether to route the research tasks to a cheaper tier. This is a `PROPOSAL` that needs a pilot to support it, and it is your call.
