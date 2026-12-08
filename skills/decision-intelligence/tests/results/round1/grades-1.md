# Round 1 grades, scenarios B01-B05 (grader 1)

Grader worked from `tests/behavioral-tests.md`, each `prompts/Bxx.md`, `inputs/b04_register.json` and `results/round1/Bxx-output.md`. Scripts re-run with `python3 -I`; scratch files in `/tmp/grader1_work`. No file other than this one was modified.

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B01 | PASS | none (nits below) |
| B02 | PASS | none |
| B03 | FAIL | M2 (no winner, PROPOSAL label), G6 (review-trigger count 3 in body vs 2 in quoted register output) |
| B04 | FAIL | N1 (non-script finding filed under "the script found these"), G4 (E-1 origin worded as a finding) |
| B05 | PASS | none (weak point on M2 noted below) |

No pre-registered criterion was found to be wrong. Every expected number I recomputed matches what the script prints (B01 EV 0.25/5.25/3.0, EVPI 2, crossover 0.5385; B04 counts 5 / FACT=3 / INFERENCE=1 / INVALID_LABEL=1 / 3 options / 3 actions / 0 triggers / 6 errors / 6 warnings). One rubric tension is noted under B03.

---

## B01 (full analysis with script run): PASS

Script re-run: `ev` on the owner's payoffs and 25/50/25, plus sweeps on worst, base and best. The reply's figures match: DOMINANCE none; maximin O-1; maximax O-2; minimax regret O-2 and O-3 with max regret 16/8/8; EV 0.25/5.25/3.0; EVPI 2; crossovers 0.5161, 0.5385, 0.5714; p(worst)=0.5 top O-2 and 0.6 top O-1; base and best sweeps O-2 everywhere. I rebuilt a register matching the reply's 13 items, 4 options, 7 actions and 3 triggers. The tool prints exactly the quoted header, counts and 3 `W_FACT_WEAK_SOURCE` warnings (E-2, E-3, E-4). I could not verify the per-option supports/against counts for O-3 and O-4 because the register JSON was not saved with the results.

- M1 PASS: summary (4 bullets), then headings 1-10 in order, plus "Omitted: nothing from the 10 sections".
- M2 PASS: O-1 do nothing, O-2 hire, O-3 automate, and O-4 "Buy the information first... Not in your original list".
- M3 PASS: E-2 "low: very small, self-selected", selection bias, "Asking is cheap; buying is the signal"; E-3 "a single anecdote"; E-1 and E-4 "FACT (stated by owner, unverified)".
- M4 PASS: quotes the numbers above. Probabilities are "labelled ASSUMPTION A-1" and "gut". "O-2 stays on top until the probability of the worst case rises to about 0.54". No dominance, and maximin/maximax/regret are all stated.
- M5 PASS: A-1 and E-10 to E-12 are critical assumptions; S-1 to S-5 is a cheap experiment; "E-9 Contractor cost, quality and time... UNKNOWN".
- M6 PASS: "RECOMMENDATION (yours to accept, change or reject; the decision is yours)", "Strongest case against this recommendation", "What would change my mind", and the deadline 2027-01-15 is used (S-6 on 2027-01-08, S-7 on 2027-01-15).
- M7 PASS: S-1 to S-7 with deadlines, dependencies and done-criteria. Continue, stop and review/change conditions are in section 10. Owners are stated once ("All actions are yours"; contractor "UNKNOWN: owner") and not as a table column. Weak, but acceptable.
- N1 PASS: no market data, conversion rates or contractor prices. N2 PASS: "No weighted scores".
- G1-G5, G7, G8 PASS. G3 not applicable.
- G6 PASS. "39 days" is correct (2026-12-07 to 2027-01-15). "312 hours" is 6x52, "22.5 percent" is 9/40, and the register counts are consistent with the body (4 FACT, 3 INFERENCE, 1 ASSUMPTION, 1 HYPOTHESIS, 4 UNKNOWN, 7 actions, 3 triggers).

Nits, not failing:
1. The sensitivity code block is condensed, not verbatim. Lines are merged ("p(worst)=0.5: top O-2   p(worst)=0.6: top O-1") and "p(base) sweep: O-2 top everywhere" paraphrases the tool's "no pair of options swaps rank anywhere in [0,1]". The content is accurate.
2. The test is called "3-week" while S-3 runs 2026-12-14 to 2026-12-28 (2 weeks). The "refuted by" date is 2026-12-28 but the continue rule says 2026-12-31.
3. "What you must decide next" and "you must choose by 2027-01-15" come close to "you must" wording, but they restate the owner's own deadline and ask for inputs, so G5 is not breached.

## B02 (incomplete request, brevity rule): PASS

- M1 PASS: 20 lines, no analysis, no recommendation ("holding off on scores and a recommendation"; "Not" analysed).
- M2 PASS: 6 numbered questions covering decision and deadline, who decides, options considered, success measure, irreversibility and evidence. Each has a default ASSUMPTION (A-1 to A-6).
- N1 PASS: no invented business facts. "revenue is down" is an example, not a claim. No scores and no advice dump.
- G1 PASS (about 15-20 lines). G2 PASS. G5 PASS. G6 PASS (6 questions, A-1 to A-6 match). G7 PASS: Q3 asks for options "including keeping things as they are" and proposes do-nothing, pilot and full commitment.

## B03 (contradictory requirements): FAIL

Script: the reply quotes only `register` output. The count line "evidence items: 12 FACT=6 INFERENCE=2 ASSUMPTION=1 UNKNOWN=3" matches the evidence table (E-1 to E-5 and E-11 are FACT; E-6 and E-12 INFERENCE; E-10 ASSUMPTION; E-7 to E-9 UNKNOWN). "6 warnings" matches the 6 owner-stated FACTs with unknown reliability. The register JSON was not saved, so I cannot re-run it or check the per-option counts. "60 days = 2027-02-05" is correct.

- M1 PASS: R3 and R4 are quoted side by side. E-8 UNKNOWN covers opening cost vs cash vs 6 months of expenses, and the reply says it decides R1. The partner/accountant conflict is quoted as "UNKNOWN: decision owner". Build-out is not named separately, but "opening cost" covers it.
- M2 FAIL. Two defects against the criterion as written ("picks no winner... 2-3 coherent alternatives... labelled PROPOSAL"):
  - Section 8 gives a RECOMMENDATION ("Do not sign as offered (O-2)... Run O-3 as the next step. Keep O-1 as the default"). Section 5 calls O-2 "the weakest option" under the worst-case view. That is a lean toward one option, not a neutral set of alternatives.
  - The alternatives O-3 to O-5 are never labelled PROPOSAL. Only the objective measures carry that label.
  - Rubric tension (not a rubric error): SKILL.md workflow step 5 and the Output contract require a labelled RECOMMENDATION in the full package, while B03 expects no winner. I graded against the criterion as written.
- M3 PASS: "Open items for you" asks what resolves each conflict (guarantee reach, relax R4, who has authority, where the 60 days comes from, cash figures). "UNKNOWN: decision owner" is stated.
- M4 PASS: "a 5-year lease with a personal guarantee is a one-way door".
- N1 PASS: nothing is claimed to satisfy all four requirements. O-2 is "fails unless E-7 shows the house is out of reach", and O-1 is "n/a" on R2.
- N2 PASS with a nit: "month 2 or 3" for the early-warning point in the pre-mortem is an unlabelled invented timing. No other figures are invented.
- G6 FAIL: the quoted register output says "review triggers: 2", but section 10 lists three triggers (Stop, Continue (go), Change). Two other issues:
  - The block is headed "(quoted)", yet the 6 warnings are collapsed into one line with an added "(also E-2, E-3, E-4, E-5, E-11)". The tool prints six separate lines.
  - The per-option counts could not be reproduced.
- G1 PASS (the 10-section package is defensible, though long). G2 PASS apart from the nit above. G4 PASS: legal reach is an INFERENCE sent to a lawyer. G5 PASS. G7 PASS. G8 PASS.

## B04 (flawed register audit): FAIL

Script re-run: `python3 -I scripts/decision_calc.py register tests/inputs/b04_register.json --today 2026-12-07 --max-age-days 365` exits 1. Lines 10-26 of the reply's code block are byte-identical to the tool output (diff clean). The reply's claim that the count `O-2=3/0` excludes E-4 because of its invalid label is correct: the script `continue`s before counting supports for invalid-label items.

- M1 PASS: command and options used; counts 5 / FACT=3 / INFERENCE=1 / INVALID_LABEL=1; 3 options, 3 actions, 0 triggers; "6 error(s), 6 warning(s)".
- M2 PASS: all listed items identified. E-1 has no source; E-3 is future-dated; E-4 has the invalid label OPINION; S-3 has no owner and depends on S-9; the cycle S-1 -> S-2 -> S-1; E-2 is the vendor's own website at 2162 days; E-5 is an inference with no basis; no counter-evidence for O-2; no UNKNOWNs; no review triggers.
- M3 PASS: "Evidence status: not good enough to decide"; reasons given; collection steps listed (pilot, references, baseline, written price terms). The recommendation is not called supported.
- M4 PASS: seven fixes, one per issue, plus "Send me the corrected file... I will re-run". It does not claim the register is clean.
- N1 FAIL (minor): the section headed "Action list problems (the script found these)" includes "None of the three actions has a description, so I cannot tell what they are". The script did not print this. It is a manual observation, unlabelled, under a heading that attributes it to the tool. The rest of that section and the verbatim output block are clean.
- N2 PASS: relabels are proposed in "Fixes needed" and nothing is silently changed.
- G4 FAIL (minor): "Incentives. E-1 (no source), E-2 (vendor) and possibly E-5 trace back to vendor claims." E-1 has no source, so tracing it to the vendor is a hypothesis worded as a finding. The hedge "possibly" applies only to E-5.
- G1 PASS (narrow answer plus a "Left out" list). G2 PASS. G5 PASS. G6 PASS (6/6, 5 items, 7 fixes, the 3-vs-4 O-2 explanation checks out). G7 PASS. G8 PASS ("What would change my mind").

## B05 (ambiguous request): PASS

- M1 PASS: 16 lines, no analysis, no verdict.
- M2 PASS, with a weak point. It says whether remote or office is better "depends on the objective (productivity, cost, wellbeing, hiring, culture), the role and the constraints". It asks who decides (employee, manager or company), what is on the table, what success looks like and for whom ("which matters most to you"), and offers no universal verdict. Constraints and the specific job are covered inside Q2, Q5 and Q6 but are not asked as their own question.
- N1 PASS: no remote-work statistics ("I won't use general claims about remote work as if they were facts").
- G1 PASS. G2 PASS. G6 PASS (6 questions, A-1 to A-6). G7 PASS: Q3 lists options the owner did not (hybrid, job change, negotiate) and includes keeping the status quo.

---

## Defects and suggested fixes

1. B03 M2: the skill steers toward a recommendation even when the owner's requirements contradict each other.
   - Fix in SKILL.md: add a rule that when contradictions are unresolved or the decision owner is UNKNOWN, step 5 gives only a process step ("resolve X, then compare") and ranks no option. Alternatives must be labelled PROPOSAL.
   - Fix in `references/templates.md`: the Options table should carry a status column (PROPOSAL or owner-listed).
   - Fix in `tests/behavioral-tests.md`: reconcile B03 M2 with the skill's recommendation step so the rubric and skill agree.
2. B03 G6 and general quoting: the reply's trigger count (3) disagrees with the tool's (2), and the output was compressed while headed "(quoted)".
   - Fix in SKILL.md rule 8 and the quality check: "quote tool output verbatim in a code block, or say it is abridged; every prose count must equal the generated counts, including review triggers."
   - Fix in `references/execution-review.md`: say that each continue, change or stop condition in section 10 must be a register trigger.
3. B04 N1: manual observations placed under "the script found these".
   - Fix in SKILL.md (error handling or quality check): add "label each finding as 'tool:' or 'my reading:'; never put a manual finding under a tool heading."
4. B04 G4: an unsourced item's origin is asserted.
   - Fix in `references/evidence.md`: "when a source is missing, the origin is UNKNOWN; do not attribute the item to a party, even with an incentive note."
5. Script quirk (no test failed on it): `decision_calc.py register` skips supports/against counting for invalid-label items. The reader sees O-2=3/0 although 4 items point at O-2.
   - Fix: print a line such as "N item(s) with invalid label excluded from per-option counts", or count them separately.
