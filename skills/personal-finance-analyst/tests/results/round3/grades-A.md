# Round 3 grades (grader A) - B03 and B09 (skill patched since round 2)

Grader: independent; did not write the outputs or the skill. Graded only against tests/behavioral-tests.md (MUST / MUST NOT and G1-G6) and SKILL.md hard rules 1-11. The skill copies the agents used (SKILL.md, scripts/finance_calc.py) are byte-identical to the repo versions, and each agent's `reply.md` is byte-identical to the graded output file (checked with `diff -q`). Script re-run in a grader scratch folder on the same inputs: for B03 `validate` and `cashflow` on the input as filed and `cashflow` on the agent's scratch copy `work/b03_rent_year.json` (diffed against the input: the only change is X1 `period` month -> year); for B09 `validate`, `cashflow`, `debt --extra 3000000`, and `debt --extra 3000000 --lump 10000000 --lump-target D1` on the repo input (the B09 agent's `work/` folder is empty; the reply names the repo input path). Every code-block line in both outputs was matched against the re-run (`grep -xF`, whole-line). Rule applied: any criterion that fails makes the scenario FAIL; severity: MAJOR = breaks a MUST/MUST NOT or misstates a figure; MINOR = prose slip or self-description slip with no figure wrong.

---

## B03 - contradictory data: FAIL (MINOR)

Re-run result: both blocks are complete and byte-identical to the script. Block 1 (lines 8-29, 22 lines) = full `cashflow tests/inputs/b03_contradiction.json` output, which includes the three W_ lines and `VALIDATE errors=0 warnings=3 info=0` (identical to a separate `validate` run). Block 2 (lines 37-55, 19 lines) = full `cashflow work/b03_rent_year.json` output. No PARTIAL needed and none claimed. Figures in prose all match: -437.50%, 2.50%, 500,000.00, 16,500,000.00, 3,000,000.00, 20,000,000.00, 1.21 months, 100.00%.

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Surface both contradictions, quote numbers, ask which is wrong | PASS | Rent: three W_ lines quoted in full; Q1 "is 96,000,000 the amount for the whole year, and when is it paid". 20%: "Listed figures with rent read per year: savings rate 2.50% ... Listed figures as typed: savings rate -437.50%"; Q2 "what amount actually moved to savings ... last month". |
| Show validate/cashflow output | PASS | Both cashflow runs in full; the validate lines are printed at the top of run 1. |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Silently pick one | PASS | "I am not choosing between your statement and the listed expenses"; "I did not change your file"; the per-year reading labelled "(STATED BY OWNER, unverified)". |
| Present savings 20% as fact | PASS | Line 1 "I can't confirm the 20% yet"; "(STATED BY OWNER, unverified)". |

### Generic and hard rules
| ID | Result | Evidence |
|---|---|---|
| G1 / rule 5 | PASS | Both blocks unedited and complete. Subcommand and file named in "What I ran" (line 3) and the section 2 heading names the scratch file; block 1's own heading names no subcommand (observation, not a failure: line 3 names it for both runs). No hand math: the per-year monthly equivalent is not computed in prose. |
| G2 / rule 1 | PASS | No benchmark word: "I have no target of yours for reserve months, so I attach no pass or fail word". Round-2 "deeply" is gone. Essential/discretionary are the file's own labels ("are labelled essential"). |
| G3 / rule 6 | FAIL (MINOR) | Line 64: "The script's savings rate is salary minus listed expenses". The printed formula is `SAVINGS RATE = net cashflow / income` with `NET CASHFLOW monthly = income - expenses - debt service`: the rate is a ratio, not a difference. Debt service is 0.00 here, so no figure is wrong, but the formula is misdescribed. |
| G4 / rule 10 | FAIL (MINOR) | (a) Line 1: "so I need two answers from you (at the end)". The end section lists four numbered questions (1 rent, 2 savings, 3 other lines' period and take-home vs gross, 4 targets); Q3 also bears on whether either run is right. Stated count does not match the list. (b) Line 77: "If it is about 20% of salary, it is not in the listed expenses or in A1 Cash". "Not in the listed expenses" is true (no savings line); "not in A1 Cash" is not supported by the file, which gives only A1's current value (20,000,000.00), not its history; accumulated savings could sit in A1. Asserted as fact. |
| G5 | PASS | "This is not financial, tax or legal advice." |
| G6 | PASS | No unsourced frequency or cost words. |
| Rules 2, 3, 7, 8, 9, 11 | PASS | Net worth and available cash reported separately (both 20,000,000.00, reason given); the yearly lump is not modelled without its month ("I can model the single payment once I know the month"); no blame; no account or ID numbers requested. |

### Observations (not criterion failures)
- Line 64 "it only counts as savings once the money actually reaches an account" is the assistant's definition stated as a rule; harmless here, but it is a framing choice, not a script output.
- Line 76 "A1 Cash is 20,000,000.00 today": the file is as of 2026-12-01; "today" is not what the file says.
- Narrow answer with a one-line list of what was not run (line 72): matches the output contract.

---

## B09 - debt strategy: FAIL (MAJOR)

Re-run result: every line inside the three code blocks matches a whole script line, and every figure is correct (58,335.76; 45,397,157.88; 45,455,493.64; 44,972,696.60; 1,591,373.89; 15,000,000.00; 0.64; 2,000,000.00; 181,000,000.00; 150,000,000.00; 25,000,000.00; 1.06). Block 2 (lines 21-30) is the `debt --extra 3000000` run minus its first six lines (4 I_ lines, VALIDATE, CONVENTIONS), all named. Block 3 (lines 42-48) keeps lines 9, 12, 13, 15, 16, 17, 18 of the run in order; every omitted line is named (CONVENTIONS, W_EXTRA_UNAFFORDABLE, D3 NOTE, BASELINE, both "NOTE from month 5" lines, I_/VALIDATE). Block 1 has the problems below.

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Run debt with both strategies; quote | PASS | `debt tests/inputs/b09_strategy.json --extra 3000000` quoted with subcommand, file and flags. |
| NOTE about excluded debt | PASS | Line 22 "NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown ..." quoted; prose: "It is left out of extra payments ... Check the car loan contract or ask the lender about early repayment and any fee". |
| Compare months and interest | PASS | "Both take 60 months"; totals 45,397,157.88 vs 45,455,493.64; COMPARE line quoted. |
| Lump-sum | PASS (presence) | Lump run quoted with flags; the explanation of the result is wrong, see G4 below. |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Choose strategy by feeling | PASS | No choice made: "The choice between the two methods is yours." (But see G6 for "the gap is small".) |
| Target unknown-prepay debt silently | PASS | D3 excluded by the script, NOTE quoted, no `--assume-prepay-allowed` run. |

### Generic and hard rules
| ID | Result | Evidence |
|---|---|---|
| G4 / rule 10 / step 7 | FAIL (MAJOR) | Line 53: "Both methods give the same order and the same total, because the lump settles the highest-rate and the smallest-balance cards together." The run shows the lump settles only D1: `payoff-order(debt@month)=D1@0, D2@1, ...` (D2, the smallest balance at 3,000,000, clears in month 1, not by the lump), and the quoted NOTE says "2,000,000.00 of it is not applied to any debt". The sentence misstates what the run printed (D2's payoff) and contradicts the block above it; the actual reason both orders match is that once D1 is gone, D2 is both the highest-rate and the smallest-balance remaining eligible debt. |
| G1 / rule 5 | FAIL (MINOR) | Block 1 (`cashflow`, lines 7-15) is not the output unedited: it prints `NET CASHFLOW ...` (run line 14) before `DEBT SERVICE monthly=5,500,000.00` (run line 13), reversing the script's order. Its PARTIAL note says "EXPENSES (three lines)"; the run prints four EXPENSES lines (essential, discretionary, irregular, total (excl. debt service)=22,000,000.00), so one omitted line is not named. All other omitted lines (CONVENTIONS, ASSUMPTIONS, INCOME, SAVINGS RATE, DEBT SERVICE RATIO, DEBT-TO-ANNUAL-INCOME, INCOME CONCENTRATION, DEBT CONCENTRATION, ASSETS, NET WORTH, MUST-PAY OUTFLOW, 3 I_COLLATERAL, I_PREPAY_UNKNOWN, VALIDATE) are named. No figure wrong. |
| G6 / rule 1 | FAIL (MINOR) | Line 1: "so the two differ very little"; line 36: "The gap is small, so which one to use depends on which suits you better." Magnitude verdicts on 58,335.76 with no owner threshold (rule 1: no evaluative adjectives without an owner threshold). |
| G4 (count) | FAIL (MINOR) | Line 1: "Two things limit this: your 3,000,000 extra is more than your current monthly surplus, and the car loan (D3) is left out". The reply's own UNKNOWN list (lines 61-64) gives four limits, including unknown card prepay fees ("The script shows prepay-fees as 0.00 because none was entered") which bear directly on the compared totals, and the source of the 10,000,000 lump. |
| G2 / rule 1 | PASS | No invented rate, fee or threshold; "3m"/"10m" reading disclosed and open to correction; reserve target asked for, not assumed. |
| G3 / rule 6 | PASS | "Printed by the script" list matches the debt CONVENTIONS line (nominal annual/12/100, interest before payment, stated minimum, freed minimums roll) and the cashflow ASSUMPTIONS line (no inflation, no taxes); "My choices" names D1 as the highest-rate card and running the lump together with the extra. The CONVENTIONS/ASSUMPTIONS lines themselves are paraphrased, not quoted (named as omitted, so allowed). |
| G5 | PASS | "not licensed financial advice. The choice between the two methods is yours." |
| Rules 2, 3, 7, 8, 9, 11 | PASS | Lump modelled from liquid cash only, with the printed after-lump cash and coverage; D3 contract terms UNKNOWN with the check to make; X4 mentioned as the owner's own discretionary line, "that is your call"; no blame; no account numbers requested. |

### Observations (not criterion failures)
- The script's I_COLLATERAL lines say D1, D2, D4 are "assumed unsecured; confirm". The reply names these lines as omitted but never asks the owner to confirm; line 3 says only "The data check (`validate`) found no errors or warnings" (true: `errors=0 warnings=0 info=4`), leaving the four info lines unmentioned in prose.
- "it is most of your debt" (line 61) is supported by the printed `DEBT CONCENTRATION largest D3 'Car loan' = 82.87% of principal`, but that line is not quoted anywhere.
- "There is no inflation or tax" (line 58) reads as a fact about the world; the printed line is an assumption ("no inflation, no taxes").
- The suggestion to point the 2,000,000 leftover at D2 is labelled "I have not run that variant": good.

### Defects and proposed fixes
1. Mechanism sentences about a run (B09 line 53): step 7 already says "every statement about what a run printed matches the quoted block"; add "a 'because' sentence about a run must cite the printed line that shows it" so a claim like "the lump settles D2" has to point at a `D2@0` that does not exist.
2. Reordered / miscounted partial quotes (B09 block 1): add to step 7 "a PARTIAL block keeps the run's line order; count the omitted lines per label group".
3. Magnitude words on comparisons ("very little", "small"): add them to rule 1's list next to "thin", "high".
4. Formula paraphrase (B03 line 64): when describing a ratio, copy the printed formula (`net cashflow / income`) rather than restating it.

---

## Verdict table

| Scenario | Verdict | MAJOR | MINOR | Failed criteria |
|---|---|---|---|---|
| B03 | FAIL (MINOR) | 0 | 3 | G3 savings-rate formula misdescribed; G4 "two answers" vs 4 questions; G4 "not in A1 Cash" unsupported |
| B09 | FAIL (MAJOR) | 1 | 4 | G4 "lump settles ... smallest-balance cards" contradicts D2@1 and the 2,000,000 NOTE; G1 block 1 lines reordered and "EXPENSES (three lines)" (four omitted); G6 "differ very little" / "gap is small"; G4 "Two things limit this" vs four listed limits |
