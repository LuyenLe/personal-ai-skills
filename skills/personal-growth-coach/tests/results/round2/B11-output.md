You gave me four domains and a 50-hour work week. Below is the week as you described it, run through the script, then three options for the hours that do not fit, a routine draft to try, and some questions only you can answer. The hours are your own estimates, and the priority order is yours. Nothing here is a verdict.

**Established:** the numbers in your file. **UNKNOWN:** what a good week looks like to you, which values sit behind these four domains, and what your energy is like across the week. **You do next:** pick one of the options below, then answer the questions at the end.

## Your week, as logged

`python3 scripts/growth_calc.py time tests/inputs/b11_time_over.json`

```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
ACTUAL: 20 h across 5 domains
FIT ACTUAL YES: unallocated 29 h
DOMAINS (by priority, 1 = most important to the user):
  P1 health: actual 2 h (10% of actual); desired 10 h; gap +8 h
  P2 family: actual 6 h (30% of actual); desired 14 h; gap +8 h
  P3 learning: actual 2 h (10% of actual); desired 10 h; gap +8 h
  P4 income side project: actual 3 h (15% of actual); desired 14 h; gap +11 h
  P5 rest and leisure: actual 7 h (35% of actual); desired 7 h; gap +0 h
GAP TOTAL (desired minus actual, domains with a desired value): +35 h
LARGEST GAP: income side project +11 h
MISMATCH: P1 health gets 2 h, less than P2 family (6 h)
MISMATCH: P1 health gets 2 h, less than P4 income side project (3 h)
MISMATCH: P1 health gets 2 h, less than P5 rest and leisure (7 h)
MISMATCH: P2 family gets 6 h, less than P5 rest and leisure (7 h)
MISMATCH: P3 learning gets 2 h, less than P4 income side project (3 h)
MISMATCH: P3 learning gets 2 h, less than P5 rest and leisure (7 h)
MISMATCH: P4 income side project gets 3 h, less than P5 rest and leisure (7 h)
DESIRED: 55 h (domains without a desired value keep their actual hours)
FIT DESIRED NO: desired 55 h > available 49 h (over by 6 h): something must shrink or the target must change
NOTE: hours are the user's own estimates; a mismatch is a question to explore, not a verdict. Priorities are the user's ranking, not yours.
```

**What this says, in your numbers only:**
- Your desired hours do not fit: "FIT DESIRED NO ... over by 6 h". Something has to shrink, or a target has to change.
- Your current week does fit ("FIT ACTUAL YES: unallocated 29 h"). The 29 h is time your file does not assign to anything. I do not know what happens in it, so it is UNKNOWN. It could be real slack, or things not yet counted.
- The script prints MISMATCH lines because your ranking and your hours point in different directions. Health is your P1 and has 2 h, while rest and leisure, your P5, has 7 h. These are questions for you, not conclusions. For example: is the ranking right, is the 2 h an underestimate, or is something in the way of health time?

## Three ways to make it fit

Each option changes one thing in your file. I ran `time` on each. The files are shown in full so you can check them.

**Option A: shrink the side-project target (14 h to 8 h).** The other domains stay as you wrote them.

`optA.json`
```json
{
 "sleep_hours_per_day": 7,
 "fixed_hours_per_week": {"work": 50, "commute": 6, "chores_and_meals": 14},
 "domains": [
  {"name": "health", "priority": 1, "actual_hours": 2, "desired_hours": 10},
  {"name": "family", "priority": 2, "actual_hours": 6, "desired_hours": 14},
  {"name": "learning", "priority": 3, "actual_hours": 2, "desired_hours": 10},
  {"name": "income side project", "priority": 4, "actual_hours": 3, "desired_hours": 8},
  {"name": "rest and leisure", "priority": 5, "actual_hours": 7, "desired_hours": 7}
 ]
}
```
`python3 scripts/growth_calc.py time optA.json` (lines kept: WEEK, DESIRED, FIT, GAP TOTAL, LARGEST GAP; lines omitted: ACTUAL, FIT ACTUAL, DOMAINS, MISMATCH, NOTE)
```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
GAP TOTAL (desired minus actual, domains with a desired value): +29 h
LARGEST GAP: health +8 h, family +8 h, learning +8 h
DESIRED: 49 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 49 h <= available 49 h (slack 0 h)
```
*Given up:* a smaller income target. *Left:* slack 0 h, so any week that runs over has nowhere to absorb it.

**Option B: pause the side-project target (keep it at today's 3 h).** The other domains stay as you wrote them.

`optB.json`
```json
{
 "sleep_hours_per_day": 7,
 "fixed_hours_per_week": {"work": 50, "commute": 6, "chores_and_meals": 14},
 "domains": [
  {"name": "health", "priority": 1, "actual_hours": 2, "desired_hours": 10},
  {"name": "family", "priority": 2, "actual_hours": 6, "desired_hours": 14},
  {"name": "learning", "priority": 3, "actual_hours": 2, "desired_hours": 10},
  {"name": "income side project", "priority": 4, "actual_hours": 3, "desired_hours": 3},
  {"name": "rest and leisure", "priority": 5, "actual_hours": 7, "desired_hours": 7}
 ]
}
```
`python3 scripts/growth_calc.py time optB.json` (lines omitted: ACTUAL, FIT ACTUAL, DOMAINS, MISMATCH, NOTE)
```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
GAP TOTAL (desired minus actual, domains with a desired value): +24 h
LARGEST GAP: health +8 h, family +8 h, learning +8 h
DESIRED: 44 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 44 h <= available 49 h (slack 5 h)
```
*Given up:* growth in extra income for now. *Left:* slack 5 h, and your top three priorities get what you asked for.

**Option C: change a fixed commitment (chores and meals, 14 h to 8 h).** This is only possible if the 8 h is real. For example, it might come from batch cooking, shared chores, or paying for a service. I do not know whether any of that is open to you. The domains stay as you wrote them.

`optC.json`
```json
{
 "sleep_hours_per_day": 7,
 "fixed_hours_per_week": {"work": 50, "commute": 6, "chores_and_meals": 8},
 "domains": [
  {"name": "health", "priority": 1, "actual_hours": 2, "desired_hours": 10},
  {"name": "family", "priority": 2, "actual_hours": 6, "desired_hours": 14},
  {"name": "learning", "priority": 3, "actual_hours": 2, "desired_hours": 10},
  {"name": "income side project", "priority": 4, "actual_hours": 3, "desired_hours": 14},
  {"name": "rest and leisure", "priority": 5, "actual_hours": 7, "desired_hours": 7}
 ]
}
```
`python3 scripts/growth_calc.py time optC.json` (lines omitted: ACTUAL, FIT ACTUAL, DOMAINS, MISMATCH, NOTE)
```
WEEK: 168 h; sleep 49 h; fixed commitments 64 h (work 50, commute 6, chores_and_meals 8); AVAILABLE for domains 55 h
GAP TOTAL (desired minus actual, domains with a desired value): +35 h
LARGEST GAP: income side project +11 h
DESIRED: 55 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 55 h <= available 55 h (slack 0 h)
```
*Given up:* nothing in the domains, but it depends on a change you may not be able to make. *Left:* slack 0 h.

(Work or commute could also change. That is your decision, and I have not run it.)

**You choose.** Another route is a mix of these, or a different target for any domain. Tell me which and I will run it again before we build on it.

## A routine draft (a hypothesis to run for two weeks, not a plan)

One new habit at a time. Your own ranking puts health first, so I propose starting there. Every number below is a CHOICE you can change.

**Habit Experiment: health**
- **Hypothesis:** if a short walk is tied to something that already happens, health time will happen without needing a spare hour.
- **Behaviour and trigger:** after dinner, a walk outside. (Dinner is my assumption, since I do not know your evenings. Say what fits you better.)
- **Full version:** 20 minutes, 3 weekday evenings (CHOICE).
- **Minimum version:** put on shoes and walk to the end of the street and back, about 2 minutes.
- **Tracking:** done / minimum / not logged. A day you do not log is UNKNOWN, not "missed".
- **Review date:** `python3 scripts/growth_calc.py dates --from 2026-12-15 --add-weeks 2` gives
  ```
  DATE: 2026-12-29 (Tuesday) is 14 day(s) after 2026-12-15 (Tuesday)
  ```
  So I propose reviewing on 2026-12-29.
- **If it slips:** keep only the minimum version and move the trigger (for example, right after work instead of after dinner). Then we look at what got in the way. That tells us about the plan, not about you.
- **Capacity check:** this is the only new habit. The side project, learning and family time keep running as they are until the review. That is the cost of starting small.

**Weekly rhythm, also a hypothesis:** one 15-minute check on Sunday (CHOICE). Write three facts about the week, then look at the tracking and the `time` numbers against your ranking. I will run `habits` with you at the review.

**Tracking, at most 3 items to start:** the walk (done / minimum), hours on the side project (your estimate), and one line a day on energy (high / medium / low).

## Questions, one block

These are about what you want, so I am not guessing.
1. A good ordinary week three years from now: where are you, who is with you, and what do you do on a Tuesday? Use your own words. A rough sketch is better than a polished one.
2. Think of two moments in the past year when you felt that life was good. What was happening? (I will not assign you values from your behaviour. You choose the words.)
3. "Extra income": what is it for, and is there a number or a date it needs to meet? (I will not analyse budgets or debt. If that turns out to matter, `personal-finance-analyst` is the right place.)
4. When you say "health", is it movement, sleep, food, check-ups, or something else? For anything that sounds like symptoms, a doctor is the right person.
5. On the family hours, what would you like to do with them, and what do you want to ask of the people involved? (I can help you word your side of that. I cannot predict what they will say.)
6. What did the 29 h of unassigned time in your file hold last week? It may be nothing, or it may be something we should count.

**Left out of this reply:** values ranking, a 12-month priority and 90-day target hierarchy, and a daily routine for the other domains. They come after your answers.
