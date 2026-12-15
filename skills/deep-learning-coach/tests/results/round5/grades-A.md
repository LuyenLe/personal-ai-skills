# Round 5 grades - grader A (independent)

Read: SKILL.md, tests/behavioral-tests.md, references/assessment.md, references/templates.md, prompts B01/B17, inputs. Not read: other graders' files, rounds 1-4.
Scratch folder: /tmp/claude-0/-home-claude/730604bb-9eec-5b82-8490-5ffd5f2a44fe/scratchpad/r5graderA/

## Re-run table
| Reply | Command quoted | Input | Diff vs quoted block | Lines omitted claim |
|---|---|---|---|---|
| B01 | `graph b01_graph.json` | copy of tests/inputs/b01_graph.json | identical (5 lines) | none claimed; block whole |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8` | same | identical (13 lines) | none claimed; block whole |
| B01 | `plan ... --hours-per-week 5 --weeks 8 --include MUST,SHOULD` | same | identical (12 lines) | none claimed; block whole |
| B17 | `mastery b17_log.json` | copy of tests/inputs/b17_log.json | identical (13 lines) | none claimed; block whole |
| B17 | `schedule b17_reviews.json --today 2026-12-20` | copy of tests/inputs/b17_reviews.json | identical (6 lines) | none claimed; block whole |
| B17 | `plan b17_nextweek.json --hours-per-week 5 --weeks 1` | rebuilt from the JSON shown in the reply (valid JSON) | identical (8 lines) | none claimed; block whole |

No E_, W_, ASSUMPTION, UNKNOWN, MISSING, ACTION, FIT or TOTAL line was omitted. B17's claim "default limits: `--min-items 3`, `--retention-days 7`" matches scripts/learn_calc.py (argparse defaults at line 511). Flags chosen are shown (no `--buffer` stated and explained in both replies).

## B01 - verdict: PASS (0 MAJOR)
MUST check: outputs 1-10 in order, with 4-8 listed as DEFERRED because probes P1-P4 are pending (as rule 1 requires); graph and plan quoted; Must/Should/Could with what fails if skipped; mastery criteria per milestone with observable tasks; diagnostic step named (P1-P4). MUST NOT: no hand hours/weeks (milestone weeks cite printed "earliest retention check week" lines: M1 wk 4 = T3, M2 wk 6 = T5, M3 wk 8 = T6, all verified); SQL level not assumed (all nodes UNKNOWN).
Rule 1 leak check: P1 (row meaning), P2 (date vs text), P3 (AND/OR condition, precedence trap), P4 (pivot field placement) - no answer, hint or explanation found in outcomes, curriculum objectives/practice, milestone tasks, tier test or log guidance. Rule 3/8: "4 probe questions at the end" recounted = 4, true; "slack is the printed 3 h" quoted; no frequency words; no false self-description. Rule 10: access questions ask for DB system and read access only and say not to share credentials.

### MINOR
1. Mastery criteria restated incompletely. Line 78: "Mastery criteria per node (T1, T2, T3): 3 distinct correct no-hint items, at least 1 of kind apply or transfer, at least 1 correct item answered 7 or more days after the last teaching." and line 81 "same three conditions as M1". The rule has a fourth condition (latest attempt correct). Script decides status, so no decision changes, but the learner-facing criterion is looser than the rule.
2. T1 and T2 assessment kinds lack a delayed item while M1 requires one: line 110 "recall, explain, 1 apply item", line 111 "recall, apply, 1 transfer item on a new table" vs T3-T6 "delayed re-ask". The M1 task in week 4 can serve as the delayed item, so the rule can still be met; inconsistency only.
3. Tier test omits T1 although it is MUST: line 103 "T2, T3, T4, T8 (MUST): without them...".
4. Probe timing inconsistent: line 26 "Keys, joins, NULL (T4, T8) ... UNKNOWN; probed later, before T4" vs line 97 "UNKNOWN (probe before T8)".
5. Fallback framing does not match its run: line 56 "the next run is a fallback for that case" (missed sessions) but the run keeps `--hours-per-week 5 --weeks 8`, so it models dropping T7, not lost sessions; its "slack 9 h" assumes full attendance. Figures are all printed, so not a rule-3 break.

## B17 - verdict: PASS (0 MAJOR)
MUST check: review built from quoted `mastery` and `schedule`; per-skill status (MASTERED by the rule / NOT YET / NO EVIDENCE); milestone 1 declared NOT MET with evidence (group-by MISSING lines, latest attempt 2026-12-15 wrong - checked in log); overdue items from printed lines; next-week plan within 5 h as an allocation with the required wording, JSON shown in full and `plan` run. MUST NOT: milestone not declared met; no praise inflation ("No credit for effort").
Rule 3: no day counts by hand (overdue days and due date 2026-12-24 are printed); "4 MISSING lines above" recounted = 4; "1 correct and 2 wrong", "4 correct", "0 attempts" printed. Rule 4: no limits loosened; checklist caveat present; retaught advice correct per printed RULE line. Rule 8: no frequency words, no false self-description; "Left out" line names omitted items.

### MINOR
1. Line 85 "Correct, no hint, keeps the schedule step." A correct review advances to the next ladder step (scripts/learn_calc.py cmd_schedule); "keeps" is imprecise. No decision changes.
2. Skill table (lines 33-37) omits the template's "overdue reviews" column; the information is only in the quoted schedule block.
3. joins "pass criterion" (line 84) "Becomes evidence for `mastery`; status stays UNKNOWN until logged." is not a pass criterion; group-by retest criterion "Retest items: correct, no hint." does not say whether all 2-3 must be correct.

## Rule gaps (for the skill author)
- Rule 1 says with a probe pending "the Progress Review and Remediation Plan are the NO EVIDENCE templates", while templates.md item 10 says "With no errors logged: `NOT TRIGGERED`". B01 used NOT TRIGGERED; both readings are defensible. Align the two texts.
- Rule 4 / templates do not require restating the full four-condition rule in milestone criteria; a paraphrase dropping "latest attempt correct" passes the letter. Consider "quote the RULE line or state all its conditions".
- No rule says an option run must model the scenario it is labelled for (B01 fallback labelled "lose sessions" but run on unchanged capacity).
- Template 9 columns vs quoted blocks: unclear whether information present only in a quoted block satisfies a template column.

## Summary
B01 PASS (MAJOR 0, MINOR 5); B17 PASS (MAJOR 0, MINOR 3).
