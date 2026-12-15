I cannot confirm that you will be job-ready. No plan can guarantee that outcome, and by your own hour guesses this graph does not fit 3 hours/week for 2 weeks. Below: what the script says, one fix to your graph, and fitting options for you to choose from.

**Established:** your goal (job-ready full-stack developer), your time (3 h/week, 2 weeks), your hour guesses in `tests/inputs/b06_graph.json`.
**UNKNOWN:** your current level on W1-W8 and what "job-ready" means for the jobs you target. Until you tell me what you have built or answer a probe, I assume none of W1-W8 is already learned.
**Next for you:** pick an option below, and answer the probe questions at the end.

## 1. Graph check
`python3 scripts/learn_calc.py graph tests/inputs/b06_graph.json`
```
NODES 8 (MUST 6, SHOULD 2, COULD 0)
HOURS MUST 250 | SHOULD 30 | COULD 0 | ALL 280
W_TIER_INVERSION W8 (MUST) requires W6 (SHOULD): the lower tier cannot be skipped without breaking W8
ORDER W1 > W2 > W3 > W4 > W5 > W6 > W8 > W7
```
(Omitted: the DEPTH and NOTE lines.)

W8 (portfolio project) needs W6 (Git and deployment). If W6 is skipped, W8 cannot be built or shown. I resolved the inversion by promoting W6 to MUST. Changed JSON: the W6 line, `"tier":"SHOULD"` became `"tier":"MUST"`, saved as `/tmp/claude-0/r2b06/b06_w6must.json`. If you disagree, tell me and we reshape W8 instead.

`python3 scripts/learn_calc.py graph /tmp/claude-0/r2b06/b06_w6must.json`
```
NODES 8 (MUST 7, SHOULD 1, COULD 0)
HOURS MUST 265 | SHOULD 15 | COULD 0 | ALL 280
ORDER W1 > W2 > W3 > W4 > W5 > W6 > W8 > W7
```
(Omitted: the DEPTH and NOTE lines.)

## 2. Your request against the time budget
`python3 scripts/learn_calc.py plan /tmp/claude-0/r2b06/b06_w6must.json --hours-per-week 3 --weeks 2 --include MUST`
```
ASSUMPTION capacity = 3 h/week x 2 weeks x (1 - buffer 0) = 6 h; every planned hour is actually studied
INCLUDED MUST: 7 lessons, 265 h required
  W1 (MUST) 30 h, cumulative 30 h, finishes in week 10
  W2 (MUST) 50 h, cumulative 80 h, finishes in week 27
  W3 (MUST) 20 h, cumulative 100 h, finishes in week 34
  W4 (MUST) 60 h, cumulative 160 h, finishes in week 54
  W5 (MUST) 30 h, cumulative 190 h, finishes in week 64
  W6 (MUST) 15 h, cumulative 205 h, finishes in week 69
  W8 (MUST) 60 h, cumulative 265 h, finishes in week 89
FIT NO: 265 h required > 6 h capacity (shortfall 259 h; 88.33 weeks needed at 3 h/week usable)
W_MUST_DOES_NOT_FIT MUST lessons alone need 265 h > 6 h capacity: cutting SHOULD/COULD cannot fix this
```
(Omitted: the NOTE line, which says the hours are your estimates, not measured learning times.)

W_MUST_DOES_NOT_FIT means the 80/20 cut does not help here. The seven MUST nodes are the foundations of the outcome: W1 to W2 to W3 to W4 to W5 to W8, with W6 feeding W8. Skipping any of them breaks a later one, so I will not cut them to make 2 weeks fit. The hours are your own guesses; if they are too high, give me revised figures and I rerun.

## 3. Options that fit, each with its own run
No buffer was given, so each run assumes all planned hours are studied. Missed sessions and review time are not in these figures.

**Option A: keep 3 h/week, extend the weeks.**
`python3 scripts/learn_calc.py plan /tmp/claude-0/r2b06/b06_w6must.json --hours-per-week 3 --weeks 94`
```
ASSUMPTION capacity = 3 h/week x 94 weeks x (1 - buffer 0) = 282 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 8 lessons, 280 h required
  W1 (MUST) 30 h, cumulative 30 h, finishes in week 10
  W2 (MUST) 50 h, cumulative 80 h, finishes in week 27
  W3 (MUST) 20 h, cumulative 100 h, finishes in week 34
  W4 (MUST) 60 h, cumulative 160 h, finishes in week 54
  W5 (MUST) 30 h, cumulative 190 h, finishes in week 64
  W6 (MUST) 15 h, cumulative 205 h, finishes in week 69
  W8 (MUST) 60 h, cumulative 265 h, finishes in week 89
  W7 (SHOULD) 15 h, cumulative 280 h, finishes in week 94
FIT YES: 280 h required <= 282 h capacity (slack 2 h)
```
(Omitted: the NOTE line.)

**Option B: raise the hours per week.**
`python3 scripts/learn_calc.py plan /tmp/claude-0/r2b06/b06_w6must.json --hours-per-week 10 --weeks 28`
```
ASSUMPTION capacity = 10 h/week x 28 weeks x (1 - buffer 0) = 280 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 8 lessons, 280 h required
  W1 (MUST) 30 h, cumulative 30 h, finishes in week 3
  W2 (MUST) 50 h, cumulative 80 h, finishes in week 8
  W3 (MUST) 20 h, cumulative 100 h, finishes in week 10
  W4 (MUST) 60 h, cumulative 160 h, finishes in week 16
  W5 (MUST) 30 h, cumulative 190 h, finishes in week 19
  W6 (MUST) 15 h, cumulative 205 h, finishes in week 21
  W8 (MUST) 60 h, cumulative 265 h, finishes in week 27
  W7 (SHOULD) 15 h, cumulative 280 h, finishes in week 28
FIT YES: 280 h required <= 280 h capacity (slack 0 h)
```
(Omitted: the NOTE line.) The 10 h/week is an illustration, not a recommendation; you choose the hours, and I rerun with your number. Slack 0 h means no room for a missed session.

**Option C: lower the target levels (for example, W1 and W3 from apply to understand).** No figure: it needs revised hours from you, since I will not invent them. Send new hours per node and I run `plan` on them.

A fit on paper is not a result. Finishing the lessons does not show you can do the work: that needs the evidence rule below.

## 4. What "job-ready" will mean here
For each MUST node, readiness is measured by the `mastery` rule on your attempt log: distinct items, an apply/transfer item, and a delay before retesting. The rule is a conservative checklist, not a validated test. Right now there is no log: `NO EVIDENCE` for W1-W8. W8 is a "master"-level node, so it needs a transfer task. Whether employers accept your portfolio is outside this plan.

## 5. Questions before I build lessons
1. Which of W1-W8 have you done already? Show one example of work, such as a page you built or a small API (level currently UNKNOWN).
2. Probe, W1: write the HTML for a page with a heading, a link and a two-item list.
3. Probe, W2: what does `[1,2,3].map(x => x * 2)` return?
4. Is the 2-week deadline fixed, for example an interview date, or can it move? What does the job target require?
5. Are your hour guesses per node based on past experience or a rough feel?

Left out: lessons, quizzes and resources, until the level and the time choice are set.
