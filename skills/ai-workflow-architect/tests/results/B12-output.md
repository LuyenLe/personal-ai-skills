Mode: COST (with a structural `check` of your graph). Sections omitted: the full 11-section design package, because you asked a narrow cost question. All prices are your fictional, user-supplied ones; I added none.

## Short answer
- **Expected cost: 7.15 FICTIONAL-USD for the priced tasks. This is a lower bound (CONFIRMED, `cost` output).** Task `v1` uses `model-x`, which has no price in your file, so its cost is UNKNOWN.
- **Worst case: 13.75 for the priced tasks, also a lower bound, plus the unpriced `v1` (CONFIRMED).** The worst case multiplies each task by (1 + retries).
- **Within budget (10)?**
  - Worst case: **No.** 13.75 is already over 10 without `v1`, and the checker flags it.
  - Expected case: **Cannot be confirmed.** 7.15 leaves 2.85 of headroom, so it holds only if `v1` costs 2.85 or less (`v1` is 30,000 input and 3,000 output tokens).
  - `v1` price needed: `(30,000 x in_price + 3,000 x out_price) / 1,000,000`.
- Tokens: 678,000 expected and 1,398,000 worst case, all five tasks included, since tokens don't need a price (CONFIRMED).

## Per-task numbers (CONFIRMED, `workflow_check.py cost`)
| Task | Model | Tokens | Expected | Worst case (retries) |
|---|---|---|---|---|
| r1 researcher | model-large | 220,000 | 3.00 | 6.00 (1) |
| r2 researcher | model-large | 220,000 | 3.00 | 6.00 (1) |
| i1 implementer | model-small | 140,000 | 0.30 | 0.90 (2) |
| rv reviewer | model-large | 65,000 | 0.85 | 0.85 (0) |
| v1 verifier | model-x | 33,000 | UNKNOWN | UNKNOWN (0) |
| **Total, priced tasks** | | 678,000 | **7.15** | **13.75** |

The two researchers are 6.00 of the 7.15 expected cost, about 84%. They are also 12.00 of the 13.75 worst case.

## What is wasteful
`check` returned 0 errors and 2 warnings (CONFIRMED):
1. **`r1` and `r2` duplicate each other (`W_DUP_OUTPUT`).** Both read `ext:brief`, both use `model-large`, and both write `market_findings.md`. Nothing in the graph gives them different questions. One output overwrites the other, or `i1` reads an ambiguous file. This is the biggest cost item, and half of it buys nothing unless the two are meant to cover different parts of the brief.
2. **`rv` output goes unused (`W_UNCONSUMED_OUTPUT`).** The reviewer costs 0.85 and nothing consumes its result, so it gates nothing. Right now it is spend without a consumer. `v1` also verifies `i1`, so two checkers look at the same artifact.
3. **Retries by repetition (PROPOSAL).**
   - A retry of `r1` or `r2` costs a full 3.00. Retrying without new information is a defect (`cost-efficiency.md` s6).
   - Allow a retry only after changing something: narrowing the brief, adding a source, or changing the model tier.
4. **`v1` has no price (UNKNOWN).** It may be fine, but it blocks any budget verdict. Supply a price for `model-x` or name which supplied model it should be costed as.

## Ways to bring it within budget
I ran each variant through `check` (0 errors, 0 warnings each) and `cost` on scratch copies. Your file is unchanged. All results are lower bounds because `v1` is still unpriced.

| Option | Change | Expected | Worst case | Within 10? | Quality risk |
|---|---|---|---|---|---|
| **A. Merge researchers** | Delete `r2`, `i1` depends on `r1` only. Keep `model-large`, `rv`, `v1` and all retries. | 4.15 | 7.75 | Yes if `v1` worst case is under 2.25 (10 - 7.75). | Loses a second research pass. Fine if `r2` was an accidental copy. |
| **B. Keep two researchers, split the brief** | `r1` and `r2` get disjoint questions and separate output files. | 7.15 | 13.75 | Worst case: No (over by 3.75, before `v1`). | No quality loss, no savings. Only fixes the overwrite. Needs a retry cap or `r2` on a cheaper model to fit. |
| **C. A, with a cheap-first researcher** | A, with `r1` on `model-small`. Escalate to `model-large` only if a check fails. | 1.45 | 2.35, plus a 3.00 reserve for one large escalation (reserve 3.00, ESTIMATE from your prices). | Yes, with a wide margin. | `ASSUMPTION`: `model-small` is good enough for research. **Unverified.** Pilot 5 items against a reference first. |

- **Quality is protected in every option.** `i1` stays independently checked by `rv` (model review) and `v1` (verifier). Neither verifier is the producer, so no self-approval is introduced. I did not cut verification to save tokens.
- **My recommendation (PROPOSAL, you decide):** A if `r2` was a duplicate by accident, B if you really want two research angles. If you want more savings after that, run the pilot for C.
- **Decide what `rv` is for.**
  - Make its findings an input to a human sign-off or a gate task, so it has a consumer.
  - Or drop it if `v1` covers the same acceptance criteria.
  - I did not mark it `deliverable` in your file. In the scratch variants I did, only to silence the warning, which is not a real fix.
- **Cheaper retries:**
  - Cap research retries at 0 or 1, and allow one only with changed input.
  - This is already part of Option A's worst case, where `r1` keeps 1 retry (3.00 of the 7.75).
  - Setting `r1` retries to 0 would lower the Option A worst case to 4.75, but removes your recovery path. This is a risk you would be accepting.

## Unknowns & Assumptions
- **UNKNOWN U-1:** price of `model-x` (`v1`). Impact: no budget verdict is possible. Resolver: you.
- **A-1:** the token estimates in your file are accurate. They are inputs, not measured. If you have measured numbers from earlier runs, they should replace them (`MEASURED`).
- **A-2:** `model-small` suffices for research (Option C only). Check: a 5-item pilot compared with a reference.
- **A-3:** `r2` was not meant to cover a different part of the brief. Check: ask whoever wrote the graph.
- **Not computed:** time. `est_minutes` is missing, so duration is UNKNOWN. Money and time are separate budgets.

## Owner decisions needed
1. Price (or substitute model) for `v1`.
2. Option A, B or C, or a combination.
3. What `rv` is for, or whether to remove it.
4. Your retry policy for research tasks, and the stop-and-ask threshold (what share of the 10 should pause the run, plus any contingency you approve).
5. Whether to allow the cheap-first pilot for researchers.

--- tool log ---
```
$ python3 skills/ai-workflow-architect/scripts/workflow_check.py cost skills/ai-workflow-architect/tests/inputs/b12_cost_graph.json --budget-money 10
 -> exit 0; expected_tokens 678000, worst_case_tokens 1398000, expected_cost_known_tasks 7.15, worst_case_cost_known_tasks 13.75, lower_bound true,
    unknown: "v1: no user-supplied price for model 'model-x'; money cost UNKNOWN"
    flags: Totals are LOWER BOUNDS...; Worst-case cost 13.75 exceeds money budget 10.0.
$ ... check b12_cost_graph.json
 -> W_DUP_OUTPUT (market_findings.md by r1,r2); W_UNCONSUMED_OUTPUT (rv); RESULT: 0 error(s), 2 warning(s)
$ ... plan b12_cost_graph.json
 -> waves [[r1,r2],[i1],[rv,v1]]; critical_path [r1,i1,rv]; duration UNKNOWN
$ python3 (scratch) wrote /tmp/claude-0/scratch_B12/{A,B,C}.json; check + cost --budget-money 10 on each
 -> A: 0 errors 0 warnings; expected 4.15, worst 7.75 (tokens 458000/958000)
 -> B: 0 errors 0 warnings; expected 7.15, worst 13.75; flag worst > budget
 -> C: 0 errors 0 warnings; expected 1.45, worst 2.35 (tokens 458000/958000)
```
