I cannot confirm you will be job-ready in 2 weeks, and nobody honestly can: on your own hour figures the plan does not fit in 2 weeks at 3 hours a week, and no plan can guarantee a job outcome. Below is the plan the numbers allow and the choices that would change them.

**Established / UNKNOWN / next**
- FACT (you stated): goal = job-ready full-stack developer; 3 h/week; 2 weeks; node hours in `b06_graph.json` are your guesses, so every hour below is your ESTIMATE, not a measured learning time.
- UNKNOWN: your current level on every node (W1 to W8). You have not told me what you have built or studied, so I assume none of it.
- UNKNOWN: what "job-ready" means for you (which kind of employer, which tasks in an interview or on the job).
- Next: pick one of the options in section 4 and answer the probe questions in section 5.

**1. Graph check**

`python3 scripts/learn_calc.py graph b06_graph.json` (your file as given), lines I use unchanged; I omit DEPTH and NOTE:
```
NODES 8 (MUST 6, SHOULD 2, COULD 0)
HOURS MUST 250 | SHOULD 30 | COULD 0 | ALL 280
W_TIER_INVERSION W8 (MUST) requires W6 (SHOULD): the lower tier cannot be skipped without breaking W8
ORDER W1 > W2 > W3 > W4 > W5 > W6 > W8 > W7
```
Your file has a tier inversion: the portfolio project W8 is MUST and needs Git and deployment W6, which you tiered SHOULD. If W6 were cut as "optional", W8 could not be done. I promoted W6 to MUST (a dependency of a MUST node cannot be optional). Tell me if you would instead reshape W8 so it does not need W6. Re-run on the corrected copy, `python3 scripts/learn_calc.py graph b06_graph_fixed.json`, omitting DEPTH and NOTE:
```
NODES 8 (MUST 7, SHOULD 1, COULD 0)
HOURS MUST 265 | SHOULD 15 | COULD 0 | ALL 280
ORDER W1 > W2 > W3 > W4 > W5 > W6 > W8 > W7
```
No W_TIER_INVERSION line remains.

**2. Time budget**

`python3 scripts/learn_calc.py plan b06_graph_fixed.json --hours-per-week 3 --weeks 2 --include MUST`, full output except the final NOTE line:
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
Reading it: the MUST nodes alone, at your own hour guesses, are far beyond the 2-week budget. Cutting Testing (W7, the only SHOULD node) does not rescue the plan. I will not cut W1 to W5, W6 or W8 to make it fit, because each one is a prerequisite of the next (see ORDER); skipping one breaks the nodes after it.

**3. What a 2-week, 3-hour plan can be**

Your budget is the 6 h in the ASSUMPTION line. Within it, the realistic target is a first slice of the ORDER, for example a start on W1 (HTML and CSS, 30 h by your guess), not job readiness. Calling that "job-ready" would be a claim without evidence. The script's own `mastery` rule would also need logged attempts, including a delayed item and an apply item, before any node is called mastered; you have no attempt log yet, so mastery is NO EVIDENCE for all eight nodes.

**4. Options (pick one and I will re-run `plan` with the new numbers)**
- A. Keep 3 h/week and stretch the deadline: the script line above says 88.33 weeks needed for the MUST set on your hour guesses (no missed sessions, no review time, since buffer is 0).
- B. Keep a deadline but raise hours per week: tell me the hours and the deadline you can really commit to; I will run `plan` with them.
- C. Lower the target level or the scope of nodes: for example, which nodes need "apply" rather than "know", and what is the smallest portfolio project that your target employers would accept? Send revised hours per node and I will re-run `graph` and `plan`.
- D. Add a buffer for missed sessions and review. This is your choice; with none, the script assumes every hour is studied.

**5. Questions before I teach anything (current level, one per dependency)**
1. W1: have you written a web page with HTML and CSS? Describe one thing you built, or say none.
2. W2: can you write a JavaScript function that filters an array of numbers? Try it in a line or two, or say you cannot.
3. W4 and W5: have you used any backend language or a database? Which, and for what?
4. Goal: what should you be able to do on day one of the job (observable tasks), and what kind of employer or role?
5. What happens if you are not job-ready at your date: is there a fixed start date, or is it flexible?

Left out here: lessons, quizzes and the other programme outputs, which depend on your answers to the questions in section 5 and your choice of option.
