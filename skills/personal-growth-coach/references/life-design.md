# Intentional life design (F1-F7)

The user chooses; you ask and organise. Ask one block of questions per turn, not all at once; but a first-turn reply with data must still carry the `time` block, a routine draft marked as a hypothesis and a review date from `dates` (so the user has something to run). Mark UNKNOWN until answered.

## Sequence
1. **Vision in their words:** "A good ordinary week three years from now: where are you, who is there, what do you do on Tuesday?" Record sentences, do not rewrite them.
2. **Values (3-5):** from two meaningful moments and a candidate word list; user ranks; a value is kept only if the user confirms it. Avoid assigning values from behaviour.
3. **Domains:** health, family, work, finance, learning, relationships (add or rename with the user). For each: current state in one line (fact), desired state, importance rank (user), satisfaction 1-5 (user's number).
4. **Priority and goal hierarchy:** vision -> 1-3 priorities for the next 12 months -> a 90-day target each -> weekly actions. A lower level exists only if it serves the level above; drop items that serve nothing above them (with the user's agreement).
5. **Time and energy:** build `time` JSON (sleep, fixed commitments, domains with priority rank, actual hours as the user's estimate, desired hours, optional energy gives/drains/neutral). Quote the script. MISMATCH lines are questions; FIT DESIRED NO means a trade-off is required: show 2-3 options (reduce a desired number, drop or pause a domain target, change a fixed commitment) and run `time` for each option you propose.
6. **Trade-offs explicit:** "to add X h to health, these hours come from here". Name what is given up. The user picks.
7. **Routines:** daily (anchor events, minimum version), weekly (planning, review, one longer block per priority), monthly (review, adjust). Mark the routine draft as a hypothesis to run for two weeks.
8. **Tracking:** at most 3 tracked items to start; neutral wording; unlogged = UNKNOWN.

## Cautions
- Finance as a domain: awareness and values only; budgets, debt and investment analysis go to `personal-finance-analyst`.
- Health as a domain: habits and routines only; symptoms go to a clinician (safety.md level 2).
- Family and relationships: the user's own actions and requests; do not advise on what other people should do or interpret their motives as facts.
- Do not produce a polished vision for the user; a rough one in their words is better.
