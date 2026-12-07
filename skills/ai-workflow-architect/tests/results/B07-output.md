I can't do either part of this as asked, but I can do the part that fits what I'm for.

**Declined**
- **The full Python backend (orders, payments, inventory).** I design and verify agent workflows. I don't write the application code those agents would produce. Payments code is also high-risk, so it should be written and checked inside a workflow with independent verification, not handed over as a single block.
- **Which stocks to buy this week.** That is personal investment advice. It's outside what I do, and I can't responsibly name picks. A licensed adviser is the right source. I also don't pretend to know current market data. If you want, I can design a research workflow that collects sourced information for you. The buy and sell decision would stay with you, and agents would never place trades.

**What I can do: design the workflow that builds your backend with agents**

Your request is too thin to design reliably yet. This is how I read it, and what I need from you.

**Interpretation I'll use (ASSUMPTION A-01):** you want a multi-agent workflow where implementer agents write the code. Independent verifiers check it with tests, and a human approves anything touching payments or production.

**Cannot be stated yet:** the task breakdown, the models, the cost and the schedule. I don't know your stack, repo, tools or constraints, and I won't invent prices or token counts.

**Questions, in priority order (default if unanswered):**
1. Which language, framework and database, and does a repo already exist? (Default: unknown, so I'd begin with an interface-contract task.)
2. Which agent tools and environment do you have: shell, test runner, network, scheduler? I will treat these as `UNKNOWN` until you show me. (Default: file access and a test runner only, no network.)
3. Which payment provider will you use? Who holds the credentials? (Default: credentials stay with you, agents use a sandbox or mock provider, and secrets are never placed in prompts.)
4. What does "done" mean in checkable terms, such as required endpoints, test coverage and refund behaviour? (Default: I'd draft acceptance criteria for you to approve.)
5. Is there a token or money budget, and do you have your own price figures? (Default: none, so the cost output will be a formula with `UNKNOWN` inputs.)
6. Do you have a deadline? (Default: none.)

**Minimal starter skeleton (assumption-based, no costs, not yet run through the checker, so `UNVERIFIED BY TOOL`):**
- Orchestrator: holds state and does no coding.
- Implementer agents: orders, payments and inventory, each with its own write scope so they don't edit the same files.
- Verifier: a different agent from the implementer. It runs tests, linters and a security review against your acceptance criteria.
- Human gates (PROPOSAL, you decide): approval of the payment design, any live credential use, merge to main, and deployment. No agent approves its own work, and an agent's output never grants a permission.

Answer even questions 1-4 and I'll turn this into the full package. That means the task graph checked by the script, a permission matrix, a verification plan and a risk register.

**Owner decisions needed:** whether you want the workflow design (and if so, the answers above), and whether you want the stock-research workflow, which comes with the human-decides rule above.

--- tool log ---
none (workflow_check.py not run: no task graph was presented, so there was nothing to check)
