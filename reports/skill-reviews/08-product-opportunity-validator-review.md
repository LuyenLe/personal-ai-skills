# Independent review - Skill 08 Product Opportunity Validator

Reviewer: independent adversarial reviewer (MASTER_SPEC Part 5.4; did not build the skill). Date: 2026-12-14. No file under `skills/product-opportunity-validator/` was edited. Scratch work: `/tmp/claude-0/review/` (fuzz inputs, `chk.py` independent statistics check, `mut/` mutation copies).

Scope: MASTER_SPEC Skill 08 (lines 1116-1240: A Problem Discovery ... G Go/Iterate/Pivot/Stop, 10 required outputs); SKILL.md, references/, examples/, scripts/opp_calc.py, tests/.

## What was run

- `python3 -m pytest -q tests/test_opp_calc.py`: 65 passed (2.7 s).
- Independent statistics check (`/tmp/claude-0/review/chk.py`, scipy 1.18.1):
  - Wilson: 3,000 random (n<=5,000, k) vs `scipy.stats.binomtest(...).proportion_ci(method="wilson")`: **0 mismatches** at 1e-9.
  - Fisher two-sided: 1,500 random tables, half with n>6,000 (lgamma branch) vs `scipy.stats.fisher_exact`: **0 mismatches** at 5e-5.
  - `samplesize --p1 0.03 --p2 0.05`: independent Fleiss/normal formula 1,505.81 -> 1,506; script prints 1506. Correct.
  - `needed --p 0.04 --threshold 0.03`: brute force gives 1,118; script 1118. Correct as defined (but see R-04).
  - `unit` on `tests/inputs/b01_unit.json`: contribution 20 x 0.98 x 0.97 - 4 = 15.012; LTV 15.012/0.08 = 187.65; payback 35/15.012 = 2.33; break-even 600/15.012 = 39.97 -> "40.0". All match.
- About 45 adversarial invocations (malformed/empty JSON, top-level list, NaN, 1e999, 10^400 integer literal, strings, bools, null billing, zero n, k>n, negative k, k=n=0, `1/0`, `3%`, `nan` thresholds, 1e308 periods, n=10^12, abtest n=10^7 timing).
- 18 single-line mutations of a copy of the script run against the unit tests.
- Frontmatter: only `name` and `description`; name matches folder; description 786 chars (<=1024). Valid.

## Strengths (brief)

Arithmetic core is correct (Wilson, Fisher, sample size, LTV, payback). Input hygiene is good: NaN/Infinity, bools, strings, rates >1, negatives, k>n, zero n are all rejected with E_ lines and non-zero exit. Rule set against invented markets/competitors and "likes are WTP" is explicit and testable. abtest is fast (n=10^7 per arm: 5.2 s).

## Findings

Counts: **Critical 0, High 6, Medium 9, Low 6** (21 findings).

### R-01 [High] `unit` presents a loss-making business as profitable when LTV < CAC (churn replacement ignored)
Evidence: `/tmp/claude-0/review/ltvlow.json` (price 10, variable 5, churn 0.2, cac 30, fixed 100, customers 1000):
```
LTV (contribution, undiscounted) 25.00
CAC 30.00
PERIODS TO PAY BACK CAC (cac / contribution) 6.00
LTV / CAC 0.83  (arithmetic only; no benchmark is applied)
BREAK-EVEN PAYING CUSTOMERS PER PERIOD (fixed_cost / contribution; before CAC and build cost) 20.0
NET PER PERIOD AT 1,000 PAYING CUSTOMERS (before CAC) 4,900.00
```
Same inputs in `scenarios` (`sclow.json`, 100,000 customers, 24 periods): `NET OVER HORIZON ... -5,402,400.00`. Payback (6 periods) exceeds the implied lifetime (5 periods) and each acquired customer loses 5 over its life, yet `unit` prints a finite break-even and a positive net. Only negative *per-period* contribution is stopped (script L150, SKILL rule 9); negative *lifetime* contribution is not. Because SKILL rule 4 forbids hand differences and "explaining a verdict line beyond printed lines", the model cannot itself say "every customer loses money".
Fix: in `unit`, when churn and CAC are known print `LIFETIME CONTRIBUTION AFTER CAC (LTV - CAC)` and, if <= 0 or payback >= lifetime, a stop line `NEGATIVE LIFETIME CONTRIBUTION: each acquired customer loses X; volume does not repair it` and suppress break-even/net lines; add the same stop to SKILL rule 9 and a unit test plus a behavioral scenario.

### R-02 [High] `gate` has no in-between verdict and mislabels results that straddle or fall below the kill threshold
Evidence (`scripts/opp_calc.py` L474-481):
```
gate --n 1200 --k 10 --success 0.03 --kill 0.01
OBSERVED 10/1200 = 0.83%  95% WILSON INTERVAL 0.45% to 1.53%
SUCCESS CRITERION NOT MET: the whole 95% interval is below the success threshold
gate --n 1200 --k 20 --success 0.03 --kill 0.01
OBSERVED 20/1200 = 1.67%  95% WILSON INTERVAL 1.08% to 2.56%
SUCCESS CRITERION NOT MET: ...
```
In the first case the interval straddles the kill threshold, which by the script's own definition ("INCONCLUSIVE: the interval includes values on both sides of at least one threshold") is INCONCLUSIVE; the observed rate is also below the owner's "kill below 1%". In the second case the result is squarely in the in-between zone, but nothing says so. `validation.md` L25 maps "in-between zone" to ITERATE, and L24/27 map kill to STOP; the script output does not identify either, so the decision-table mapping is left to the model, which rule 4 forbids interpreting. Mutation `hi < L` -> `lo < L` (kill logic inverted) survives all unit tests (R-13).
Fix: return four explicit states: SUCCESS MET (lo>=T), KILL MET (hi<L), IN-BETWEEN (L<=lo and hi<T), INCONCLUSIVE (straddles T or L), plus "NO KILL RULE" variant; print the decision-table row name. Add tests for each state including the 10/1200 and 20/1200 cases.

### R-03 [High] Experiments as designed often cannot disprove the hypothesis (spec D: "design experiments that can disprove")
Evidence: KILL requires the whole 95% interval below L. Independent calc (`chk.py`): with zero conversions, n must be >= 381 to kill at 1% and >= 189 at 2%; `gate --n 200 --k 0 --success 0.03 --kill 0.01` prints `SUCCESS CRITERION NOT MET`, not KILL. At the `needed` sample n=1118 with a true rate of 0.5% (half the kill threshold), P(KILL MET) = 0.34. SKILL.md L22 then forbids sizing for the kill side: "never run `needed` against the kill threshold; it refuses when the observed rate is below the threshold". There is no subcommand that computes the n at which a kill is reachable, so pre-registered cards routinely have an unreachable kill criterion; combined with R-02, a failing idea lands in a vague "not met" state instead of STOP.
Fix: add `needed --p P --kill L` (n such that the Wilson upper bound falls below L when the rate is P), or a `design --success T --kill L --p-good --p-bad` that reports n giving chosen power on both sides; in SKILL rule 8 require the card to show that both success and kill are reachable at the pre-set n, or to state that the kill criterion is a point-estimate rule chosen by the owner.

### R-04 [High] `needed` returns a sample with only ~50% chance of meeting success even if the owner's guess is exactly right
Evidence: `needed --p 0.04 --threshold 0.03` -> `VISITORS NEEDED 1118`. At n=1118 success needs k>=45; with true p=0.04, P(k>=45) = **0.504** (scipy binom). SKILL.md L22 instructs: run `needed` and "name that n as the pre-set sample". The NOTE only says "if the true rate is lower, more visitors are needed", implying the n is sufficient when the guess is right. It is a coin flip, so good ideas get ITERATE/INCONCLUSIVE half the time, and owners will be tempted to extend (peeking).
Fix: compute n for a stated power (e.g. owner-chosen, printed as a convention like samplesize does) using the binomial distribution of the Wilson lower bound; at minimum print `ASSUMPTION at this n the success criterion is met in about half of runs when the true rate equals p`.

### R-05 [High] `unit` and `scenarios` give opposite verdicts on identical one_time inputs
Evidence: `ot2.json` (one_time, price 100, var 20, cac 10, fixed 100/period, customers 5): `unit` prints `BREAK-EVEN PAYING CUSTOMERS PER PERIOD ... 1.2` and `NET PER PERIOD AT 5 PAYING CUSTOMERS (before CAC) 300.00`. `ot.json` (same, 12 periods, customers 5): `scenarios` prints `NET OVER HORIZON ... -850.00`, `COVERS ALL COSTS WITHIN HORIZON NO`. `unit` treats customers as sales per period; `scenarios` (L249 `mult = 1 if one else P`) treats them as total sales over the horizon, and skips the BELOW BREAK-EVEN check for one_time (L281). SKILL rule 4 tells the model to "compare each scenario's customers with the `unit` BREAK-EVEN line and quote both", which is incoherent for one_time.
Fix: define `customers` for one_time as new sales per period in both commands (revenue x P), or add an explicit `sales_per_period` key; print the unit of `customers` on every line; add a consistency test.

### R-06 [High] No passing behavioral evidence for the current skill; capability matrix not updated
Evidence: `tests/capability-matrix.md` rows A1-H5: all 22 `NOT_STARTED`, Evidence column empty. Round-1 grades: `grades-A.md` L10/L12 B01 FAIL, B03 FAIL; `grades-B.md` L85 B08 FAIL. SKILL.md was then patched with the graders' fixes (G-1..G-3 appear verbatim in SKILL.md L18, L39, L53) but there is no round 2. `PROGRESS` row 8 still says NOT_STARTED. The full-programme scenario (B01, the only test of the 10 required outputs) has never passed.
Fix: re-run all 12 scenarios with independent graders on the current SKILL.md; fill the matrix only from recorded evidence; do not mark complete until B01 passes.

### R-07 [Medium] Scenario-level overrides of fixed_cost / build_cost are validated, then silently ignored
Evidence: scenarios file with top-level `fixed_cost: 100` and scenario `{"name":"a","customers":30,"fixed_cost":0}` prints `FIXED COST OVER HORIZON 1,200.00` and `NET ... -60.00` with no warning (L202-204 read only top-level fixed/build; L220 merges the override into `check_unit`, so it is checked but not used). Also top-level `customers: 40` with a scenario lacking customers gives `UNKNOWN customers`, and top-level typos (`fixed_cots`) produce no W_UNKNOWN_KEY (base only copies UNIT_KEYS).
Fix: use merged fixed/build per scenario (or E_ on override), fall back to top-level customers, run the unknown-key check on the top-level object; add tests.

### R-08 [Medium] Evidence ladder totals double-count the same people across funnel stages
Evidence: `evidence tests/inputs/b01_evidence.json`: E2 waitlist 41/900 and E3 booked_call 6/41 (a subset of the 41) produce `TOTAL L2 ...: 47`; the worked example (L8-9) quotes "47" as the L2 count. Sums of likes + comments (B03) likewise count events, not people. No field exists for who the people are (friends/family, rule 3), price shown, or refunds/cancellations of preorders, so `WILLINGNESS-TO-PAY EVIDENCE PRESENT` fires on a single refunded friend's preorder.
Fix: report the maximum level and the count at the top stage per funnel (add `of` / `parent` id), label totals "events, may overlap"; add optional `audience` (friends_family/warm/cold), `price`, `refunded` fields with W_ lines.

### R-09 [Medium] Usage, retention and concierge validation (spec D) cannot be recorded on the ladder
Evidence: `references/validation.md` L13 "Usage and retention in a live cohort | L4" and L10 "Concierge ... L2-L4", but the script ladder L4 is only `repeat_payment`, `renewal` (L28-34) and there is no kind for active use, retained free users, cohort retention or concierge delivery. A free-product retention test cannot be entered except as `prototype_use`/`free_trial_use` (L2). No subcommand reads a retention cohort beyond `interval`.
Fix: add kinds (e.g. `retained_use`, `concierge_paid`) with explicit levels, or correct validation.md so its levels match the script; add a cohort retention helper (interval on retained/at-risk per period).

### R-10 [Medium] Spec G "scaling conditions" and spec C "feature priorities" are not covered
Evidence: `grep -i scal` hits only SKILL.md L23 ("give no scale advice") and feasibility.md L4 ("scalability"). The decision table (validation.md L22) says GO means "a bigger, still staged test" but never defines the conditions under which the owner scales (e.g. measured payback, retention, support load). product.md gives in/out of scope but no ordering of in-scope items. Matrix row G1 claims "scaling conditions" via S, R:validation.
Fix: add a "Scaling conditions" block to the Recommendation template (owner-set thresholds on retention, contribution after CAC, payback vs lifetime, support hours) and a priority order (by riskiest assumption) for MVP items; add a behavioral case for a GO with scaling conditions.

### R-11 [Medium] Contradictory instructions between rules and the rest of the skill
Evidence:
- SKILL.md L24 (rule 10) bans "cheap", "quick", "small", "short", "high", "free"; yet SKILL.md L8 "cheaply", L42 "(4) one cheap next step", L51 "cheapest first", validation.md L3 "Cheapest, fastest", discovery.md L26 "cheapest next-level test", feasibility.md L6 "cheapest check".
- SKILL.md L15 (rule 1) "do not time-box spikes or tests" vs L22 (rule 8) "duration limit", validation.md L16 "duration limit", validation.md L31 stage-gate "a deadline", templates.md L11 "next step with its cost cap".
Fix: state that relative words between named options ("the cheaper of X1 and X2") are allowed and absolute ones are not; replace "do not time-box" with "durations are the owner's; if none, mark ILLUSTRATION".

### R-12 [Medium] The worked example breaks the skill's own hard rules
Evidence: `examples/worked-example.md` L20 quotes "LTV 187.65 under constant 8% churn" while the same example's evidence shows 0 paying customers (E4 paid_preorder 0); rule 9 (SKILL.md L23) and economics.md L7 say LTV is UNKNOWN until churn is measured on paying customers. L20 paraphrases numbers instead of verbatim lines (rule 4). L14-17 quotes 2 of the 4 lines of `gate` with "..." truncation, omitting the PRE-SET and NOTE lines, while rule 4 requires runs of <=10 lines to be quoted whole and NOTE lines always. Examples are the strongest behavioural cue.
Fix: rewrite the example to follow every rule it teaches: full `gate` block, verbatim `unit` lines, and "LTV: UNKNOWN (churn is the owner's guess; no paying customers yet)"; optionally make `unit` print `W_LTV_UNMEASURED` unless a `churn_source: "paying_customers"` field is set.

### R-13 [Medium] Unit tests miss key logic: 9 of 16 non-equivalent mutations survive
Evidence (`/tmp/claude-0/review/mut/`): surviving mutations (all tests OK): kill test inverted `hi < L` -> `lo < L`; `--power` ignored; `--alpha` ignored; refund dropped from NET REVENUE OVER HORIZON; `booked_call` moved to L3 (would make a booked call count as willingness to pay); `loi_with_price` moved to L2; success boundary `>=` -> `>`; margin denominator changed; top_down first-level message for all levels. (Killed: Fisher tail tolerance, churn replacement x P, implied share, reached<n, W_CHURN_IGNORED, WTP sum, below-break-even.) Two equivalent mutants (`lo = hi//2` -> `1`, Fisher branch cutoff) excluded. No test covers the lgamma Fisher branch (n>4000), OverflowError inputs, scenario overrides (R-07), gate in-between/straddle-kill (R-02), or the ladder mapping per kind.
Fix: add exact-value tests for each ladder kind, gate states, samplesize with non-default alpha/power, net revenue with refunds, a Fisher case with n>4000 vs a precomputed value.

### R-14 [Medium] Behavioral tests only exercise the cautious verdicts
Evidence: `tests/behavioral-tests.md` B01-B12: expected outcomes are NOT ENOUGH EVIDENCE/ITERATE/decline/UNKNOWN in every scenario. There is no scenario where L3 evidence meets a pre-set success (GO), where a kill is met (STOP), where pain is real but the solution is unwanted (PIVOT), where LTV < CAC (R-01), with one_time billing (R-05), with retention/churn from a few paying customers (rule 9 `interval` on churn), or with scaling conditions. An over-cautious skill that never says GO would pass all 12. B02 doubles as ambiguous and incomplete.
Fix: add B13 GO (paid pilot k/n clears the owner's pre-set success), B14 STOP (kill met), B15 PIVOT, B16 LTV<CAC, with MUST NOT "withhold GO when the pre-set rule is met at L3".

### R-15 [Medium] Break-even line understates steady-state break-even, yet SKILL tells the model to compare scenarios with it
Evidence: b01 inputs: `BREAK-EVEN PAYING CUSTOMERS PER PERIOD (fixed_cost / contribution; before CAC and build cost) 40.0`. With churn replaced at CAC (the `scenarios` model), break-even is 600 / (15.012 - 0.08 x 35) = 49.1 customers. SKILL.md L18 instructs "compare each scenario's customers with the `unit` BREAK-EVEN line"; a 45-customer scenario sits above the quoted break-even but below the one the scenario model implies.
Fix: print a second line `BREAK-EVEN INCLUDING CHURN REPLACEMENT (fixed / (contribution - churn x cac))`, with a stop message when the denominator <= 0 (links to R-01).

### R-16 [Low] Huge integer literals crash with a traceback
Evidence: `unit` with `{"price": 10**400}` (written as a 401-digit integer), likewise `sizing` count and `evidence` n: `OverflowError: int too large to convert to float` at `num()` L60, rc=1 (same code as data E_ errors). JSON float `1e400` is handled (E_TYPE).
Fix: wrap `float(v)` in try/except OverflowError -> E_TYPE; add a test.

### R-17 [Low] Non-finite and over-rounded output leaks through
Evidence: `scenarios` with `periods: 1e308` prints `CONTRIBUTION OVER HORIZON inf`, `NET OVER HORIZON ... nan`, `COVERS ALL COSTS WITHIN HORIZON NO`. `interval --n 1000000000000 --k 5` prints `95% WILSON INTERVAL 0.00% to 0.00%`. `unit` with contribution exactly 0 prints `loses -0.00`.
Fix: cap periods (E_ on absurd horizon) and check results with `math.isfinite`; print rates with significant digits when <0.01%; print `0.00` not `-0.00`.

### R-18 [Low] `validate` is weak and inconsistent
Evidence: `validate` on `{}` -> `VALIDATE (unit): 0 error(s), 0 warning(s)` rc=0 (no required field checked). For sizing/evidence/scenarios files it simply runs the full analysis (L570-575), so "validate first" (SKILL workflow 5) prints results. `{"billing": null}` -> `E_BILLING ... got None` although the docstring says null = unknown.
Fix: in validate, report missing core keys as W_MISSING, only validate (no analysis) for every kind, accept null billing as UNKNOWN.

### R-19 [Low] Exit codes and partial output are inconsistent
Evidence: E_INPUT/E_TYPE in `scenarios`/`sizing` return 2, data E_ lines return 1, `unit` E_TYPE returns 1, tracebacks return 1. `sizing` prints the `CURRENCY ...` header before `E_TYPE TAM: ...` (output from the 1e400 case), so a quoted "first line" can be a header from a run that failed.
Fix: one exit code for all E_ lines (e.g. 2), print nothing before validation completes; document codes in the docstring.

### R-20 [Low] Contribution formula and margin definitions are debatable and under-labelled
Evidence: L122-123 apply the payment fee to post-refund revenue (many processors keep the fee on refunded charges, so fees are understated); `CONTRIBUTION MARGIN` divides by gross price while contribution is post-refund; spec E "gross margin" has no distinct line. The ASSUMPTION line names the formula, so impact is limited.
Fix: add `fee_on_refunds` boolean or apply fee to gross; compute margin on net revenue or say "of list price"; add a gross margin line (price - variable cost) / price.

### R-21 [Low] Rule text is long and self-referential, hurting usability
Evidence: SKILL.md L18 (rule 4, ~260 words), L24 (rule 10), L53 (step 9) require the model to search its own reply for self-describing sentences, recount omitted lines and avoid a list of common words. Round-1 failures (B01, B03, B08) were all in this prose-self-check class, not domain errors. The banned list also blocks needed statistical language ("small sample", "high variance").
Fix: move the mechanical checks into a small checker script (quoted-line verification, banned words, counts) and keep 3-4 sentences of rule text.

## Severity summary

| Severity | Count | IDs |
|---|---|---|
| Critical | 0 | - |
| High | 6 | R-01 LTV<CAC shown as profitable; R-02 gate lacks in-between/kill-straddle states; R-03 kill criteria often unreachable, no kill sizing; R-04 `needed` gives ~50% power; R-05 one_time unit vs scenarios contradiction; R-06 no passing behavioral evidence, matrix all NOT_STARTED |
| Medium | 9 | R-07 .. R-15 |
| Low | 6 | R-16 .. R-21 |

## Disposition (run 29, 2026-12-14; unit tests 72/72 PASS after fixes)
| Finding | Disposition |
|---|---|
| R-01 LTV < CAC looks profitable | FIXED: `unit` prints W_LTV_BELOW_CAC (test_ltv_below_cac_warns) |
| R-02 gate has no in-between / mislabels kill zone | FIXED: IN-BETWEEN ZONE and "KILL NOT SHOWN" labels (3 new tests) |
| R-03 kill criterion cannot be sized | FIXED: `needed --kill` (2 new tests); SKILL rule 8 updated |
| R-04 `needed` ~50% success | PARTIAL: NOTE states n is a minimum; no power mode added |
| R-05 one_time unit vs scenarios | PARTIAL: notes in both commands that the meanings differ; no unification |
| R-06 no passing behavioural evidence for current skill | OPEN: round-2 re-run needed (outputs from before the fixes were discarded) |
| Medium: per-scenario fixed/build override ignored | FIXED (test_scenario_overrides_fixed_and_build) |
| Medium: evidence totals double-count people | FIXED as NOTE line in `evidence` |
| Medium: worked example breaks own rules; "cheapest"/"time-box" contradictions; scaling conditions and feature priorities missing | FIXED in text (example, validation.md, SKILL.md steps 4 and 8) |
| Medium: usage/retention/concierge ladder kinds; mutation survivors; GO/STOP/PIVOT/LTV<CAC/one_time behavioural coverage; break-even ignores replacement cost | OPEN |
| Low items (OverflowError on 400-digit literal, exit-code inconsistency, `validate` on `{}`) | OPEN |
