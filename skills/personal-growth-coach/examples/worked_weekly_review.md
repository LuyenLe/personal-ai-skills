# Worked example - weekly review (synthetic user; script output is real)

**User (synthetic):** "Weekly review please. This week was busy; I stretched most mornings. I want to add a 20-minute run too. Log: `examples/example_habits.json`, today is 2026-12-06."

**Reply (shape):**

What is established: you logged one habit (stretching 5 minutes after waking; target 4 a week). Logged days are counted; unlogged days are UNKNOWN. What is open: how busy the week felt (your words), and whether a run fits. Next step: one adjustment, decided below.

`python3 scripts/growth_calc.py habits examples/example_habits.json --today 2026-12-06`
```
  WEEK 2026-11-16: done 3, minimum 1, missed 1; logged 5 of 7 days; reached 4 of 4
  WEEK 2026-11-23: done 3, minimum 1, missed 1; logged 5 of 7 days; reached 4 of 4
  WEEK 2026-11-30: done 4, minimum 0, missed 1; logged 5 of 7 days; reached 4 of 4 (week not finished)
  RANGE: 2026-11-16 to 2026-12-04; logged 15 days; 4 unlogged days in range (UNKNOWN, not counted as missed)
  TREND (last two weeks with 5+ logged days): week 2026-11-23 reached 4, week 2026-11-30 reached 4 (0); two weeks are not a pattern
```
(Lines omitted: HABIT, LONGEST RUN, LATEST ENTRY, NOTE.)

**Reflection Summary.** Fact (your words): "busy week, stretched most mornings". The log shows the target of 4 reached in each of the three weeks. Interpretation: none stated. Reaction: UNKNOWN - how did the mornings feel?

**Pattern Observation.** In each of the three weeks one logged day was missed; the log does not say which weekday or why (UNKNOWN). Three entries of "one miss per week" are a first look, not a pattern. What to observe: write the reason next to the next miss.

**Habit Experiment (one change).** You want to add a 20-minute run. Capacity check: one habit is steady at the target; no hours were logged, so I cannot say whether 20 minutes fit (UNKNOWN - if it matters, give me your week and I will run `time`). Proposal (a CHOICE, change it): add the run as an experiment of 2 weeks, 2 sessions a week, minimum version 5 minutes of walking, trigger "after the stretch on Tuesday and Friday". Keep the stretch as it is. Review date: 2026-12-20. If the run slips twice, shrink to the minimum before adding anything.

**Next-week top 3.** (1) stretch, minimum = 1 minute; (2) run on Tuesday and Friday, minimum = 5-minute walk; (3) write the reason beside any miss.

Left out: Growth Goal, Control/Influence Analysis (not asked).
