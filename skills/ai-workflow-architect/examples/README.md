# Examples (synthetic)

| File | What it shows |
|---|---|
| `clean_graph.json` | 6-task publish workflow: researcher -> implementer -> independent reviewer -> human approval -> irreversible publish -> independent post-publish check. |
| `clean_graph.check.txt`, `clean_graph.plan.txt` | Real output of `check` (0 errors, 0 warnings; every task has `done_when`, work tasks have `model`) and `plan` (lower bound: the human gate and two tasks have no `est_minutes`). |
| `broken_graph.json` | The B04 test graph with 8 deliberate defects (unknown dependency, cycle, concurrent writes, lock-order deadlock, self-approval, irreversible task without gate, non-idempotent retry, unverified writes). |
| `broken_graph.check.txt` | Real output of `check` on it (8 errors, 15 warnings, exit 1; the two aggregated warnings W_NO_DONE_WHEN and W_NO_MODEL list the 12 tasks that lack those fields). |

Re-run from the skill folder:
```
python3 scripts/workflow_check.py check examples/clean_graph.json
python3 scripts/workflow_check.py check examples/broken_graph.json
python3 scripts/workflow_check.py plan  examples/clean_graph.json
```
Worked behavioural replies produced by the skill (and their independent grades) are in `tests/results/`. All names and numbers here are synthetic.
