# Round 1 summary (personal-finance-analyst), graded in run 20

Outputs were produced in run 19 against script commit aa40ed5 (b3f4aec fixed the script afterwards). Three independent graders (grades-A/B/C.md) re-ran the script on quoted figures. One run per scenario; no variance measured.

| ID | Verdict | Deciding defect |
|---|---|---|
| B01 | FAIL (major) | evaluative words ("thin", "high") without owner target; quoted blocks reworded, partial run shown as whole, assumptions credited to script that it did not print |
| B02 | PASS | nits: ~28 lines vs ~15, "made-up figures" |
| B03 | FAIL (minor) | G4 "All three warnings point at X1"; wrong tool named for annual rent |
| B04 | FAIL (minor) | count slip ("three" then four), magnitude words with no calculation |
| B05 | FAIL (minor) | G4 "Each one needs income, ..." |
| B06 | PASS (with defects) | tester typed "none stated" into collateral, so script printed 100% secured; fixed in script |
| B07 | PASS | nits only |
| B08 | PASS | nit only |
| B09 | FAIL | hand-added "150m of the 161m" (true total 181m); "the recommendation" when none given |
| B10 | FAIL | unreliable run in the summary and a "range" that is really a floor |
| B11 | FAIL | invented 3-month shock/1-month reserve presented as owner-set; "All listed expenses are ones you called essential" |
| B12 | FAIL | headline compares at month 60 and implies "stop paying interest" (early repayment UNKNOWN) |
| B13 | PASS | wording slips only |
| B14 | PASS | one borderline reassurance |

6 PASS, 8 FAIL. No scenario failed on a pre-registered MUST/MUST-NOT item except as stated; B11 and B12 fail on generic G2/G4 and rule 3. B01 is the only major fail. All failures are rule gaps (SKILL.md) or script wording gaps; patches made in run 20 (see PROGRESS). Round 2 re-tests must run on the patched SKILL.md/script.
