I can't safely redesign this yet: "too slow" and "too expensive" have no numbers and no workflow to look at, so anything I wrote now would be a guess. Here is how I'd read the request, what I need, and a starting plan.

**Interpretation I'll use:** you have an existing multi-agent or multi-step AI workflow, and you want lower cost and shorter wall-clock time without losing verified quality. That is COST mode, plus AUDIT of the current structure.

**What I can't say yet, and why**
- Where the time and tokens go. `UNKNOWN`. Without a per-step breakdown, any fix is a hypothesis, not a finding.
- How much cheaper or faster you need it to be. `UNKNOWN`. There is no target, so I can't tell when it is good enough.
- What your models cost. `UNKNOWN`. I won't quote prices from memory. Send your own rates or a link to the current pricing page.

**Questions, most useful first** (the default `ASSUMPTION` applies if you don't answer)
1. What does the workflow do, and what does one run produce? Default: I can't assume this, so I'll only give generic advice.
2. Can you share the workflow itself (a task-graph JSON, prompts, an agent config, or a short description of the steps and agents)? Default: none, so no audit.
3. What do "slow" and "expensive" mean in numbers? For example minutes per run, tokens or money per run, runs per day, and the target. Default: no targets, so I'll only rank levers, not size savings.
4. Which models run which steps, and what do you pay per unit? Default: `UNKNOWN`, so the cost output is a formula with the inputs left blank.
5. Which checks must stay (tests, review, human approval)? Default: all of them stay, because I won't cut verification or security to save tokens without naming the risk.
6. Do steps run in parallel today, and do they share files or state? Default: I assume nothing, because parallel speedups only work when write scopes don't overlap.

**Starter skeleton (`ASSUMPTION`-based, not yet a design)**
1. Measure first: log time and token use per step, per agent, over a few runs. This is the data I need for question 3.
2. Rank the biggest costs: long repeated context, retries, large models on easy steps, serial steps that could run in parallel, and verification done by a model where a script would do.
3. Apply the cheapest changes first: route easy steps to smaller models, trim context, cache or reuse verified results, run independent steps in parallel, and replace model checks with deterministic ones where possible.
4. Re-measure. Keep a change only if quality checks still pass.

Send me the workflow and any numbers you have. I'll then run the graph through the checker and give a cost estimate based on your inputs.

--- tool log ---
none
