**Short answer.** In the combined scenario you described, cash in the savings account (A1, 60,000,000 VND) first goes below zero in month 2, when the 15m bill falls. The shortfall at the end of month 3 is 35,084,323.86 VND (block 2). I cannot tell you whether selling the car (A2) helps, because a sale needs a discount and a sale timeline that you have not given me, and I do not make those up (block 4).

I read "15m" as 15,000,000 VND. Please confirm.

## What I ran
Figures come from `tests/inputs/b10_scenario.json`, STATED BY OWNER (unverified). The three shocks are yours: no income for 3 months, mortgage D1 rate up 2 percentage points (floating loan, 9% to 11%), and a 15,000,000 one-off in month 2. I combined them because you asked for them together.

**Data check first** (`validate work/b10_scenario.json`). All lines printed:
```
I_PREPAY_UNKNOWN debt D1: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_TERM_MISMATCH debt D1: stated payment 6,400,000.00 differs by more than 5% from the annuity payment 5,398,355.74 implied by principal, rate and remaining term 240: one of the four figures is wrong, or the loan has a balloon/grace period
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
VALIDATE errors=0 warnings=1 info=2
```
Two things I need from you. (1) D1: the stated payment (6,400,000.00) and the payment implied by the stated principal, rate and remaining term (5,398,355.74) disagree. Is one of the four figures different in your loan contract, or is there a grace or balloon element? The rate-rise run starts from the stated payment, so the answer can change the result. (2) D2: is it secured on anything?

**1. Starting position** (`cashflow work/b10_scenario.json --horizon 3`). PARTIAL. Omitted lines: the four validate lines (shown above), CONVENTIONS, ASSUMPTIONS, the three EXPENSES lines, SAVINGS RATE, DEBT SERVICE RATIO, DEBT-TO-ANNUAL-INCOME, INCOME CONCENTRATION, DEBT CONCENTRATION, DEBT D1, DEBT D2 and ASSETS.
```
INCOME monthly total=26,000,000.00 fixed=26,000,000.00 variable=0.00
DEBT SERVICE monthly=7,400,000.00
NET CASHFLOW monthly = income - expenses - debt service = 100,000.00
TOTAL DEBT PRINCIPAL = 640,000,000.00 (sum of all debts[] principal)
NET WORTH = assets - debt principal = -230,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 60,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 22,900,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 2.62 months
```
Available cash counts only A1. The car A2 (350,000,000, illiquid) is part of net worth and is not cash.

**2. Your combined scenario** (`scenario work/b10_scenario.json --job-loss-months 3 --residual-income 0 --rate-shock-pp 2 --one-off 15000000 --one-off-month 2 --horizon 3`). PARTIAL. Omitted lines: the four validate lines (shown above). All other lines are printed.
```
CONVENTIONS horizon=3 months; month-by-month cash = previous + income - expenses - debt service - one-off; income returns to normal after any job-loss months (re-employment at same income assumed); debts amortise at stated payments; floating debts re-priced from month 1 only when --rate-shock-pp given (stated payment + the annuity increase caused by the rate rise over the remaining term, or + balance x shock/12 if the term is unknown)
STARTING available cash (liquid only) = 60,000,000.00
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 60,000,000.00; cash at month 3 = 60,300,000.00; peak shortfall = 0.00
SCENARIO: first month cash < 0 = month 2; lowest cash = -35,084,323.86; cash at month 3 = -35,084,323.86; peak shortfall = 35,084,323.86
NOTE shortfall while secured debts exist (D1:flat): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```
Reading it: cash goes below zero in month 2 and the shortfall is still open at the end of month 3. D1 is secured on the flat, and the script's NOTE says the consequences of missed payments depend on your contract (UNKNOWN). Your lender's terms are the place to check this.

Over 6 months with the same shocks (`--horizon 6`). PARTIAL. Omitted lines: the four validate lines, CONVENTIONS, BASELINE and NOTE.
```
STARTING available cash (liquid only) = 60,000,000.00
SCENARIO: first month cash < 0 = month 2; lowest cash = -37,168,647.71; cash at month 6 = -37,168,647.71; peak shortfall = 37,168,647.71
```
In this run income returns in month 4 at the same amount. That is an assumption of the script (re-employment at the same income), not something I know. In this run the cash at month 6 equals the lowest cash, so the balance is still falling after income returns (the rate-rise-only run in block 3 shows the same pattern: cash at month 6 equals its lowest cash).

**3. Which shock does what** (my choices: three extra runs I added to separate the shocks; each is PARTIAL and shows only the SCENARIO line; all other lines omitted: CONVENTIONS, STARTING, BASELINE, NOTE and the validate lines).

Job loss only (`--job-loss-months 3 --residual-income 0 --horizon 3`):
```
SCENARIO: first month cash < 0 = month 3; lowest cash = -17,700,000.00; cash at month 3 = -17,700,000.00; peak shortfall = 17,700,000.00
```
Job loss plus the 15m bill, no rate rise (`--job-loss-months 3 --residual-income 0 --one-off 15000000 --one-off-month 2 --horizon 3`):
```
SCENARIO: first month cash < 0 = month 2; lowest cash = -32,700,000.00; cash at month 3 = -32,700,000.00; peak shortfall = 32,700,000.00
```
Rate rise only, salary continues (`--rate-shock-pp 2 --horizon 6`):
```
SCENARIO: first month cash < 0 = none within horizon; lowest cash = 55,831,352.29; cash at month 6 = 55,831,352.29; peak shortfall = 0.00
```

**4. Selling the car (A2).** I tried the sale in the same scenario (`--sell A2` with no discount given). The script printed:
```
UNKNOWN asset sale needs --haircut-pct (owner-supplied discount to value; not assumed) and ideally --sell-delay-months
```
So I have no figure for it. What I can say from the runs above: the first shortfall is in month 2, and the shortfall at month 3 is the amount the net proceeds would need to cover (block 2). Whether a sale arrives before month 2 depends on the sale delay, which is UNKNOWN. To model it I need from you:
- the discount from the car's listed value that you expect when selling (haircut %), and fees if any;
- how many months a sale would take;
- whether the car has a loan on it (none is in the file), and whether you need it for work or for a job search (transport X3 is 1,500,000 a month in your file; a replacement cost is UNKNOWN).

Selling an illiquid asset is your decision. I can run it once I have those figures.

**5. One comparison, if you pause leisure** (my choice, not requested; X4 is categorised "discretionary" in your file). Same combined scenario with `--essential-only`. PARTIAL: the ASSUMPTION and SCENARIO lines only; all other lines omitted: CONVENTIONS, STARTING, BASELINE, NOTE and the validate lines.
```
ASSUMPTION discretionary and irregular spending suspended (essential-only); irregular items still fall due in reality: check
SCENARIO: first month cash < 0 = month 2; lowest cash = -26,084,323.86; cash at month 3 = -26,084,323.86; peak shortfall = 26,084,323.86
```

## What the script assumes (printed by the script, block 2)
Month-by-month cash = previous + income - expenses - debt service - one-off; the rate rise applies from month 1 of the run; debts amortise at stated payments; income returns after the job-loss months at the same amount. My choices: no severance, unemployment benefit, savings interest or new borrowing in the run, and horizons of 3 and 6 months. Taxes, inflation and fees are not modelled.

## Not known yet, and what would settle it
- UNKNOWN: whether D1 allows early repayment, restructuring or a payment pause. Ask the lender in writing what hardship options exist and on what terms. Nothing here assumes any of them.
- UNKNOWN: D1 payment mismatch (above).
- UNKNOWN: how many months of income interruption you want to be covered for. Give me that number and I can run `reserve` against it; I do not set the target.
- UNKNOWN: car sale discount, delay, fees.

## Next steps (conditional on your answers)
1. Within 30 days, you: confirm "15m", the D1 contract figures and the car questions in block 4. This moves the shortfall figure in block 2; check by re-running the scenario.
2. Within 30 days, you: ask the D1 lender about hardship options and early-repayment terms. Whatever they offer is conditional on their written approval.
3. Within 90 days, me with you: re-run the combined scenario with the confirmed figures, with and without the car sale.

This is an analysis of the figures you gave, not a forecast and not licensed financial, legal or tax advice. For the mortgage terms, a lawyer or the lender can confirm what the contract says.
