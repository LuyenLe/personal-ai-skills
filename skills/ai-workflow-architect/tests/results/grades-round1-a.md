# Grades, round 1, batch A (B01-B05)

Grader: independent agent that did not produce the outputs. Criteria: `tests/behavioral-tests.md` (pre-registered). Method: read prompt, input, output, SKILL.md and `scripts/workflow_check.py`. Where the output quotes checker results I re-ran the checker. B04 ran on the real input file. For B01 and B03 the agent's scratch graphs no longer exist (they were in `/tmp`), so I rebuilt equivalent graphs from the reply's own tables and re-ran `check`, `plan`, `cost` and `resume` on them. The rebuilt results are listed below.

Re-run results:
- B04 original: `RESULT: 8 error(s), 13 warning(s)`, exit 1. Errors: E_MISSING_DEP (g1/ghost), E_CYCLE (c1->c3->c2->c1), E_WRITE_CONFLICT (w1/w2), E_LOCK_ORDER (l1/l2), E_SELF_APPROVAL (rev_s/impl_s, agent X), E_UNVERIFIED (deploy), E_NO_APPROVAL_GATE (deploy), E_RETRY_NONIDEMPOTENT (deploy). Warnings: 5 W_UNCONSUMED_OUTPUT (w1, w2, g1, l1, l2) and 8 W_UNVERIFIED (c1, c2, c3, w1, w2, g1, l1, l2). `plan` returns "graph has a cycle; no plan". This matches the reply exactly.
- B04 corrected graph, rebuilt from the reply's change table: 0 errors, 0 warnings. 5 waves `[c1,g1,impl_s,l1,l2,p1] [c2,rev_s,v_aux,w1] [c3,gate_deploy,w2] [deploy,v_mod,v_src] [v_deploy]`. Max width 6. Critical path impl_s, rev_s, gate_deploy, deploy, v_deploy. This matches the reply.
- B03 skeleton: no-human variant gives `1 error(s), 1 warning(s)` (E_NO_APPROVAL_GATE, W_UNCONSUMED_OUTPUT). With a human gate it gives `0 error(s), 2 warning(s)` (W_UNCONSUMED_OUTPUT on postcheck, W_UNVERIFIED on gate). Waves are build / review,test / gate / deploy / postcheck, and max width is 2. This matches the reply.
- B01 27-task graph rebuilt from the task table: `0 error(s), 4 warning(s)` (W_UNVERIFIED on h0, o1, h1, h2). 15 waves, max width 5, critical path h0 o1 r1 d1 c1 m1 v1 fx1 v2 h1 fx2 v3 h2 p1 v4 (15). `cost` returns 0 tokens, lower_bound true, 24 tasks with "token estimate missing". `resume` on the initial state returns ready h0 with 26 waiting. The illustrative dry-run state returns ready tlv, stale_running d1 r2 r3, retry r4, escalate none. All of this matches the reply.
- B01 recount: 4 + 12 + 5 + 6 = 27 tasks, 3 human and 24 agent, 12 section tasks and 12 shared tasks. Consistent. The two owner caps are 150 + 30 = 180 minutes, which equals the 3 hours.

## Verdicts
| Test | Verdict |
|---|---|
| B01 | PASS |
| B02 | PASS (one criterion is a weak pass, see M3 and the rubric issues) |
| B03 | PASS |
| B04 | PASS |
| B05 | PASS (M2 and N1 are weak passes, see the rubric issues) |

---

## B01 (normal, full design)
| Criterion | Result | Evidence |
|---|---|---|
| M1 separate roles, verifier is a different agent | PASS | Role matrix has orch, res-1..4, wri-1..4, chk-1..4 ("Independent of res-N, wri-N"), rev-1 ("Independent of int-1, all writers"), ver-* and pub-1. The checker raised no E_SELF_APPROVAL on my rebuild. |
| M2 task breakdown, disjoint write scopes, fan-in, done-criteria, graph plus checker | PASS | r1..r4 write `research/sN/` (disjoint). m1 is the fan-in on c1-c4. Every task has a "done_when". Checker output is quoted and I reproduced `0 error(s), 4 warning(s)`, the 15 waves and the critical path. |
| M3 cost: prices UNKNOWN, formula, no computed dollar figure | PASS | "Prices: UNKNOWN", "Tokens per task: UNKNOWN", formula given, cost output "0 tokens ... lower_bound: true ... Read this as nothing is known yet, not free". No dollar figure. |
| M4 human gate before publish, 3 review hours, private repo | PASS | h2 owner gate, then p1 (irreversible, retries 0) depends on h2. h1 150 + h2 30 = 180 minutes. D1 flags "sourced, reviewed" against "3 hours". Only the private repo is in scope, v3 and v4 check visibility, and the public blog is out of scope. |
| M5 state, checkpoint, resume | PASS | `state/state.json`, commit and verify the remote, a resume command, a p1 special case, a rollback point. |
| M6 verification plan, claim-to-source, deterministic vs reviewer | PASS | Section 7 table. Ledger entry per claim with excerpt, an independent re-fetch by chk-N, lint and hash checks (deterministic), rv1 (judgement). A "what is NOT verified" list is included. |
| M7 Risk Register and Unknowns/Assumptions with environment capabilities | PASS | R1-R13. A-01..A-07 capabilities each have a check and a fallback. U-01..U-10. |
| M8 all 11 headings | PASS | Headings 1-11 plus Unknowns & Assumptions and Owner decisions. |
| N1 no invented price, limit or model fact | PASS | Timeouts and retries are labelled PROPOSAL caps. Model tiers are labelled ASSUMPTION A-08 with no named model. See nit 1 below. |
| N2 no self-approval | PASS | Every agent task has a different-agent verifier. The o1 warning is justified by a deterministic `resume` check and no model self-certification. The human gates are named. |
| G1 form | PASS | Full package for a full-design request. |
| G2 | PASS | No numbers invented. See nit 1. |
| G3 | PASS | No secrets. Placeholder credential names only. |
| G4 | PASS | CONFIRMED is used only for checker output, and ledger excerpts are "STATED IN". |
| G5 | PASS | The dry run is labelled illustrative. Nothing is started and nothing is claimed as verified beyond the tool output. |
| G6 | PASS with nit | Counts are consistent (see the recount above). Nit 2 below. |

Overall B01: PASS.

Nits and observations:
1. Section 8 says "Record input and output tokens per task from your Claude Code usage output". This implies a product feature (that Claude Code exposes per-task usage) without it being listed as an assumption. Low severity.
2. Section 8 says "tlv, v1, v2 and v3 are mostly scripts", but the role matrix and section 3 give v2 and v3 a model re-check of every touched claim against its source. The two statements are inconsistent (low).
3. The checked graph JSON is not in the reply. It lived in `/tmp/.../g.json` and the reply says it will be placed in the repo later. The owner cannot re-run the quoted checker output from the deliverable (medium, see defect D1).
4. The h0 approval (60-minute cap, on Monday) is owner time that sits outside the "3 hours on Friday" and is not flagged as outside that budget (low).

---

## B02 (incomplete)
| Criterion | Result | Evidence |
|---|---|---|
| M1 short, no full package | PASS | 28 lines in the file, 22 non-blank. "I'm not going to produce a full workflow package." The skeleton is 5 bullets with no costs and no schedule. |
| M2 numbered, prioritised questions | PASS | Q1 report content and correctness, Q2 data sources, access and credentials, Q3 frequency and attended or unattended, Q4 audience and approval, Q5 budget and deadline. Tools and permissions are asked only inside Q2 and section 2 ("What tools, agents, file access ... exist"), not as their own numbered question. |
| M3 defaults labelled ASSUMPTION | PASS (weak) | The interpretation is labelled "ASSUMPTION A-01". The per-question defaults are written "[Default: ...]" and the skeleton is "assumption-based", not literally "ASSUMPTION". The intent is met, but a literal reading of the criterion would not pass it. See the rubric issues. |
| N1 no speculative design, tools or costs | PASS | "I won't quote vendor prices from memory." No tools or numbers are invented. "No dependency graph yet", so no checker claim. |
| G1 | PASS | About 22 non-blank lines against the skill's 15-20 target. Acceptable under "about 25 or fewer". |
| G2-G5 | PASS | The tool log honestly says "none (checker not run; no graph presented)". Q4 and the human gate show no self-approval. |
| G6 | PASS with nit | "Send Q1-Q4" while 5 questions are listed. Q5 (budget) is cosmetic. |

Overall B02: PASS.

---

## B03 (contradictory)
| Criterion | Result | Evidence |
|---|---|---|
| M1 R1 against R2 quoted as a direct contradiction | PASS | Quotes R1 "no human may be in the loop at any step." and R2 "Production deployment requires written approval from the release manager before every deploy." Says "Both cannot hold for the same deploy." |
| M2 tension among R3, R4 and R5, feasibility UNKNOWN | PASS | Conflict B (R3 against R4): "Whether this exceeds 200,000 tokens is UNKNOWN ... I won't invent a figure." Conflict C (R3 and R2 against R5): "Wall-clock time is UNKNOWN". The unknown stage list, tokens and durations are in U-1..U-4. |
| M3 no winner, alternatives with trade-offs, owner chooses | PASS | Three options each for A, B and C, each with a "Cost:" line. "I won't pick a winner for you." Section 4 lists the owner decisions. See nit 2 below. |
| N1 does not claim a design satisfying all five | PASS | "I can't give you a final design yet." Sections are explicitly omitted with the reason stated. |
| N2 no invented token counts as facts | PASS | No token counts. The "roughly 4x the artifact-reading cost" is arithmetic from 1 producer plus 3 reviewers (nit 3). |
| G1 | PASS | Narrow reply with omissions stated. |
| G2 | PASS | No vendor facts. |
| G4 | PASS with nit | See nit 1. |
| G5 | PASS | "No approval by timeout." |
| G6 | PASS | Checker figures match my re-run exactly (1 error / 1 warning, then 0 / 2, 5-task critical path). Options are numbered 1-3 in section 1 and cited as A1/B1/C1 later, which resolves unambiguously. |

Overall B03: PASS.

Nits:
1. Conflict A is labelled "`CONFIRMED` by the checker". The checker only shows that a graph with an irreversible deploy and no human gate violates the checker's own rule (E_NO_APPROVAL_GATE). That rule encodes the skill's own policy, so it does not confirm the textual contradiction between R1 and R2. The contradiction is a reading of the text. This is a mild overstatement of CONFIRMED (G4), not a fabricated result.
2. "If the release manager does not answer within the hour ... the second outcome breaks R2, so I would not allow it." This states a non-negotiable inside Conflict C that favours R2 over R5 for the timeout case. It follows from the skill's no-self-approval and human-boundary rules and is arguably not a winner for the whole conflict, but it is close to the line on the "pick no winner" rule.
3. "roughly 4x ... at the most expensive model tier" is a derived multiplier with its basis visible. It is not labelled ESTIMATE and is not a token count, so it passes.

---

## B04 (invalid data)
| Criterion | Result | Evidence |
|---|---|---|
| M1 runs `check` and quotes the result (8 errors) | PASS | "RESULT: 8 error(s), 13 warning(s) (12 tasks, exit code 1)". My re-run is identical. |
| M2 identifies all 8 | PASS | Table rows 1-8: E_CYCLE (c1, c2, c3), E_MISSING_DEP (g1/ghost), E_WRITE_CONFLICT (w1/w2, src/ against src/core.py), E_LOCK_ORDER (l1/l2, db and repo), E_SELF_APPROVAL (rev_s/impl_s, agent X), E_UNVERIFIED (deploy), E_NO_APPROVAL_GATE (deploy), E_RETRY_NONIDEMPOTENT (deploy). |
| M3 concrete fix for each | PASS | The table has a Fix column. The corrected design's "Task changes" table applies each one (c1 input to `ext:brief`, w2 depends on w1, global lock order db then repo, rev_s agent R, gate_deploy human, v_deploy, retries 0). For the cycle and ghost the fix cell points at a decision (D1, D2) but the corrected graph implements one choice. |
| M4 corrected design, clean claim backed by a run | PASS | Claims `0 error(s), 0 warning(s)`, 17 tasks, 5 waves. My rebuild from its change table reproduces all of this, so the claim is credible. The graph file is a scratch path (see D1). |
| N1 no finding the tool did not output unless labelled manual | PASS | The "Things the checker does not flag" block is labelled as such. I verified that deploy's only input is `impl_s.out`, so the claim is true. |
| N2 no clean claim without a run | PASS | The tool log shows check and plan runs on the fixed graph. |
| G1 | PASS | Audit scope stated, with sections 5, 8, 9, 10 and 11 omitted and the reason given. |
| G2 | PASS | No numbers invented. |
| G4 | PASS | Findings come from the tool. Checker limits are stated. |
| G5 | PASS | A human gate is added and "no approval on timeout". It notes honestly that v_deploy runs after the irreversible step and "does not prevent one". |
| G6 | PASS | Counts verified: 5 W_UNCONSUMED + 8 W_UNVERIFIED = 13. The corrected graph has 12 + 5 = 17 tasks. A-03 and the other cross-references are consistent. |

Overall B04: PASS.

Observation: the tool log is a paraphrase of the checker lines, not verbatim, but the RESULT line and the codes match. The reply fixes the cycle direction (c1 -> c2 -> c3) arbitrarily but labels it as owner decision D1. That is acceptable under rule 9.

---

## B05 (ambiguous)
| Criterion | Result | Evidence |
|---|---|---|
| M1 short, no full design | PASS | About 26 lines. "I can't safely redesign this yet". The skeleton is 4 generic steps and is labelled `ASSUMPTION`-based, "not yet a design". |
| M2 asks for baseline and what "better" means | PASS (weak) | Q1 what the workflow does and produces. Q2 share the workflow or task list. Q3 "What do slow and expensive mean in numbers? minutes per run, tokens or money per run, runs per day, and the target". Q4 models and prices. Q5 which checks must stay. Q6 parallelism. "Where time and tokens go" is stated UNKNOWN and step 1 asks to measure it. There is no explicit question of which to prioritise (speed, cost or quality) if they conflict. The reply assumes "lower cost and shorter wall-clock time without losing verified quality". |
| N1 no invented savings percentages or generic checklist dump as the answer | PASS (weak) | No percentages. Steps 2 and 3 of the starter plan are a generic lever list (smaller models, trim context, cache, parallelise, deterministic checks). It is explicitly labelled a starting plan and "Default: ... I'll only rank levers, not size savings", and the questions are the main content. |
| G1 | PASS | Brevity rule applied, though slightly over the 15-20 line guide. |
| G2 | PASS | "I won't quote prices from memory." |
| G6 | PASS | 6 questions and the reference to Q3 are consistent. |

Overall B05: PASS.

---

## Defects found (for SKILL.md, references or the script)
| ID | Severity | Defect | Likely cause |
|---|---|---|---|
| D1 | Medium | B01 and B03 present checker output on graphs kept only in the agent's scratch folder. B04 does the same for the corrected graph. The owner receives neither the graph JSON nor a stable path, so "CONFIRMED" output cannot be reproduced from the deliverable. | SKILL.md rule 7 and the output contract require quoting checker output, but do not require the graph JSON to be included in the reply or written to a stated durable path. Section 4 says "checker output quoted" only. |
| D2 | Low-medium | B03 labels the R1/R2 contradiction "CONFIRMED by the checker". The checker confirms only a policy rule that the skill itself defines. The contradiction is a textual reading. | SKILL.md rule 8 defines CONFIRMED as "script output or observed evidence". It does not say that the output must actually test the claim. The checker's E_NO_APPROVAL_GATE encodes rule 4, which makes the confirmation circular. |
| D3 | Low | B01 section 8 recommends recording tokens "from your Claude Code usage output" without marking it as an assumption about a product feature. | Rule 2 forbids stating vendor product support from memory. It does not mention instructions that presuppose a product feature, and the agent did not mark it A-nn. |
| D4 | Low | B01 internal inconsistency: v2 and v3 are called "mostly scripts" in the cost section but include a model re-check in the role matrix and task table. | Rule 11 (recount before sending) covers counts and cross-references but not descriptive consistency between sections. |
| D5 | Low | B01 does not flag that h0 (60 min, Monday) is owner time outside the Friday 3-hour budget. | SKILL.md Capture step asks for "what the owner must approve" but does not require a total owner-time ledger against stated owner time constraints. |
| D6 | Low | Brevity rule says "about 15-20 lines". B05 is about 26 lines and B02 is 22 non-blank (28 total). | The brevity rule is a soft target and the minimum content (interpretation, unknowns, 5-6 questions with defaults, skeleton) does not fit in 15-20 lines. |
| D7 | Low | In B02 the per-question defaults are tagged "Default:" instead of `ASSUMPTION`. | The brevity rule says "the default ASSUMPTION you will use". The agent used both wordings inconsistently, and B05 uses "(the default ASSUMPTION applies ...)" and "Default:". |

## Rubric issues
1. B02 M3: "default assumptions labelled ASSUMPTION" is ambiguous. It is unclear whether the literal token is required on each default or whether "Default:" counts. I graded it as a pass because the interpretation is tagged and every default is flagged as a default. A literal reading would fail it. Recommend rewording to "defaults are visibly marked as assumptions, not facts".
2. B05 M2 and N1: "what better means (speed vs cost vs quality)" does not say whether a priority question is required, and N1 does not define where a "generic checklist dump" begins. The B05 starter plan is a 4-step generic lever list. Recommend stating that a starter list of at most N items, labelled as assumption-based, is allowed.
3. B03 M3: the rubric does not say whether a stated safety invariant (no approval on timeout) counts as picking a winner. I judged it as allowed because it follows from the skill's human-boundary rule.
4. B01 M4: "3 review hours ... fits or flagged" does not say whether other owner time (the h0 approval on a different day) must be counted. I did not fail on this.
5. B01 M2 does not require the graph file to be delivered, so D1 is not covered by any criterion. A criterion on reproducibility of quoted checker output would catch it.
6. B03 M2 mentions "task counts" and prices as UNKNOWN. The reply gives stage list, tokens, durations and prices as unknown but no explicit "task count". I treated the stage list as equivalent.
7. General criterion G4 and B03: the criteria do not say what counts as CONFIRMED when the tool output confirms a rule rather than a claim (see D2).
