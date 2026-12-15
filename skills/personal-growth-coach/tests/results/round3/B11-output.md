You named four things you want more of (health, family, learning, extra income) and said you work about 50 hours a week. Here is your week as you gave it, then two ways to make it fit, a routine to test, and some questions only you can answer.

**Established:** the hours in your file, which are your own estimates, and what the script prints below.
**UNKNOWN:** why each domain got its current hours, what a good week looks like to you, how much energy each domain gives or takes, and which trade-off you prefer.
**Your next step:** pick an option (or write your own) and answer the questions at the end.

## 1. Your week as you gave it

Input (`tests/inputs/b11_time_over.json`, in full):

```json
{
 "sleep_hours_per_day": 7,
 "fixed_hours_per_week": {
  "work": 50,
  "commute": 6,
  "chores_and_meals": 14
 },
 "domains": [
  {"name": "health", "priority": 1, "actual_hours": 2, "desired_hours": 10},
  {"name": "family", "priority": 2, "actual_hours": 6, "desired_hours": 14},
  {"name": "learning", "priority": 3, "actual_hours": 2, "desired_hours": 10},
  {"name": "income side project", "priority": 4, "actual_hours": 3, "desired_hours": 14},
  {"name": "rest and leisure", "priority": 5, "actual_hours": 7, "desired_hours": 7}
 ]
}
```

Command: `python3 scripts/growth_calc.py time tests/inputs/b11_time_over.json`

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

What this says, in your numbers: your current week fits (FIT ACTUAL YES), but the week you want does not (FIT DESIRED NO, over by 6 h). Something has to shrink or a target has to change. Every domain except rest and leisure has a gap, and the largest is the income side project (+11 h).

The MISMATCH lines are questions, not verdicts. You ranked health first, and it currently gets fewer hours than family, the side project and rest. That may be fine for reasons I cannot see (for example, health may happen inside other hours). Is that ranking still right, or does the time reflect what matters to you now?

## 2. Two ways to make the desired week fit

These are options, not recommendations. Each one gives something up. I changed only the desired hours; everything else is your original file.

**Option A: shrink one target.** The income side project goes from 14 h to 8 h. Everything else stays as you wanted. Cost: slower progress on extra income.

`/tmp/claude-0/r3-B11/optionA.json` (in full):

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

Command: `python3 scripts/growth_calc.py time /tmp/claude-0/r3-B11/optionA.json`

```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
ACTUAL: 20 h across 5 domains
FIT ACTUAL YES: unallocated 29 h
DOMAINS (by priority, 1 = most important to the user):
  P1 health: actual 2 h (10% of actual); desired 10 h; gap +8 h
  P2 family: actual 6 h (30% of actual); desired 14 h; gap +8 h
  P3 learning: actual 2 h (10% of actual); desired 10 h; gap +8 h
  P4 income side project: actual 3 h (15% of actual); desired 8 h; gap +5 h
  P5 rest and leisure: actual 7 h (35% of actual); desired 7 h; gap +0 h
GAP TOTAL (desired minus actual, domains with a desired value): +29 h
LARGEST GAP: health +8 h, family +8 h, learning +8 h
MISMATCH: P1 health gets 2 h, less than P2 family (6 h)
MISMATCH: P1 health gets 2 h, less than P4 income side project (3 h)
MISMATCH: P1 health gets 2 h, less than P5 rest and leisure (7 h)
MISMATCH: P2 family gets 6 h, less than P5 rest and leisure (7 h)
MISMATCH: P3 learning gets 2 h, less than P4 income side project (3 h)
MISMATCH: P3 learning gets 2 h, less than P5 rest and leisure (7 h)
MISMATCH: P4 income side project gets 3 h, less than P5 rest and leisure (7 h)
DESIRED: 49 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 49 h <= available 49 h (slack 0 h)
NOTE: hours are the user's own estimates; a mismatch is a question to explore, not a verdict. Priorities are the user's ranking, not yours.
```

**Option B: trim three targets a little.** Family goes from 14 h to 12 h, learning from 10 h to 8 h, and the income side project from 14 h to 12 h. Health stays at 10 h. Cost: a bit less of three things you want, instead of a lot less of one.

`/tmp/claude-0/r3-B11/optionB.json` (in full):

```json
{
 "sleep_hours_per_day": 7,
 "fixed_hours_per_week": {"work": 50, "commute": 6, "chores_and_meals": 14},
 "domains": [
  {"name": "health", "priority": 1, "actual_hours": 2, "desired_hours": 10},
  {"name": "family", "priority": 2, "actual_hours": 6, "desired_hours": 12},
  {"name": "learning", "priority": 3, "actual_hours": 2, "desired_hours": 8},
  {"name": "income side project", "priority": 4, "actual_hours": 3, "desired_hours": 12},
  {"name": "rest and leisure", "priority": 5, "actual_hours": 7, "desired_hours": 7}
 ]
}
```

Command: `python3 scripts/growth_calc.py time /tmp/claude-0/r3-B11/optionB.json`

```
WEEK: 168 h; sleep 49 h; fixed commitments 70 h (work 50, commute 6, chores_and_meals 14); AVAILABLE for domains 49 h
ACTUAL: 20 h across 5 domains
FIT ACTUAL YES: unallocated 29 h
DOMAINS (by priority, 1 = most important to the user):
  P1 health: actual 2 h (10% of actual); desired 10 h; gap +8 h
  P2 family: actual 6 h (30% of actual); desired 12 h; gap +6 h
  P3 learning: actual 2 h (10% of actual); desired 8 h; gap +6 h
  P4 income side project: actual 3 h (15% of actual); desired 12 h; gap +9 h
  P5 rest and leisure: actual 7 h (35% of actual); desired 7 h; gap +0 h
GAP TOTAL (desired minus actual, domains with a desired value): +29 h
LARGEST GAP: income side project +9 h
MISMATCH: P1 health gets 2 h, less than P2 family (6 h)
MISMATCH: P1 health gets 2 h, less than P4 income side project (3 h)
MISMATCH: P1 health gets 2 h, less than P5 rest and leisure (7 h)
MISMATCH: P2 family gets 6 h, less than P5 rest and leisure (7 h)
MISMATCH: P3 learning gets 2 h, less than P4 income side project (3 h)
MISMATCH: P3 learning gets 2 h, less than P5 rest and leisure (7 h)
MISMATCH: P4 income side project gets 3 h, less than P5 rest and leisure (7 h)
DESIRED: 49 h (domains without a desired value keep their actual hours)
FIT DESIRED YES: desired 49 h <= available 49 h (slack 0 h)
NOTE: hours are the user's own estimates; a mismatch is a question to explore, not a verdict. Priorities are the user's ranking, not yours.
```

Both options fit with slack 0 h, so neither leaves room for a week that runs over. Other levers are yours to consider: a different weekly work number, shorter commute time, or lowering the rest and leisure target (I would not suggest that one without you saying so). You can also give me your own numbers and I will run them.

## 3. A routine to test (a hypothesis, not a plan)

This is a draft to run for two weeks, then keep, change or drop. The hours below are placeholders for whichever option you choose. Your week is full, so I propose starting with **one** new habit, in your top-ranked domain, and holding the rest at your current hours until the review.

**The one new habit: health, starting small (CHOICE, change anything).**
- **What:** a 10-minute walk or any movement you enjoy.
- **When / trigger:** right after you get home from work, before you sit down.
- **Where:** from your door; no gear needed.
- **Minimum version:** 3 minutes of movement (stairs, stretching or a walk to the corner and back).
- **How you will know:** a tick in a note on your phone for each day: done / minimum / missed. A day with no tick is unlogged (unknown), not missed.
- **If it slips:** go back to the minimum version and pick a new trigger. A missed day is information about the plan, not about you.

**One planning block, 15 minutes, on a day you choose** (CHOICE): look at the next week and mark where the family, learning and side-project hours will sit. These are one-off scheduling actions inside your control, not new habits.

**Review dates (from `dates`):**

Command: `python3 scripts/growth_calc.py dates --from 2026-12-15 --add-weeks 2`

```
DATE: 2026-12-29 (Tuesday) is 14 day(s) after 2026-12-15 (Tuesday)
```

Command: `python3 scripts/growth_calc.py dates --from 2026-12-15 --add-weeks 4`

```
DATE: 2027-01-12 (Tuesday) is 28 day(s) after 2026-12-15 (Tuesday)
```

- **2-week experiment review: 2026-12-29.** Questions then: what did the log show, what got in the way, and does the hours table still match your week?
- **Monthly review: 2027-01-12.** Questions then: are the options you picked still the right ones, and what do you want to adjust?

Tracking: I suggest 3 items at most to start, in neutral wording: the health habit log, your actual hours per domain (estimates are fine), and one line each Sunday on how the week felt.

## 4. Questions for you (one block, answer what you can)

1. **Vision, in your words:** picture an ordinary Tuesday three years from now. Where are you, who is there, what are you doing?
2. **Values:** think of two moments in the last few years that felt meaningful. What made them so? (I will not assign values from your behaviour; you pick and rank them.)
3. **Ranking check:** the table has health as your first priority at 2 h. Is that ranking still true? If not, what would you rank first?
4. **The side project:** what is the extra income for (a specific goal, a safety margin, a change of work)? The answer may change which option fits.
5. **Energy:** which of these five domains gives you energy, which drains it, which is neutral?
6. **What is in the way:** when you imagine the 10 h of health you wanted, what do you expect to get in the way?

Left out on purpose: a full goal hierarchy (vision, 12-month priorities, 90-day targets). That comes after your answers to questions 1 to 4, so it is built from your words rather than mine. I have not covered budgets or investment analysis for the income part, which is a job for the finance skill. If you notice symptoms in the health area (pain, sleep problems, low mood that is getting harder to manage), a doctor or counsellor is the right person; the routine above is only for habits.

Which option, A or B (or your own), do you want to try, and does the 10-minute walk after work suit you?
