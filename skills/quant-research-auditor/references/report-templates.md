# Report templates (compact)

## Coverage table (Section 1)
| Area | Coverage (FULL/PARTIAL/NONE) | Why |
|---|---|---|
| Data quality | | |
| Bias (all catalog items assessed?) | | |
| Statistics (trade list available? n?) | | |
| Backtest & execution (code/rules/costs?) | | |
| OOS & robustness (clean holdout?) | | |

## Bias Register row
| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |

## Finding row
| ID (F-01) | Class | Severity | Status | Description | Evidence (file/row/line/value) | Corrective action | Verification of fix |
Class = Data problem | Methodology problem | Statistical problem | Implementation problem | Execution problem | Lack of evidence | Potential lack of edge.
Severity: Critical = invalidates the claim by itself; High = materially changes the conclusion; Medium = weakens confidence; Low = hygiene.

## Verdict block
**Verdict: <PASS|FAIL|INCONCLUSIVE>** (if the reported figures were not reproduced from the list: `Claim as reported: FAIL` / `Strategy: <verdict on recomputed list>`) - Decisive reason: ... - What would change it: ... - Scope of validity: tested conditions only. Not investment advice.

## Corrective action row
| Priority | Action | Finding(s) addressed | Proof it worked (check to rerun) |

## Evidence request list (INCONCLUSIVE)
Numbered; each item states what is needed, why, and which verdict dimension it unlocks.
