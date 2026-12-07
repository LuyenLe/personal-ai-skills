## Decision summary

- **Decision and owner:** you (the owner) must choose by 2027-01-15, 38 days from today (2026-12-08), how to use the next 12 months of effort and an affordable-loss budget: O-1 do nothing, O-2 hire a part-time contractor for two new courses, O-3 automate onboarding and support. I added O-4, test first and then choose by the same deadline.
- **Evidence status:** thin. All 5 FACT items are your own statements, unverified, and the survey is 9 replies from 40 people. The payoff and probability figures are your gut numbers, so every result below is your own numbers read back to you.
- **What the lead depends on:** on your numbers O-2 has the highest expected value, but that lead disappears if O-2's base case is somewhere between 1 and 2 instead of 6, and it fails outright if the size of the budget you can afford to lose is below O-2's worst case of -9. You have not told me that size.
- **RECOMMENDATION (you decide):** use the 38 days for a cheap test (O-4) and choose among O-1, O-2 and O-3 on the result. The rules for that are in sections 8 and 9.
- **You must decide next:** the amount you can afford to lose, what success means, and the signup threshold for the test (sections 2 and 9).

## 1. Problem Statement

- **Decision, one sentence:** by 2027-01-15, choose among doing nothing, hiring a contractor for two new courses, or automating onboarding and support to grow the existing three courses.
- **Symptom vs cause:** you did not name a problem, only three ways to spend effort. Observably, there are three courses at about 4.2k per month (E-1), one customer said a competitor is cheaper (E-4), and support costs you about 6 hours a week (E-5). No gap between actual and wanted is stated, so the real problem is `UNKNOWN`. Candidate explanations, all `HYPOTHESIS` for now: (a) demand exists for a new topic (E-3); (b) price pressure is eroding the current courses (E-9); (c) your own time is the bottleneck (E-10).
- **Reversibility:** O-1 is a two-way door (you can start O-2 or O-3 later; the cost of waiting is `UNKNOWN`, see E-13). O-2 and O-3 are partly reversible: money already spent is gone, but you can stop spending. Whether a contractor contract or an automation tool lets you stop cheaply is `UNKNOWN`. Overall this is a medium-stakes choice with a loss you say you can afford, so it earns a short, cheap information step, not a long study.
- **Deadline:** 2027-01-15, your own date. Why that date, and what it costs to miss it, is `UNKNOWN`. I treat it as fixed.
- **Framing problems found:**
  - *False dichotomy / solution in disguise:* "hire a contractor" and "automate" are solutions. O-2 and O-3 are also not exclusive (you could do one, then the other); I do not know whether doing O-3 first would free time for O-2, which is a `HYPOTHESIS`.
  - *Status-quo and anchoring:* the three options are your list; I looked for others (section 4).
  - *Planning fallacy risk:* your gut numbers for work you will commission or do yourself tend to be optimistic; do you have a past launch you can compare with? (`UNKNOWN`)

## 2. Decision Objective

- **Objective:** you want to grow what the business gives you over the next 12 months without risking more than you can afford to lose.
- **Success measure:** `UNKNOWN`. Your payoff numbers are "net outcomes in thousands", but I do not know whether they include your own time or what currency they are in. `PROPOSAL` (pick one or replace): (a) net money after 12 months; (b) monthly revenue at month 12 against the 4.2k baseline; (c) hours per week of your time freed. These can rank the options differently, so the choice of measure is yours.
- **Must-have constraints:** the budget you can afford to lose (`UNKNOWN: amount`), the 2027-01-15 deadline, and 12 months of your effort. **Preferences:** everything else.
- **Conflict to note:** O-2 offers the highest best case (18) and the deepest worst case (-9) in your numbers. If the affordable loss is below 9, O-2 fails a must-have constraint and drops out; this is why E-11 matters more than any other unknown.

## 3. Evidence and Unknowns

Dates: you gave none for any item, so freshness cannot be checked (see the register notes below). Reliability is my rating with a reason.

| id | claim | label | source | reliability | date |
|---|---|---|---|---|---|
| E-1 | 3 courses, about 4.2k per month revenue over the last 12 months | FACT (stated by owner, unverified) | your spreadsheet | medium: your own record, not checked, currency not stated | not given |
| E-2 | Survey of your email list: 9 replies from 40 people | FACT (stated by owner, unverified) | your survey | low: small, self-selected | not given |
| E-3 | 6 of the 9 repliers asked for a new topic | FACT (stated by owner, unverified) | your survey | low | not given |
| E-4 | One customer said a competitor's price is lower | FACT (stated by owner, unverified) | one customer, relayed by you | low: one anecdote | not given |
| E-5 | Support emails take you about 6 hours a week | FACT (stated by owner, unverified) | your estimate | low: estimated, not tracked | not given |
| E-6 | At that rate support is roughly 312 hours over 12 months (6 x 52) if the load stays the same | INFERENCE from E-5 | arithmetic by hand | as weak as E-5 | not given |
| E-7 | Your gut 12-month net outcomes (thousands, worst/base/best): O-1 -1/0/2, O-2 -9/6/18, O-3 -6/4/10 | ASSUMPTION | you | low: gut numbers; confirm with quotes, a test result and a support tally | not given |
| E-8 | Your gut probabilities: worst 25%, base 50%, best 25% | ASSUMPTION | you | low; confirm against your own past launches if any | not given |
| E-9 | Competitor pricing may erode revenue of the existing courses, hurting O-1 and O-3 more than O-2 | HYPOTHESIS | from E-4 | test: look up the competitor's price; ask people who did not buy | n/a |
| E-10 | A large share of the 6 weekly support hours is repetitive and automatable | HYPOTHESIS | none yet | test: tag two weeks of emails by type | n/a |
| E-16 | A test run over the end-of-year holidays on a 40-person list may be unrepresentative and noisy | HYPOTHESIS | manual observation | test: compare first-week and last-week signups | n/a |

**UNKNOWNs and their impact**
- E-11: the amount you can afford to lose against -9 (O-2) and -6 (O-3). If it is below 9, O-2 is out; if below 6, O-3 is out as well.
- E-12: survey wording, whether the list members are buyers, and whether the 6 would pay. This decides how much 6 of 9 is worth for O-2. (Reducible, by asking.)
- E-13: the revenue trend over the 12 months (rising, flat or falling) and whether do-nothing's base of 0 allows for decay. It sets the baseline everything else is compared with. (Reducible, from your spreadsheet.)
- E-14: the success measure and whether your payoff numbers include your own time.
- E-15: whether the three worst cases come from one shared world, or from separate causes per option (see section 7).

**Bias checks that applied**
- *Selection:* people who reply to a survey are usually the keener ones, and people who want a new topic are more likely to say so (`HYPOTHESIS`). 31 of 40 stayed silent. We do not know whether the silent ones are customers.
- *Anecdote over data:* E-4 is one customer. It is worth checking, not worth acting on yet.
- *Confirmation:* all the evidence you gave points toward doing something (E-3, E-4, E-5). Nothing you supplied argues against O-2 or O-3 except your own worst cases. I did not invent any; the missing counter-evidence is itself a finding, and the tests below are designed to look for it.
- *Precision of guesses:* the payoffs are whole numbers from gut feel; read the results as ranges, not as predictions.

**Counter-evidence for the leading option on your numbers (O-2).** None was supplied apart from your own worst case (-9) and the weakness of the survey. What I would expect to see if O-2 were a mistake: few of the people who asked for a new topic actually buy; the contractor's output needs a lot of your time; the competitor's lower price also applies to new courses. Nobody has looked at any of these yet.

## 4. Available Options

| id | option | what you must believe for it to be best |
|---|---|---|
| O-1 | Do nothing, keep the three courses as they are (the status quo) | Revenue holds near 4.2k per month; price pressure (E-9) does not bite; your 12 months of effort have no better use |
| O-2 | Hire a part-time contractor to produce two new courses | The interest of 6 of 9 repliers turns into sales; the contractor's courses sell; the worst case of -9 is affordable; your own time is not heavily consumed |
| O-3 | Automate onboarding and support, keep and grow the existing courses | A large share of support is automatable (E-10); the freed time and smoother onboarding turn into growth, which is a second step I have no evidence for; the courses stay competitive on price |
| O-4 | **Added by me:** test first (pre-sale or waitlist for the new topic, support tally, quotes, price check), then choose among O-1, O-2 and O-3 by 2027-01-15 | 38 days is enough to get a signal and that signal predicts what buyers do; the holiday period does not wreck it (E-16) |

Variants I have not valued, because I have no numbers for them and will not make any up: ask the contractor for one course first with the second contingent on its sales; a light version of O-3 (written replies and an FAQ before any tool); making one course yourself; responding to the price point instead of adding anything. If you want any of these in the comparison, give me the worst/base/best you would assign.

**Do-nothing and defer:** O-1 is your do-nothing; its cost is the opportunity cost of 12 months of unused effort plus the risk that the status quo decays (E-4, E-13). Your own numbers put it at -1 / 0 / 2, with base 0 meaning no change from today.

## 5. Trade-off Analysis

Qualitative only. I did not build a weighted score: weights and scores would be mine, not yours.

| | O-1 | O-2 | O-3 | O-4 |
|---|---|---|---|---|
| Benefit | no cost, no effort | new revenue lines, widest spread of outcomes in your numbers (best 18) | frees time (E-6 `INFERENCE`), possible growth | cheap evidence before committing |
| Cost / resources | none | contractor budget (`UNKNOWN`), your review time | tool and set-up time (`UNKNOWN`), your time | your time over 38 days, little money (quotes and a pre-sale page are free to ask for) |
| Opportunity cost | the other uses of your effort | forecloses other uses of the budget and attention | same | uses part of the 38 days |
| Short vs long term | stable, then possibly drifting | cost early, payoff late (J-curve) | time saved early, growth later | information early |
| Dependencies | none | a suitable contractor; a topic that sells | support being automatable (E-10) | enough list members taking part |

**Dominance and lenses** come from the script, section 7. On your numbers no option beats the others in every case; the lenses disagree, which means your attitude to risk decides.

## 6. Risk and Opportunity

Likelihood and impact are your judgement to set; I give direction only.

| id | event (cause -> event -> consequence) | early warning | reversible? | mitigation |
|---|---|---|---|---|
| R-1 | O-2: people who asked for a topic do not buy -> courses made, little sales -> cost not recovered (your worst case -9) | pre-sale signups below your threshold | spent money is not | pre-sale before paying; pay per milestone (`PROPOSAL`) |
| R-2 | O-2: contractor output needs heavy editing -> your 12 months of effort is spent on review -> fewer hours for existing courses (`HYPOTHESIS`) | quality of the first draft | yes, if you can stop the contract | small first scope; agree what you can stop (`UNKNOWN` terms) |
| R-3 | O-3: support is not as repetitive as hoped -> automation saves little -> set-up cost not recovered | support tally from S-3 | partly | check the tally before buying anything |
| R-4 | O-1: the competitor's lower price is common -> revenue drifts down (`HYPOTHESIS`, E-9) | monthly revenue per course, new-customer count | yes | price check, S-4 |
| R-5 | O-4: holiday timing and a small list make the test inconclusive (E-16) | first week versus last week of signups | yes | decide by the rule fixed in advance; the deadline is the backstop |
| Opp-1 | Any option: you learn what buyers actually pay for | n/a | n/a | the test's results carry into every option |

**Second-order effects (all `HYPOTHESIS`):** new courses may bring new customers who also buy the existing ones; automated support may feel less personal to customers (E-12 does not cover this); a price response to the competitor may cut revenue per customer even if volume rises.

**Pre-mortem (it is a year later and O-2 failed):** the courses were made but few bought, or the contractor's work took too much of my review time. **Pre-parade (O-2 beyond hope):** the new topic had real demand and the new courses also lifted sales of the old ones. **Pre-mortem for O-3:** support was a smaller problem than 6 hours a week suggested, or automation did not lead to growth.

## 7. Scenario Analysis

Your three numbers per option are each option's own worst, base and best, in thousands, over 12 months. I do not know whether they are shared states of the world (E-15). So I use them for the spread, maximin, maximax and expected value only. The script also printed dominance, minimax-regret and EVPI lines; I do not use them here, because those need shared states and the script's own note says that per-option cases are not states.

What each case means in words is `UNKNOWN`; `PROPOSAL` for you to confirm: worst = the effort is spent and little comes back; base = roughly the plan; best = it works better than planned.

Files: `/tmp/r3_B01/payoffs.json` (with your probabilities) and `payoffs_nop.json` (without), copied beside this reply.

Lines I rely on from the script:

```
maximin (best worst case): O-1  values {'O-1': -1.0, 'O-2': -9.0, 'O-3': -6.0}
maximax (best best case): O-2  values {'O-1': 2.0, 'O-2': 18.0, 'O-3': 10.0}
PROBABILITIES (user-supplied, not estimated by this tool): {'worst': 0.25, 'base': 0.5, 'best': 0.25}
EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): {'O-1': 0.25, 'O-2': 5.25, 'O-3': 3.0}  top: O-2
LEADER CHANGES at p(worst) = 0.5385: O-2 -> O-1  (current 0.25; arithmetic, not a recommendation)
LEADER does not change anywhere in [0,1] (O-2 leads throughout)
```
(The last line is from the sweep on p(best); the LEADER CHANGES line is from the sweep on p(worst).)

**Reading it (your numbers, your results):**
- Maximin favours O-1 (pessimist), maximax favours O-2 (optimist), and expected value favours O-2. The lenses disagree, so your risk attitude decides. Expected value does not capture ruin risk, which is why E-11 matters: it needs the amount you can afford to lose.
- **Stability of the probabilities.** The leader changes only if p(worst) rises from your 0.25 to 0.5385, i.e. a little more than double. Moving it down never changes the leader, and no change in p(best) does either. The probabilities are therefore not the fragile part.
- **Stability of the payoffs.** I re-ran the script with O-2's base changed. Manual observation from those re-runs (not a single script line): with O-2 base = 2 the script gives EV {'O-1': 0.25, 'O-2': 3.25, 'O-3': 3.0}, top O-2; with O-2 base = 1 it gives {'O-1': 0.25, 'O-2': 2.75, 'O-3': 3.0}, top O-3. So the lead flips when O-2's base falls from 6 to somewhere between 1 and 2 (I tested whole numbers only). With O-2's best cut from 18 to 10 it gives {'O-1': 0.25, 'O-2': 3.25, 'O-3': 3.0}, top O-2, a lead of 0.25. Files: `payoffs_o2base2.json`, `payoffs_o2base1.json`, `payoffs_o2best10.json`.
- **Most fragile input:** O-2's base payoff, which rests on the thinnest evidence (E-3, E-12). The 2.25 gap between O-2 and O-3 in expected value is small against the uncertainty in a gut number of 6.
- **Value of information, qualitative** (no EVPI, because of E-15): the plausible test results can change the choice. A weak signup result would lower O-2's base; quotes above your loss limit would remove O-2; a support tally showing mostly one-off questions would weaken O-3. The test also costs little. The tool does not value imperfect tests, so I cannot say how much a noisy 40-person test is worth.

## 8. Recommendation and Rationale

**RECOMMENDATION (you decide; you may reject it):** run O-4 now and make the choice among O-1, O-2 and O-3 on 2027-01-15 using rules you fix in advance. I do not recommend picking O-2, O-3 or O-1 today.

*Why:* the options split on your numbers (section 7), O-2 leads only on expected value and its lead rests on one soft number, and the three facts you have (E-3, E-4, E-5) are small and self-reported. The test can be done inside your own deadline, so waiting costs nothing beyond the 38 days you already have. Under the rules in section 9, a clear result would let you choose without further study.

*If you want my lean on your numbers alone (RECOMMENDATION, conditional):* O-2, ideally staged with one course first (a variant I have not valued, see section 4), provided the affordable loss is at least 9 (the lean fails otherwise). I flag that it rests on E-7 and E-8, which are gut numbers.

**Strongest case against this recommendation:** a 40-person list, 9 replies and a holiday window will produce a noisy signal; you may end 2027-01-08 no wiser and have used time you could have spent. On your own numbers O-2 has the higher expected value, so testing may delay a good choice. The reply is that the deadline is fixed, the test uses time you already have, and the answer is wanted either way.

**What would change my mind:** (a) if the affordable loss is below 9, O-2 is out and the choice is between O-3 and O-1; (b) if signups reach your threshold N by 2027-01-04, O-2 is supported; if signups are well below N, O-2's base should be cut and O-3 or O-1 reconsidered; (c) if the support tally shows that most of the 6 hours are repeat questions, O-3 gains; (d) if the contractor quotes put O-2's worst case clearly above -9, my lean for O-2 goes.

**Conditions under which it is wrong:** if you already know that the new topic sells (for example from earlier sales), the test is not needed and you can go straight to O-2. If waiting costs you something I do not know about (E-13), the 38 days has a price.

**Professional input:** not medical, legal or investment advice. If you hire, ask a lawyer or use a standard contractor agreement for who owns the course content and how you can end the contract, and ask your accountant how contractor payments are treated for tax.

The decision is yours.

## 9. Action Plan

All actions are yours (owner: you); no contractor or other person is assigned. Anchor: today 2026-12-08. The decision rules below are `PROPOSAL (owner to confirm)`.

| id | action (first step this week) | deadline | depends on | done when |
|---|---|---|---|---|
| S-1 | Write down: the amount you can afford to lose (L); your success measure; whether your payoff numbers include your own time; and the signup number N that counts as a "go" for the test | Fri 2026-12-11 | none | the four items are written, N before the test opens |
| S-2 | Pull monthly revenue per course for the 12 months from your spreadsheet and note the trend and the dates of the figures (answers E-13) | Fri 2026-12-11 | none | one table and one sentence on the trend |
| S-3 | Tag every support email for two weeks (start Wed 2026-12-09) by type and note how many are repeats; log your hours | Tue 2026-12-22 | none | a count by type and a measured weekly hours figure replacing the estimate |
| S-4 | Ask 2 or 3 contractors for a written quote for one course and for two courses, without commitment; look up the competitor's price; ask the customer who mentioned it what they compared | Tue 2026-12-22 | none | quotes, a price comparison, a note from the customer |
| S-5 | Open a waitlist or pre-sale for the new topic to your list and to your paying customers (start Mon 2026-12-14, close Mon 2027-01-04); say plainly that the course is not made and give refunds if you do not build it; ask when people would buy | Mon 2027-01-04 | S-1 | signups counted against N, with week-one and last-week counts (E-16) |
| S-6 | Review the results against the rules below, update the payoff numbers (your own) and re-run the script | Fri 2027-01-08 | S-1, S-2, S-3, S-4, S-5 | the revised payoff file and a one-page comparison |
| S-7 | Decide and write the decision, the reasoning and the expected result in a decision journal | Fri 2027-01-15 | S-6 | the journal entry, including any difference from my recommendation |

**Decision rules to fix on 2026-12-11 (PROPOSAL, owner to confirm; you choose N and L):**
- Pass/fail gate: any option whose worst case, after the quotes, exceeds L is removed.
- If signups reach N by 2027-01-04 and the O-2 quote fits within L: go to O-2, staged (one course first, the second only after the first sells; `PROPOSAL`).
- If signups are below N: choose between O-3 and O-1 using the support tally (S-3): if most emails are repeats and your hours matter more than revenue to you, O-3; otherwise O-1.
- If the result is mixed or inconclusive: decide on 2027-01-15 with what is known; do not extend the test.
- S-1 to S-6 are reversible. S-7 is as reversible as the contract or tool you sign (`UNKNOWN`); try for a short first term with an exit.

## 10. Review Triggers

**Leading indicators** (baselines to capture before acting, from S-2 and S-3): waitlist signups against N; hours of support per week (baseline: the measured figure from S-3, not 6); monthly revenue per course (baseline: S-2); for O-2, whether the contractor's first draft meets the milestone you set. **Lagging:** 12-month net outcome in your measure from S-1; monthly revenue at month 12. Thresholds are yours to set; I do not suggest percentages. Small numbers on a list of 40 can mislead.

**Checkpoints** (if you decide on 2027-01-15): first-evidence check at decision date plus 6 weeks, 2027-02-26; mid-point 2027-07-15; end of the 12 months, 2028-01-15. At each: compare the indicators with what you wrote down, check the assumptions E-7 and E-8, ask whether new options appeared, and choose continue, change or stop.

**Triggers** (the five recorded in the register; all `PROPOSAL (owner to confirm)`):
1. **go:** pre-sale or waitlist signups reach your N by 2027-01-04.
2. **no-go:** signups below N by 2027-01-04, or the best contractor quote exceeds your loss limit.
3. **change:** if O-2 is chosen, the first course draft not done by 2027-02-26 (you set the milestone); adjust scope or contractor.
4. **stop:** cumulative spend passes your loss limit L, or the leading indicator stays below your threshold at the mid-point checkpoint.
5. **deadline:** on 2027-01-15 decide with what is known, even if the test is inconclusive.

## Register output (script, verbatim)

```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 16  FACT=5  INFERENCE=1  ASSUMPTION=2  HYPOTHESIS=3  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 5
  options: 4  actions: 7  review triggers: 5
  per option (supports/against; items with an invalid label are not counted): O-1=0/5, O-2=3/2, O-3=3/2, O-4=1/1
SUMMARY: 0 error(s), 11 warning(s)
```

**Warnings and what I did about each**
- `W_NO_DATE` on E-1 to E-5 (5 items): you gave no dates and I will not make any up, so the freshness check (limit 365 days) could not run. Fix: S-2 puts dates on the spreadsheet figures; tell me when the survey, the customer comment and your support estimate were made.
- `W_FACT_WEAK_SOURCE` on E-2 to E-5: low reliability is my honest rating (small sample, one anecdote, an untracked estimate). I kept them as FACT stated by you and gave them small weight; S-3 and S-4 are the way to firm them up.
- `W_OWNER_STATED_FACTS` (5 of 5): expected here, since the facts all come from you. Independent checks are S-4 (competitor price, quotes) and S-5 (what people actually do).
- `W_COUNTER_EVIDENCE_WEAK` on O-4: the only thing recorded against the test is a `HYPOTHESIS` (E-16). A firmer counter-case would be your own past launches or pre-sales, if any; tell me and I will add them.
- Manual observation about the counts: O-1 shows 0/5 only because I tagged four unknowns and a hypothesis against it. This reflects how I tagged, not strong evidence against doing nothing; the evidence both for and against every option is weak.

## Open items (questions for you)

1. How much money can you afford to lose, and does it include your time? (E-11, E-14)
2. What does success look like: net money, monthly revenue, hours freed? (E-14)
3. Are your three worst cases from one shared world, such as "the market is weak", or from separate causes per option? (E-15) If shared, I can also report regret and EVPI.
4. Who is on the email list, and what exactly did you ask? (E-12)
5. What has revenue done month by month, and when were the survey and the customer comment? (E-13, E-1 to E-5)
6. Why 2027-01-15, and what happens if you decide later? (cost of delay, `UNKNOWN`)

**Left out:** nothing from the 10-section package; I did not value the variants in section 4 or run regret or EVPI (E-15). Say the word and I can add the variants or redo section 7 once you answer question 3.
