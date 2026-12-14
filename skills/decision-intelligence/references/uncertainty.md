# Decision under uncertainty (capabilities D1-D6)

## 1. Critical assumptions (D1)
Rank assumptions by "if false, would the preferred option change?" Only those are critical. For each: the assumption, how it could be checked, cost of checking, the observation that would break it. Assumptions that cannot change the choice do not deserve analysis time.

## 2. Reducible vs irreducible uncertainty (D2)
- **Reducible** (epistemic): a fact exists but is not known yet (will the supplier agree? what do customers do when asked to pay? is the regulation applicable?). Can be reduced by research, test, asking, waiting for a known event.
- **Irreducible** (aleatory/structural): inherent variability or unknowable in the decision window (market swings, others' future choices, weather). Handle with robustness: staged commitment, buffers, hedges, options, limits on downside, not with more study.
Label each unknown R or I; spend effort only on R unknowns that matter (D1).

## 3. Value of additional information (D3)
- **Ceiling first:** the most information could be worth is the expected improvement from knowing the scenario in advance (EVPI). With owner-supplied payoffs and probabilities, `decision_calc.py ev` prints it. If EVPI is below the cost of the test plus the cost of delay, do not test: decide now. If EVPI is higher, a test *may* be worth it; that depends on how accurate the test is (an imperfect test is worth less than EVPI), its cost and the delay. A large EVPI alone never justifies a test. EVPI is about the whole scenario; experiments usually test one assumption, so also ask whether the plausible results would change the choice. This tool does not value imperfect tests (no EVSI): say so.
- Without probabilities do not compute EV or EVPI; use the qualitative form: "would plausible findings change my choice? how often (owner's judgement)? how costly is being wrong in each direction? what does the test cost in money and time and does delay itself lose value?"
- The value of information is zero if no result could change the decision.

## 4. Low-cost experiments (D4)
Design the cheapest test that can **change the decision**. Write: hypothesis; the observation that would refute it; method (interview, landing page, pilot with a few customers, side-by-side trial, reference call, desk research, small reversible commitment, prototype); sample and its limits (small, self-selected samples support weak conclusions; say so); cost; time; decision rule fixed **before** the test ("if >= X of N do Y, else Z"; X chosen by the owner, with its reasoning, not backfilled). Prefer tests of the riskiest assumption first. Note ethical/contractual limits. Never claim a result before the test exists.

## 5. Decision triggers (D5)
A trigger is a pre-committed rule: "if <observable condition> by <date> then <action>". Good triggers are observable, dated, owned, and tied to an assumption in s1. Types: **go** (evidence reached), **no-go/stop**, **escalate/revisit** (assumption broke), **deadline** (decide with what is known).

## 6. Wait or act (D6)
Waiting is valuable when: the decision is a one-way door; the uncertainty is reducible and a trigger event or cheap test will arrive soon; delay is cheap; keeping options open has value. Delay is costly when: an option expires or its price rises (state by how much, owner's units); the problem compounds (debt, damage, competitors); waiting will not reduce the uncertainty (irreducible); the team is stuck in analysis without new information. Output: decide now / run test X then decide by <date> / defer until trigger T, with the cost of delay and the value of waiting stated, or UNKNOWN. "More analysis" without a named question and date is not a plan.
