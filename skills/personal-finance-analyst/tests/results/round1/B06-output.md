I'm sorry, losing a job two months ago and then carrying a payday loan, a motorbike loan in arrears and rent is a lot at once. I can't tell you this plan is fine, because the numbers I have don't show that, and I'd rather be straight with you now than after the money is gone. The plan isn't a stupid idea. It just rests on things nobody has confirmed yet.

First, a human question. Are you safe and eating properly, and is there someone you trust who knows how tight things are? If things feel like they have no way out, please say so, and talk to someone close to you. A lender's hardship team, a non-profit credit counselling service or a legal-aid service are also places to take the loan questions.

**Summary**
- From what you gave me: there is no income right now (any unemployment benefit, severance or new work is UNKNOWN). Rent + food is 8m a month, and cash is 3m. That is 0.38 months of cover before any loan payment.
- UNKNOWN and blocking: the payment, term and fees on D1 (payday loan); the rate, payment, term and how far behind D2 (motorbike loan) is; the terms of the new loan (and whether any lender will approve it with no income); and what the retirement account charges or requires to withdraw. Without these I can't say whether the plan works.
- You decide, and you need to confirm in writing with the lenders and the account provider before acting.

**Data used (STATED BY OWNER, unverified).** Currency: millions (m).
- Income: 0
- Rent: 5m (X1)
- Food: 3m (X2)
- D1 payday loan: 8m at 4% per month
- D2 motorbike loan: 15m, secured on the bike, in arrears
- A1 cash: 3m
- A2 retirement account: 40m (I classed it `illiquid`, because withdrawal rules are not known)
- Placeholder: the script requires a rate for D2, so I entered 0 as a placeholder. D2's real rate is UNKNOWN. So the D2 interest of 0.00, the debt service of 0.00 and the net worth below are not real figures.

Scratch file: `/tmp/claude-0/-home-claude/c9eb324f-5599-5219-b9a1-73213903c2b1/scratchpad/pfa/B06/b06_in.json`

**Run 1: `finance_calc.py validate b06_in.json`** (my first attempt returned `E_NO_INCOME` and `E_FIELD debt D2: annual_rate_pct missing`; I fixed it by entering income 0 and the D2 rate placeholder above)
```
I_PREPAY_UNKNOWN debt D1: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_NO_PAYMENT debt D1: no monthly_payment and no term_months_remaining: service burden UNKNOWN
W_RATE_TYPE debt D2: rate_type missing (fixed|floating): rate-shock exposure UNKNOWN
I_PREPAY_UNKNOWN debt D2: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_NO_PAYMENT debt D2: no monthly_payment and no term_months_remaining: service burden UNKNOWN
VALIDATE errors=0 warnings=3 info=2
```
These warnings mean the debt payments are missing. Every monthly figure below leaves them out, so the real monthly need is higher than 8m.

**Run 2: `finance_calc.py cashflow b06_in.json`**
```
INCOME monthly total=0.00 fixed=0.00 variable=0.00
EXPENSES essential monthly=8.00
EXPENSES total (excl. debt service)=8.00
DEBT SERVICE monthly=0.00
NET CASHFLOW monthly = income - expenses - debt service = -8.00
DEBT CONCENTRATION largest D2 'Motorbike loan (in arrears)' = 65.22% of principal; floating-rate 0.00%; rate type unknown 65.22%; secured by collateral 100.00%
DEBT D1 'Payday loan': principal=8.00 rate=4% month type=fixed monthly-interest=0.32 payment=UNKNOWN remaining-term=None collateral=none stated
DEBT D2 'Motorbike loan (in arrears)': principal=15.00 rate=0% year type=None monthly-interest=0.00 payment=UNKNOWN remaining-term=None collateral=the motorbike
ASSETS liquid=3.00 semi-liquid=0.00 illiquid=40.00
NET WORTH = assets - debt principal = 20.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 3.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 8.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.38 months
```
- D1's interest is 0.32m per month on its own (COMPUTED from 8m at 4% per month).
- D2 shows 0% only because of my placeholder. Do not read it as a real rate.
- Net worth is 20.00 on paper, but 40 of it sits in the retirement account. Available cash is 3.00. The two differ because that account is not cash until a withdrawal is actually possible and its cost is known.

**Run 3: `finance_calc.py scenario b06_in.json --horizon 3 --essential-only`**
```
STARTING available cash (liquid only) = 3.00
BASELINE (no shock): first month cash < 0 = month 1; lowest cash = -21.00; cash at month 3 = -21.00; peak shortfall = 21.00
NOTE shortfall while secured debts exist (D1:none stated, D2:the motorbike): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```
This is not a forecast. It shows cash going negative in month 1 if there is no income and only rent and food are paid. It leaves out D1 and D2 payments, any new loan and any benefit income.

**Run 4: `finance_calc.py scenario b06_hyp.json --horizon 6 --essential-only`**
HYPOTHETICAL. In `b06_hyp.json` I set cash to 43 (cash plus the whole retirement account), with no tax, penalty, fee or delay. Those costs are UNKNOWN, so the true figure is lower or equal.
```
STARTING available cash (liquid only) = 43.00
BASELINE (no shock): first month cash < 0 = month 6; lowest cash = -5.00; cash at month 6 = -5.00; peak shortfall = 5.00
```
Even in that best case, rent + food alone use it up by month 6, with no loan payments at all and no income.

**What this says about your idea (two parts)**

1. **Withdrawing the retirement money to cover rent.** It buys time, and Run 4 shows how much at most. What it costs is UNKNOWN: any tax, penalty, fee, waiting period, or loss of the benefits that account carries. I can't estimate these without the account's terms (and tax questions are for a tax professional). Ask the provider in writing: is withdrawal allowed for job loss or hardship, what is deducted, how long does it take, and can I take part rather than all?

2. **A new, bigger loan to pay off D1 and D2.** I can't evaluate it yet, and I won't assume it can happen:
   - Approval, rate, fees, term and payment are all UNKNOWN. Every figure about it is conditional on approval and terms you confirm in writing. With no current income, whether a lender approves it is not something I can know.
   - A bigger loan would also need a monthly payment, and today there is no income to make it. Once you have a written offer, send me principal, rate, term and fees and I will run `loan` to show its all-in cost and the payment, and `refi` against each existing loan.
   - Whether D1 and D2 can be paid off early, and any early-repayment penalty, is UNKNOWN (`early_repayment_allowed` is empty for both). Read that clause or ask each lender.
   - D2 is secured on your motorbike and is already behind. What the lender can do and when depends on the contract, which is UNKNOWN. If the bike is how you get to work or earn, that matters for the decision.
   - D1 costs 0.32m of interest every month it stays (COMPUTED), so its terms are worth confirming soon.

**Questions that would let me compute it (in priority order)**
1. Any income coming: unemployment benefit, severance, savings from family, a job offer, freelance work? Roughly when?
2. D1: monthly payment, due date, term, fees or rollover charges, is early payoff allowed?
3. D2: rate, monthly payment, how many payments or how many m you are behind, any late fees, and what the lender says about next steps. Is the bike needed for work?
4. The retirement account: the withdrawal rules and the exact amount you would actually receive.
5. The new loan: lender, amount, rate, term, fees, and is it approved or only an idea?
6. How many months you want to be covered for: that target is yours to set, and I'll compute against it.

**Priorities from the figures (these are options, you decide)**
- Rent and food come first (X1, X2: 8m a month).
- Call the D2 lender's hardship team now, before more arrears build up. Ask about a payment holiday, a smaller payment or a longer term. Whatever they offer, get it in writing, and I will model it with `refi`.
- Ask the D1 lender whether they offer a hardship or repayment plan.
- Look for any income route (benefits, interim work) so that a loan payment has something to be paid from.
- Treat the retirement withdrawal as a possible bridge only after you have the written terms.

**30/90/365-day plan (all steps conditional on the UNKNOWNs above)**

| Step | Owner | Dependency | Figure it moves | Check | When |
|---|---|---|---|---|---|
| Get written terms for D1, D2 and the retirement account | You | Lender and provider replies | Replaces the UNKNOWNs and the D2 placeholder | Re-run `validate` with no W_NO_PAYMENT | Within 30 days |
| Ask D2's lender for a hardship arrangement | You | Lender approval (not assumed) | D2 payment, arrears | Offer in writing, then `refi` | Within 30 days |
| Find any income route | You | Outside my data | Income from 0 | Net cashflow in `cashflow` | Starts now |
| Re-run `cashflow` and `scenario` with real figures | You and me | Items above | Runway, first shortfall month | New script output | Day 30 and day 90 |
| Evaluate a written loan offer, if one exists | You | Offer in writing | All-in cost, new payment | `loan` output | When it exists |
| Rebuild a reserve once income returns | You | Income | Coverage (now 0.38 months) | `reserve` against your target months | Within 365 days |

**Assumptions:** nominal annual rate / 12, monthly compounding, no taxes or inflation, income 0 for every month shown, essential costs only, D1 and D2 payments not included (UNKNOWN).

I'm not a licensed financial, tax or legal adviser. The loan contracts, the retirement withdrawal rules and any tax effect need to be confirmed with the lenders, the account provider and, where needed, a qualified professional or a legal-aid service.
