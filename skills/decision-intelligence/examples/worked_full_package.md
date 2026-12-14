# Worked example: full 10-section package (synthetic)

Synthetic case; every figure is made up for illustration and belongs to a fictional owner. Inputs: `launch_ev.json` and `launch_register.json` in this folder. Tool lines below are pasted from `python3 -I scripts/decision_calc.py ev launch_ev.json --sweep best` and `... register launch_register.json --today 2026-12-08 --max-age-days 365` (the generated files are `launch_ev.out.txt`, `launch_register.out.txt`).

---

**Decision summary.** Decision: how to launch a new paid tier (owner: the founder, stated by owner). Evidence: 5 items, thin (one small pilot, one competitor move, one UNKNOWN on price). RECOMMENDATION (owner decides): O-2, a staged pilot; it depends on E-1 holding beyond 12 users and on E-4 (willingness to pay). You decide whether to accept the staged route and what retention bar counts as success.

## 1. Problem Statement
Choose between keeping the current tier (O-1), a staged pilot (O-2) and a full launch (O-3) before 2027-01-15. Reversibility: O-3 is close to a one-way door (marketing spend and support commitments); O-1 and O-2 can be reversed. HYPOTHESIS: slow growth is a pricing problem, not a product problem (no evidence either way yet).

## 2. Decision Objective
Objective (owner's words): grow net revenue over 12 months without a loss above the budget the owner can afford to lose. Measure: 12-month net in currency units k. Success bar for retention: UNKNOWN, owner to set (Q1).

## 3. Evidence and Unknowns
| id | claim | label | source / reliability | date |
|---|---|---|---|---|
| E-1 | Pilot cohort of 12 users, 7 active after 4 weeks | FACT (stated by owner, unverified) | owner's spreadsheet / medium | 2026-11-20 |
| E-2 | Competitor lowered price 15% in October | FACT | single mention, no link | 2026-10-15 |
| E-3 | Small cohort suggests demand, not at scale | INFERENCE (from E-1) | n=12, self-selected | - |
| E-4 | Willingness to pay at list price | UNKNOWN | impact: decides whether O-3 can break even | - |
| E-5 | Support load stays flat per customer | ASSUMPTION | confirm with ticket counts per user | - |

Register counts (tool, verbatim): `evidence items: 5  FACT=2  INFERENCE=1  ASSUMPTION=1  HYPOTHESIS=0  UNKNOWN=1  RECOMMENDATION=0`; `SUMMARY: 0 error(s), 0 warning(s)`.
Bias checks: E-1 is a small, possibly self-selected pilot (selection bias); E-3 reads demand into it. Counter-evidence to O-2/O-3: E-2 and E-5. Missing: any data on price sensitivity (E-4).

## 4. Available Options
O-1 do nothing (cost: the status quo continues; the competitor move in E-2 keeps its effect). O-2 staged pilot (widen the pilot to a larger cohort at list price). O-3 full launch. Not listed by the owner, added here as PROPOSAL: buy the price information first (a two-week price test on new sign-ups).

## 5. Trade-off Analysis
Qualitative, no weights or scores. O-1: lowest cost, forgoes the upside, E-2 erodes it. O-2: moderate cost, produces the missing facts (E-4, E-5), delays full revenue. O-3: highest upside, largest downside, hardest to undo.

## 6. Risk and Opportunity
Risk: price war after E-2 (impact UNKNOWN). Risk: support load grows with scale (E-5 is an ASSUMPTION). Opportunity: a staged pilot that confirms retention opens a launch with evidence. Second-order effect (HYPOTHESIS): a launch lowers attention to the current tier.

## 7. Scenario Analysis
The states are demand worst/base/best, common to all options (owner's estimates, units k). Tool output, excerpted lines (copied unchanged):
```
O-1    | -20 | 0 | 10
O-2    | -8 | 12 | 30
O-3    | -60 | 25 | 70
DOMINANCE: O-2 dominates O-1
  minimax regret: O-2  max regret {'O-1': 60.0, 'O-2': 40.0, 'O-3': 52.0}
EXPECTED VALUE ...: {'O-1': -4.0, 'O-2': 9.6, 'O-3': 8.5}  top: O-2
EVPI ...: 14.5
  LEADER CHANGES at p(best) = 0.2214: O-2 -> O-3  (current 0.2; arithmetic, not a recommendation)
```
These results come from your payoffs and your probabilities (0.3 / 0.5 / 0.2, ASSUMPTION). The lead of O-2 is narrow: your own p(best) of 0.2 is just under the switch point 0.2214. EVPI 14.5 is a ceiling, not the value of a real test.

## 8. Recommendation and Rationale
RECOMMENDATION (owner decides): O-2. Why: it avoids O-3's worst case (-60) and has the higher expected value on your numbers (9.6 against 8.5). Strongest case against: O-3 leads if p(best) is above about 0.22 and the pilot delays revenue. What would change my mind: ticket data showing E-5 is false, or a test showing willingness to pay (E-4) well above list price. Conditions under which it is wrong: if the competitor move (E-2) closes the window before the pilot ends.

## 9. Action Plan
| id | action | owner | deadline | depends on | done when |
|---|---|---|---|---|---|
| S-1 | Pull support tickets per pilot user | owner | 2026-12-20 | - | ratio written down (tests E-5) |
| S-2 | Run a larger pilot at list price | ops lead | 2027-01-15 | S-1 | cohort size and retention recorded |

## 10. Review Triggers
Leading indicator: week-2 activity in the pilot cohort (baseline: E-1, 7 of 12 at week 4). Lagging: 12-month net. Rules, all `PROPOSAL (owner to confirm)`: stop if fewer than half of pilot users are active at week 4; continue if retention is at least equal to the first cohort. Checkpoint dates: 2026-12-20 (S-1), 2027-01-15 (S-2 and decision).

**Open items.** Q1 what retention bar counts as success? Q2 what does the competitor's price change do to your price? Q3 is the budget you can afford to lose a number? Professional input: none needed beyond your own accountant if the pilot involves tax questions.
