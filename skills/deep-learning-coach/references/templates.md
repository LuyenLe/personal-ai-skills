# Output templates (full programme, 10 outputs in order)

Keep each output as short as the learner's situation allows. Ids: outcomes O1.., nodes (graph ids), milestones M1.., quiz items Q1.., exercises X1.., rubric criteria C1...

1. **Learning Roadmap** - goal as outcomes (O-ids) | learner facts (level evidence, hours/week, weeks, resources; FACT/INFERENCE/UNKNOWN) | `graph` and `plan` blocks quoted | milestones M1.. with dates from the plan weeks | what is cut and its cost | open questions.
2. **Competency Map** - table: outcome | skill (node id) | tier | target level | prerequisites | status (FACT/INFERENCE/UNKNOWN).
3. **Curriculum** - ordered nodes from `graph` ORDER: id | objective ("can ...") | tier | hours (source) | practice | assessment (kinds of items: must include apply or transfer for any node meant to reach mastery) | milestone. Each milestone M1.. lists its own mastery criteria (items, kinds, delay), not only the first.
4. **Lesson Plan** - for the next lesson only unless asked: objective, prerequisites check (probe), explanation path (problem > idea > traced example > rule > wrong version > retrieval question), practice at progressive difficulty, exit check, review dates.
5. **Visual Study Guide** - `/visualstudyguide` format (commands.md).
6. **Quiz** - 5-8 items with id, kind (recall/apply/transfer), difficulty, expected answer in the Answer Key section, not inline; delivered one at a time in interactive use.
7. **Practice Exercises** - `/practice` format; synthetic context given in full.
8. **Answer Key and Rubric** - in a full-programme document: a separate section marked "open after attempting". In an interactive `/practice` or `/quizme` flow the key is NOT sent until the learner has attempted or asks: expected answers with the reasoning, wrong answers a learner might give, each with the misconception tag it reveals; rubric table id | criterion | max | weight (weights sum to 100) | what each score level looks like.
9. **Learning Progress Review** - from `mastery`/`schedule` quotes: skill | status | MISSING | overdue reviews | milestone status (evidence). With no log: `NO EVIDENCE` and the log format to start keeping.
10. **Remediation Plan** - top misconception (tally quoted) | likely cause | re-teach step with contrasting case | retest items (new) and pass criterion set before retesting | review dates (`schedule`) | owner's hours needed (`plan`). With no errors logged: `NOT TRIGGERED`.

Opening block (3-5 lines): established (FACT) / UNKNOWN that blocks the plan / the learner's next action.
