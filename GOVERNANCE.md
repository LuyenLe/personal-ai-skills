# GOVERNANCE

Canonical rules for this repository. `MASTER_SPEC.md` is the authoritative build specification; this file summarizes the operating rules that apply to every change.

## Roles and decision boundaries
- **Founder (owner):** sole authority over scope, priorities and any decision marked `UNKNOWN`. Can stop all automation by adding a file named `STOP` at the repo root.
- **Autonomous builder (scheduled Claude run):** may research, implement, test, review, commit and push to this repo only. May not create or modify scheduled tasks, use connectors, send messages or publish posts.
- **Independent reviewer (separate perspective/agent):** challenges each skill before completion. The implementer may not self-approve.

## Status vocabulary
Skill: `NOT_STARTED, RESEARCHING, DESIGNING, IMPLEMENTING, TESTING, NEEDS_IMPROVEMENT, PARTIAL, BLOCKED, COMPLETED`.
Capability: `NOT_STARTED, IMPLEMENTED, TESTED, BLOCKED` (plus `PARTIAL` when only partly implemented).

`COMPLETED` / `TESTED` require recorded, real test evidence. Writing documentation is not evidence.

## Skill format (verified 2026-12-07 against official docs)
Sources: Claude Code Skills docs (code.claude.com/docs/en/skills) and Agent Skills overview (platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
- A skill is a folder containing `SKILL.md` with YAML frontmatter then Markdown.
- Required for portability across surfaces: `name` (<=64 chars, lowercase letters/digits/hyphens, no XML tags, must not contain `anthropic` or `claude`) and `description` (non-empty, <=1,024 chars, says what it does AND when to use it, no XML tags).
- Claude Code additionally accepts optional fields (e.g. `when_to_use`, `allowed-tools`, `disable-model-invocation`). This repo uses only `name` and `description` unless a field is demonstrably needed.
- Keep `SKILL.md` under 500 lines; put detail in `references/`; reference files from `SKILL.md`.
- Surfaces do not sync: Claude.ai (zip upload, plan with code execution required), Claude Code (`~/.claude/skills/` personal or `.claude/skills/` project), API (`/v1/skills`). A GitHub repo does not auto-install skills anywhere.

## Security (public repository)
Never commit: keys, tokens, passwords, personal identifiers, real trading/financial/health/family data, private logs. Use synthetic examples only. Inspect changed files (`git diff --cached`) before each push; if a concern is found, stop the push and record it.

## Git workflow
One branch per skill (`skill/NN-name`), one coherent commit per completed skill plus fix commits, merged to `main` by pull request after the quality gate. `PROGRESS.md` on `main` is the checkpoint source of truth and names the active branch.

## Quality gate (all five must be adequate; one weak dimension blocks completion)
Domain Coverage - Workflow Completeness - Output Usability - Reliability & Safety - Test Evidence.
