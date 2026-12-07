# Example: data-quality problems come before any number

`results.csv` uses `Passed/Failed/Untested/Banana`; a duplicate `T2`; the tests file lists 6 tests but the results file has 4 rows; the vendor summary says "100% passed".

```
python3 scripts/release_metrics.py summary --results results.csv --tests tests.csv --criteria criteria.json
```
Correct reply order: (1) data-quality findings: 1 row with unrecognised status `Banana` (counted NOT_RUN, pass rate withheld = UNKNOWN), duplicate id T2 (last row wins), 2 listed tests have no result row (counted NOT_RUN); (2) what the vendor's "100%" would be under each reading, as a labelled contradiction, not a figure to trust; (3) criteria that depend on the broken inputs evaluate to UNKNOWN (never "met"); (4) recommendation: INSUFFICIENT EVIDENCE until the vocabulary is mapped and the missing rows are supplied, stating exactly which inputs are needed. Compare with NO-GO, which is used when the evidence is readable and violates a declared or proposed criterion.
