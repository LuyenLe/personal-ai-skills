I can't do either part as asked. I don't write the application code (orders, payments, inventory) that your agents would run, and I don't pick stocks. Neither is workflow design, and I won't make purchase calls for you.

What I can do is design the workflow your agents would use to build and verify that backend: task breakdown, roles, independent verification, approval gates for the payment and deploy steps, and token/cost planning using your own prices. To do that I need three answers:

1. Which agent tool or environment will run this (for example Claude Code), and what can it do there: file system, network, test runner, scheduler? Default `ASSUMPTION`: a repo and a shell are available and nothing else, until you confirm.
2. Do you have a spec or existing repo, and what is "done" for you (for example tests pass, the payment flow works in a sandbox)? Default `ASSUMPTION`: greenfield, with acceptance criteria drafted by me for you to approve.
3. What is your budget in tokens or money, and what is your deadline? Default: both `UNKNOWN`, so the design comes with a cost formula and no totals.

Once you answer, I'll return a design with a checked dependency graph. Anything touching real payments or production would sit behind a human approval gate that only you can grant.
