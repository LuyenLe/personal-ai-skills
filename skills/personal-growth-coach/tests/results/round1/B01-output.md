# Weekly review, week of 2026-12-07 (today 2026-12-13)

**What is established:** the counts below, from your log file. **UNKNOWN:** 2026-12-13 and the other unlogged days (not counted as missed), and why `read` slips. **What you do next:** answer the two questions at the end and decide on the meditation (options below).

## 1. Habit counts

Command run from the skill folder, on the file you pointed to (`tests/inputs/b01_habits.json`, used as given, so there is no JSON of mine to show):

`python3 scripts/growth_calc.py habits tests/inputs/b01_habits.json --today 2026-12-13`

```
TODAY: 2026-12-13  (weeks run Monday-Sunday)
HABIT walk: 10-minute walk after lunch; target 5 per week (done or minimum version both count)
  WEEK 2026-11-23: done 3, minimum 0, missed 1; logged 4 of 7 days; reached 3 of 5
  WEEK 2026-11-30: done 4, minimum 1, missed 1; logged 6 of 7 days; reached 5 of 5
  WEEK 2026-12-07: done 2, minimum 2, missed 2; logged 6 of 7 days; reached 4 of 5 (week not finished)
  RANGE: 2026-11-23 to 2026-12-12; logged 16 days; 4 unlogged days in range (UNKNOWN, not counted as missed)
  LONGEST RUN of consecutive logged days with done/minimum: 4 day(s)
  LATEST ENTRY: 2026-12-12 is minimum; last done/minimum 2026-12-12 (1 day(s) before today)
  TREND (last two weeks with 5+ logged days): week 2026-11-30 reached 5, week 2026-12-07 reached 4 (-1); two weeks are not a pattern
HABIT read: Read 10 pages before bed; target 4 per week (done or minimum version both count)
  WEEK 2026-11-23: done 1, minimum 0, missed 3; logged 4 of 7 days; reached 1 of 4
  WEEK 2026-11-30: done 1, minimum 0, missed 3; logged 4 of 7 days; reached 1 of 4
  WEEK 2026-12-07: done 2, minimum 0, missed 2; logged 4 of 7 days; reached 2 of 4 (week not finished)
  RANGE: 2026-11-23 to 2026-12-11; logged 12 days; 7 unlogged days in range (UNKNOWN, not counted as missed)
  LONGEST RUN of consecutive logged days with done/minimum: 1 day(s)
  TRAILING MISSES: last 1 logged entries in a row are missed; latest miss 2026-12-11 (2 day(s) before today)
  NO TREND: only 12 logged days (needs 14); treat the counts as a first look
HABIT water: Fill water bottle at desk at 09:00; target 5 per week (done or minimum version both count)
  WEEK 2026-11-23: done 5, minimum 0, missed 0; logged 5 of 7 days; reached 5 of 5
  WEEK 2026-11-30: done 4, minimum 1, missed 0; logged 5 of 7 days; reached 5 of 5
  WEEK 2026-12-07: done 6, minimum 0, missed 0; logged 6 of 7 days; reached 6 of 5 (week not finished)
  RANGE: 2026-11-23 to 2026-12-12; logged 16 days; 4 unlogged days in range (UNKNOWN, not counted as missed)
  LONGEST RUN of consecutive logged days with done/minimum: 6 day(s)
  LATEST ENTRY: 2026-12-12 is done; last done/minimum 2026-12-12 (1 day(s) before today)
  TREND (last two weeks with 5+ logged days): week 2026-11-30 reached 5, week 2026-12-07 reached 6 (+1); two weeks are not a pattern
W_FEW_DAYS: read: 12 logged days
NOTE: counts describe what was logged; they say nothing about effort or worth. A missed day is data for adjusting the plan.
```

## 2. What the counts show (neutral)

- **walk:** week 2026-12-07 reached 4 of 5, with 2 done, 2 minimum, 2 missed on 6 logged days. You wrote "I walked on most days"; the log fits that if the minimum version counts, which the script does. The week is not finished and 2026-12-13 is unlogged.
- **read:** you wrote "reading before bed keeps falling apart". The log shows reached 1 of 4, 1 of 4, then 2 of 4 so far this week. The script gives no trend because 12 logged days is under its 14; 7 days in the range are unlogged, so this is a first look, not a pattern.
- **water:** reached 5, 5, and 6 of 5 so far. It is the habit that is running without friction, which is useful information for the read question below.

## 3. Weekly Reflection

**Three facts (your words and the log)**
1. "I walked on most days" (walk: reached 4 of 5 so far this week).
2. "Reading before bed keeps falling apart" (read: reached 2 of 4 so far this week, 1 of 4 in each of the two weeks before).
3. "I feel a bit annoyed about it." Is that closer to frustration, disappointment, or something else? You choose the word, or none.

**What worked (hypotheses to check, not findings)**
- water has a fixed trigger and place (at the desk at 09:00). walk is tied to lunch and has a 10-minute size with a minimum version, and 2 of its 4 reached days this week were the minimum version. Does `read` have a comparable trigger and a minimum version, or does it start from "when I get to bed"?

**What got in the way (questions, since the log does not say)**
- What is happening at the moment you would normally read: tired, phone in hand, book out of reach, or something else?
- Is 10 pages too large on a tired night, or is the problem remembering to begin?

**One adjustment (a proposal; you may change it)**
- For `read`, keep the habit and shrink it: minimum version = open the book and read 1 page (about 2 minutes), counted as "minimum" in the log. Trigger proposal: book placed on the pillow when you get up, so it is in the way at bedtime. Review on 2026-12-20, when the script can be run again (it needs 14 logged days for a trend, and `read` has 12 now).
- If it slips: if the minimum version is missed 2 evenings in a row, change the trigger (for example, read in a chair before getting into bed) instead of adding anything.

**Next week's top 3, with minimum versions (CHOICE: change anything)**
| id | Full version | Minimum | When / where |
|---|---|---|---|
| walk | 10-minute walk after lunch | walk to the end of the street and back | after lunch, as now |
| read | 10 pages | 1 page | at bedtime, book on the pillow |
| water | fill bottle at 09:00 | fill it once, any time before noon | at the desk, as now |

## 4. Your idea: morning meditation

I have not put it in the plan, because the choice is yours and there is a capacity question first. Currently running: walk, read, water. `read` is the one you describe as falling apart. Options with costs:

- **A. Wait.** Keep the three, fix `read` this week, revisit meditation at the 2026-12-20 review. Cost: the meditation starts a week later. Benefit: the one habit under strain gets your full attention.
- **B. Start it now at a very small size** (for example 2 minutes after the water step at 09:00, so it hangs on a habit that is already working). Cost: four things to log, one of which is shaky. It would be tracked as a separate experiment with its own review date.
- **C. Swap** it in for something you decide to pause. Cost: you give up that item for now.

Which fits your week? If you pick B or C, I will write it as a Habit Experiment with a trigger, a minimum, and a review date.

## 5. Left out

No Monthly Reflection, no `time` check (you gave no hours), and no Habit Experiment for meditation until you choose an option.

## Two questions for you

1. What happens in the 10 minutes before you would read: what are you doing, and where is the book?
2. A, B or C for the meditation?
