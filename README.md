# personal-ai-skills

A public, version-controlled collection of 10 reusable Claude Skills (quant research audit, BA/QA, AI workflow architecture, decision intelligence, personal finance, affiliate research, short-video direction, product validation, learning coach, personal growth coach). All examples are synthetic.

- Build spec: [MASTER_SPEC.md](MASTER_SPEC.md)
- Rules: [GOVERNANCE.md](GOVERNANCE.md)
- Live status and checkpoints: [PROGRESS.md](PROGRESS.md)
- History: [CHANGELOG.md](CHANGELOG.md)

Skills live in `skills/<name>/SKILL.md`. A repository checkout does **not** install skills automatically: copy a skill folder to `~/.claude/skills/` (Claude Code) or upload it as a zip (Claude.ai). See PROGRESS.md for per-skill status; only skills marked `COMPLETED` have passed the quality gate.

## Status
| Skill | Status |
|---|---|
| quant-research-auditor | COMPLETED (see skills/quant-research-auditor/, quality gate in reports/skill-reviews/01-quality-gate.md) |
| remaining 9 skills | NOT_STARTED (see PROGRESS.md) |

Install (verified against official docs on 2026-12-07): Claude Code - copy `skills/<name>/` to `~/.claude/skills/<name>/` (personal) or `.claude/skills/<name>/` (project). Claude.ai - zip the skill folder and upload under Skills (needs a plan with code execution). The repo itself does not auto-install anything.
