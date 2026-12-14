**/8020 statistics for A/B testing: S1, S2, S3, S4 and S6 are the Must core, and on your own hour guesses that core is longer than 12 hours.**

- Established: your goal (run and read simple website experiments), your 12-hour total, and your hour figures (FACT, stated by you; you called them guesses).
- UNKNOWN: your current level in every topic (see the 3 probes at the end). The tiers below are INFERENCE from your goal, not from your level.
- Next for you: answer the probes and tell me how many weeks the 12 hours spread over, then choose how to close the shortfall.

**Graph check** (`learn_calc.py graph tests/inputs/b04_graph.json`, whole block quoted except the NOTE line):

```
NODES 8 (MUST 4, SHOULD 2, COULD 2)
HOURS MUST 13 | SHOULD 6 | COULD 7 | ALL 26
W_TIER_INVERSION S4 (MUST) requires S6 (COULD): the lower tier cannot be skipped without breaking S4
ORDER S1 > S2 > S3 > S6 > S4 > S5 > S7 > S8
DEPTH S1=0 S2=1 S3=2 S6=1 S4=3 S5=4 S7=4 S8=4
```

Your graph lists S6 (CLT intuition, COULD) as a prerequisite of S4 (hypothesis tests, MUST). I resolved it by promoting S6 to MUST, because S4 is in your goal and your graph says S4 depends on S6. If you think S4 can be taught without S6, tell me and I will reshape S4 instead. Re-run on the promoted copy (`learn_calc.py graph b04_graph_s6must.json`, NOTE line omitted):

```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 15 | SHOULD 6 | COULD 5 | ALL 26
ORDER S1 > S2 > S3 > S6 > S4 > S5 > S7 > S8
DEPTH S1=0 S2=1 S3=2 S6=1 S4=3 S5=4 S7=4 S8=4
```

No W_ line remains.

**Triage table** (tiers are INFERENCE from "run and read simple website experiments"; hours are yours)

| Id | Item (your hours) | Tier | What fails if skipped | Impact of skipping | Safe to skip? |
|---|---|---|---|---|---|
| S1 | Mean, variance, distributions (3 h) | MUST | Every later item uses these terms. | You cannot read a CI or a p-value, because both are built from the mean and the spread. | No |
| S2 | Sampling and randomisation (2 h) | MUST | Visitors are not assigned to A or B by chance. | Groups can differ before the change, so a difference may come from who was in each group. The result looks valid and is wrong. | No |
| S3 | Confidence intervals (4 h) | MUST | You see a difference but not how uncertain it is. | You report "B is higher" with no sense of how far the true gap could be from what you measured. | No |
| S6 | CLT intuition (2 h) | MUST (promoted from COULD) | S4 depends on it in your graph. | The test in S4 becomes a recipe you cannot check, e.g. when the data is skewed. | No, while S4 stays as drawn |
| S4 | Hypothesis tests and p-values (4 h) | MUST | You cannot judge whether an observed gap is within what chance produces. | You treat any gap as a win, or misread a p-value. | No |
| S5 | Sample size and power (4 h) | SHOULD | You start a test without knowing how much traffic it needs. | You can still read results, but you may stop a test with too little data to say anything. | Yes for reading experiments; no if "run" means you plan the test yourself (then it is a candidate for promotion) |
| S7 | Multiple comparisons (2 h) | SHOULD | You test many metrics or variants and treat each result alone. | Extra chances for a false positive build up; a "winner" can appear by luck. | Yes, if you test one metric per experiment at first |
| S8 | Bayesian A/B testing (5 h) | COULD | A second framework is missing. | You lose a different style of reading results; the S1-S4 route still works. | Yes |

**Cannot safely skip:** S1, S2, S3, S6, S4.
**Do first:** S1 then S2 then S3 then S6 then S4 (the ORDER line above).
**Cut list and its cost:** S8 (Bayesian view; no effect on reading frequentist results), then S7 (watch for many-metric tests yourself), then S5 (you will need a rule of thumb for how long to run a test, which I would have to source with you).

**Time check.** You gave a total, not hours per week, so I entered it as 12 h x 1 week purely as a stand-in for the budget (the script's ASSUMPTION line says so). `learn_calc.py plan b04_graph_s6must.json --hours-per-week 12 --weeks 1 --include MUST`:

```
ASSUMPTION capacity = 12 h/week x 1 weeks x (1 - buffer 0) = 12 h; every planned hour is actually studied
INCLUDED MUST: 5 lessons, 15 h required
  S1 (MUST) 3 h, cumulative 3 h, finishes in week 1
  S2 (MUST) 2 h, cumulative 5 h, finishes in week 1
  S3 (MUST) 4 h, cumulative 9 h, finishes in week 1
  S6 (MUST) 2 h, cumulative 11 h, finishes in week 1
  S4 (MUST) 4 h, cumulative 15 h, finishes in week 2
FIT NO: 15 h required > 12 h capacity (shortfall 3 h; 1.25 weeks needed at 12 h/week usable)
W_MUST_DOES_NOT_FIT MUST lessons alone need 15 h > 12 h capacity: cutting SHOULD/COULD cannot fix this
NOTE hours are the owner's or the plan's estimates, not measured learning times
```

The same run with `--include MUST,SHOULD` gives 21 h required, FIT NO, shortfall 9 h. So the 12 hours cover the Must core only if something else changes. Dropping S5, S7 and S8 does not close the gap. Options:

- (a) Your hours are guesses. If S3 or S4 take less than you wrote, the fit changes; give me revised figures and I re-run `plan`.
- (b) Lower a target level, e.g. S3 or S4 from apply to understand. This costs you the ability to compute and judge results yourself, so it works against your goal "run and read".
- (c) Add hours or weeks beyond 12 h; I re-run `plan` with your figures.
- (d) Reshape S4 so it needs only a short CLT note instead of the full S6 lesson. Its cost is that S4 becomes less well grounded.

I would not recommend cutting S2 or S6; the table shows what each cut breaks.

**Three probes (so I do not assume your level; one per dependency chain):**
1. S2: you split visitors between A and B. Why assign them at random instead of showing A on Monday-Wednesday and B on Thursday-Sunday?
2. S3: A converted 200 of 5000 visitors, B converted 230 of 5000. In your own words, what would a 95% confidence interval on the difference tell you, and what would you need to calculate it?
3. S4: a test reports p = 0.03. What does that mean, and what does it not mean?

"I don't know" is a useful answer. How many weeks do the 12 hours cover, and does "run" include deciding how long a test lasts?

Left out: lessons, quizzes and a full programme (ask for `/walkmethrough S2` or `/quizme` after the probes).
