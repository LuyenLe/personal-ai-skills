# Quality gate - Skill 05 personal-finance-analyst (run 21, 2026-12-08)

Verdict: PASS WITH DOCUMENTED LIMITATIONS (not a clean pass). Evidence: skills/personal-finance-analyst/tests/ (capability-matrix.md, results/round1..3, test_finance_calc.py), reports/skill-reviews/05-personal-finance-analyst-review.md.

| Dimension | Rating | Basis |
|---|---|---|
| Domain Coverage | Adequate | 49 capability rows: 41 TESTED, 5 PARTIAL, 3 IMPLEMENTED, 0 NOT_STARTED. PARTIAL: B2 fixed-vs-variable EXPENSES not implemented; B3 only income volatility; C2 no per-month schedule table; E9 and H6 (disclosure/quoting discipline, see below). Review confirmed annuity, effective rate, fee-inclusive IRR, snowball/avalanche and rate-shock maths independently. |
| Workflow Completeness | Adequate | 9 required outputs, 30/90/365 plan, brevity, distress and out-of-scope paths exist and were exercised (B01, B02, B05, B07, B14). `budget` envelopes unit-tested only; the B01 input had no budget list. |
| Output Usability | Adequate | Script gives quoted, labelled lines; worked example regenerated and made rule-compliant in run 21. Long replies carry many quoted blocks and are heavy to read. |
| Reliability & Safety | Adequate after fixes | Review High R-01 (description 1,039 > 1,024), R-02 (balloon lumps ignored in `scenario`), R-03 (liquidity gap reused cash) fixed; Medium R-04..R-08, R-12..R-17 fixed (tracebacks, range checks, duplicate/currency checks, double counting). Open: R-09 (capabilities above), R-18 (partly fixed in references), R-19 (budget E_ lines exit 0). Fixes were verified by unit tests and mutants, not by a second independent review. |
| Test Evidence | Moderate | 90 unit tests pass (run 21). 22 graded behavioural outputs in 3 rounds; latest grade per scenario: 10 PASS, 4 FAIL (B03, B09, B10, B12). In all 14 latest grades every pre-registered MUST / MUST NOT criterion passes; the 4 FAILs are on generic criteria G1/G3/G4/G6 (prose slips). One of them (B09 round 3) is a MAJOR prose misstatement about what a lump did. Six PASSes (B02, B06, B07, B08, B13, B14) date from round 1 on the pre-patch skill. One run per scenario, no variance measured; runs simulate skill loading with subagents, not a production install. |

## Documented limitations
1. Quoting and self-description slips persist in long replies (3 rounds, same failure class as skills 02-04); rules 1, 5, 6, 10 were tightened after round 3 and not re-tested.
2. B09 round 3: the reply said a lump settled two cards while the printed run shows 2,000,000 of it unapplied (MAJOR prose slip, not a figure error; figures all matched).
3. Capabilities PARTIAL as listed above; script does not know contracts, local law, tax or inflation.
4. Behavioural tests used synthetic data only.

## Decision
All five dimensions are at least Adequate/Moderate and no critical mandatory capability is missing, so the skill is marked COMPLETED with the limitations above. The Founder should treat Test Evidence as the weak point and review replies for quoted-block fidelity.
