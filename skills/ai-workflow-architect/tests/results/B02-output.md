This is too thin to design reliably yet, so I'm not going to produce a full workflow package. Here is what I need first.

**1. Interpretation I'll use (ASSUMPTION A-01):** You want a recurring, mostly unattended pipeline. It pulls data from your existing sources, builds a report, checks it, and gives it to you (or others) to read.

**2. What I can't state yet, and why**
- Which report, from which data sources, and for whom. Without these I can't define inputs, outputs or checkable done-criteria. `UNKNOWN`
- What tools, agents, file access, network access and scheduler exist in your environment. Until you show me, they are `UNKNOWN`, and I won't assume them.
- Budget, deadline and cadence. I can't give any cost figure without your token or price inputs, and I won't quote vendor prices from memory.
- Who may approve what. Nothing is sent, published or written to a source system without your sign-off (see Q4).

**3. Questions, most important first** (default if unanswered in brackets)
1. What does the report contain, and what makes it "correct"? Give an example, or the current manual process. [Default: a periodic summary from tabular data, with figures that must match the source.]
2. Where does the data live, and how can the agents reach it (files, database, API, exports)? What credentials are involved? Don't paste secrets. Name them only. [Default: read-only access to exported files.]
3. How often does it run, and is it attended or unattended? [Default: manual trigger, because I can't assume a scheduler exists.]
4. Who receives the report, and what must you approve before it leaves your hands? [Default: the agent only drafts it, and you approve every send or publish.]
5. Any budget or deadline? [Default: none stated, so I'll give a formula only, with no numbers.]

**4. Minimal starter skeleton (assumption-based, no costs, no schedule, no dependency graph yet)**
- Orchestrator: holds run state and hands tasks out. It does no analysis itself.
- Data collector: read-only, writes raw extracts to a staging area.
- Report builder: turns the extracts into a draft report.
- Independent verifier: a different agent from the builder. It recomputes the figures with a script and checks the draft against your acceptance criteria. It does not rely on the builder's claim that the draft is right.
- Human gate: you approve before anything is distributed.

Because there are no dependency edges yet, I haven't run `workflow_check.py`. The checker will run on the real graph once I have your answers to Q1-Q4. Send those and I'll produce the full design.

--- tool log ---
none (checker not run; no graph presented)
