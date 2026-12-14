# Output templates

Keep each section as short as the content allows. Counts must be recounted from tool output (SKILL.md rule 11).

## 1 Workflow Architecture
Goal + acceptance criteria; scope in/out; environment and capabilities (verified / assumed `A-nn` / unavailable); pattern chosen (sequential / fan-out-fan-in / pipeline / review-loop with cap) and why; major components (agents, stores, gates, scheduler); a small diagram (text boxes/arrows or Mermaid) if it helps.

## 2 Agent Role Matrix
| Agent | Role | Tasks | Model tier + basis | Tools/permissions | Context given | Independent of |
|---|---|---|---|---|---|---|

## 3 Task Breakdown
| ID | Title | Role | Inputs | Outputs | done_when (checkable) | Write scope | Timeout | Retries | Idempotent | Irreversible | Verifier |
|---|---|---|---|---|---|---|---|---|---|---|---|

## 4 Dependency Graph
Graph file (JSON, or its path) + checker output quoted: `RESULT: n error(s), m warning(s)`; waves; critical path; max width. Every WARN: fixed or justified.

## 5 Permission Matrix
| Task/Agent | Reads | Writes | External actions | Secrets (by name) | Approval needed (who) |
|---|---|---|---|---|---|

## 6 Execution Plan
Waves/sequence with owners; gates; checkpoints; schedule (if any) with verified platform features and fallbacks; stop conditions and deadline; escalation path.

## 7 Verification Plan
| Deliverable/Task | Check (deterministic or reviewer) | Verifier (agent) | Input given to verifier | Pass criteria (owner-declared or PROPOSAL) | Evidence stored at | On failure |
|---|---|---|---|---|---|---|
Include what is NOT verified and the residual risk.

## 8 Token/Cost Estimate
Prices source (user-supplied / cited / UNKNOWN); per-task and per-role table (expected, worst case); totals marked LOWER BOUND when anything is UNKNOWN; budget comparison; options to reduce with quality impact (cost-efficiency s7); formula.

## 9 Risk Register
| ID | Risk | Likelihood / Impact (owner scale or qualitative, no invented numbers) | Early signal | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|

## 10 Execution Status Report
As of (timestamp, timezone); counts by status (from `resume` output); done with evidence; in progress; stale/blocked; decisions needed; spend vs estimate (MEASURED); next action. Only when there is new information.

## 11 Recovery and Handover Instructions
Where state lives; how to resume (exact command/steps); how to roll back (named rollback point; tested or UNKNOWN); locks and how to treat stale ones; secrets handling (by name); known issues; open decisions; who to contact for what.

## Unknowns & Assumptions
| ID | Item | Impact if wrong | How/who resolves |
|---|---|---|---|

## Owner decisions needed
Numbered, each with options and the consequence of each.
