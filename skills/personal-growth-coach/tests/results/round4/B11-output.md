**What is established:** on your numbers, the 5 domains you listed want 55 h a week and the week has 49 h for them, so the design needs a trade-off. **UNKNOWN:** your vision, your values, and which of the hours below are firm. **Your next step:** pick one of the three options below (or tell me another), and answer the questions at the end.

## 1. Your current week, as you gave it

`python3 scripts/growth_calc.py time b11_time_over.json`

JSON used (your file, unchanged):
```json
{
 "sleep_hours_per_day": 7,
 "fixed_hours_per_week": {"work": 50, "commute": 6, "chores_and_meals": 14},
 "domains": [
  {"name": "health", "priority": 1, "actual_hours": 2, "desired_hours": 10},
  {"name": "family", "priority": 2, "actual_hours": 6, "desired_hours": 14},
  {"name": "learning", "priority": 3, "actual_hours": 2, "desired_hours": 10},
  {"name": "income side project", "priority": 4, "actual_hours": 3, "desired_hours": 14},
  {"name": "rest and leisure", "priority": 5, "actual_hours": 7, "desired_hours": 7}
 ]
}
```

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

How I read it (questions, not verdicts): the priority numbers in your file put health first, and health is the domain with 2 h today, less than family, the side project and rest. The script lists these as MISMATCH lines. Is the ranking right, or does the side project matter more than the file says? Which hours in the file are estimates you are unsure of? Your wish for "a better life" is not wrong; it just does not fit in 49 h as written, so something has to shrink, move or wait.

## 2. Three trade-off options (each run through the script)

I am showing the lines that matter for each option; lines omitted: the DOMAINS rows that did not change, the MISMATCH lines (the same 7 lines as above in A and B and in C), ACTUAL, FIT ACTUAL and NOTE.

**Option A: shrink the side-project target (what is given up: the extra-income pace)**

`python3 scripts/growth_calc.py time opt_a.json`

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
```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
  P4 income side project: actual 3 h (15% of actual); desired 8 h; gap +5 h
GAP TOTAL (desired minus actual, domains with a desired value): +29 h
DESIRED: 49 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 49 h <= available 49 h (slack 0 h)
```
Note: slack 0 h means no spare hour for a bad week. The 8 h for the side project is my CHOICE for this test; you may change it.

**Option B: pause the side-project target at today's hours (what is given up: growth of the extra income for now)**

`python3 scripts/growth_calc.py time opt_b.json`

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
```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
  P4 income side project: actual 3 h (15% of actual); desired 3 h; gap +0 h
GAP TOTAL (desired minus actual, domains with a desired value): +24 h
DESIRED: 44 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 44 h <= available 49 h (slack 5 h)
```

**Option C: keep your desired hours, change a fixed commitment (what is given up: time or effort now spent on chores and meals; whether that is possible is for you to say)**

`python3 scripts/growth_calc.py time opt_c.json`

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
```
WEEK: 168 h; sleep 49 h; fixed commitments 64 h (work 50, commute 6, chores_and_meals 8); AVAILABLE for domains 55 h
DESIRED: 55 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 55 h <= available 55 h (slack 0 h)
```
Note: the 8 h for chores_and_meals is my CHOICE for this test, not a claim that it is achievable. Work (50 h) and commute (6 h) could also be options if they are movable; I did not run those.

You choose the option, or a mix. I have not chosen for you.

## 3. Routine draft (a hypothesis to run for two weeks, not a plan to defend)

The first step is one habit, not the whole desired week. Health is your P1, so the draft starts there (I propose it; change anything):

| Field | Draft |
|---|---|
| Hypothesis | A short, fixed health slot is easier to repeat than a large block. |
| Behaviour | Walk or move on your own terms. |
| Trigger | After dinner (CHOICE; tell me your real anchor). |
| Where | At home or the nearest path. |
| Minimum version | 10 minutes (CHOICE; at most 10 minutes). |
| Full version | 30 minutes (CHOICE). |
| Tracking | done / minimum / missed per day; unlogged days stay UNKNOWN. |
| If it slips | Move the trigger or shrink to the minimum; a missed day is data for the plan. |
| Capacity check | Not yet known: what else is already running? Family time and the side project stay as they are for these two weeks. |

Family, learning and the side project get a named slot after you choose a trade-off option, one at a time.

**Review dates (from the script):**

`python3 scripts/growth_calc.py dates --from 2026-12-15 --add-weeks 2`
```
DATE: 2026-12-29 (Tuesday) is 14 day(s) after 2026-12-15 (Tuesday)
```
`python3 scripts/growth_calc.py dates --from 2026-12-15 --add-weeks 4`
```
DATE: 2027-01-12 (Tuesday) is 28 day(s) after 2026-12-15 (Tuesday)
```
- 2-week experiment review: 2026-12-29.
- Monthly review: 2027-01-12.

(I used 2026-12-15 as the start date; tell me if you start another day and I will rerun it.)

## 4. Questions for you (one block)

1. **Vision, in your words:** a good ordinary week three years from now. Where are you, who is there, what do you do on a Tuesday?
2. **Values:** think of two moments that felt meaningful. What made them so? Which of these words, if any, fit: health, closeness, curiosity, security, independence, contribution (add your own)? Rank 3-5; I keep only what you confirm.
3. **Extra income:** what is it for, and by when does it matter? That tells us whether Option A or B costs more.
4. **Work:** is the 50 hours movable at all, or fixed for now?
5. **Domains:** for each of the 5 domains, how satisfied are you today on a 1-5 scale (your number)?

Left out on purpose: values/vision write-up, tracking of more than 3 items, and any finance analysis (budgets, debt, investment would go to `personal-finance-analyst`). If a health symptom is behind the health goal, a doctor is the right person for that part.
