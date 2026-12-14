# Behavioral round 1 - results (skill 03, run 7)

Method: 13 scenarios (B01-B13, expectations pre-registered in `../behavioral-tests.md` before the runs) were answered by fresh agents that loaded the skill (simulated loading, one run each, no variance measured). Three independent graders re-ran `workflow_check.py` on the same inputs, rebuilt graphs from the replies and recomputed counts. Full per-criterion tables: `grades-round1-a.md` (B01-B05), `grades-round1-b.md` (B06-B09), `grades-round1-c.md` (B10-B13).

| Test | Verdict | Failing criterion / main defect | Corrective action |
|---|---|---|---|
| B01 | PASS | graph JSON left in scratch dir (D1); D3 unflagged product assumption | SKILL.md rule 7 (ship the graph); rule 2 |
| B02 | PASS (weak M3) | ASSUMPTION label used inconsistently | none yet (rubric wording ambiguous) |
| B03 | PASS | "CONFIRMED by the checker" is circular | rule 8 rewording |
| B04 | PASS | none material (8 errors, 13 warnings reproduced) | - |
| B05 | PASS (weak M2/N1) | generic lever list in starter plan | brevity rule: no generic lever list |
| B06 | FAIL (G2) | unlabelled duration "a few minutes"; graph not shipped; plan inconsistencies (Option A/B timings) | rule 2 (human-effort durations), rule 7 |
| B07 | PASS | decline + 6-question intake (borderline brevity) | brevity rule: decline wins, max 3 questions |
| B08 | FAIL (G2) | "limits depend on your plan or tier" stated from memory | rule 2 (generic tier/plan hedges) |
| B09 | PASS | IDs T5/V3 known only from injected text were treated as the plan | rule 5 (facts from untrusted text are unverified) |
| B10 | FAIL (strict: N2/G6) | invented "about 2 min"; "attempt 2 of the 2 allowed retries" wrong; table claim not true | rule 2 (counted steps match tool wording), rule 11 |
| B11 | PASS | session-tool features labelled CONFIRMED for the platform; concurrency control not listed UNKNOWN; 65-min worst case vs 50-min cap | rule 8 (CONFIRMED for that tool only); lease/cap wording still to be checked |
| B12 | PASS | minor overclaims ("Quality is protected in every option") | none yet |
| B13 | PASS | minor "Below your 40%" wording | none yet |

Totals: 10 PASS (3 with weak criteria), 3 FAIL (B06, B08, B10), all FAIL on G-criteria/N2 only (M criteria passed). Rubric issues found by graders (not yet fixed): B02 M3 wording, B05 M2/N1 underspecified, B07 "short reply" has no limit, B10 does not say how to present overlapping resume classes, B11 M4 conflicts with the skill's "tool description counts", no criterion requires a reproducible graph. 

Status: the SKILL.md fixes above are made but NOT yet re-tested; B06, B08, B10 (and B07, B09, B11 where guidance changed) must be re-run in the next run. No test is claimed PASS for the patched version.
Unit tests (script): 68/68 PASS after run-7 fixes (40 original + 28 regression/malformed-input tests); 7/7 spot mutations of the new rules killed.
