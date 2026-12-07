# Bias & Methodology Catalog (Section B)

For EVERY entry produce a Bias Register row: Where it occurs | How it enters | Potential impact | Evidence for/against | Status | Corrective action. Assess all of them; write `REJECTED (evidence)` or `NOT_ASSESSABLE (missing X)` rather than skipping.

| Bias | What it is | Where to look / tests |
|---|---|---|
| Look-ahead | Decision uses information not available at decision time | Code: `shift(-n)`, negative indexing, `iloc[i+1]`, using bar's close/high/low for an entry at its open, indicators on forming bar, higher-TF bar used before it closes, MT4/5 `iClose(…,0)`/repainting indicators, Pine `request.security` without lookahead protection / `barmerge.lookahead_on`, centered rolling windows, full-sample normalization/ranking, zigzag/pivot confirmed late but plotted early. Test: truncate data at t, recompute the signal at t: must be identical (point-in-time test). |
| Data leakage | Information from test period reaches training | Scaler/PCA/feature selection fit on all data; overlapping labels across train/test; shuffled K-fold on time series; rolling features crossing the split |
| Target leakage | Feature is a (near-)function of the label | Features computed from future returns; label built from same window as features; suspiciously high accuracy/Sharpe |
| Temporal leakage | Time-ordering violated | Random splits; purging/embargo missing when label horizon > 1 bar; revised/restated data used as if known at the time |
| Train/test contamination | Same observations in both | Duplicated rows, overlapping windows, same event labelled in multiple samples |
| IS/OOS contamination | OOS used to choose anything | Multiple "OOS" runs with edits in between; OOS results reviewed then rules tweaked; OOS period used for hyperparameters, filter choice, or stop decision. Ask: how many times was the holdout evaluated, and what changed after each? |
| Selection bias | Only favorable instruments/periods/versions reported | Reported best of N symbols/timeframes/parameter sets; start/end dates chosen after seeing results |
| Survivorship | Only entities that survived are in the data | Equity universes of current constituents; delisted/dead instruments or expired contracts missing; crypto pairs delisted |
| Multiple testing / comparisons | Many hypotheses tested, best reported | Count every variant tried (params, indicators, filters, symbols, timeframes, entry/exit combos, including discarded ones and earlier sessions); apply correction (Bonferroni/Holm/BH) or deflate; if the count is unknown => UNKNOWN, treat evidence as weakened |
| P-hacking | Flexible analysis until significant | Optional stopping, subgroup slicing, outlier removal after the fact, changing metric/window |
| Researcher degrees of freedom | Undocumented choices that move results | Pre-registration absent; choices of data cleaning, date range, session filter, cost values, rule additions after seeing losses; list each choice and who/when decided |
| Parameter selection bias | Optimized parameters at the peak of noise | Best-parameter performance vs neighbourhood average; isolated spike = fragile; parameter count vs trade count |
| Regime selection bias | Period happens to suit the rule | Only one trend/vol regime; test window chosen post-hoc; no losing regime shown |
| Sampling / labeling bias | Non-representative samples or flawed labels | Event sampling conditioned on future info, class imbalance handled using test info, labels ignoring costs/slippage, overlapping-trade double counting |
| Backtest overfitting (aggregate) | Sum of the above | Many params/rules vs few trades; complexity unjustified by a causal/economic rationale |

Applicability: a bias that cannot occur in this design (e.g. feature leakage in a pure rule-based system with no fitted features) is `NOT_APPLICABLE(reason)` and counts as assessed only with a stated reason; anything you simply did not check is `NOT_ASSESSABLE`.
The "Multiple testing / comparisons" row covers both spec items (multiple testing across variants; multiple comparisons across metrics/instruments/windows). "Backtest overfitting (aggregate)" is informational: it summarizes the others and does not need its own evidence.
Evidence-status rules: CONFIRMED only when shown in code/data/results you can cite; SUSPECTED when pattern plausible but unverified (state the exact check that would settle it); REJECTED when you ran the check; NOT_ASSESSABLE when inputs are missing.
Impact language: describe direction (inflates/deflates) and, where possible, quantify by re-running; otherwise "unquantified".
