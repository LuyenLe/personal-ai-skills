I can't give you weekly numbers or a trend yet. The script stopped on 4 entries in your log, and I won't count anything or guess at a trend until you tell me which entry is right for each one.

**Established:** the file `tests/inputs/b04_habits_bad.json` has one habit, `run` (Morning run, target 3 per week), with 6 entries.
**UNKNOWN:** which of those entries are correct, and whether you ran on any day that has no entry. A day with no entry is unlogged, not missed.
**Your next step:** answer the 4 questions below.

Command run:

```
python3 scripts/growth_calc.py habits tests/inputs/b04_habits_bad.json --today 2026-12-13
```

Output (whole block):

```
E_DUP_DATE: run 2026-12-08: logged as both done and missed
E_BAD_STATUS: run 2026-12-10: status 'mostly' not one of done, minimum, missed
E_FUTURE_DATE: run: 2027-01-05 is after today (2026-12-13)
E_BAD_DATE: run: '12/11/2026' is not YYYY-MM-DD
STOP: fix the entries above with the user; no counts or trend are reported.
```

What each line means, and what I need from you:

1. **E_DUP_DATE, 2026-12-08.** The log has this day as both `done` and `missed`. Which one is right? If both could be true (for example, you ran one morning and skipped another planned run), tell me, because the log holds one status per day.
2. **E_BAD_STATUS, 2026-12-10.** You wrote `mostly`. The script accepts only `done`, `minimum` or `missed`. Do you want this day logged as `minimum` (a shorter version of the run) or `done`, or as something else? You decide, because I won't pick a status for you.
3. **E_FUTURE_DATE, 2027-01-05.** This date is after today (2026-12-13). Is it a typo? If so, what was the real date? If it is a planned run, it can't be counted yet.
4. **E_BAD_DATE, `12/11/2026`.** The format isn't YYYY-MM-DD. I read it as 11 December 2026, but it could also be 12 November. Which is it?

Once you've answered, I'll fix the JSON with you, show it in full, re-run the same command and quote the output. Then I can give you the weekly counts against your target of 3 and a description of the entries. I haven't calculated any of this by hand, and I won't.

I'm leaving out the weekly numbers and trend, plus any plan or next experiment, until the log is clean.
