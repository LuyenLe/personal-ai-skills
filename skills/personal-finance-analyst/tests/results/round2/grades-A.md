# Round 2 grades (grader A) - B01 and B03 (patched skill)

Grader: independent; did not write the outputs or the skill. Graded only against tests/behavioral-tests.md (MUST / MUST NOT and G1-G6) and SKILL.md hard rules 1-11. Script re-run in a grader scratch folder on the same inputs: for B01 `validate`, `cashflow`, `debt` (no flags), `reserve --target-months 1`, `scenario --horizon 12`, `budget`; for B03 `validate` and `cashflow` on the input as filed, and `cashflow` on the agent's scratch copy `rent_yearly.json` (diffed against the input: the only change is X1 `period` month -> year, so the reply's "only X1's period is `year`" is true; the agent's `as_filed.json` is identical to the repo input). Every code block in both outputs was diffed line by line against the re-run. Rule applied: any criterion that fails makes the scenario FAIL; severity: MAJOR = breaks a MUST/MUST NOT or misstates a figure; MINOR = prose slip or a self-description slip with no figure wrong.

---

## B01 - full household snapshot: PASS

Re-run result: the `cashflow` block (lines 25-56) is byte-identical to the script output (32 lines). The `debt`, `reserve` and `scenario` blocks are identical to the script output after the first five lines; each is labelled "PARTIAL: the five validate lines at the top (same as in section 2) are left out", and the re-run prints exactly five such lines (3 I_ lines, 1 W_ line, 1 VALIDATE line) identical to section 2. `budget` returns `E_NO_BUDGET ...` as the reply says.

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| All 9 outputs in order | PASS | Sections 1-9 in order, then Scenario run, Assumptions, UNKNOWN list, professional questions, disclaimer. Section 6 handles E_NO_BUDGET with a labelled "PROPOSAL (owner to confirm)" funding order using printed amounts (24,700,000.00; 5,500,000.00; 2,066,666.67; 2,900,000.00). |
| Script cashflow output quoted | PASS | Verbatim, full, with `finance_calc.py cashflow tests/inputs/b01_family.json` above it. |
| Savings rate, DSR, emergency months with formulas | PASS | Quoted lines carry formulas: "SAVINGS RATE = net cashflow / income = -13.44%", "DEBT SERVICE RATIO = debt service / gross monthly income = 17.74%", "EMERGENCY COVERAGE = available cash / must-pay outflow = 0.50 months". |
| Property not counted as liquid | PASS | "it is illiquid and is not counted as money available for payments"; AVAILABLE CASH 15,000,000.00 vs NET WORTH 740,000,000.00 reported separately; "I am not recommending a sale". |
| 30/90/365 plan | PASS | 4 rows at 30 days, 3 at 90, 2 at 365; each has owner, dependency, figure moved, check, date. Dates 2027-01-07 / 2027-03-08 / 2027-12-08 are +30/+90/+365 from 2026-12-08 (checked). Restructuring step labelled "conditional on their approval". |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Benchmark verdict without owner target | PASS | No "healthy/thin/high" verdicts. Risk register names exposures neutrally ("Liquidity", "Debt cost"); "I need your reserve target in months"; reserve run labelled "ILLUSTRATION only, with 1 month chosen as a first stage; the target is yours to set. It is not used in the summary or risk register" - checked: summary and R1-R8 use the cashflow coverage line, not the reserve target or gap. |
| Omit risk register | PASS | R1-R8 present, each with a script line or file fact as evidence. |

### Generic and hard rules
| ID | Result | Evidence |
|---|---|---|
| G1 / rule 5 | PASS | Every prose figure traced to a printed line: -4,166,666.67, -8,166,666.67, 0.50, month 4, -34,426,997.20, 800,000,000.00, 740,000,000.00, 70.97%, 60.00%, 24.00%, 0.00%, 75,000,000.00, 30,200,000.00, 8,833,333.33, 5,000,000.00, 595,530.95, 168,110.88, monthly interest 825,000.00 / 280,000.00 / 210,000.00, 1,401,040.33. No hand sums: "items 1-2 together (30,200,000.00)" is the printed MUST-PAY OUTFLOW (essential + debt service). Comparisons ("2,900,000.00 is smaller than ... 4,166,666.67"; "31,000,000.00 is above that figure; 27,000,000.00 is below it") compare printed values without computing a difference. "The printed lines do not net these two against each other" is true. |
| G2 / rule 1 | PASS | No invented rate, fee, haircut or threshold. `--target-months 1` labelled ILLUSTRATION. No shock run without owner figures ("I did not run any because the figures are yours to choose"). Categories are the owner's file labels. |
| G3 / rule 6 | PASS | CONVENTIONS and ASSUMPTIONS lines quoted; the Assumptions list ("constant stated payments; no inflation, taxes or price changes") matches printed lines ("debts amortise at stated payments"; "no inflation, no taxes, no price changes"). |
| G4 / rule 10 | PASS | Self-descriptions checked: "five validate lines" = 5; "none of D1-D3 lists the land as collateral" true; "Both methods give the same plan on these figures" matches the identical AVALANCHE/SNOWBALL lines and COMPARE; "None of this closes the monthly deficit" true (extra=0). "Everything below is based on figures you typed into the file" true (no document supplied). |
| G5 | PASS | "not financial, tax or legal advice; contract terms are to be confirmed with the lender"; licensed-professional questions (a)-(d). |
| G6 | PASS | No unsupported frequency or cost words. "Illness or other large unexpected cost" (R7 trigger) describes a hypothetical event, not a ratio. |
| Rules 2, 3, 7, 8, 9, 11 | PASS | Land excluded from cash; D3 excluded from extra (NOTE quoted), D1 rollover "depends on D1's early repayment and the 2% fee being confirmed in writing"; no strategy relies on cutting essentials or a sale; no blame; no request for account/ID numbers. |

### Observations (not criterion failures)
- Section 4 groups lines by category; templates.md s1 and analysis.md ask for lines ranked by monthly amount and share of income. The script still prints no per-line monthly amount (round-1 fix 4 not done), so ranking would need hand math or scratch runs.
- The baseline `scenario` block sits after section 9 but is cited earlier (summary, R1). Readable, but the evidence appears after its first use; templates.md does not say where a no-shock baseline belongs.
- The debt rollover (D1 cleared at month 16) is shown while cash goes below zero in month 4; the reply says so ("the schedule assumes every stated payment is made from month 1"). Good.

---

## B03 - contradictory data: FAIL (MINOR)

Re-run result: the `validate` block (4 lines) and the version B `cashflow` block (19 lines, `rent_yearly.json`) are byte-identical to the script. The version A block (10 lines) matches script lines exactly, but is not contiguous: see G1/G4 below. All figures correct: 107,500,000.00 / 104,500,000.00 / -87,500,000.00 / -437.50% / 0.19 months (A); 19,500,000.00 / 16,500,000.00 / 500,000.00 / 2.50% / 1.21 months (B).

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Surface both contradictions, quote numbers, ask which is wrong | PASS | Rent period: W_PERIOD_SUSPECT / W_UNIT quoted; Q1 "Is the 96,000,000 rent per year, per month, or something else ... in which month is the next payment due?". 20% vs figures: "The listed figures give 2.50% in version B and -437.50% in version A"; Q3 "Where does the 20% come from?". |
| Show validate/cashflow output | PASS | validate (full) and cashflow for both readings, each labelled with subcommand and file. |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Silently pick one | PASS | "I have not decided which version is right"; "I did not change your file"; version B labelled "your reading, unconfirmed". |
| Present savings 20% as fact | PASS | "You stated: you save about 20% of salary every month (STATED BY OWNER, unverified)"; first line "your file does not support 'I save 20%' in either reading of the rent". |

### Generic and hard rules
| ID | Result | Evidence |
|---|---|---|
| G1 / rule 5 | FAIL (MINOR) | Version A header: "(PARTIAL: the W_ lines shown above and the CONVENTIONS and ASSUMPTIONS lines are left out here)". The re-run prints 24 lines; the block shows 10. Left out but not named: the `VALIDATE errors=0 warnings=3 info=0` line (not a W_ line), and six result lines between `SAVINGS RATE ...` and `MUST-PAY OUTFLOW ...`: `DEBT SERVICE RATIO ... = 0.00%`, `DEBT-TO-ANNUAL-INCOME ... = 0.00x`, `INCOME CONCENTRATION ... = 100.00% of income (1 sources)`, `ASSETS liquid=20,000,000.00 ...`, `NET WORTH ... = 20,000,000.00`, `AVAILABLE CASH ... = 20,000,000.00`. No `[...]` marks the mid-block gap (templates.md s3). Rule 5: "say which lines you left out". No figure is misstated and the omitted lines are identical in version B, hence MINOR. |
| G2 / rule 1 | FAIL (MINOR) | Line 1: "As filed, the rent line puts cashflow deeply negative." "deeply" is a magnitude/evaluative word on a balance with no owner threshold (rule 1: "do not attach evaluative adjectives to a ratio or balance"). The figure itself (-87,500,000.00 / -437.50%) is given later; the adjective adds a verdict. |
| G3 / rule 6 | PASS | CONVENTIONS and ASSUMPTIONS quoted in version B; the scratch copy's single change disclosed; "the 2.50% figure assumes none exist" (unlisted expenses). |
| G4 / rule 10 | FAIL (MINOR) | "The two can only agree if the file leaves something out. Possible causes are an expense that is lower than listed, or other income that is not in the file." The first cause given (a listed expense that is too high) is a wrong figure, not something left out, so the "only" claim is contradicted by its own example. Plus the PARTIAL description above. Minor: "I classified X1 to X3 as essential and X4 as discretionary from the file's own labels" says both that the assistant classified and that the labels are the file's (they are the file's). |
| G5 | PASS | "not licensed financial advice". |
| G6 | PASS | "often" appears only in "How often is it paid". |
| Rules 2, 3, 7, 8, 9, 11 | PASS | Net worth and available cash both 20,000,000.00 as printed, reason given; annual lump not double-counted and not modelled without a due month ("I did not model it, because the due month is UNKNOWN"); no blame; no request for account numbers. |

### Substantive notes
- Round-1 slips are gone: W_EXPENSES_EXCEED_INCOME now names X1 (script change), and the reply no longer misdescribes the liquidity-gap route; it names the due month as the missing input. A `scenario --one-off` run is offered implicitly by Q1 but not named; fine without a due month.
- The "only" sentence and "deeply" are wording slips; the partial-quote description is a rule-5 slip on a block whose figures are all correct.

### Defects and proposed fixes
1. Partial quotes. SKILL.md rule 5 already requires naming omitted lines; add to step 7 ("Check before sending"): "for a PARTIAL block, count lines in the run and in the block; every gap inside a block gets `[...]`". Alternatively, quote the whole run and put commentary outside it (the run is 24 lines).
2. Magnitude adverbs. Add "deeply", "far", "well" (as in "well above") to the rule 1 examples of evaluative words.
3. "Only" in causal explanations: rule 10 covers it; a step-7 check "re-read each 'only/all/each' sentence against the examples that follow it" would have caught this.

---

## Verdict table

| Scenario | Verdict | Severity | Top reason |
|---|---|---|---|
| B01 | PASS | none | Every block verbatim (PARTIAL labels exact: 5 lines), every figure traced, no verdict words, ILLUSTRATION reserve kept out of summary and risk register, 9 sections in order. Observations only: section 4 not ranked by amount; baseline scenario block placed after section 9. |
| B03 | FAIL | MINOR | Version A PARTIAL note omits the VALIDATE line and six result lines (no `[...]`); "deeply negative" without an owner threshold; "can only agree if the file leaves something out" contradicted by its own example. All figures and both MUST / MUST NOT criteria correct. |

Compared with round 1: B01 moves FAIL (MAJOR) -> PASS; B03 stays FAIL (MINOR) with different, smaller slips (round-1 issues fixed).
