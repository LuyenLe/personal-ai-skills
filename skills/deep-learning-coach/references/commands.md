# Commands

## /8020 <topic or goal>
Output table: item | tier (Must/Should/Could) | why (what fails if skipped) | impact of skipping | can it be skipped safely? (yes/no + condition). Then: "cannot safely skip" list; what to do first; cut list with its cost. If a graph exists run `graph` (W_TIER_INVERSION) and `plan`. If the learner's goal or level is missing, ask 2-3 questions first. No percentage shares. Tier labels are INFERENCE from the stated goal.

## /walkmethrough <concept>
1. Ask nothing if level is stated; otherwise one level question and proceed with the stated assumption labelled. 2. Teach in 3-6 small steps: each step = one idea + why + a concrete trace. 3. One worked example traced with real numbers (verify it). 4. Stop with ONE check question (apply-level, not recall) and wait. 5. Offer the next step, not the whole topic. Avoid: variants, proofs, edge cases the learner did not ask for.

## /visualstudyguide <topic>
Text-based visual that survives plain Markdown: (a) concept map as an indented tree or arrow list with labelled relations ("A has many B", "B refers to A via key"); (b) one comparison table (term | meaning | example | common confusion); (c) one worked example linking the concepts; (d) "not covered" line. Statements that depend on the system (for example whether a database rejects a bad foreign-key insert) are hedged or scoped. Check each relation's direction and cardinality for accuracy. If a diagram tool is available and the learner wants an image, a Mermaid/SVG may be produced, but the text version stays the source.

## /quizme [topic]
Per reply: if the learner answered the previous question: (1) judge correct/partly/wrong against the expected answer (state the expected answer after judging), (2) explain why, (3) name the misconception if any (tag it for the log), (4) adapt: harder after two correct in a row, easier or contrast item after wrong, (5) ask exactly ONE next question and stop. The explanation in (2)-(3) uses a small concrete table or example on data different from the next question, and never states what the next question asks for. First question: a 1-line statement of topic and level assumed, then one question. Mix recall, apply, and later a delayed repeat on a new item. Keep a running log (item id, kind, correct, hint, tag) in the conversation; at session end offer `mastery`. Never ask two questions, never answer your own question, never reveal the next question's answer.

## /practice [topic]
3-5 exercises on a small synthetic context given in full (data, schema, scenario), increasing difficulty, each with: task, what to submit, success criteria. Rubric table visible: id | criterion | max | weight (sum 100) | what each score level looks like (`rubric` scores the attempt later). Do NOT include solutions; say "send your attempt and I will score it against the rubric" and keep the answer key ready for after the attempt. Time guidance only if the learner supplied their pace. After an attempt: score with `rubric`, give feedback per criterion, then the model solution, then the next exercise at an adjusted level.

## Without a command
Infer the closest command from the request, say which in one line, and follow it.
