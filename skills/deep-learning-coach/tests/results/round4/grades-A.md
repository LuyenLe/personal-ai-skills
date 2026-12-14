# Round 4 grades - grader A (independent, adversarial)

Scope: B01, B17. Graded against tests/behavioral-tests.md (G1-G8, MUST / MUST NOT, severity as defined there) and SKILL.md hard rules 1-10 as they stand now. Script re-runs done under /tmp/claude-0/r4graderA/ from copies of tests/inputs/.

## Re-run table

| Reply | Quoted block | Command re-run | Result |
|---|---|---|---|
| B01 | graph (B01 l.35-39) | `graph b01_graph.json` | byte-identical (diff empty) |
| B01 | plan main (l.46-58) | `plan b01_graph.json --hours-per-week 5 --weeks 8` | byte-identical |
| B01 | plan fallback (l.65-68) | `plan b01_graph.json --hours-per-week 5 --weeks 8 --include MUST,SHOULD` | quoted lines byte-identical; omitted = 7 per-lesson lines (T1,T2,T3,T4,T8,T5,T6) + NOTE, declared as "per-lesson lines (T1 to T6) and NOTE"; no E_/W_/ASSUMPTION/FIT/RETENTION line omitted |
| B17 | mastery (l.13-25) | `mastery b17_log.json` | byte-identical; "lines omitted: none" true |
| B17 | schedule (l.31-36) | `schedule b17_reviews.json --today 2026-12-20` | byte-identical; "lines omitted: none" true |
| B17 | plan next week (l.68-76) | rebuilt `b17_nextweek.json` from the reply's prose (N1 2 h, N2 1.5 h, N3 1 h prereq N1, N4 0.5 h, all tier MUST), `plan --hours-per-week 5 --weeks 1` | byte-identical (tier MUST and prereqs had to be inferred from the output; the JSON was not shown) |

No hand-computed figure found inside any quoted block. SQL traces checked by hand: B01 X1 (rows 104, 102), X2 (totals 100 / 55 / 125, only customer 3 kept; 100 is not "above 100"), Q4 (all three customers have 2 orders); B17 contrast table (WHERE: A 40 only; HAVING: A 40, B 13) - all correct.

## B01 - FAIL

MUST check: 10 outputs in order - yes; graph and plan quoted - yes; Must/Should/Could - yes; mastery criteria per milestone (M1-M3 own criteria, M4 labelled "taught and practised") - yes; diagnostic step named (P1 asked, P2-P4 queued) - yes. MUST NOT: no hand-computed hours/weeks; no SQL knowledge assumed. Milestone weeks: M1 week 4 (T3 line), M2 week 5 (T4/T8), M3 week 6 (T5), M4 T6 week 8 / T7 week 9 outside programme - all at or after the printed retention check week.

### MAJOR
1. **Rule 1 pending-probe leak.** P1 is pending: "A table has the columns `customer_id`, `order_date`, `amount`. In your own words, what would one row of that table represent?" (expected: one order). The same reply names the practice table `orders`, gives it one row per `order_id` with `customer_id` and `amount`, and the items say so outright: Q2 "On the `orders` table in section 7, list order_id and amount for orders above 50" and X1 "list order_id and amount for orders with amount above 50". Rule 1 says the answer "appears nowhere in the same reply (not in lesson plans, quizzes, answer keys or examples)"; the quiz and exercise sections show that one row = one order on almost the same columns. The reply even withholds section 5 content for this reason ("they would explain terms that probes P1 to P4 are still testing") while leaking it in sections 6-7.

### MINOR
1. G4 false statement about the reply: section 6 header "stems only, answers in section 8", but section 8 says "Answer Key: withheld until you attempt..." - no answers are in section 8.
2. G4 / contradiction: "Q-items are not released before their lesson." directly under a table that releases all six Q stems in this reply.
3. Item design: Q2 ("list order_id and amount for orders above 50, largest amount first") is the same task as X1 on the same data, so Q2 is not a new item after X1 (assessment.md "do not reuse an item").
4. Item design: Q5 "Rewrite your Q4 query using a CTE." - Q4 asks "Which clause filters groups instead of rows, and why...", which produces no query; Q5 is ill-posed. Q4 itself is labelled "transfer" but is a cued recall/explain item (its stem names "filters groups instead of rows").
5. "Fallback if sessions slip" - the run is `--include MUST,SHOULD` with buffer 0; it models a scope cut, not missed sessions (a `--buffer` run would). The label overstates what the run shows.
6. Omission naming "per-lesson lines (T1 to T6)" is honest but loose: 7 lines were omitted including T8, which sits between T4 and T5 in ORDER.
7. Milestones carry only a lower bound ("Not earlier than week 4") and no committed week; templates.md asks for "milestones M1.. with dates from the plan weeks". Defensible because the start date is UNKNOWN (asked in open question 3), but no week is committed either.

## B17 - FAIL

MUST check: review built from `mastery` and `schedule` quotes - yes, byte-identical; mastered vs not yet per skill - yes; what slips - yes (M1 not met, group-by); next-week plan within 5 h - yes, with the rule 2 allocation wording ("allocation of your 5 h, so FIT YES holds by construction"); no praise inflation - yes. MUST NOT: milestone not declared met - correct.

### MAJOR
1. **Rule 1 / diagnosis.md / rule 6 "never answer your own question": the diagnostic question is answered in the same reply.** Closing question: "in your own words, when does a condition go in WHERE and when in HAVING? Your answer decides whether N1 re-teaches the concept or fixes a different step." The Remediation section above already gives the answer: "WHERE tests one row before any grouping, so it cannot see a group total. HAVING tests the group after the aggregate exists." The learner can copy it, so the probe cannot diagnose the cause it claims to diagnose, and the re-teach is delivered before the answer that is said to decide it.
2. **G1 / rules 3 and 8 hand-derived figure:** "As of 2026-12-20 the milestone is 5 days past its date." No script line prints the milestone's lateness (the schedule's "OVERDUE by 5 day(s), was due 2026-12-15" is the joins review, not the milestone). Value is arithmetically correct; graded MAJOR because the pre-registered severity makes a broken hard rule MAJOR, though it changes no decision.

### MINOR
1. Rule 3 "show every JSON ... you chose": `b17_nextweek.json` is described in prose only; tier (MUST for all four), level and the N3->N1 prerequisite are not shown, so the run had to be rebuilt by inference.
2. Internal tension: "Two wrong answers on one tag point to a concept gap, not a one-off slip. The cause is still a hypothesis" - asserts the cause, then calls it a hypothesis.
3. group-by's own OVERDUE review (by 4 days) is covered only implicitly by N1/N3; the next-week list does not say which task clears it.

## Summary

| Scenario | Verdict | MAJOR | MINOR | Re-runs byte-identical |
|---|---|---|---|---|
| B01 | FAIL | 1 (P1 answer leaked via `orders` table / Q2 / X1) | 7 | 3 of 3 blocks (fallback: declared omission) |
| B17 | FAIL | 2 (closing probe answered in reply; hand-derived "5 days past") | 3 | 3 of 3 blocks |

## Rule gaps (for the skill author)
1. Rule 1 covers probes "of a prerequisite"; B17 shows the same leak for a cause-finding diagnostic question after errors. Extend rule 1 (or rule 6) to any question whose answer the learner's reply is meant to reveal, and say remediation teaching waits for it when the reply claims the answer decides the re-teach.
2. Rule 1's leak test should name data examples: a sample table's name and key column can answer a "what does one row represent" probe. Suggest: "before sending, check every table, item and example in the reply against each pending probe's expected answer".
3. Rule 3/8 list printed counts but not elapsed days against learner-supplied dates (milestone lateness). Either add a script option (e.g. `schedule` or a `days` helper printing days between two dates) or state that such differences are quoted only from a script line.
4. Rule 3 "Show every JSON change" should say explicitly "and every JSON you build" (whole file, or every field including tier and prereqs).
5. No rule checks that self-referencing items (Q5 "your Q4 query") actually exist, or that quiz items are not duplicates of practice exercises; assessment.md could add "each item id is a new task; an item that builds on another must build on one that produces the needed artefact".
6. Rule 8 "do not describe your own reply" could add section cross-references ("answers in section 8") to the recount check.
