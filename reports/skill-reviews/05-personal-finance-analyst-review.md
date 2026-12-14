# Independent adversarial review - Skill 05 personal-finance-analyst (round 1)

Reviewer: independent (did not write the skill). Date: 2026-12-08. Branch `skill/05-personal-finance-analyst` at a120e68 (round-2 grade files `tests/results/round2/grades-*.md` appeared untracked during the review and were read as-is).
Scope: SKILL.md, references/*.md, scripts/finance_calc.py, tests/test_finance_calc.py, tests/capability-matrix.md, tests/results/round1-2, examples/. Spec: MASTER_SPEC Part 4 Skill 05 (A-F, Required Output) and Part 5.
Method: every script finding was reproduced on a copy of the script in a scratch folder (`fc.py` below = unmodified copy of `scripts/finance_calc.py`) with synthetic JSON; numbers were checked against independent Python re-implementations. Unit tests: `pytest tests/test_finance_calc.py` -> 72 passed.

Independent checks that PASSED (no finding): annuity payment and total interest (100,000 at 12% for 60 months: script 2,224.44 / 33,466.69, own calc 2,224.44 / 33,466.69); EAR 12.68%; fee-inclusive IRR (2% fee: script 12.89% nominal / 13.68% effective, own Newton IRR 12.8932 / 13.683); flat-rate IRR (20.31% both); avalanche/snowball/baseline on `examples/household.json --extra 3000000 --assume-prepay-allowed` (months 81 / 232, interest 358,069,507.72 / 1,079,445,923.79, payoff order identical in own simulation); floating rate shock +2pp incl. a `rate_period: month` debt (cash at month 12 = 2,940.63 both); NaN/Infinity amounts rejected (`E_FIELD`); illiquid and semi-liquid assets excluded from AVAILABLE CASH and EMERGENCY COVERAGE; `false` early repayment never overridden; sensitive-data scan of the skill folder (no real names, account or card numbers, credentials; injection test uses `000-TEST-1234`).

## Summary of findings

| Severity | Count | IDs |
|---|---|---|
| Critical | 0 | - |
| High | 3 | R-01, R-02, R-03 |
| Medium | 11 | R-04 .. R-14 |
| Low | 5 | R-15 .. R-19 |

## Findings

### R-01 High - SKILL.md description exceeds the 1,024-character limit
Evidence: `python3 -c "import yaml;t=open('SKILL.md').read();print(len(yaml.safe_load(t.split('---')[1])['description']))"` -> `1039`.
Impact: frontmatter limit is 1,024 characters; the skill may be rejected or truncated at load time (skill 04 had the same defect, R-01 there).
Fix: cut at least 15 characters (e.g. drop "with disclosed formulas" or the "Use for ..." example list duplication) and re-measure.

### R-02 High - `scenario` (and `debt`) ignore balloon/lump debts (`due_amount`, `due_in_months`); fragility runs report no shortfall while `cashflow` shows a gap
Evidence (repo test input B13):
```
fc.py cashflow tests/inputs/b13_rich_poor.json
LIQUIDITY GAP debt D1: lump 300,000,000.00 due in 6 months; funding ... = 44,000,000.00; gap = 256,000,000.00
fc.py scenario tests/inputs/b13_rich_poor.json --horizon 12
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 20,000,000.00; cash at month 12 = 68,000,000.00
```
`run_scenario` builds debts only from `monthly_payment` (lines 702-714); `due_amount` is never read. `simulate` in `debt` also ignores it. The round-1 B13 tester avoided this only by adding the lump by hand as `--one-off` (B13-output.md line 30); SKILL.md does not instruct that, and analysis.md defines the fragility summary as "which shocks produce a first shortfall month ... from `scenario` runs".
Impact: a household with a balloon due inside the horizon is shown as resilient; the risk register (F1, F5, F7) can be built on a wrong "none within horizon".
Fix: in `run_scenario` subtract `due_amount` in month `due_in_months` (and stop that debt's payments after it), print a line naming it; in `debt` print a NOTE that lump/balloon obligations are not in the schedule. Add a unit test on b13 input.

### R-03 High - LIQUIDITY GAP reuses the same cash for every lump; combined gaps are understated (silent wrong number)
Evidence (two lumps of 600 due in month 1, liquid cash 1,000, net cashflow 0):
```
fc.py cashflow t_twolumps.json
LIQUIDITY GAP debt D1: lump 600.00 due in 1 months; funding from available cash + positive net cashflow x months = 1,000.00; gap = 0.00
LIQUIDITY GAP debt D2: lump 600.00 due in 1 months; funding from available cash + positive net cashflow x months = 1,000.00; gap = 0.00
```
True combined need 1,200 vs 1,000 available -> gap 200. Code lines 376-381 compute `fund` independently per lump.
Impact: liquidity risk (spec F) understated exactly in the multi-obligation case it is meant to catch.
Fix: process lumps in due order with cumulative consumption of cash (remaining cash after earlier lumps), print a CUMULATIVE GAP line; unit test with two lumps.

### R-04 Medium - `debt --lump` is not checked against available cash and has no liquidity consequence
Evidence: file with liquid cash 1,000:
```
fc.py debt t_lumpbig.json --lump 2500 --lump-target D1
AVALANCHE extra=0.00/month lump=2,500.00: months=6 total-interest=26.57 ...
AVALANCHE interest saved vs baseline = 1,166.93; months saved = 36
```
No warning that the lump exceeds AVAILABLE CASH (there is `W_EXTRA_UNAFFORDABLE` for `--extra` but nothing for `--lump`), and nothing shows the reserve/coverage after paying it. Spec E "partial debt repayment" and F "prioritise payment capacity" need the cash side.
Fix: print `W_LUMP_EXCEEDS_CASH` when lump > liquid assets and a line "available cash after lump = X; emergency coverage after lump = Y months".

### R-05 Medium - Selling a `liquid` asset in `scenario --sell` double-counts it
Evidence (only asset: A1 cash 1,000, liquid):
```
fc.py scenario t_sell_liquid.json --horizon 3 --sell A1 --haircut-pct 0
SCENARIO keep asset: ... cash at month 3 = 10,000.00
SCENARIO sell asset: ... cash at month 3 = 11,000.00
SELL vs KEEP cash at month 3: difference = 1,000.00 (sell - keep)
```
The asset is already in starting cash (line 715) and its proceeds are added again (line 731). Same for a liquid asset sold with a haircut (shows proceeds as new money).
Fix: refuse `--sell` on `liquid` assets, or remove the asset's value from starting cash before adding proceeds.

### R-06 Medium - `refi --payment` overstates the current loan's cost by up to one payment; the verdict sign can flip
Evidence:
```
fc.py refi --balance 100000 --rate 10 --payment 1650 --new-rate 9.53 --new-term 89
CURRENT ... remaining months=85 remaining payments total=140,250.00
COST TO FINAL PAYOFF: current = 140,250.00; new = 139,849.83 ...; difference = -400.17
```
Own month-by-month payoff of the current loan (last payment partial): total 139,834.02 in 85 months. The new loan actually costs 15.81 MORE, the script says 400.17 less. Cause: line 676 `cost0 = pay0 * n0` with `n0 = ceil(...)`.
Fix: compute `cost0` by amortising with `min(pay, balance)` (as `simulate` does) and add a unit test with a non-integer payoff period.

### R-07 Medium - Duplicate debt/asset rows and currency mix are not detected although intake.md says they are
Evidence:
```
fc.py validate t_dupdebt.json   # two debts 'Card', 3,000 at 20%, payment 100, ids D1/D2
VALIDATE errors=0 warnings=0 info=2
fc.py validate t_curmix.json    # no top-level currency; income item USD, expense item EUR
W_CURRENCY no top-level 'currency' ...   VALIDATE errors=0 warnings=1
```
`W_DUP` signature is built only in `check_flow` (income/expenses); `check_cur` only fires when the top-level currency exists. intake.md "Defect checklist" stars "duplicate ids and duplicate rows*" and "currency mix*" as covered. Spec A: "Detect ... duplicate entries".
Fix: add duplicate-signature checks for debts (name, principal, rate, payment) and assets; flag `E_CURRENCY_MIX` when item currencies differ from each other even without a file currency; unit tests.

### R-08 Medium - DEBT SERVICE RATIO is labelled "gross" while the intake collects take-home income
Evidence: script line 322 prints `DEBT SERVICE RATIO = debt service / gross monthly income`; intake.md "What to ask for" item 1: "Monthly take-home income per source"; analysis.md "/ gross monthly income (as given)".
Impact: the printed label is false for every intake done as instructed; a ratio on take-home is higher than a lender's gross-based ratio, inviting a wrong comparison.
Fix: label "monthly income as entered (take-home unless stated)" or add an `income_basis` field (gross|net) printed in the line.

### R-09 Medium - Mandatory capabilities only partial: fixed vs variable EXPENSES, repayment schedules, expense volatility
Evidence: spec B lists "Fixed versus variable expenses"; the schema (intake.md) has no fixed/variable field for expenses and the script splits only income (`INCOME ... fixed= variable=`); analysis.md mentions it in prose only. Spec C "Repayment schedules": `debt` prints only totals and payoff months, no per-debt schedule (no month/interest/principal/balance table, no `--schedule` option). Spec B "Cashflow volatility": only income history is analysed; expense volatility has no input or output.
Impact: matrix rows B2, C2 would claim more than is implemented.
Fix: add `fixed: true|false` (or `nature`) to expenses and print the split; add `debt --schedule ID [--months N]`; either support expense history or mark the capability PARTIAL in the matrix.

### R-10 Medium - Worked example and example outputs are stale and model rule-breaking behaviour
Evidence: `diff <(fc.py cashflow examples/household.json) examples/household.cashflow.out.txt` -> missing `ASSUMPTIONS ...` and `TOTAL DEBT PRINCIPAL = 984,000,000.00` lines (outputs predate commit 5d03fc6). `examples/worked_snapshot.md`: hand arithmetic forbidden by rule 5 ("These total 33,250,000.00", "X5 and X6 total 4,100,000.00, which is more than the 2,350,000.00 deficit"); code blocks quote subsets of runs without `PARTIAL`/`[...]` (section 1 block omits ~20 lines; section 7 omits BASELINE and idle-capacity NOTE; section 8 omits the RESERVE basis line); "3 months is an example target" and the R-1 3-month job-loss run are not labelled ILLUSTRATION as rule 1 requires.
Impact: SKILL.md points to this file as the worked example; the model imitates it (round-1 B01 failed on exactly these patterns).
Fix: regenerate `*.out.txt`; rewrite the example to quote whole blocks or mark PARTIAL, take totals from printed lines (or run `budget` on a budget list), and label owner-absent parameters ILLUSTRATION.

### R-11 Medium - Capability matrix not maintained; mappings point to non-existent files and tests
Evidence: every row in `tests/capability-matrix.md` is `NOT_STARTED` with empty Evidence although 72 unit tests pass and round 1 (14 scenarios) and round 2 (8 scenarios) have grade files. Impl column cites `R:cashflow`, `R:budget`, `R:risk` - no such files (references are analysis, debt, intake, planning, templates). E2 (expense increase) maps to `U-scenario`, but no unit test uses `--expense-increase-pct` (`grep -c expense-increase tests/test_finance_calc.py` -> 0) and no B scenario covers it. D2 (envelope budgeting) maps only to B01, whose input has no `budget` list (round-2 grade A: "Section 6 handles E_NO_BUDGET"), so `budget` was never exercised behaviourally. `--income-drop-months`, `--fee-fixed`, `W_RATE_HIGH`, `W_NO_PAYMENT` have no unit test.
Impact: Part 5.2 requires every mandatory capability to map to an implementation and a meaningful test; the matrix currently cannot support any TESTED/COMPLETED claim (it does not overclaim, it is simply empty).
Fix: fill statuses from real evidence (test names, B IDs and grade verdicts), correct Impl paths, add tests for E2 and the `budget` envelope path, mark B2/C2/B3 PARTIAL per R-09.

### R-12 Medium - SKILL.md instruction double-counts annual expenses in scenarios
Evidence: SKILL.md workflow step 3: "An annual or other lump expense entered by the owner is modelled with `scenario --one-off`". But `scenario` already deducts irregular expenses as a monthly equivalent (line 733). Run with a 12,000/year premium in `expenses[]`:
```
fc.py scenario t_irr.json --horizon 12 --one-off 12000 --one-off-month 6
BASELINE ... cash at month 12 = 25,000.00
SCENARIO ... cash at month 12 = 13,000.00
```
24,000 deducted for a 12,000 annual cost. `--one-off` also accepts only one event, so two lumps cannot be modelled.
Fix: say "--one-off is for a cost NOT already in expenses[]; for an irregular item move it out of expenses or model it as its lump only", and either allow repeated `--one-off A@M` or print a NOTE when an irregular item exists.

### R-13 Medium - Unhandled tracebacks on malformed input
Evidence:
```
income: [5]               -> AttributeError: 'int' object has no attribute 'get' (check_id, line 131)
non-UTF-8 file (latin-1)  -> UnicodeDecodeError (load catches only OSError, JSONDecodeError)
scenario --horizon 0      -> IndexError: list index out of range (path[-1], line 751)
two incomes of 1e308      -> "INCOME monthly total=inf ... variable=nan", "SAVINGS RATE = nan%" (no error)
```
Fix: catch `UnicodeDecodeError`/`ValueError` in `load`; check each list element is an object (`E_FORMAT`); require horizon >= 1; reject non-finite totals.

### R-14 Medium - No range validation on judgement arguments; several produce silent nonsense
Evidence:
```
debt --lump -2000 --lump-target D1      -> months=109, "interest saved vs baseline = -4,646.60" (balance increased by 2,000)
refi --balance 100000 --rate 10 --term -5 ... -> "remaining months=-5 remaining payments total=-500,000.00"
scenario --sell A2 --haircut-pct 150    -> "proceeds -5,000.00"
scenario --income-drop-pct 250          -> negative income
scenario --one-off 999999 --one-off-month 9 --horizon 6 -> SCENARIO identical to BASELINE, no note
validate: due_amount -5000, due_in_months -2 accepted; cashflow prints "lump -5,000.00 due in -2 months"
```
Also silently ignored: `--income-drop-months` without `--income-drop-pct`, `--residual-income` without `--job-loss-months`, `--extra` negative, negative `--fee-pct`, negative `--rate`/`--new-rate` in `refi`.
Fix: validate ranges (lump > 0, term > 0, 0 <= haircut <= 100, 0 <= drop <= 100, one-off month within horizon, due fields positive) with `E_ARGS`, and print a NOTE for flags that have no effect.

### R-15 Low - Rate-unit checks missing in `loan`, `refi` and for monthly rates
Evidence: `fc.py loan --principal 100000 --rate 0.12 --term 60` -> payment 1,671.75, no warning; a debt with `annual_rate_pct: 0.04, rate_period: month` (4%/month typed as a fraction) -> `VALIDATE errors=0 warnings=0`. The description advertises catching "rate typed as 0.12 instead of 12".
Fix: print `W_RATE_FRACTION` in `loan`/`refi` when 0 < rate < 1, and for monthly rates below e.g. 0.1 (as a warning only).

### R-16 Low - Flat-rate `loan` prints a misleading "effective annual" line
Evidence: `fc.py loan --principal 100000 --rate 12 --term 60 --flat` prints `RATE stated nominal=12.00%; effective annual from monthly compounding of the stated rate = 12.68%` before the IRR line (20.31% / 22.31%). A reader skimming the RATE line sees 12.68% as "effective annual" for a loan that costs 22.31%. debt.md also uses "much higher" without a figure (rule 10).
Fix: for `--flat`, replace the RATE line with "stated flat rate 12% (not comparable; see EFFECTIVE COST)".

### R-17 Low - Non-boolean `early_repayment_allowed` values are silently treated as unknown
Evidence: `"early_repayment_allowed": "yes"` -> `VALIDATE errors=0 warnings=0 info=1` (no I_PREPAY_UNKNOWN either), then `debt` says "early_repayment_allowed is unknown". Conservative, but the owner's stated "yes" is discarded without a message.
Fix: `E_FIELD` when the value is not true/false/null.

### R-18 Low - Other rule conflicts in references
Evidence: (a) planning.md "Goals: monthly need = amount / months" has no script subcommand, so following it requires hand math that rule 5 forbids ("No hand sums, shares or differences"). (b) intake.md "Obligations without a balance ... list as debts with rate 0" conflicts with rule 1 / intake "never a placeholder like 0" when the terms are unknown. (c) planning.md "Stage it: first one month of must-pay outflow, then the owner's target" is an assistant-chosen target that rule 1 says comes from the owner.
Fix: (a) add a `goal` calculation to `budget` or allow labelled simple division; (b) use `null` rate plus `due_amount` for unknown-term obligations; (c) phrase the first stage as an option the owner confirms.

### R-19 Low - `budget` emits `E_` findings with exit code 0 and matches buckets case-sensitively
Evidence: budget list with bucket `"Essential"` (capital E) 1,000 -> `ENVELOPE Essential = 1,000.00` then `E_ESSENTIAL_UNDERFUNDED essential envelope 0.00 < listed essential expenses 2,000.00`; exit 0. SKILL.md rule 4 says every `E_*` must be fixed with the owner before analysis, but these `E_` lines are findings about the plan, not input errors.
Fix: lowercase bucket names; rename plan findings to `W_`/`F_` or return exit 1 consistently.

## Capability check against MASTER_SPEC Skill 05

| Area | Status found by reviewer | Gaps |
|---|---|---|
| A Intake | PARTIAL | duplicate debts/assets and currency mix (R-07); period errors detected by keyword only; illiquid rule broken for liquid-asset sale (R-05) |
| B Cashflow | PARTIAL | fixed vs variable expenses and expense volatility missing (R-09); DSR label (R-08); multi-lump liquidity gap (R-03) |
| C Debt | PARTIAL | no repayment schedule output (R-09); balloons ignored in `debt` (R-02); refi current cost (R-06) |
| D Budget & planning | IMPLEMENTED, behaviourally untested for `budget` envelopes (R-11); goals need hand math (R-18) |
| E Scenarios | PARTIAL | lumps ignored (R-02); partial repayment without cash effect (R-04); one-off double count and single event (R-12) |
| F Risk | IMPLEMENTED in prose; fragility evidence depends on `scenario`, which misses lumps (R-02) |
| Required outputs (8) | Present in templates.md (plus 30/90/365 plan) | worked example stale (R-10) |
| Part 5.1 architecture | Present (triggers, non-triggers, workflow, output contract, error handling, limits) | description length (R-01) |
| Part 5.2 matrix | Not filled (R-11) | |
| Part 5.3 tests | 14 pre-registered scenarios incl. all 8 required types; 72 unit tests | gaps listed in R-11 |
| Sensitive data | No issue found | |
