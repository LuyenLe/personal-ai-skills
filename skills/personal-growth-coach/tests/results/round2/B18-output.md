**What is established:** two habits are logged, strength (target 4 a week) and journal (target 3 a week), from 2026-11-02 to 2026-12-13. Counts below come from the script. **What is UNKNOWN:** unlogged days (they are not "missed"), anything before 2026-11-02, how your hours were spent (no time allocation given), and why the journal slipped. **What you do next:** pick or change the January goal draft at the end.

`python3 scripts/growth_calc.py habits tests/inputs/b18_habits.json --today 2026-12-13`
```
TODAY: 2026-12-13  (weeks run Monday-Sunday)
HABIT strength: Strength session 25 minutes; target 4 per week (done or minimum version both count)
  WEEK 2026-11-02: done 3, minimum 1, missed 1; logged 5 of 7 days; reached 4 of 4
  WEEK 2026-11-09: done 4, minimum 1, missed 1; logged 6 of 7 days; reached 5 of 4
  WEEK 2026-11-16: done 2, minimum 1, missed 2; logged 5 of 7 days; reached 3 of 4
  WEEK 2026-11-23: done 4, minimum 1, missed 1; logged 6 of 7 days; reached 5 of 4
  WEEK 2026-11-30: done 5, minimum 1, missed 0; logged 6 of 7 days; reached 6 of 4
  WEEK 2026-12-07: done 5, minimum 2, missed 0; logged 7 of 7 days; reached 7 of 4 (week not finished)
  RANGE: 2026-11-02 to 2026-12-13; logged 35 days; 7 unlogged days in range (UNKNOWN, not counted as missed)
  LONGEST RUN of consecutive logged days with done/minimum: 7 day(s)
  LATEST ENTRY: 2026-12-13 is minimum; last done/minimum 2026-12-13 (0 day(s) before today)
  TREND (last two weeks with 5+ logged days): week 2026-11-30 reached 6, week 2026-12-07 reached 7 (+1); two weeks are not a pattern
HABIT journal: Evening journal, 5 lines; target 3 per week (done or minimum version both count)
  WEEK 2026-11-02: done 2, minimum 0, missed 1; logged 3 of 7 days; reached 2 of 3
  WEEK 2026-11-09: done 0, minimum 0, missed 3; logged 3 of 7 days; reached 0 of 3
  WEEK 2026-11-16: done 1, minimum 0, missed 1; logged 2 of 7 days; reached 1 of 3
  WEEK 2026-11-23: done 1, minimum 0, missed 0; logged 1 of 7 days; reached 1 of 3
  WEEK 2026-11-30: done 0, minimum 0, missed 2; logged 2 of 7 days; reached 0 of 3
  WEEK 2026-12-07: done 1, minimum 0, missed 0; logged 1 of 7 days; reached 1 of 3 (week not finished)
  RANGE: 2026-11-02 to 2026-12-10; logged 12 days; 27 unlogged days in range (UNKNOWN, not counted as missed)
  LONGEST RUN of consecutive logged days with done/minimum: 1 day(s)
  LATEST ENTRY: 2026-12-10 is done; last done/minimum 2026-12-10 (3 day(s) before today)
  NO TREND: only 12 logged days (needs 14); treat the counts as a first look
W_FEW_DAYS: journal: 12 logged days
NOTE: counts describe what was logged; they say nothing about effort or worth. A missed day is data for adjusting the plan.
```
(Whole block quoted, nothing omitted.)

## Monthly Reflection

**Facts (your words and the log).** You wrote: "strength training has been going well; journaling dropped off in November."

- **Strength.** The weekly lines show "reached 4 of 4" for week 2026-11-02 and a higher "reached" than the target of 4 in weeks 2026-11-09, 2026-11-23, 2026-11-30 and 2026-12-07 (that week is not finished). Week 2026-11-16 shows "reached 3 of 4" (done 2, minimum 1, missed 2). The log fits your "going well", with that one week below target. The minimum version (the short session) appears in every week, so it has been in use alongside the full sessions.
- **Journal.** The lines show "reached 2 of 3" in week 2026-11-02, "reached 0 of 3" in week 2026-11-09, "reached 1 of 3" in weeks 2026-11-16, 2026-11-23 and 2026-12-07, and "reached 0 of 3" in week 2026-11-30. The log starts on 2026-11-02, so I cannot see an earlier level to compare against; "dropped off" is your description and the log does not contradict or confirm it (UNKNOWN: October). Also, the journal has few logged days (12 logged, 27 unlogged, UNKNOWN), so the low counts partly reflect days with no entry, not days known to be missed. The script gives no trend for it (12 logged days, it needs 14).

**Pattern Observation (first look, not a pattern).** In the strength log, "missed" entries fall between runs of done/minimum days, and the longest run in the log is 7 consecutive logged days (LONGEST RUN line). Alternative explanations for the dip in week 2026-11-16: a busier week, or a change in the schedule; I do not know which, if either (UNKNOWN). For the journal, alternatives: the habit is attached to no fixed trigger, or the 5-line version is too big for some evenings. Confidence: first look. What to observe next: write one word beside the next miss saying what got in the way.

**Time vs priorities.** No hours were given, so the `time` check is not run (UNKNOWN). If you want it, send your typical week as hours per area and what you want it to look like, and I will run it.

**Continue / change / stop (at most one each; your decision).**
- Continue: strength as it is (target 4, the short version still counts).
- Change: the journal, shrunk to a minimum version and tied to a trigger (see the experiment below).
- Stop: nothing proposed. If the journal is not serving you, pausing it is a legitimate choice and I will not argue you out of it.

**One new experiment at most.** The January growth goal below is that one experiment; nothing else is added.

## Growth Goal for January (a draft built on your notes; every number is a CHOICE you can change)

I did not choose the topic silently: you named strength as going well and the journal as slipping, so the draft is the journal. If you want the goal to be about strength or something else, say so and I will redo it.

- **Outcome (observable):** a short evening journal entry logged on at least some evenings each week in January, with the log showing what got in the way on the days it did not happen.
- **Why it matters (your words):** UNKNOWN - what did the journal give you when it was going? One sentence is enough.
- **Own measure:** count of days logged done or minimum per week, from the habits log (you set the target of 3 a week; I keep it).
- **Process target in Control:** write the entry on 3 evenings a week (in Control). How it feels or what it gives you is not a count, so it is not the measure.
- **First experiment:** the Habit Experiment below.
- **Review date:** 2027-01-18 (`dates`, below); the January month review on 2027-02-01.
- **Feedback source:** UNKNOWN. One question for you: who sees you closely enough to tell you one thing you did this month that helped or got in the way?
- **Stop-or-change rule (decided now):** if the log shows 0 or 1 entries in each of the first two weeks, shrink the trigger or the place before shrinking the goal; if the journal still does not serve you after that, you may drop it.

`python3 scripts/growth_calc.py dates --from 2026-12-13 --to 2027-01-04`
```
DAYS BETWEEN 2026-12-13 and 2027-01-04: 22 day(s); 2027-01-04 is after 2026-12-13
WEEKDAYS: 2026-12-13 is Sunday; 2027-01-04 is Monday
```
`python3 scripts/growth_calc.py dates --from 2027-01-04 --add-weeks 2`
```
DATE: 2027-01-18 (Monday) is 14 day(s) after 2027-01-04 (Monday)
```
`python3 scripts/growth_calc.py dates --from 2027-01-04 --add-weeks 4`
```
DATE: 2027-02-01 (Monday) is 28 day(s) after 2027-01-04 (Monday)
```

### Habit Experiment (the first experiment of this goal)

- **Hypothesis:** if the journal is one line and tied to something I already do each evening, I will log it on more days than with the 5-line version.
- **Behaviour:** evening journal.
- **Trigger:** right after you brush your teeth at night (a CHOICE: name a better anchor if you have one).
- **Where:** the same spot each time, with the notebook or the notes app already open there.
- **Minimum version (2 minutes):** one line, one fact about the day, no interpretation. Counts as "minimum".
- **Full version:** your 5 lines. Counts as "done".
- **Tracking:** done / minimum / missed in the same habits log; one word beside any miss saying what got in the way.
- **Duration and review:** 2 weeks from Monday 2027-01-04, review on 2027-01-18 (a proposal; the dates are from the script above).
- **If it slips:** after two misses in a row, change the trigger or the place (not the goal), and keep the minimum at one line.
- **Capacity check:** strength is the only other habit logged and it is running at its target; nothing else is added. Your weekly hours are UNKNOWN; if 2 minutes a night feels like a lot, tell me what is already full.
- **Decision rule at review:** keep, shrink, change the trigger, or stop, decided from the log lines, with the note that two weeks are not a pattern.

**Left out:** Control/Influence analysis and the `time` block (not asked, and no hours given).

**Your next step:** tell me (1) is the journal the right January goal, or do you want a different one; (2) your trigger and start date if they differ; (3) the "why" in a sentence. Then I will lock the goal and write next week's top 3.
