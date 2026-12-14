# Worked example (synthetic data; script output quoted from the repo's own test inputs)

Idea: a booking tool for independent home tutors. Files: `tests/inputs/b01_evidence.json`, `b01_unit.json`, `b01_scenarios.json` (all synthetic).

`python3 scripts/opp_calc.py evidence tests/inputs/b01_evidence.json` (lines omitted: the per-row lines, the other TOTAL lines and the NOTE lines):
```
TOTAL L2 behaviour that costs time or contact details (not money): 47
TOTAL L3 commitment of money or a priced written commitment: 0
NO WILLINGNESS-TO-PAY EVIDENCE: nobody has paid, deposited or signed a priced commitment (L3-L4 total 0). ...
```
Reading: the owner has interest (L2), no payment-grade evidence. Recommendation word: NOT ENOUGH EVIDENCE. Next test X1: a priced pre-order page with honest terms (what exists, delivery date, refund), success and kill thresholds set by the owner before traffic.

`python3 scripts/opp_calc.py gate --n 1200 --k 31 --success 0.03 --kill 0.01`:
```
OBSERVED 31/1200 = 2.58%  95% WILSON INTERVAL 1.83% to 3.64%
INCONCLUSIVE: the interval includes values on both sides of at least one threshold; a decision needs more data or a rule fixed in advance for this case
```
Reading: neither success nor kill is shown; apply the in-between rule fixed beforehand (e.g. extend to the pre-set sample).

`python3 scripts/opp_calc.py unit tests/inputs/b01_unit.json` (excerpt): contribution per customer-period 15.01, LTV 187.65 under a constant 8% churn that is the owner's ASSUMPTION (no paying customers yet, so churn is not measured and this LTV is not evidence), payback 2.33 periods. These are arithmetic on the owner's inputs, not a forecast. `scenarios` shows no scenario covers build and fixed cost within 12 periods at those inputs.
