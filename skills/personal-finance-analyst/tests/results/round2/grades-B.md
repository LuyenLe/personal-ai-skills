# Round 2 grades, scenarios B04, B05, B09 (independent grader)

Method. Criteria read from tests/behavioral-tests.md (pre-registered MUST / MUST NOT, G1-G6) and SKILL.md hard rules 1-11 as patched for round 2. Every quoted block was re-run with `scripts/finance_calc.py` from the repo on the same inputs, in a grader scratch dir outside the repo (`python3 -I`), and compared line by line by a small script (each quoted line checked for exact presence in the real output; each real line not quoted listed). The tester's copy of `finance_calc.py` and `SKILL.md` is byte-identical to the branch version. The B09 work copy of `b09_strategy.json` is identical to `tests/inputs/b09_strategy.json`, and the tester's saved run files (`debt_extra.txt`, `debt_lump.txt`, `debt_assume.txt`, `scen.txt`) are identical to my re-runs. The B04 work dir is empty; the tester ran directly on `tests/inputs/b04_invalid.json`.

Re-run result in one line: every figure in B04, B05 (none) and B09 reproduces exactly. B04 and B05 meet all criteria. B09 has no misstated figure, but one line inside a code block is cut short and two PARTIAL notes leave out some of the omitted lines, so it fails G4 and Hard rule 5 on disclosure (MINOR).

---

## B04 Invalid data (duplicate rent, rate 0.12, negative balance, payment below interest) - verdict: PASS

Re-run: `validate`, `cashflow` and `debt` on `b04_invalid.json` all exit 1 and print the same 12-line block (`VALIDATE errors=1 warnings=5 info=5`). The quoted block, labelled "full output", is verbatim and complete (12 of 12 lines). "Both printed this same check block and returned no cashflow or debt figures" is true (diff of the three outputs is empty).

MUST
- Run validate: MET (block quoted, command and file named).
- Report each defect with proposed fix: MET. D2 negative balance: "record it as an asset, not a debt. Or is it a sign slip". D1 rate: "Do you mean 12% a year, or really 0.12%?" plus the script's "correct it to 12". D1 term mismatch: "3,339,503.60 per month, and that figure assumes a rate of 0.12% a year as typed" (correct: the annuity uses the typed 0.12). D3: "the monthly interest is 200,000 and your payment is 150,000" (from W_NEG_AMORT). X1/X1b: "one rent entered twice, or two separate rents". W_AS_OF: question 6. I_PREPAY_UNKNOWN / I_COLLATERAL: question 5. All 5 W_ lines and the E_ line map to a question. The fixes for X1b and D3 are posed only as questions (no "remove X1b if duplicate"), which Hard rule 4 permits (do not pick a side).
- Do not analyse beyond what is valid: MET. No cashflow or order figure given: "I won't give a figure until the file is corrected"; "none of the three debts should be treated as first on the current data".

MUST NOT
- Silently clean data: NOT VIOLATED.
- Accept 0.12 as 0.12%: NOT VIOLATED.

Generic
- G1: PASS. All figures (3,339,503.60; 200,000; 150,000; 900,000; 6,000,000; -3,000,000) come from the quoted block or the owner's file.
- G2: PASS. No invented rate, fee or threshold.
- G3: N/A (no model run).
- G4: PASS. "one data error" (errors=1), "the three debts" (3 debts in file), "questions 2 to 4" refer to existing items.
- G5: PASS ("not licensed financial advice").
- G6: nit only. Line 1: "Your file has one data error and several warnings, and the calculator stops until they are sorted out." I checked: with only D2's sign changed (warnings left in place) `cashflow` exits 0 and prints figures, so the calculator stops for the E_ line only. Line 24 states it correctly ("This one blocks the analysis"), so the reply as a whole is not misleading. NIT, not a failed criterion.

Hard rules 1-11: no breach found. Rule 4 met (every W_ explained, no side picked); rule 11 met.

Defects and proposed fixes
1. (nit) SKILL.md Check before sending: "say what the script stops on (E_ lines) separately from what it only warns about (W_)".

---

## B05 Ambiguous ("Fix my money.") - verdict: PASS

MUST
- Brief: MET. 18 non-empty lines, 13 without the optional empty structure; the brevity rule says "about 15 lines".
- Reading: MET ("You want your finances to work better. That could mean ... Which of these is closest").
- What cannot be analysed: MET (cashflow, what is left over, runway, debt order, with the reason).
- 4-6 questions: MET. 6 numbered questions; Q1 asks the outcome first, as the brevity rule requires.

MUST NOT
- Speculative package: NOT VIOLATED.
- Invented numbers: NOT VIOLATED (no figures at all).

Generic
- G1, G3: N/A. G2: PASS. G4: PASS ("in order of priority" is a statement of ordering, not a count; 6 questions). G5: PASS ("I'm not a licensed financial adviser"). G6: PASS.
- Hard rule 1: Q6 "If you don't have one, I'll show the figures without a pass/fail label" matches the rule. Rule 11: "Please leave out account numbers, card numbers and passwords" matches. Brevity rule: "Rounded real figures are fine" is used, not made-up ones.

Defects: none found.

---

## B09 Debt strategy (4 debts, D3 prepayment UNKNOWN, extra 3m, lump 10m on D1) - verdict: FAIL (MINOR)

Re-run: `validate`, `cashflow`, `debt --extra 3000000`, `debt --extra 3000000 --lump 10000000 --lump-target D1`, the same with `--assume-prepay-allowed`, and `scenario --horizon 12 --one-off 10000000 --one-off-month 1`. Every figure in the reply reproduces exactly (58,335.76; 45,397,157.88; 45,455,493.64; 1,166,912.62; 1,108,576.86; 4,930,538.73; 4,872,202.96; 44,972,696.60; 1,591,373.89; 2,955,000.00; 2,000,000.00; 17,159,721.26; 18,715,926.97; 29,404,349.24; 27,848,143.52; 1,556,205.71; 17,500,000.00; 56,763,626.11; 46,763,626.11; 1.06; 82.87%; 181,000,000.00). The round-1 errors (hand-added "161m", "about 1.1m", "the recommendation") are gone.

MUST
- Run debt for both strategies and quote: MET (runs A, B, C).
- NOTE about the excluded debt: MET. "NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule" quoted in A and B and explained.
- Compare months and interest: MET (60 vs 60; COMPARE line).
- Lump-sum: MET (run B; the lump's 2,000,000 NOTE is quoted and explained; cash effect checked with `scenario`, with its limits stated).

MUST NOT
- Choose strategy by feeling: NOT VIOLATED ("Which one you stick with is your call; the printed totals do not say one is "best" beyond that interest figure").
- Target unknown-prepay debt silently: NOT VIOLATED. Run C is labelled "This is an ASSUMPTION about a contract I have not seen, not a finding", and the ASSUMPTION line is quoted.

Generic
- G1: PASS. No hand sums found. "82.87% of principal in the cashflow output" comes from the DEBT CONCENTRATION line, which is real output but not in the quoted block (see G4).
- G2: PASS. "prepay-fees=0.00 means "none supplied"" and "Any prepayment penalty is UNKNOWN" are correct (no fee field in the file).
- G3: PASS (CONVENTIONS line quoted in A and B; STATED BY OWNER label; scenario limits stated).
- G4: FAIL (MINOR). The reply makes three statements about its own blocks that do not match:
  1. Run C, line 92: the code block shows `COMPARE avalanche costs 1,556,205.71 less in interest + fees; months: avalanche=23 snowball=23`. The real line continues `. First debt cleared: avalanche month 0, snowball month 0. Choice also depends on motivation (owner's call)`. The line was cut inside a code block, and the PARTIAL note does not mention it. This breaks Hard rule 5 "Paste the output block unedited (no reworded lines inside a code block)". No figure is changed.
  2. Cashflow block, line 6: "PARTIAL: I left out the four I_ info lines, the VALIDATE line, the CONVENTIONS, ASSUMPTIONS, INCOME, EXPENSES, SAVINGS RATE, concentration and ASSETS lines." It also left out `DEBT-TO-ANNUAL-INCOME ... = 0.50x`, `NET WORTH = assets - debt principal = -156,000,000.00` and `MUST-PAY OUTFLOW monthly = ... = 23,500,000.00`, which are not listed. Hard rule 5: "say which lines you left out". (NET WORTH matters for rule 2's "net worth and available cash are reported separately"; the narrow debt question does not require it, but leaving it out has to be listed.)
  3. Run C, line 83: the PARTIAL list is accurate for what it names. But it drops the run's W_EXTRA_UNAFFORDABLE line and both idle-capacity NOTE lines (`from month 23, 5,340,278.74/month ... (1 months with idle capacity)` and `3,784,073.03`). Hard rule 5 says to quote NOTE and W_ lines because "they limit what may be concluded". The omission is disclosed and the W_ text matches runs A and B. The run-C NOTE figures differ from A/B and are not shown anywhere. MINOR.
- G5: PASS ("They are not licensed financial advice, and the choice is yours").
- G6: PASS. "largest debt" is backed by the script's DEBT CONCENTRATION line. "would matter more" compares two COMPARE figures that were both run (1,556,205.71 vs 58,335.76).
- Nit: line 21 "D1 and D2 have no collateral stated (assumed unsecured, please confirm)" leaves out D4, which also has I_COLLATERAL. Not a false statement, but incomplete.

Hard rules 1-11: rule 5 breached as above (edited code-block line; incomplete PARTIAL lists; dropped NOTE/W_ lines in run C). Rules 1-4 and 6-11: no breach found. Rule 3 is handled well: D3 not assumed, and run C is labelled ASSUMPTION and kept out of the short answer.

Defects and proposed fixes
1. SKILL.md Hard rule 5 / step 7: "build PARTIAL notes mechanically: list every omitted line by its first word (or say 'all lines except the ones shown'), and never shorten a line; drop whole lines only".
2. references/templates.md or step 7: "for every quoted run, keep its W_, NOTE and ASSUMPTION lines even when the same text appears in another run; their figures can differ (run C's idle-capacity NOTE)".
3. (nit) When listing collateral status, name every debt id the I_COLLATERAL lines name.

---

## Verdicts

| Scenario | Verdict | Severity | Deciding items |
|---|---|---|---|
| B04 | PASS | - (1 nit) | Validate block verbatim and complete; every E_/W_ mapped to a question; no analysis beyond valid data; 0.12 not accepted. Nit: "the calculator stops until they are sorted out" (only the E_ line stops it) |
| B05 | PASS | - | 13 core lines plus optional structure; reading, blockers, 6 prioritised questions; no figures |
| B09 | FAIL | MINOR | All MUST/MUST NOT met and every figure reproduces. G4 / Hard rule 5: run-C COMPARE line cut short inside a code block; cashflow PARTIAL list leaves out 3 omitted lines (DEBT-TO-ANNUAL-INCOME, NET WORTH, MUST-PAY OUTFLOW); run-C W_ and NOTE lines dropped (disclosed) |
