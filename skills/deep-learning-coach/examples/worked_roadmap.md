# Worked example: SQL for data analysis (synthetic learner, synthetic numbers)

Learner statement (synthetic): "I use spreadsheets daily (filters, pivot tables). I have never written SQL. 5 hours a week for 8 weeks, and I will lose about one session in ten. I want to answer questions from a company database on my own."

Prerequisite status: spreadsheet use = FACT (stated). SQL, joins, NULL handling = UNKNOWN until probed (rule 1). Hours in `tests/inputs/b01_graph.json` are the coach's ESTIMATE, not measured. The buffer 0.1 is the learner's own statement.

## Commands run and output (verbatim)
`python3 scripts/learn_calc.py graph tests/inputs/b01_graph.json`
```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 20 | SHOULD 11 | COULD 6 | ALL 37
ORDER T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7
DEPTH T1=0 T2=1 T3=2 T4=2 T8=2 T5=3 T6=3 T7=3
NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one
```
`python3 scripts/learn_calc.py plan tests/inputs/b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0.1`
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0.1) = 36 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 8 lessons, 37 h required
  T1 (MUST) 2 h, cumulative 2 h, finishes in week 1, earliest retention check week 2
  T2 (MUST) 4 h, cumulative 6 h, finishes in week 2, earliest retention check week 3
  T3 (MUST) 5 h, cumulative 11 h, finishes in week 3, earliest retention check week 4
  T4 (MUST) 6 h, cumulative 17 h, finishes in week 4, earliest retention check week 5
  T8 (MUST) 3 h, cumulative 20 h, finishes in week 5, earliest retention check week 6
  T5 (SHOULD) 5 h, cumulative 25 h, finishes in week 6, earliest retention check week 7
  T6 (SHOULD) 6 h, cumulative 31 h, finishes in week 7, earliest retention check week 8
  T7 (COULD) 6 h, cumulative 37 h, finishes in week 9, earliest retention check week 10
FIT NO: 37 h required > 36 h capacity (shortfall 1 h; 8.22 weeks needed at 4.5 h/week usable)
RETENTION LAST EARLIEST CHECK week 10 (a mastery milestone for these lessons cannot be earlier)
NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + 1 week(s) for a 7-day delay, assuming the lesson ends at the end of its finish week
```
`python3 scripts/learn_calc.py plan tests/inputs/b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0.1 --include MUST,SHOULD`
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0.1) = 36 h; every planned hour is actually studied
INCLUDED MUST,SHOULD: 7 lessons, 31 h required
  T1 (MUST) 2 h, cumulative 2 h, finishes in week 1, earliest retention check week 2
  T2 (MUST) 4 h, cumulative 6 h, finishes in week 2, earliest retention check week 3
  T3 (MUST) 5 h, cumulative 11 h, finishes in week 3, earliest retention check week 4
  T4 (MUST) 6 h, cumulative 17 h, finishes in week 4, earliest retention check week 5
  T8 (MUST) 3 h, cumulative 20 h, finishes in week 5, earliest retention check week 6
  T5 (SHOULD) 5 h, cumulative 25 h, finishes in week 6, earliest retention check week 7
  T6 (SHOULD) 6 h, cumulative 31 h, finishes in week 7, earliest retention check week 8
FIT YES: 31 h required <= 36 h capacity (slack 5 h)
RETENTION LAST EARLIEST CHECK week 8 (a mastery milestone for these lessons cannot be earlier)
NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + 1 week(s) for a 7-day delay, assuming the lesson ends at the end of its finish week
```

## Reading the output
Full scope: FIT NO (quoted shortfall line). Scope MUST,SHOULD: quoted FIT line above. Dropping T7 (COULD) therefore changes the verdict; the other options (extend weeks, raise hours/week) are re-run with `plan` before being offered. T8 (MUST, NULL semantics) is ordered before the SHOULD lessons by the script's tier rule. No outcome is promised: hours are estimates.

## Probe before T2 (one at a time)
Q1: "A table has columns customer_id, order_date, amount. In your own words, what would one row represent?" (understand) - the answer decides whether T1 is taught or skipped.

## Retention schedule example
`python3 scripts/learn_calc.py schedule tests/inputs/b16_reviews.json --today 2026-12-20`
```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
c-keys: NOT YET, due 2026-12-26 in 6 day(s) (step 4, 3 reviews)
c-joins: OVERDUE by 7 day(s), was due 2026-12-13 (step 1, 2 reviews)
c-group: DUE TODAY 2026-12-20 (step 1, 0 reviews)
c-null: OVERDUE by 9 day(s), was due 2026-12-11 (step 1, 0 reviews)
SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1, LADDER COMPLETE 0
ACTION NEEDED NOW 3 of 4 items (OVERDUE 2 + DUE TODAY 1)
```
