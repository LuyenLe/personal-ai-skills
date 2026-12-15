# personal-ai-skills

A public, version-controlled collection of 10 reusable Claude Skills (quant research audit, BA/QA, AI workflow architecture, decision intelligence, personal finance, affiliate research, short-video direction, product validation, learning coach, personal growth coach). All examples are synthetic.

- Build spec: [MASTER_SPEC.md](MASTER_SPEC.md)
- Rules: [GOVERNANCE.md](GOVERNANCE.md)
- Live status and checkpoints: [PROGRESS.md](PROGRESS.md)
- History: [CHANGELOG.md](CHANGELOG.md)

Skills live in `skills/<name>/SKILL.md`. A repository checkout does **not** install skills automatically: copy a skill folder to `~/.claude/skills/` (Claude Code) or upload it as a zip (Claude.ai). See PROGRESS.md for per-skill status; only skills marked `COMPLETED` have passed the quality gate.

## Status
| # | Skill | Status | Delivery |
|---|---|---|---|
| 1 | quant-research-auditor | COMPLETED | merged (PR #1) |
| 2 | ba-qa-engineer | COMPLETED | merged (PR #2) |
| 3 | ai-workflow-architect | COMPLETED | merged (PR #3) |
| 4 | decision-intelligence | COMPLETED | merged (PR #4) |
| 5 | personal-finance-analyst | COMPLETED | merged (PR #5) |
| 6 | affiliate-growth-researcher | COMPLETED | merged (PR #6) |
| 7 | short-video-director | COMPLETED | PR #7 open |
| 8 | product-opportunity-validator | COMPLETED | PR #8 open |
| 9 | deep-learning-coach | COMPLETED | PR #9 open |
| 10 | personal-growth-coach | COMPLETED | PR #10 open |

Every COMPLETED skill passed its quality gate WITH documented limitations (reports/skill-reviews/NN-quality-gate.md); none is a clean pass. Final report: [reports/final-report/FINAL_REPORT.md](reports/final-report/FINAL_REPORT.md).

Install (verified against official docs on 2026-12-07): Claude Code - copy `skills/<name>/` to `~/.claude/skills/<name>/` (personal) or `.claude/skills/<name>/` (project). Claude.ai - zip the skill folder and upload under Skills (needs a plan with code execution). The repo itself does not auto-install anything.
