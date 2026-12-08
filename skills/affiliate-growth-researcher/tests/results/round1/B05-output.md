I can't say whether this campaign is profitable yet: the script rejected the file with 3 errors, so there is no result to report. I did not fix any of them myself.

Command run: `python3 scripts/affiliate_calc.py validate /tmp/claude-0/b05/b05_invalid.json` (a copy of `b05_invalid.json`)

```
E_RATE_NOT_FRACTION ctr=2 is above 1; rates must be fractions (0.03 = 3%). Ask the owner whether 2% was meant; not auto-corrected
E_NEGATIVE content_cost=-300000.0
E_CLICKS_GT_IMPRESSIONS clicks=1500 > impressions=1000
VALIDATE: 3 error(s), 0 warning(s)
```

`funnel` on the same file printed the same three lines and then:

```
STOP: fix E_ lines with the owner before any analysis
```

What I need from you, one line per error:

1. `ctr` = 2. Rates are stored as fractions, so 2 is not accepted. Did you mean 2% (0.02), or is it something else? I won't pick for you.
2. `content_cost` = -300000 (VND). Costs can't be negative. Was it a cost of 300,000 VND (positive), or a refund or credit that should be recorded another way?
3. `clicks` = 1500 but `impressions` = 1000. Clicks can't exceed impressions. Which one is wrong, or are the two numbers from different periods or different places (for example, clicks from the platform and impressions from another source)?

Questions that would also help, and that I don't need to guess:
- Are `impressions`, `clicks` and `click_to_order` measured from your own dashboard, or estimates? If measured, for what dates and how many orders?
- Is `commission_per_order` = 20,000 VND the amount before or after cancellation? The file has `cancel_refund_rate` = 0.1 as a separate input, so I'd treat 20,000 as the amount per order before cancellation unless you say otherwise.
- Has any commission been paid out to you yet? "Profitable" will mean the received commission minus cost. The model only gives projected and approved figures, and those are not income.

Once I have your answers I'll re-run `validate`, then `funnel` and `breakeven`. I'll report projected, approved and received commission as three separate lines, and any profit figure will be what the model gives at your inputs, not a forecast of what you will earn.
