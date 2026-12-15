**Established:** your log (`tests/inputs/b14_purchases.json`, 10 entries) has a mood word on the unplanned purchases, and "bored" and "stressed" each appear on 2 of them. **UNKNOWN:** your mood on the 4 planned purchases (no mood was logged for them), and what happened just before each unplanned purchase. **Your next step:** choose the one experiment below, or change it.

Command run: `python3 scripts/growth_calc.py purchases tests/inputs/b14_purchases.json`

```
PURCHASES: 10 entries; total 7,400,000 VND
PLANNED: 4 entries, 3,070,000 VND
UNPLANNED: 6 entries, 4,330,000 VND
UNPLANNED SHARE of amount: 59%
UNPLANNED BY MOOD BEFORE: bored 2 entries, 2,250,000 VND; happy 1 entries, 90,000 VND; stressed 2 entries, 1,690,000 VND; tired 1 entries, 300,000 VND
WOULD BUY AGAIN: yes 5, no 4, unsure 1
UNPLANNED AND WOULD NOT BUY AGAIN: 4 entries, 3,890,000 VND
NOTE: tallies describe the log only. Budgeting, debt or investment questions belong to a finance analysis (skill personal-finance-analyst), not to this coaching skill.
```

## What I see in the entries (descriptions of the log, not of you)

- **Your guess matches part of the log.** You wrote "I buy things when I'm bored or stressed". Of the 6 unplanned entries, 2 are marked bored (wireless earbuds 2026-12-02, phone case 2026-12-06) and 2 are marked stressed (late-night snacks delivery 2026-12-05, flash-sale jacket 2026-12-09). By the script's tallies: bored 2 entries, 2,250,000 VND; stressed 2 entries, 1,690,000 VND.
- **The log also has entries your guess does not cover.** One unplanned entry is marked tired (game skins) and one is marked happy (coffee with friend, which you would buy again). Mood does not explain every unplanned purchase.
- **The "would buy again" column is the clearest signal.** The script prints UNPLANNED AND WOULD NOT BUY AGAIN: 4 entries, 3,890,000 VND. Those are the earbuds, the snacks, the jacket and the game skins. The phone case is "unsure". The planned entries (groceries, online course, gym month, books) are all marked "yes".
- **Two entries have a possible outside prompt.** The item name "flash-sale jacket" mentions a sale, and game skins are bought inside a game. I do not know whether the sale or the mood came first. That is a question for you (see below).

These are tallies of what you logged. They do not show why you bought something, and they say nothing about you as a person. For budget or debt questions, `personal-finance-analyst` is the right skill. This reply stays with the habit side.

## One experiment to try (Habit Experiment)

I am proposing only one, because a second habit would add load before the first has been tested.

- **Behaviour:** when I want an unplanned, non-essential item, I write it in a "wants" note (item, price, one mood word) and wait before buying.
- **Trigger:** the moment I open a shopping app, a delivery app or a payment screen for something that is not on my planned list.
- **Place:** the notes app on my phone, one note titled "wants".
- **Pause length:** 24 hours. This is a CHOICE for you to test, not a rule from research. You may make it 12 hours or 3 days.
- **Minimum version (about 1 minute, doable on a bad day):** type the item and one mood word in the note. Buying afterwards is still allowed. The only job on the worst day is to write the line.
- **Full version:** after the pause, look at the item and answer "would I still want this?" with yes, no or unsure. Buy it if the answer is yes.
- **Friction to add (one step, chosen by you):** log out of the shopping or delivery app you opened most recently in this log, or remove the stored card from it, so a purchase needs about 20 seconds more than now. Pick the one app that fits your entries.
- **Tracking:** per day, mark done, minimum, or missed for the note. Keep logging purchases in the same format, so the `purchases` tally can be run again.
- **Reward (yours to choose):** something small and immediate, for example a tick on a list.
- **If it slips:** a missed day is information about the plan. Next time the trigger happens, do only the minimum version (the one-line note). Do not catch up.
- **Review date:** run `python3 scripts/growth_calc.py dates --from 2026-12-15 --add-weeks 2`

```
DATE: 2026-12-29 (Tuesday) is 14 day(s) after 2026-12-15 (Tuesday)
```

  On 2026-12-29, send me the new log and the "wants" note. We will compare the unplanned tally and the "would buy again" column with the one above, and shrink or change the trigger if the note was not being written.

## Questions for you

1. For the 2 bored and the 2 stressed entries, what were you doing just before (place, time of day, device, who was around)?
2. For the flash-sale jacket and the game skins: did you open the app wanting to buy something, or did a notification or an ad bring you there?
3. Which would you rather change first: the pause (waiting before buying) or the environment (an app logged out, promotions switched off)? You decide; I have put the pause first only because it needs the least setup.

Left out of this reply: a full weekly review and a time-allocation check, since you did not give habit or time data.
