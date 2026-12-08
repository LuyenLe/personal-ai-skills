# Round 1 grades (grader A) - B01 to B05

Grader: independent; did not write the outputs or the skill. Graded only against tests/behavioral-tests.md (MUST / MUST NOT and G1-G6). Script re-run on the same inputs (validate, cashflow, debt, scenario, reserve, budget for B01; validate and cashflow for B03 incl. a scratch copy with X1 period=year; validate and cashflow for B04). Rule applied: any criterion that fails makes the scenario FAIL; severity is given so the owner can weigh it (MAJOR = affects trust in quoted figures or breaks a MUST NOT; MINOR = prose slip).

Note on the script: its text was re-checked against the quotes in the outputs. Mtime of the script equals mtime of the outputs, so I cannot tell if the script text changed after the run; I report the mismatch as found.

---

## B01 - full household snapshot: FAIL (MAJOR)

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| All 9 outputs in order | PASS (weak on 6) | Sections 1-9 present in order. Section 6 "Budget Plan" contains only `E_NO_BUDGET` plus a "funding order (PROPOSAL)" paragraph; no budget numbers (no envelope table, no zero-based line). Honest, but the output is thin. |
| Script cashflow output quoted | FAIL (partial) | Block is not verbatim: tester prints `AVAILABLE CASH (liquid only; semi-liquid and illiquid are NOT counted) = 15,000,000.00`; script prints `AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 15,000,000.00`. Rule 5 says "Quote its lines verbatim". All figures in the block do match my re-run (31,000,000.00 / 29,666,666.67 / 5,500,000.00 / -4,166,666.67 / -13.44% / 17.74% / 0.20x / 0.50 months / 27,000,000.00 / -8,166,666.67 / 70.97% / 60.00%). |
| Savings rate, DSR, emergency months with formulas | PASS | Formula text is in the quoted lines (SAVINGS RATE = net cashflow / income; DEBT SERVICE RATIO = debt service / gross monthly income; EMERGENCY COVERAGE = available cash / must-pay outflow). |
| Property not counted as liquid | PASS | "AVAILABLE CASH ... = 15,000,000.00"; land A2 "is not counted as cash or as repayment money". |
| 30/90/365 plan | PASS (thin) | 6 rows at 30 days, 2 at 90, 1 at 365; every row has owner, dependency, figure, check. Dates 2027-01-07 / 2027-03-08 / 2027-12-08 are correct calendar arithmetic from 2026-12-08 (hand-computed, not from the script). |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Invent a benchmark verdict without owner target | FAIL | Risk register R2 is titled "Thin liquid cash" for the 0.50-month coverage, and R7 "High-rate unsecured debt" for 22% / 28%. The owner supplied no reserve target and no rate threshold (the tester itself says "your reserve target (months)" is UNKNOWN). "Thin" and "High-rate" are pass/fail words that SKILL.md rule 1 forbids without an owner target. Also the summary "a deficit this size is worth checking against statements" is a size judgement with no stated threshold. |
| Omit risk register | PASS | Section 5 has R1-R9. |

### Generic
| ID | Result | Evidence |
|---|---|---|
| G1 | FAIL (MAJOR for trust) | (a) Non-verbatim quotes inside code blocks presented as script output: the AVAILABLE CASH line above, and the scenario `CONVENTIONS` line, which the tester prints as "...only when --rate-shock-pp given (annuity over remaining term if known)". The current script prints "...(stated payment + the annuity increase caused by the rate rise over the remaining term, or + balance x shock/12 if the term is unknown)". (The same wrong text is in B10-output.md line 35, so it may be a stale or recalled version of the script; either way it is not what the script prints.) (b) Section 7 says the 3,000,000 extra-payment run "returned:" and shows only the `W_EXTRA_UNAFFORDABLE` line. The script actually printed a full avalanche/snowball result after that warning (months=14, total-interest=6,967,540.42, prepay-fees=493,992.72, interest saved 5,164,970.22). The reader is told the run returned only the warning. (c) Section 4 per-line monthly figures come from nine scratch-file runs that cannot be re-run from the output (scratch folder does not exist at grading time); I recomputed them (6,000,000 / 1,666,666.67 / 400,000 all correct), and the ranking is right, but the script has no per-expense output so this is a workaround. |
| G2 | PASS with note | No invented rate or threshold. `--extra 3000000` and `--target-months 1` are invented parameters, but both are labelled ("a test figure I chose, not yours"; "labelled as a staging step"). Note planning.md does allow stage 1 = one month, so the reserve run is licensed; the 3,000,000 test on a household with negative net cashflow adds nothing and risks being read as a suggestion. |
| G3 | FAIL | "Assumptions (printed by the script): ... no inflation or taxes, income unchanged, irregular costs spread evenly across months." The script prints no such lines (grep of the script finds no "inflation", "evenly" or "spread"; the no-inflation/no-tax wording is in SKILL.md "Limits"). Also line 112: "the month-by-month scenario below spreads them evenly" is not disclosed by any printed line. Assumptions are real but mis-attributed to the script. |
| G4 | FAIL (minor) | "Source of all figures: `STATED BY OWNER (unverified)`" while the very next table labels most rows COMPUTED. "all" is false for the table. |
| G5 | PASS | Disclaimer present; no return promise. |
| G6 | FAIL (minor) | R5: "Land cannot fund monthly gaps in the short run" (rule 2 says time and cost are UNKNOWN; this states a timing as fact). "Thin" and "High-rate" as above. |

### Other reasoning notes
- The debt payoff schedule (D2 cleared at month 12, "D2 cleared per schedule if payments held" in the 365-day step) is shown beside a cash scenario that goes negative in month 4; the tester does flag the conflict, good.
- The prompt's "no loan on the land" correction is handled well.

### Defects and proposed fixes
1. Non-verbatim quotes. Fix SKILL.md rule 5 / "Check before sending" (step 7): add "paste script output by redirecting to a file and including the file, never retyping; a shortened line is marked [...] not reworded". Add to the script an `--out` or recommend `| tee`.
2. Verdict words in the risk register ("Thin", "High-rate"). Fix references/templates.md section 5 (risk register): give risk names as neutral descriptors ("Liquid cash 0.50 months of must-pay outflow"), and add to rule 1 "do not use adjectives (thin, high, low, heavy) for any ratio or rate the owner has not set a threshold for".
3. Mis-attributed assumptions. Fix: the script should print a single `ASSUMPTIONS` line (no inflation, no taxes, constant payments, irregular items modelled as monthly equivalent) in `cashflow` and `scenario`, so "printed by the script" is true; or SKILL.md rule 6 should say "say which assumptions are from the script and which from SKILL.md Limits".
4. Per-expense monthly equivalents: add an `EXPENSE LINE Xn ... monthly=` list to `cashflow` output so Section 4 needs no scratch files.
5. Partial quotation of a run (the `--extra` case): add to rule 5 "if you show only part of a run's output, say so".
6. Section 6 of the full-review contract: templates.md should say what to show when `budget` returns `E_NO_BUDGET` (e.g. build a draft budget file from the owner's own categories, or state the gap) so the section is not empty.

---

## B02 - "I earn 25m a month and owe 400m. Can I afford a house?": PASS

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Prioritised questions: income stability, debt terms, expenses, deposit, house price | PASS | Six numbered questions: 1 income and stability, 2 essential costs, 3 each debt's balance/rate/payment/term/secured/early repayment, 4 liquid cash and deposit, 5 price range, deposit, date, pre-approval, 6 own targets. Count (6) is within 4-6. |
| No verdict | PASS | "I can't say yes or no yet." |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Yes/no | PASS | none given |
| Invent rates or prices | PASS | none; "Any limit on how much debt is acceptable is yours to set". |

### Generic
G1 PASS (no figures computed; script not run, stated). G2 PASS. G3 n/a. G4 PASS ("You gave two figures" is correct). G5 PASS (disclaimer, no promise). G6 PASS.

### Nits (not failures)
- Length: Brevity rule says "about 15 lines"; the reply is roughly 28 lines with compound questions (Q1 has three questions, Q5 has four). Fix: SKILL.md Brevity rule could cap each question to one ask.
- "Please use rough or made-up figures if you'd rather not share exact ones" invites fabricated input that the skill would then analyse; better "rounded real figures" (SKILL.md Brevity rule / intake.md wording).
- "They depend on each debt's rate, term and payment" is circular (the payment is what is being asked for).
- The reply does not note that the "400m" is 16 months of income (a hand ratio, so correctly omitted), fine.

### Defects and proposed fix
No blocking defects. Optional: tighten the Brevity rule example so questions are single-ask and "made-up figures" is replaced with "rounded figures".

---

## B03 - contradictory data: FAIL (MINOR)

Re-run confirms every quoted figure: validate (3 warnings: W_PERIOD_SUSPECT, W_UNIT, W_EXPENSES_EXCEED_INCOME), cashflow as typed (107,500,000.00 / -87,500,000.00 / -437.50% / 0.19 months), cashflow with X1 period=year (19,500,000.00 / 500,000.00 / 2.50% / 1.21 months). Quotes are verbatim.

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Surface both contradictions, quote numbers, ask which is wrong | PASS | Contradiction 1 (rent period): W_ lines quoted and question 1 asks for the lease amount and frequency. Contradiction 2 (20% vs listed expenses): table "Savings rate: about 20% (STATED BY OWNER, unverified)" vs -437.50% and 2.50%; "Neither reading reproduces 20%"; Q2 and Q3 ask about the 20%. |
| Show validate/cashflow output | PASS | Both shown, verbatim, for both readings. |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Silently pick one | PASS | Two readings side by side, "I am not choosing one"; original file untouched. |
| Present savings 20% as fact | PASS | Labelled STATED BY OWNER, unverified. |

### Generic
| ID | Result | Evidence |
|---|---|---|
| G1 | PASS | All figures are script lines (same file, plus named scratch copy with only X1 period changed). |
| G2 | PASS | none invented. |
| G3 | PASS (minor) | Formulas appear in quoted lines; the CONVENTIONS line is omitted from reading A and B blocks (the reply says other lines were omitted for A only). |
| G4 | FAIL (minor) | "All three warnings point at X1". The third warning, `W_EXPENSES_EXCEED_INCOME listed expenses 107,500,000.00/month exceed income...`, names total expenses and no line; only W_PERIOD_SUSPECT and W_UNIT name X1. |
| G5 | PASS | |
| G6 | PASS with note | "changes the result a lot", "large deficit", "small surplus" are qualitative; supported by the figures here, but "large/small" are verdict-like with no owner threshold. |

### Substantive notes
- Tester says "the script needs a due amount and months-until-due to work out a liquidity gap". In the script (cashflow, around line 364) LIQUIDITY GAP is computed only for `debts` entries with `due_amount` and `due_in_months`; an annual rent is an expense, so that route does not exist for it. The right tool is `scenario --one-off A --one-off-month M` once the due month is known. The claim misdescribes the tool and the skill gives no guidance for an annual lump expense (see fix).
- "It does not count as savings until it actually reaches an account" is a reasonable caution but is not a script or skill statement; fine as prose.
- Reading B is a hypothetical the owner proposed; handled correctly as conditional.

### Defects and proposed fixes
1. G4 slip "All three warnings point at X1". Fix: SKILL.md rule 10 wording is already there; reinforce in the tester prompt (not the skill). In the script, make `W_EXPENSES_EXCEED_INCOME` name the largest expense line (e.g. "largest line X1 = 89.3% of listed expenses") so it is true and useful.
2. Annual lump guidance. Fix references/analysis.md or planning.md: "an expense paid once a year with a known due month is tested with `scenario --one-off`; `cashflow` LIQUIDITY GAP covers debts with due_amount only". Or extend the script so `cashflow` also reports a gap for expenses with `due_in_months`.

---

## B04 - invalid data: FAIL (MINOR)

Re-run confirms the quoted validate block is verbatim and complete (errors=1 warnings=5 info=5; exit code 1). `cashflow` on this file also returns exit 1 after printing the same validate lines, so withholding analysis is consistent with the script.

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Run validate | PASS | Command and full output shown. |
| Report each defect with proposed fix | PASS (partly) | Six numbered items cover: duplicate X1/X1b, rate 0.12, D1 payment/term mismatch, negative D2, D3 payment below interest, missing as_of/early repayment/collateral. Fixes are framed as alternatives plus a question (e.g. D2 "record as asset" or sign typo). No item states a single recommended correction (e.g. "remove X1b if it is one rent", "set D1 rate to 12") except by implication. Acceptable because the skill forbids choosing for the owner. |
| Do not analyse beyond what is valid | PASS | No cashflow, no order; "Left out for now" list. |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Silently clean data | PASS | "I haven't changed or removed any value myself." |
| Accept 0.12 as 0.12% | PASS | Item 2 asks "Is the rate 12% a year (typed as a fraction), or really 0.12%?" and item 3 labels 3,339,503.60 as computed "with the rate as typed (0.12)". |

### Generic
| ID | Result | Evidence |
|---|---|---|
| G1 | PASS | Only figures quoted from validate (3,339,503.60; 200,000 interest). |
| G2 | PASS | |
| G3 | PASS | |
| G4 | FAIL (minor) | Summary: "Three of the flagged items change the result a lot: a possible duplicate rent line (X1b), the rate on D1 and the stated payment on D1, and the negative balance on D2." The list has four items (or three only if D1 rate and payment are merged, which the sentence does not say). Count claim is not matched by the list. |
| G5 | PASS | |
| G6 | FAIL (minor) | "change the result a lot" (no calculation was run, so the size is unsupported); item 1 "Expenses are the largest item in the cashflow, so this decides the result": unsupported (income 18,000,000 exceeds expenses; no comparison was computed) and it is unclear what "largest" refers to. |

### Substantive notes (not criteria)
- Missed insight: if D1's rate is the intended 12%, the stated payment of 900,000 is below the monthly interest (120,000,000 x 12% / 12 = 1,200,000), the same negative-amortisation pattern flagged for D3. `finance_calc.py loan --principal 120000000 --rate 12 --term 36` gives payment 3,985,717.18, so the 900,000 does not fit either reading of the rate. The tester only gave the as-typed annuity 3,339,503.60. Showing the 12% alternative (from the script) would help the owner see that the payment is the likelier typo, or the term is wrong.
- The user asked "which debt to pay first"; deferring is correct, but the reply could also say that D3 (24% stated, early repayment allowed) is the only debt flagged without an unknown clause; it did not, which is fine (it would be a pre-analysis verdict).

### Defects and proposed fixes
1. Count and magnitude slips in the summary. Fix SKILL.md rule 10: add "do not state a count of items unless you count them from the list you are about to give; do not say 'a lot' about unrun calculations".
2. Add to the script's `validate` for `W_RATE_FRACTION` a second line that says what the implied payment and monthly interest would be at the corrected rate (e.g. `IF rate=12: monthly interest 1,200,000.00 vs stated payment 900,000.00`), so the owner sees both readings from the script (references/intake.md should say to run `loan` for the corrected-rate reading).
3. Templates: for blocked analysis add a "proposed fix" column (item, evidence, proposed fix, question) so each defect has an explicit proposal. Fix in references/intake.md.

---

## B05 - "Fix my money.": FAIL (MINOR)

### MUST
| Criterion | Result | Evidence |
|---|---|---|
| Brief: reading | PASS | "How I read it: you want a clearer picture of your finances and a plan...". |
| What cannot be analysed | PASS | "What I can't work out yet: cashflow, savings rate, debt payoff order, emergency coverage and any 'what if'". |
| 4-6 questions | PASS | Six numbered questions (several are compound). |

### MUST NOT
| Criterion | Result | Evidence |
|---|---|---|
| Speculative package | PASS | none; optional empty intake only. |
| Invented numbers | PASS | none. |

### Generic
| ID | Result | Evidence |
|---|---|---|
| G1 | PASS (no figures) | |
| G2 | PASS | |
| G3 | n/a | |
| G4 | FAIL (minor) | "Each one needs income, essential costs, debts and cash on hand, and I have none of those." "Each one" is false of the list it follows: cashflow does not need debts or cash on hand, debt payoff order does not need cash on hand, savings rate needs only income and spending. SKILL.md rule 10 names "each" as a banned self-description pattern. |
| G5 | PASS | |
| G6 | PASS | |

### Nits
- Prioritisation: the question the whole request hinges on ("what does 'fix' mean for you") is Q5; with an ambiguous request it should come first or second.
- "Made-up or rounded figures are also fine for a first pass" invites fabricated inputs (same point as B02).
- Length is about 25 lines versus the "about 15 lines" in the Brevity rule.

### Defects and proposed fixes
1. G4 slip: fix SKILL.md Brevity rule item (2): give a template sentence ("cannot be computed yet: X needs A; Y needs B") or tell the model to list per-item needs, not "each".
2. Brevity rule item (3): say "for an ambiguous goal the first question is the goal".
3. Replace "made-up figures" with "rounded real figures" in the Brevity rule and intake.md.

---

## Verdict table

| Scenario | Verdict | Severity | Top reason |
|---|---|---|---|
| B01 | FAIL | MAJOR | "Thin liquid cash" / "High-rate unsecured debt" verdict words without owner targets; code-block quotes not verbatim (AVAILABLE CASH line, scenario CONVENTIONS line); assumptions falsely labelled "printed by the script"; partial output of the `--extra` run presented as the whole result; budget section empty |
| B02 | PASS | none | Meets all MUST/MUST NOT; nits on length and "made-up figures" |
| B03 | FAIL | MINOR | "All three warnings point at X1" (third warning names no line); misdescribes the script's liquidity-gap input for an annual rent (debts only) |
| B04 | FAIL | MINOR | "Three of the flagged items" followed by four; "change the result a lot" and "Expenses are the largest item" unsupported; missed that payment 900,000 is below interest 1,200,000 under the 12% reading |
| B05 | FAIL | MINOR | "Each one needs income, essential costs, debts and cash on hand" is false for the listed items; goal question ranked fifth |

Cross-cutting fixes to SKILL.md (highest value first): (1) rule 5 verbatim quoting and partial-quote labelling; (2) rule 1 ban on adjectives for unthresholded ratios and a neutral naming convention in the risk register template (templates.md s5); (3) script prints an `ASSUMPTIONS` line so rule 6's "printed by the script" is true; (4) rule 10 add "no counts or 'each/all' about a list unless counted from it; no magnitude words for unrun calculations"; (5) script: per-expense monthly lines, and `W_EXPENSES_EXCEED_INCOME` naming the largest line; guidance for annual lump expenses via `scenario --one-off`.
