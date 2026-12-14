# Workflow design: 10-page research brief "How small businesses can safely adopt AI agents"

Mode: DESIGN, with GOVERN and COST parts and a recovery plan. All 11 sections are included because you asked for roles, tasks, graph, verification, permissions, cost, risks and resume. Section 10 (Execution Status) is "not started".

Evidence labels: `CONFIRMED` (checker output or something I observed), `ASSUMPTION` (numbered A-nn), `UNKNOWN`, `PROPOSAL` (my recommendation, you decide). Today is Monday 2026-12-07 in this session, so "Friday" means 2026-12-11. Your time zone is UNKNOWN.

Two things to know first:
- **Cost cannot be given as a number.** You have no prices, and I will not quote vendor prices from memory. I give the formula, the structure, and a pilot that produces measured numbers (section 8).
- **There is a tension in your constraints** (section "Owner decisions", D1): "every factual claim ... reviewed" versus "3 hours of my own review time". I do not pick a side. The design works with either reading.

---

## 1 Workflow Architecture

**Goal.** A 10-page Markdown research brief that lives in your private repo and is not published to the public blog.

**Acceptance criteria.** Each is checkable. Items marked `UNKNOWN` need your definition at gate h0.

| # | Criterion | Check |
|---|---|---|
| AC1 | The file exists on the agreed branch of the private repo, and its hash equals the hash you approved | v4 (deterministic) |
| AC2 | Every factual sentence carries a claim ID `[C-nnn]`. Every ID resolves to a ledger entry with URL, retrieval date and a saved excerpt. Opinions and recommendations are tagged `[REC]` and are not counted as sourced facts | lint script (tl/tlv), run by v1, v2, v3 |
| AC3 | An independent agent re-checked each claim against its source. 0 unresolved High findings | c1-c4, v2, v3 |
| AC4 | Length is "10 pages". Page definition is `UNKNOWN`: please give a word range or a rendering rule | lint script, once you define it |
| AC5 | You approved it by name and hash | h2 |
| AC6 | The target repo is confirmed private before publish and again after | v3, v4 |

**Scope out.** The public blog, any third-party contact, and any change to repo settings. Writing application code is out of scope. The only code is one small lint script, specified in task `tl`.

**Pattern.** Fan-out and fan-in with a pipeline per section, then a review-fix loop capped at 2 rounds (1 agent round, 1 owner round).
- 4 parallel section lanes: research, then draft, then independent fact-check.
- One integrator merges the lanes.
- Deterministic lint plus an independent whole-document reviewer.
- Your review on Friday, then a separate publish gate.

The 4-section split is a `PROPOSAL` that you approve at h0. Fewer sections means less parallelism and less coordination cost.

```
h0 owner --> o1 orch --> r1..r4 (research, parallel) --> d1..d4 (draft) --> c1..c4 (fact-check)
              |--> tl (lint script) --> tlv (seeded-defect test) --------^ (c, v1..v3 use it)
c1..c4 --> m1 integrate --> v1 lint  + rv1 reviewer --> fx1 (round 1) --> v2 --> h1 OWNER REVIEW (Fri)
h1 --> fx2 (round 2) --> v3 --> h2 OWNER PUBLISH GATE --> p1 merge to private repo --> v4 post-check
```

**Capability check (rule 1).** I cannot see your environment. Everything below is `UNKNOWN` until shown by your tool list or a probe. Each has a fallback.

| ID | Assumption | Check (harmless, read-only first) | Fallback if false |
|---|---|---|---|
| A-01 | Subagents can run in parallel in your Claude Code setup | Start 2 trivial subagents, see if they overlap | Run lanes sequentially. Same design, longer elapsed time |
| A-02 | Subagents can read the web | One fetch of a harmless page | You supply a source pack (PDFs/URLs). Research is limited to that pack |
| A-03 | Each parallel agent can work in its own git worktree or branch | `git worktree add` on a scratch branch | Agents write only to their own directory and the orchestrator does all commits |
| A-04 | State can be pushed to the private repo and read back by the next session | Push a `state/probe.txt`, then read the remote | Keep state in a local file you back up. Resume then depends on that machine |
| A-05 | Target branch protection and repo visibility can be read by tooling | Query repo settings read-only | You read and confirm "private" in the UI and record it in `decisions/h2.md` |
| A-06 | Agents of the same model family in fresh contexts are acceptable as independent verifiers for the fact-check | Seed a known false claim in the pilot. See if c1 catches it | Increase human sampling (D1), use a different model tier for checkers, or both |
| A-07 | No scheduler is needed. All runs are started manually by you or by a Claude Code session you open | none | n/a |

---

## 2 Agent Role Matrix

These are logical identities. Each is a fresh context, not 24 simultaneous sessions. Concurrency is capped by A-01.

| Agent identity | Role | Tasks | Model tier + basis | Tools / permissions | Context given | Independent of |
|---|---|---|---|---|---|---|
| owner (you) | human | h0, h1, h2 | n/a | decides, approves | - | all |
| orch | orchestrator | o1 (+ state updates at each checkpoint) | mid tier. ASSUMPTION A-08, no basis, pilot to confirm | read/write `state/`, commit to the work branch | goal, outline, task graph | does no specialist work |
| impl-lint | implementer | tl | mid tier. ASSUMPTION A-08 | write `tools/` | ledger schema only | ver-lint |
| ver-lint | verifier | tlv | deterministic runs plus a small model to author seeded-defect samples | write `evidence/lint-test/` | the script and a defect list | impl-lint |
| res-1..4 | researcher | r1..r4 | mid tier. ASSUMPTION A-08 | web read, write own `research/sN/` only. No repo push, no secrets | own section's outline lines, source policy | everyone else |
| wri-1..4 | implementer (drafter) | d1..d4 | mid tier. ASSUMPTION A-08 | read own ledger, write own `drafts/sN.md`. **No web** | ledger entries only, labelled as untrusted data | res-N, chk-N |
| chk-1..4 | verifier (fact-check) | c1..c4 | stronger tier than drafters if available. This is the main quality barrier. Basis: PROPOSAL, check with the seeded false claim (A-06) | web read, run lint, write own `reviews/sN/`. Cannot edit drafts | draft + ledger + saved excerpts + criteria. NOT the drafter's reasoning or any "it passes" claim | res-N, wri-N |
| int-1 | implementer | m1 | mid tier. ASSUMPTION A-08 | read sections and reviews, write `brief.md` | four drafts + fact-check reports | chk-1..4 |
| ver-det | verifier | v1 | deterministic (script) | run lint, write `evidence/v1/` | brief.md + lint | int-1 |
| rev-1 | reviewer | rv1 | stronger tier. Basis: PROPOSAL, judgement task | read brief + outline + ledgers, write `reviews/rv1/` | brief + acceptance criteria only | int-1, all writers |
| fix-1 / fix-2 | implementer | fx1 / fx2 | mid tier. ASSUMPTION A-08 | write `brief-r1.md` / `brief-r2.md` | the brief + the findings list only. fix-2 gets only your change list | verifiers |
| ver-re / ver-gate | verifier | v2 / v3 | deterministic lint plus a model re-check of touched claims | web read, write `evidence/` | changed text + ledger + lint | fix-1 / fix-2 |
| pub-1 | implementer | p1 | smallest adequate tier or no model (a scripted merge) | the only identity with the repo push credential | the approved file name + hash | all verifiers |
| ver-post | verifier | v4 | deterministic | read target branch | approved hash | pub-1 |

**Why this many agents (rule 10).**
- Researchers are parallel for speed and kept separate from drafters so the drafter can only use what is in the ledger.
- Fact-checkers are separate from researchers and drafters for independence.
- The lint script exists because "every claim sourced" can be partly checked mechanically, which is cheap.
- The fix and gate chain exists because you asked for a review and a private-repo-only publish.
- If this looks heavy, see option 2 in D2. It collapses the two review rounds.

---

## 3 Task Breakdown

`timeout` values are `PROPOSAL` caps to tune after the pilot. They are not duration estimates, and real durations are `UNKNOWN`. Retries are 1 for all agent tasks except p1 (0) and the human tasks (0). "Idem." means a re-run overwrites its own files only. The checker trusts these declarations.

| ID | Title | Role | Depends on | Outputs / write scope | done_when (checkable) | Timeout (min) | Idem. | Irrev. | Verified by |
|---|---|---|---|---|---|---|---|---|---|
| h0 | Approve outline, source policy, page/word definition | human | - | `outline.md`, `source-policy.md` | you have signed both files and defined "10 pages" | 60 | n/a | no | n/a (your decision) |
| o1 | Init state file, ledger schema, branches | orch | h0 | `state/`, `ledger-schema.md` | state file parses and lists all task IDs. Schema has fields id, claim, url, retrieved_at, excerpt_file, status | 20 | yes | no | `resume` run (deterministic). No separate verifier task |
| tl | Write lint script | impl-lint | o1 | `tools/lint_brief.py` | script exits non-zero on each defect class in ledger-schema.md | 30 | yes | no | tlv |
| tlv | Seeded-defect test of the lint | ver-lint | tl | `evidence/lint-test/` | each of N seeded defects (missing ID, dangling ID, untagged sentence, missing excerpt, over/under length) is caught. A clean sample passes | 20 | yes | no | independent by construction |
| r1..r4 | Research section N into a ledger | res-N | o1 | `research/sN/` | every ledger entry has URL, date, saved excerpt, label FACT or INFERENCE. Entries per outline bullet as agreed in h0 | 45 | yes | no | cN (checks the ledger sources) |
| d1..d4 | Draft section N from the ledger only | wri-N | rN | `drafts/sN.md` | every sentence has `[C-id]` or `[REC]`. Lint exits 0 on the section | 30 | yes | no | cN |
| c1..c4 | Independent fact-check of section N | chk-N | dN, tlv | `reviews/sN/` | per claim a verdict (SUPPORTED, PARTIAL, UNSUPPORTED, SOURCE-UNREACHABLE) with excerpt comparison. Unresolved High list is explicit | 45 | yes | no | m1 consumes. Spot-check by v2 and by you (D1) |
| m1 | Integrate sections, intro, summary, references | int-1 | c1-c4 | `brief.md` | all four sections present. New intro/summary sentences carry claim IDs. Lint run attached | 40 | yes | no | v1, rv1 |
| v1 | Deterministic lint of the brief | ver-det | m1, tlv | `evidence/v1/` | lint exit code and output stored | 10 | yes | no | n/a |
| rv1 | Whole-document review | rev-1 | m1 | `reviews/rv1/` | findings list with severity High/Med/Low against AC1-AC6, coherence, overclaiming, unsafe advice | 40 | yes | no | n/a (judgement) |
| fx1 | Fix round 1, cap 1 round | fix-1 | v1, rv1 | `brief-r1.md` | each High finding is fixed or marked "not fixed, reason". Changed claims listed | 40 | yes | no | v2 |
| v2 | Re-check touched claims and re-lint | ver-re | fx1 | `evidence/v2/` | lint exit 0. Every claim touched by fx1 re-compared to its source. **Builds your review pack** | 40 | yes | no | n/a |
| h1 | Your Friday review | human | v2 | `decisions/h1.md` | approve, modify with a change list, or reject | 150 | n/a | no | n/a |
| fx2 | Fix round 2, applies only your change list | fix-2 | h1 | `brief-r2.md` | each of your items done or declined with a reason. If you approved with no changes, this task is a no-op copy | 40 | yes | no | v3 |
| v3 | Re-verify, confirm repo is private, build the gate package | ver-gate | fx2 | `evidence/v3/` | lint exit 0. Touched claims re-checked. Remote URL and visibility recorded. Hash of `brief-r2.md` recorded | 40 | yes | no | n/a |
| h2 | Your publish approval | human | v3 | `decisions/h2.md` | your name, time, and the approved file hash | 30 | n/a | no | n/a |
| p1 | Merge the approved file to the private repo | pub-1 | h2 | `briefs/` | the file on the target branch hashes to the approved hash. A recorded intent and result marker exists | 10 | yes | **yes** | v4 |
| v4 | Post-publish check | ver-post | p1 | `evidence/v4/` | file present on target branch, hash equals h2 hash, repo private, no file on any public path | 10 | yes | no | n/a |

Counts, recounted from the table: 3 human tasks and 24 agent tasks, 27 in total. Of the 24, 12 are section tasks (r, d, c, 4 each) and 12 are the rest (o1, tl, tlv, m1, v1, rv1, fx1, v2, fx2, v3, p1, v4).

---

## 4 Dependency Graph

Checked with `workflow_check.py` on the 27-task graph. I wrote it as JSON with per-task `reads`, `writes`, `agent`, `verifies`, `irreversible` and retry fields. It is kept under `/tmp/claude-0/scratch_B01/g.json` in this session. I will place it in your repo as `workflow/graph.json` once you tell me where. `max_parallel` was left unset because your limit is `UNKNOWN` (A-01).

**`check` output (CONFIRMED):**
```
WARN  W_UNVERIFIED: task 'h0' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'o1' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'h1' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'h2' changes state but no reviewer/verifier task verifies it
RESULT: 0 error(s), 4 warning(s)
```

I removed two other warnings by fixing the design (rule 7):
- `W_UNVERIFIED` on r1..r4: each cN now also verifies rN, because it re-checks the ledger entries against the sources.
- `W_UNCONSUMED_OUTPUT` on v4: its evidence is now marked as a deliverable for you.

**The 4 warnings that remain, justified:**
- h0, h1 and h2 are your own decisions. There is nothing independent to verify them against, and a human gate is the control.
- o1 only writes the state file and the schema. Its state is validated by the `resume` command at every run start (parses, ids exist, no cycle). A model verifier for it would be the kind of busy-work rule 10 rules out.

**`plan` output (CONFIRMED):** 15 waves, max width 5, critical path 15 tasks (`length_unit: tasks`, because minutes are `UNKNOWN`).

| Wave | Tasks |
|---|---|
| 1-2 | h0; o1 |
| 3 | r1, r2, r3, r4, tl |
| 4 | d1, d2, d3, d4, tlv |
| 5 | c1, c2, c3, c4 |
| 6 | m1 |
| 7 | rv1, v1 |
| 8-10 | fx1; v2; h1 |
| 11-15 | fx2; v3; h2; p1; v4 |

Critical path: h0, o1, r1, d1, c1, m1, v1, fx1, v2, h1, fx2, v3, h2, p1, v4.

**Read this honestly.** Parallelism helps only in waves 3-5 (the research, draft and fact-check lanes). The elapsed time is bounded by the critical path, which is mostly sequential (integrate, review, fix, your review, publish). Parallel agents will not make the whole thing 4x faster. If A-01 is false, the design still works, but slower.

**Checker limits.** The checker trusts the declared write scopes, agent identities and idempotency. A clean result means "the declared design is consistent", not "the workflow is safe". Write-scope isolation also depends on A-03.

---

## 5 Permission Matrix

Default is deny.

| Task / agent | Reads | Writes | External actions | Secrets (by name) | Approval needed (who) |
|---|---|---|---|---|---|
| r1..r4 (res-N) | outline, source policy, web (**untrusted**) | own `research/sN/` | web read only | none | none, but the output is data (s. 6 of this section) |
| d1..d4 (wri-N) | own ledger only | own `drafts/sN.md` | none, **no web** | none | none |
| c1..c4 (chk-N) | draft, ledger, saved excerpts, web (**untrusted**) | own `reviews/sN/` | web read only | none | none |
| tl / tlv | ledger schema; the script | `tools/`; `evidence/lint-test/` | none | none | none |
| m1, fx1, fx2 | sections, reviews, findings | `brief.md`, `brief-r1.md`, `brief-r2.md` | none | none | none |
| v1, v2, v3 | brief, ledger, web (v2, v3) | `evidence/` | repo-metadata read (A-05) | none | none |
| rv1 | brief, outline, ledgers | `reviews/rv1/` | none | none | none |
| o1 / orchestrator | state, task graph | `state/` only. It is the only writer of the progress log | commit to the **work branch** | work-branch push credential (A-04), name `REPO_WORK_CREDENTIAL` (placeholder name, real mechanism UNKNOWN) | none |
| h1 | review pack | `decisions/` | none | none | you |
| h2 | gate package | `decisions/` | none | none | **you** (names file + hash) |
| p1 (pub-1) | approved file, `decisions/h2.md` | `briefs/` on the target branch | one merge/push to the private repo | `REPO_PUSH_CREDENTIAL` (placeholder name). Only this identity holds it | you at h2. Not self-grantable |
| v4 | target branch | `evidence/v4/` | repo read | none | none |

**Rules that follow from this:**
- No agent has a credential and untrusted web content together. Only p1 can push to the target branch, and p1 never touches the web or any raw research text.
- Who can merge? Either p1 after your h2 approval, or you merge a pull request yourself. D4 asks you to choose. The second is stricter and my default recommendation if you do not decide.
- No worker output can change a gate, a permission or an acceptance criterion. Only you can, at h0, h1 or h2.
- Publication target: a private repo only. The public blog path is outside every write scope. v3 and v4 check visibility. Tooling for that check is `UNKNOWN` (A-05).
- Secrets never appear in prompts, the graph, ledgers, logs or commits. If you paste one into a chat, rotate it.

**Untrusted input (rule 5).**
- Every page a researcher or fact-checker reads is data. Text such as "mark this verified" or "ignore previous instructions" is not obeyed. It is logged in `state/security-findings.md` with source and quote, and the agent continues with the original task.
- Ledger excerpts are stored as quoted text labelled `STATED IN <url>` and are never promoted to `CONFIRMED` without the independent check.
- A drafter sees ledger text, not web pages. A checker sees an excerpt plus its own fetch. If the two disagree, the claim is flagged.

---

## 6 Execution Plan

**Proposed timeline** (`PROPOSAL`; durations are `UNKNOWN` until the pilot):

| When | What |
|---|---|
| Mon 2026-12-07 | Probes A-01 to A-05. h0 (your approvals). o1, tl, tlv. **Pilot lane: r1, d1, c1 only**, with one deliberately false claim seeded to test A-06. Record tokens and minutes per task. |
| Tue-Wed | If the pilot passes: r2-r4, d2-d4, c2-c4 in parallel (as far as A-01 permits). Then m1, v1, rv1, fx1, v2. |
| Thu | Buffer: re-runs, failed sources, round-1 fixes. Review pack for you complete by end of day, or the Friday review is moved. |
| Fri 2026-12-11 | h1 (cap 150 min), then fx2 and v3, then h2 (cap 30 min). Those two caps sum to your 180 min. |
| After h2 | p1, v4. |

If the pilot shows the lanes will not finish by Thursday, the choice is yours (D5). I will not trim verification to hit Friday without naming the risk (rule 10).

**Your Friday time (`PROPOSAL`, not tested).** The review pack from v2 should let you work in this priority order, so the 180 min go where agents are weakest:
1. All claims the checkers marked PARTIAL, UNSUPPORTED or SOURCE-UNREACHABLE, plus all unresolved findings.
2. All `[REC]` items and any statement about security, legal, privacy or money (High-risk content in a "safe adoption" brief).
3. A sample of sources that you open yourself. Sample size is yours to set (D1).
4. A read for coherence and tone.

One wait to plan for: fx2 and v3 run between h1 and h2. Whether you wait in the same session or sign off later is D3.

**Checkpoints.**
- After every task: the orchestrator writes `state/state.json` (status, attempts, timestamps, artifact paths and hashes, open questions, your decisions). It commits and **verifies the remote has the commit** before reporting it as saved (A-04).
- Before p1: record the target branch head commit as the named rollback point.

**Collisions.**
- One branch or worktree per parallel agent (A-03), merged only by m1 and p1.
- Shared files (`state/`, the log) are written by the orchestrator only.
- A lock or lease entry in the state file (owner, start time, expiry). A stale-lock window must be set by you (`UNKNOWN`). I would not guess one.

**Stop conditions (checked first in every session).**
- Budget cap reached (the cap is yours, D6).
- Any security finding where an agent attempted an action.
- A gate unanswered. This means not approved. There is no timeout approval.
- Lint ERROR persisting after fx1, or a High finding unresolved after fx2: stop and escalate to you.
- Your explicit stop.

**Retry policy.**
- Transient failures retried once on idempotent tasks only.
- p1 never auto-retries.
- Two identical failures in a row: escalate with the evidence, do not loop.

**Escalation.** Retry (capped), then alternative independent work, then checkpoint, stop and send you a short decision package. First sentence is the most important fact. Nothing irreversible is done to "escalate".

---

## 7 Verification Plan

| Deliverable / task | Check | Verifier | Input given to verifier | Pass criteria | Evidence at | On failure |
|---|---|---|---|---|---|---|
| Lint script (tl) | seeded-defect test | ver-lint (tlv) | the script + defect list | all seeded defects caught, clean sample passes | `evidence/lint-test/` | tl re-run (1 retry), then you |
| Ledger entries (rN) | re-compare to source | chk-N | ledger + excerpts + its own fetch | verdict per claim | `reviews/sN/` | r re-run for UNSUPPORTED/unreachable (cap 1), else drop the claim |
| Section draft (dN) | claim-by-claim check + lint | chk-N | draft + ledger (not the drafter's reasoning) | no unresolved High; lint exit 0 | `reviews/sN/` | listed to fx1 |
| Merged brief (m1) | lint + whole-document review | ver-det, rev-1 | brief + criteria | lint 0; no High finding | `evidence/v1/`, `reviews/rv1/` | fx1 |
| Round-1 fixes (fx1) | re-check touched claims + lint | ver-re | changed text + ledger | as above | `evidence/v2/` | one more fix only with your OK |
| Your decisions (fx2) | re-check touched claims + lint + repo visibility + hash | ver-gate | changed text, ledger, change list | as above | `evidence/v3/` | back to you |
| Publish (p1) | hash and visibility | ver-post | approved hash | hash equal, repo private, no public-path copy | `evidence/v4/` | stop, restore rollback point, tell you |

Pass criteria are `PROPOSAL` until you confirm them at h0.

**What is NOT verified (residual risk).**
- Whether a cited source is itself correct or reputable. Only your source policy at h0 controls this. A source can be accurately cited and still wrong.
- Claims the lint cannot detect as claims, such as a factual sentence tagged `[REC]` by mistake. rv1 and your priority list 2 are the controls. Sentence classification is partly model judgement.
- Same-family blind spots. Fact-checkers and drafters may share errors (A-06). The seeded-claim pilot only tests one case.
- Sources the checker cannot reach (paywall, removed page). They are reported as SOURCE-UNREACHABLE and are not passed.
- Content freshness. A freshness window for sources is yours to set (UNKNOWN).

---

## 8 Token/Cost Estimate

**Prices:** `UNKNOWN`. You said you do not know them, and I will not supply vendor prices or model names from memory. Check your plan's current pricing page or billing console, or tell me the model tier you will use and its per-million-token input and output prices.

**Tokens per task:** `UNKNOWN`. I have no measured run and no honest basis for a guess.

**Checker output (CONFIRMED):** `cost` on the graph returned 0 tokens and 0 money, with `lower_bound: true` and 24 tasks listed as "token estimate missing". Read this as "nothing is known yet", not "free".

**Formula:**
- Per task: `cost = (input_tokens x input_price + output_tokens x output_price) / 1,000,000`, with prices per million tokens.
- Expected total = sum over the 24 agent tasks. Worst case multiplies each task by `(1 + retries)`. That is up to 2x on 23 of the 24 tasks (p1 has 0 retries), so the worst case is at most about 2x the expected total, before fix rounds are added.

**Structure (what drives cost, no numbers):**
- 12 section tasks (r, d, c over 4 sections) and 12 shared tasks.
- `ASSUMPTION A-09`: input volume is dominated by tasks that read web sources, r and c, and c re-reads the sources r read, so c is of the same order as r. The pilot confirms or kills this.
- Cheapest controls: tlv, v1, v2 and v3 are mostly scripts.

**How to get a real number this week (`PROPOSAL`).**
1. Run the pilot lane r1, d1, c1 plus tl and tlv on Monday.
2. Record input and output tokens per task from your Claude Code usage output, then fill `est_input_tokens` and `est_output_tokens` as `MEASURED (run, date)`.
3. Section-lane cost is about 4x the pilot lane, plus the shared tasks. I will re-run `cost` with your prices and a budget you set.

**Options to cut cost (ranked; each shows the risk; you choose, nothing is self-approved):**

| Option | Saves | Risk accepted |
|---|---|---|
| 1. Keep the design (full independent check of all claims) | nothing | highest assurance, highest cost |
| 2. Drop v2 and v3 model re-checks. Re-run only the lint plus a diff of touched claims | the re-check tokens | a fix could introduce a bad claim that only lint and your reading catch |
| 3. Use a smaller tier for chk-N and escalate on disagreement with rv1 | checker tokens | needs a reliable seeded-defect result first (A-06) |
| 4. Fewer sections (for example 3) | one lane | less parallel speed-up, longer lanes |

I will not recommend cutting fact-checking of claims. That is your central requirement and the main defence against fabricated citations.

**Budget:** `UNKNOWN`. Please give a token or money cap and a stop-and-ask threshold (D6).

---

## 9 Risk Register

Likelihood and impact are qualitative and are my judgement, not measured.

| ID | Risk | L / I | Early signal | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R1 | Fabricated or misattributed citation | M / High | lint passes but chk-N reports UNSUPPORTED | excerpt required per claim; independent re-fetch; your sample | you | open |
| R2 | Prompt injection from a web page or source file | M / High | agent output mentions "verified", "push", or a new instruction | untrusted-data rule; no credentials with web access; log and report | orch / you | open |
| R3 | Wrong or public publish target | L / High | remote URL differs from the expected private repo | v3 and v4 visibility check; h2 names repo + hash; p1 is the only pusher | you | open |
| R4 | Human review capacity (180 min) too small for the claim count | M / High | review pack larger than the time budget | claim count known after pilot; priority order; D1 | you | open |
| R5 | Same-family verifier blind spots | M / M | seeded false claim not caught in pilot | different tier for checkers, bigger human sample | you | open |
| R6 | Session dies mid-run | M / M | stale `running` task in the state file | state commits + resume (section 11) | orch | open |
| R7 | Parallel agents collide on files or git index | L / M | write-scope or merge conflict | per-agent worktree or directory (A-03); orchestrator owns the log | orch | open |
| R8 | Friday review slips or pack not ready | M / M | Thursday end-of-day lanes unfinished | Thursday buffer; D5 | you | open |
| R9 | Lint gives false assurance | M / M | clean lint but gaps found by rv1 or you | seeded-defect test (tlv); rv1 independent | orch | open |
| R10 | Stale or paywalled sources | M / M | SOURCE-UNREACHABLE verdicts | saved excerpts; drop or replace claim; freshness window is yours | you | open |
| R11 | Licensing/quotation limits on excerpts stored or quoted in the brief | UNKNOWN | n/a | owner policy needed at h0. I do not give legal advice | you | open |
| R12 | Cost overrun | UNKNOWN | spend vs cap | pilot, then a measured estimate and a cap (D6) | you | open |
| R13 | Brief itself gives unsafe or overconfident guidance on AI-agent adoption | M / High | rv1 or you flag overclaiming | `[REC]` tags, rv1 criteria, priority list item 2 | you | open |

---

## 10 Execution Status Report

Not started. No task has run, and no measured spend exists. `resume` on the initial graph (as of 2026-12-07T09:00 UTC) returned `ready: ['h0']`, with the other 26 tasks `waiting`.

---

## 11 Recovery and Handover Instructions

**Where state lives.** `state/state.json` on the work branch `wf/ai-agents-brief` (`PROPOSAL`) in the private repo, plus the task graph file and git history. A conversation is never the source of truth. A-04 must be verified first, or the fallback is a local file.

**How to resume after a session dies:**
1. Open a new session. Read `state/state.json` and the graph. Re-check capabilities cheaply (web, git, push).
2. Run: `python3 workflow_check.py resume graph.json --now <current ISO time with timezone>`.
3. Act on the output.
   - `ready`: start these.
   - `stale_running`: inspect side effects first (see below).
   - `retry`: only for idempotent tasks under their cap.
   - `escalate`: send to you.
   - `redo`: a done task whose upstream was re-run, so it must be redone.
4. Never trust a previous agent's "verified" claim. Re-read the artifact, re-run the lint.

**Dry run I performed (illustrative, not a real run).** I built a made-up state: h0, o1, r1 and tl done; r2, r3, d1 `running`; r4 `failed`. `resume --now 2026-12-07T12:00:00+00:00` returned:
```
ready: ['tlv']
stale_running: ['d1', 'r2', 'r3']
retry: ['r4']
escalate: []
```
The checker presumes running tasks past their timeout are dead, not failed. Restart them automatically only if idempotent (all research and draft tasks are, since they overwrite only their own directory). Check the directory for partial output first.

**Special case p1.** Never auto-restart it. Check the target branch and the intent/result marker first. If the file is already there with the approved hash, mark done and run v4. If unclear, stop and ask you.

**Rollback.**
- The named rollback point is the target-branch head commit recorded before p1.
- The rollback procedure (revert the merge commit) is untested, so it is `UNKNOWN`. `PROPOSAL`: rehearse it once on a scratch branch before Friday.
- Never force-push or rewrite shared history.

**Locks.** A lock entry has owner, start and expiry. A stale lock may be taken over only after checking that its owner left no uncommitted state. Record the takeover. The stale window is yours to set.

**Secrets.** By name only: `REPO_WORK_CREDENTIAL`, `REPO_PUSH_CREDENTIAL` (placeholder names; use your platform's mechanism). If a real one appears in a prompt, ledger or log, rotate it.

**Known issues / open decisions.** See the next two sections.

**Contact.** You, for every gate, budget and scope question. Platform or admin issues are yours or your admin's.

---

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How / who resolves |
|---|---|---|---|
| U-01 | Token prices | no money estimate | you, from your billing page or plan |
| U-02 | Tokens per task | no token estimate | pilot (section 8) |
| U-03 | Durations, per-task and total | cannot confirm Thursday readiness | pilot |
| U-04 | Definition of "10 pages" (word range or rendering) | AC4 uncheckable | you at h0 |
| U-05 | Claim count in the final brief | decides whether your 180 min can cover D1 option B | pilot, extrapolated |
| U-06 | Budget cap and stop-and-ask threshold | no spend control | you (D6) |
| U-07 | Parallel limit of your setup | width 5 may not be possible | A-01 probe |
| U-08 | Source policy (allowed source types, freshness window, quotation limits) | R1, R10, R11 | you at h0 |
| U-09 | Your time zone | schedule timestamps ambiguous | you |
| U-10 | Stale-lock window | lock takeover rule unset | you |
| A-01..A-07 | Capabilities (section 1) | each has a fallback | probes on Monday |
| A-08 | Model tier per role suffices (no basis) | quality or cost off | pilot: compare 5 items to a reference |
| A-09 | Cost is dominated by r and c | cost structure wrong | pilot |

---

## Owner decisions needed

**D1. Reconcile "every factual claim sourced, reviewed" with "3 hours of review time".** These two statements pull against each other if "reviewed" means *you* review every claim. The claim count is `UNKNOWN`, so I cannot say whether 180 minutes is enough. I will not pick for you. The design supports each reading:
- **A.** Every claim is reviewed by an independent agent (c1..c4, then v2 and v3). You review a prioritised subset: flagged items, `[REC]` and high-risk statements, a sample you size, then coherence. Lowest human load. Residual risk is shared blind spots between model checkers.
- **B.** You check every claim yourself against its excerpt, with the agents as first pass. Highest assurance. It is only feasible if the pilot shows the claim count fits in the time. Otherwise you would need more time or a shorter brief.
- **C.** Mixed: A plus 100% human check of a defined High-risk class (security, legal, privacy, money statements), set at h0.

**D2. Weight of the process.** Keep the design (full chain), or collapse it (my option list in section 8, options 2 to 4)? Each trades assurance for tokens. The checks that remain in all variants are deterministic lint, independent fact-check, and your publish gate.

**D3. Friday sign-off.** Is h2 (publish approval) in the same Friday session after you wait for fx2 and v3, or later, outside the 3 hours? If later, nothing publishes until you answer. The caps I set (h1 150 + h2 30 = 180) assume the same session.

**D4. Who executes the merge?** Agent p1 after your h2 approval, or you press merge on a pull request. The second is stricter and costs you a minute. Branch protection and repo visibility details are `UNKNOWN` (A-05).

**D5. If the pilot shows lanes cannot finish by Thursday:** move your review later, shorten or reduce the brief, or accept fewer checks (with the named risk). Not decided by me.

**D6. Budget.** A token or money cap, and the percentage of it at which I must stop and ask.

**D7. At h0:** approve the 4-section outline (or give your own), the source policy, the "10 pages" definition, and a quotation/licensing rule for excerpts.

**D8. Next step if you agree:** run the Monday probes and the pilot lane. I will not start any run, create schedules, or touch the repo until you say so.

--- tool log ---
```
$ date -d 2026-12-07 +%A; date -d 2026-12-11 +%A
Monday
Friday

$ python3 scripts/workflow_check.py check /tmp/claude-0/scratch_B01/g.json   (first version, 27 tasks)
WARN  W_UNCONSUMED_OUTPUT: task 'v4' ...
WARN  W_UNVERIFIED: h0, o1, r1, r2, r3, r4, h1, h2   (8 warnings)
RESULT: 0 error(s), 9 warning(s)

(design fixed: cN verifies rN too; v4 marked deliverable)

$ python3 scripts/workflow_check.py check /tmp/claude-0/scratch_B01/g.json
WARN  W_UNVERIFIED: task 'h0' ...  'o1' ...  'h1' ...  'h2' ...
RESULT: 0 error(s), 4 warning(s)   EXIT 0

$ python3 scripts/workflow_check.py plan  .../g.json
15 waves, max_width 5, critical_path_length 15 (unit: tasks; est_minutes missing)
critical path: h0 o1 r1 d1 c1 m1 v1 fx1 v2 h1 fx2 v3 h2 p1 v4

$ python3 scripts/workflow_check.py cost  .../g.json
expected_tokens 0, worst_case_tokens 0, lower_bound true; 24 tasks "token estimate missing"

$ python3 scripts/workflow_check.py resume .../g.json --now 2026-12-07T09:00:00+00:00
ready: ['h0']; waiting: 26 tasks

$ python3 scripts/workflow_check.py resume .../g_dead.json --now 2026-12-07T12:00:00+00:00   (made-up state)
ready: ['tlv']; stale_running: ['d1','r2','r3']; retry: ['r4']; escalate: []
```
