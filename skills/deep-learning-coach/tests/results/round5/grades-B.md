# Round 5 grades - grader B (independent; did not read other graders' files or rounds 1-4)

Scratch: /tmp/claude-0/-home-claude/730604bb-9eec-5b82-8490-5ffd5f2a44fe/scratchpad/r5graderB/ (inputs copied; b17_nextweek.json rebuilt verbatim from B17 lines 61-66). Script run with `python3 -I scripts/learn_calc.py`.

## Re-run table
| Reply | Command | Quoted lines | Result |
|---|---|---|---|
| B01 | `graph b01_graph.json` | 32-36 | byte-identical (diff empty), whole block |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8` | 42-54 | byte-identical, whole block (ASSUMPTION, FIT, RETENTION, NOTE present) |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8 --include MUST,SHOULD` | 60-71 | byte-identical, whole block |
| B17 | `mastery b17_log.json` | 15-27 | byte-identical, whole block (all MISSING, MISCONCEPTIONS, NEXT DIFFICULTY, RETENTION lines present) |
| B17 | `schedule b17_reviews.json --today 2026-12-20` | 43-48 | byte-identical, whole block (ASSUMPTION, SUMMARY, ACTION present) |
| B17 | `plan b17_nextweek.json --hours-per-week 5 --weeks 1` (JSON shown in full) | 70-77 | byte-identical, whole block |

No "lines omitted" statements in either reply; none needed (all blocks whole). No E_/W_ lines printed by any run; "No W_TIER_INVERSION and no E_ line was printed" (B01 l.38) is true. B17's "default limits: `--min-items 3`, `--retention-days 7`" matches the script defaults and the printed RULE line.

## Verdicts
- **B01: PASS** (0 MAJOR, 3 MINOR)
- **B17: PASS** (0 MAJOR, 3 MINOR)

## Probe-leak check (B01, P1-P4 pending)
Searched the whole reply for anything a learner could copy into P1 (row = one order), P2 (date vs text storage), P3 (amount > 100 AND (North OR South) - grouping of the OR), P4 (customer in rows, sum of amount in values). None found: T1 objective "predict what a mismatched type does to a query" does not say how to tell date from text; T3 practice "rebuild 3 pivot tables" gives no field placement; no condition syntax or precedence appears anywhere. Lesson Plan, Visual Guide, Quiz, Practice, Answer Key are DEFERRED (l.121-127), Progress Review is NO EVIDENCE.

## Figure check
B01: every hour/week figure (37 h, 40 h, slack 3 h / 9 h, weeks 4/6/8/9 for milestones) appears in a printed line; milestone weeks are the max printed "earliest retention check week" of the covered nodes (M1: T3 week 4; M2: T5 week 6; M3: T6 week 8). "4 probe questions" recounts correctly (P1-P4). Node hours are the learner's (FACT).
B17: "4 correct no-hint attempts", "1 correct and 2 wrong", "0 logged attempts" are printed fields; "OVERDUE", "2026-12-24" printed; review outcomes on 12-10/12-15 and latest attempt 2026-12-15 read directly from the input JSON (no arithmetic). 2/2/1 h split labelled an allocation with the exact rule-2 wording; plan run confirms FIT.

## MAJOR
None.

## MINOR
B01
1. Milestone mastery criteria restate only 3 of the 4 conditions of the script's rule. l.78: "3 distinct correct no-hint items, at least 1 of kind apply or transfer, at least 1 correct item answered 7 or more days after the last teaching." The script RULE also requires "(4) the latest attempt is correct". A `mastery` run would still catch it, so no decision changes now.
2. Self-reference with no target. l.119: "Review dates come from `schedule` once lessons are taught and a log exists (DEFERRED, see below)." The DEFERRED list below (l.121-127) does not list review dates or `schedule`; it only covers outputs 4-8. Small G4 slip.
3. The fallback option is framed as a session-loss scenario but does not model lost sessions. l.58: "Fallback if you lose sessions: ... --include MUST,SHOULD" runs at the full 40 h capacity, so it shows a scope cut, not lost time. The figures are printed and correct; only the framing is loose. FIT is YES, so no option was required.

B17
1. Wrong description of what the schedule does. l.85: "Correct, no hint, keeps the schedule step." In the script (`step = min(step + 1, len(ladder)) if ok`), a correct review moves to the next step; it does not keep the current one. This is teaching about the tool, it changes no decision this week.
2. Count derived by hand from the quoted block. l.36: "4 MISSING lines above". The count is correct (l.20-23), but the script does not print it. Under a strict reading of rule 8 it is a derived count.
3. The joins row has no pass criterion set in advance. l.84: "Becomes evidence for `mastery`; status stays UNKNOWN until logged." The column header promises "Pass criterion (set now, before the retest)". The row repeats the logging instruction and gives no criterion.

## Hard-rule walk (summary)
| Rule | B01 | B17 |
|---|---|---|
| 1 prerequisites/probes/labels | OK: spreadsheet = FACT, T1-T8 UNKNOWN, 4 probes, deferral correct | OK: joins UNKNOWN, not failure |
| 2 numbers/sources | OK: learner hours, no resources named | OK: allocation wording exact |
| 3 script quoting | OK: all blocks whole, flags stated | OK: all blocks whole, new JSON in full, flags stated |
| 4 mastery evidence | OK except MINOR B01-1 (T7 marked know level, rule not applied) | OK: retaught date instructed; limits not loosened |
| 5 80/20 | OK: no inversion; cut of T7 and its cost stated | n/a |
| 6 interactive | n/a (probes withheld, not answered) | n/a |
| 7 correctness | OK | MINOR B17-1 |
| 8 self-description/counts/words | MINOR B01-2; no unsourced frequency words found | MINOR B17-2 |
| 9 learning science | no claims | ladder labelled heuristic (printed) |
| 10 privacy | OK: "do not share credentials or personal data" | OK |

## Rule gaps
1. Rule 1 says the Remediation Plan with a pending probe is "the NO EVIDENCE template". templates.md #10 says "With no errors logged: NOT TRIGGERED". B01 followed templates.md. The two sources should agree on one label.
2. Rule 8 does not say whether counting lines in the reply's own quoted script block ("4 MISSING lines") is hand arithmetic or a recount of a stated list.
3. No rule requires milestone criteria to restate all conditions of the printed RULE line, for example "latest attempt correct". Suggested fix: "state milestone mastery criteria by quoting the RULE line or naming all its conditions".
4. The skill never explains schedule step semantics (a correct review advances the step, a failed review resets it). Replies have to guess them.
5. With FIT YES, nothing requires an option run to model the scenario its label names, such as lost sessions.
