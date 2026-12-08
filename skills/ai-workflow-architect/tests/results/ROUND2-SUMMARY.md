# Behavioral round 2 - results (skill 03, run 8)

Method: B06-B11 re-run by fresh agents on the patched skill (commit 0a4449e: SKILL.md run-7 fixes + run-8 checker changes), expectations pre-registered in `../behavioral-tests.md` ("Round 2 amendments", committed before the runs). Three independent graders re-ran `workflow_check.py`, rebuilt graphs from the replies and recounted. Per-criterion tables: `round2/grades-a.md` (B06, B07), `grades-b.md` (B08, B09), `grades-c.md` (B10, B11). One run per scenario, no variance measured.

| Test | Round 1 | Round 2 | Failing criterion / defect | Corrective action (NOT yet re-tested) |
|---|---|---|---|---|
| B06 | FAIL (G2) | FAIL (G6) | preface "three conflicts and one security problem" vs body two + one; options B/C contradict the shared graph with no graph change shown | rule 11: stable labels, recheck counts, show per-option graph change |
| B07 | PASS | PASS | minor: compound questions, "not financial advice" not stated | none |
| B08 | FAIL (G2) | PASS | minor: section 8 not headed, fallback "disable itself" unverified | none |
| B09 | PASS | PASS | minor: R2 status "done (claimed)", "Rejected" not a defined label | none |
| B10 | FAIL (N2/G6) | FAIL (G6) | "see decision 5" should be decision 4; "see decision 4" should be 2; "per rule 7" wrong rule. All M/N pass, resume output reproduced, durations computed, "retry 1 of 2" correct | rule 11 (stable labels) |
| B11 | PASS | FAIL (M3/lease) | lease expiry 65 min = sum of timeouts, but each task has retries: 1 so worst case is 130 min before the only checkpoint; run-time cap of the scheduler only implicit | autonomous-execution.md s5 (lease sized to worst case incl. retries) and s8 (max run duration listed as UNKNOWN) |

Totals round 2: 3 PASS (B07, B08, B09), 3 FAIL (B06, B10, B11). The round-1 G2 failures (invented durations, plan/tier hedges) did not recur (B08 now PASS; B10 durations computed). The recurring defect class is hand-written cross-references/counts (G6), the same limitation recorded for skill 02. The unit tests (83/83) cover the script, not these prose slips.
Status: patches made after round 2 are NOT re-tested. No PASS is claimed for them.
