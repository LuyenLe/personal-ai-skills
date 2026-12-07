# Example: decision table exposes undefined outcomes

Spec sentence: "Closing a ticket requires a resolution comment; Critical tickets also need manager approval." Only the allowed outcomes are written down.

```
python3 scripts/testgen.py decision-table --conditions CommentPresent,Critical,ManagerApproved \
  --rule "T,F,*=close allowed" --rule "T,T,T=close allowed"
```
Tool result (computed): 8 combinations, **3 covered, 5 UNCOVERED, 0 conflict**. The uncovered rows are: no comment (any severity/approval: 4 rows) and comment + Critical + no approval (1 row).

How to report it: the spec implies "refused" for those rows but does not say what the user sees, whether the ticket stays Resolved, or whether an attempt is logged. List them as questions (`Q-nn`), write the expected result as `UNKNOWN (Q-nn)`, and mark the dependent test cases BLOCKED / ASSUMPTION-BASED. Do not claim the table is "fully defined by the spec"; say "3 of 8 combinations are specified".
