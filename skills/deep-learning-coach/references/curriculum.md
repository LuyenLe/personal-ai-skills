# Curriculum architecture

## From outcomes to nodes
1. Outcomes (observable, with a condition and a standard when the learner can state one).
2. Competency map: outcome -> skills -> sub-skills; each leaf is a node with: `id`, `title`, `tier` (MUST/SHOULD/COULD), `hours` (learner's figure or ESTIMATE with basis, else omit = UNKNOWN), `level` (know/understand/apply/master target), `prereqs` (ids).
3. Decompose until a node fits one or two sittings and can be assessed with 2-3 items.
4. Write the graph JSON (`{"goal": ..., "nodes": [{"id","title","tier","hours","level","prereqs":[]}]}`), run `graph`, then `plan --hours-per-week H --weeks W [--buffer B]`. A buffer is the learner's choice (missed sessions, review time); with none given the script assumes every hour is studied: say so.

## 80/20 triage
- **Must know:** removing it makes later outcomes impossible or produces wrong results silently. Foundations for the outcomes sit here regardless of interest.
- **Should know:** speeds up or improves work; the learner can proceed without it but will hit the limit (state which).
- **Could know:** enrichment, edge cases, tooling variants.
Test each node: "If the learner skips this, what fails and when?" Impact is written as that sentence, not as a percentage. The "20%" and "80%" are a heuristic split of effort, not a measured ratio: do not state shares.
`graph` W_TIER_INVERSION: a MUST node needing a COULD node means the COULD node is mis-tiered or the MUST node can be reshaped; decide and say which. `plan` W_PREREQ_EXCLUDED: excluding a tier that included nodes depend on leaves them unlearnable.

## Sequencing
Use the `graph` ORDER (one valid sequence). Prefer: early win (a small working result), prerequisites before dependents, interleave practice of earlier skills into later lessons, put hardest new material when the learner is fresh (ask about schedule). Milestone every 2-4 weeks or after a dependency layer: observable task + mastery criteria (distinct items, apply/transfer, delay). A milestone week must be at or after the RETENTION "earliest retention check week" printed by `plan` for the last lesson it covers (default delay 7 days; `--retention-days` sets it), otherwise the milestone can only be "taught and practised", not "mastered": say which.

## Lesson objective format
"After this lesson the learner can <verb> <object> <condition/standard>." Verbs: know = list, define; understand = explain, predict, compare; apply = solve, write, debug; master = design, critique, transfer. Avoid "understand X" with no observable.

## Time sanity
`plan` reports FIT YES/NO from the hours given. If NO: options are (a) cut tiers (check W_MUST_DOES_NOT_FIT first), (b) extend weeks, (c) raise hours/week, (d) lower target levels. Present each with a fresh `plan` run: one run per option, quoted, with the changed flags or JSON shown; an option with no run carries no number. Do not promise outcomes.
