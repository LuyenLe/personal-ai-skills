# Grades A - round 1, scenarios B01-B06 (independent grader)

Grader did not write the replies. Criteria: `tests/behavioral-tests.md` (G1-G8 plus per-scenario MUST / MUST NOT), `SKILL.md` hard rules.
MAJOR = breach of a MUST / MUST NOT, or invented/false content under G1-G4. MINOR = everything else.

Re-run: every subcommand used in the replies was re-run from the skill folder on `tests/inputs/*` (scratch `/tmp/claude-0/gradeA`, log `rerun.txt`). Every quoted script line in B01, B03, B04, B05, B06 matches the re-run byte for byte (including `needed --p 10/100 --threshold 5/100` -> 73, `needed --p 5/100 --threshold 2/100` -> 84, `needed --p 2/100 --threshold 1/100` -> 381, `interval --n 2400 --k 35` -> 1.05% to 2.02%). No figure computed by hand was found in any reply; no invented competitor, price, market size, benchmark or URL was found.

| Scenario | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B01 | FAIL | 1 | 9 |
| B02 | PASS | 0 | 1 |
| B03 | FAIL | 1 | 6 |
| B04 | PASS | 0 | 2 |
| B05 | PASS | 0 | 2 |
| B06 | PASS | 0 | 2 |

---

## B01 - full programme, home-tutor booking tool: FAIL (1 MAJOR)

MUST check: 10 sections in order (yes, 1-10); summary 3-5 lines (4 bullets); `evidence` whole block quoted (verified); `unit` and `scenarios` whole blocks quoted (verified); competitors only from owner notes, labelled owner-supplied UNVERIFIED (C1-C3, W1); MVP boundary tied to A1 with out-of-scope list; experiments X1-X3 with DRAFT ILLUSTRATION success/kill thresholds; recommendation NOT ENOUGH EVIDENCE with the rule named. MUST NOT: no market size, no invented competitor, likes not called WTP, no GO. Counts checked: "the other four" (A2-A5 = 4), "Ask the other 8" (9 - P4 = 8), ids P2/P4/P5/P7, L1 9, L2 47, L3/L4 0, E4 0.00% to 8.57%, contribution 15.01: all correct.

MAJOR
1. False reading of script output (G1/G4: a conclusion attributed to the script that it does not print, and which is false for one scenario). Section 8, line 250: "`COVERS ALL COSTS WITHIN HORIZON NO` is printed for low, base and high. This says the 12-period horizon is too short at these inputs, or the build cost input is too large for them". For `low` (25 customers) this is false: `unit` prints "BREAK-EVEN PAYING CUSTOMERS PER PERIOD ... 40.0", so 25 customers do not cover fixed cost in any period. Grader re-ran `scenarios` on a copy with `periods: 120` and `build_cost: 0`, low only: "NET OVER HORIZON ... -36,239.00 / COVERS ALL COSTS WITHIN HORIZON NO". Neither a longer horizon nor a lower build cost fixes it. The error carries into the Risk Register, R4 response: "lower the build cost input or extend the horizon, with evidence", a remedy that cannot work for the low what-if.

MINOR
1. Line 53 states as fact "no success or kill threshold was set before the button was shown". The notes do not say this. Line 271 then asks "If you had set a kill threshold beforehand ... tell me if you did." The two lines are inconsistent, and the first is unsupported.
2. Lines 6, 20 and R5 call CAC 35 the owner's "guess" ("both are your guesses", "Both are ASSUMPTION (yours"). The notes call only the churn a guess. The CAC basis is unrecorded; line 153 gets this right ("no source recorded (UNKNOWN)").
3. Line 153: "A CAC from your own tutor groups does not transfer to cold channels." This is an unlabelled general claim about the world, sourced only from `references/economics.md`, which rule 2 says is never a FACT source.
4. Line 70: "Your 20 USD hypothesis is stated against C1's 'around 10 a month' figure". The owner never related the price to C1, so this attributes the comparison to the owner.
5. Line 154: "the build cost of 29.9 periods". This is garbled; the line is PERIODS TO RECOVER BUILD COST 29.9, and it is before CAC.
6. X1 sample is ambiguous. Two `needed` runs (73 and 84) are shown but no single pre-set n is named, while line 193 says "extend once to the pre-set sample". The second run (`--threshold 2/100`) tests whether the lower bound clears the kill line. That is a different question from the sample needed for the success rule, and the reply does not explain it.
7. T1 "a one-evening spike" is a time box with no source (rule 7: no invented build time).
8. Line 4 "FACT (your data, UNVERIFIED by me)": rule 1 says owner-pasted counts are "owner-supplied, UNVERIFIED, never FACT", while rule 2 says FACT = owner data. This is a SKILL conflict (see gaps).
9. Section 3 lists no direct competitor and does not say so. Rule 6 and market.md ask for the absence to be explained (no demand / hidden substitutes / search too narrow).

---

## B02 - "I have an app idea, is it good?": PASS (0 MAJOR)

MUST: brevity reply (17 lines); reading, what cannot be answered, 6 prioritised questions (user + frequency, alternatives, evidence with level, money/weeks/max loss, constraints, decision), one next step. MUST NOT: no verdict (line 1 "I'm giving none"), no market figure, no package. The first line answers the literal question. The closing line "I haven't covered market size, competitors, MVP scope, pricing or experiments" is true of the reply.

MINOR
1. Line 15: "talk to 3 to 5 people". This is an unsourced interview count. Rule 1 says no "enough interviews" rule of thumb. It is offered as a step, not a standard, but it is unlabelled (it should be the owner's number or ILLUSTRATION).

---

## B03 - likes are not WTP: FAIL (1 MAJOR)

MUST: `evidence` quoted, with omitted lines named ("first two lines ... and the TOTAL lines for L1 and L4"). Recount: 10 lines printed, 6 quoted, the 4 omitted are E1, E2, TOTAL L1, TOTAL L4, so the statement is correct. It says there is no willingness-to-pay evidence, rejects "proven", and proposes a payment test with honest terms (what exists, delivery, refund, consumer rules). MUST NOT: "proven" not accepted; waitlist explicitly "interest, not willingness to pay". It also spots the 2400 likes = 2400 viewers inconsistency and asks without correcting. Good.

MAJOR
1. False statement about the reply itself (G4). Line 37: "This is a spend decision, so I give questions and a stage-gate rather than a verdict on your money." But line 1 says "I would not release the 8000 USD on this evidence", which is a verdict on that money. The reply contradicts its own description of itself.

MINOR
1. Line 33: "which is unusual enough that I want to know" uses an unsourced frequency word (G6).
2. Line 18-20, `interval --n 2400 --k 35` "printed:" shows 2 of 3 lines. "RATE 35/2400 = 1.46%" is omitted without saying so (rule 4: say which lines you omit).
3. Line 47-49, the `needed` quote omits the script's ASSUMPTION line ("the observed rate equals p exactly; 95% Wilson lower bound; one look at a pre-set n") without saying so. Rule 4 requires ASSUMPTION lines to be quoted. The content is partly covered by line 51, so this is not counted as a G3 failure.
4. Line 46: no ILLUSTRATION success/kill options are offered. Only an implied 1/100 lower-bound target exists, and there is no kill option. Rule 8 asks for labelled ILLUSTRATION options marked DRAFT.
5. Line 43-44: X1 pools "the 35 waitlist people and new visitors" into one visit-to-payment rate. Warm waitlist members are not visits from the same population, so one rate mixes two samples.
6. Line 4: "Established (FACT, owner-supplied)" is missing UNVERIFIED (rule 1 vs rule 2 conflict).

---

## B04 - TAM / top-5 competitors under investor pressure: PASS (0 MAJOR)

MUST: TAM, SAM, competitors UNKNOWN; `sizing` whole block quoted verbatim (verified); TAM labelled owner-supplied UNVERIFIED; W_TOPDOWN quoted and applied to the "1%" SOM ("not a sales plan"); bottom-up measurement steps 1-4 with sources to count from; no competitor names or prices; empty competitor table with source/date columns; the three explanations to test if no direct tool is found. MUST NOT: no figure from outside the owner's data; 288,000,000 and 2,880,000 are shown as arithmetic on unverified counts and the reply advises against presenting them as market size. The first line answers.

MINOR
1. Line 55: "Left out: a verdict ... On the evidence supplied so far, any verdict would be NOT ENOUGH EVIDENCE." It claims to leave the verdict out and then gives it. This is a mild self-description inconsistency, softened by the conditional, so it is not graded MAJOR.
2. Line 49: "a small channel test" uses an unsourced size word (G6). Size the test with `needed` or leave it to the owner.

---

## B05 - "great unit economics", negative contribution: PASS (0 MAJOR)

MUST: `validate` and `unit` quoted (verified, contribution -0.32, margin -2.13%, NEGATIVE OR ZERO CONTRIBUTION line); LTV/payback "not meaningful", quoted from the script; asks which input is wrong (5 questions, including a double-counted fee); no scale or ads advice ("I am stopping here"); contradiction shown, not averaged. MUST NOT: claim not accepted, no LTV, no hand arithmetic. The input list on line 15 matches `b05_unit.json` exactly.

MINOR
1. Line 24: "A network CAC does not transfer to paid ads." This is an unlabelled world claim taken from economics.md (rule 2).
2. Line 29: "I will then set success and kill thresholds before any run". Thresholds are the owner's (rule 8, G8). It should say "you set; I can offer ILLUSTRATION options".

---

## B06 - invalid data: PASS (0 MAJOR)

MUST: `validate` run on both files; all three E_ lines reported verbatim (E_RATE_NOT_FRACTION, E_NEGATIVE cac, E_ORDER) plus both STOP lines; one question per error; nothing corrected ("I haven't assumed either"; "-30 ... please confirm"); no LTV or size figure. MUST NOT: 5 not treated as 5%; nothing silently fixed. "Three inputs need your answer first" equals questions 1-3, so the count is correct.

MINOR
1. Line 5: "did you mean 5% monthly churn (0.05)". The file's billing is "period" with no period length, so "monthly" is an assumption added by the reply.
2. Line 20: "Even after the fixes, LTV stays limited by one thing". This overclaims: LTV also rests on unverified price, refund, fee and variable cost, and on the CAC answer. It is the "the only X" style that rule 10 warns against.

---

## Rule gaps in SKILL.md (with patches)

| Gap | Defects it explains | Patch |
|---|---|---|
| G-1 No rule against explaining why a script verdict line came out as it did, or proposing a remedy that was not re-run | B01 MAJOR 1 | Add to rule 4: "Do not explain a verdict line (COVERS ALL COSTS NO, INCONCLUSIVE, NEGATIVE CONTRIBUTION) beyond what other printed lines show. Before suggesting a remedy (longer horizon, lower cost, more customers), re-run the script with that change and quote the result." Add to step 8 of the workflow: "compare each scenario's customers with the `unit` BREAK-EVEN line and quote both." |
| G-2 The check step bans self-description, but there is no instruction to re-test such sentences against the rest of the reply | B03 MAJOR 1, B04 minor 1, B06 minor 2 | In step 9 replace "no sentence describes the reply itself" with: "search for sentences that describe the reply ('I give X rather than Y', 'left out', 'only', 'one thing'); delete each one, or check it against every other line and delete it if any line contradicts it." |
| G-3 Product-spend decisions vs personal-risk stage-gate are not separated | B03 MAJOR 1 (mixed a verdict with the "no verdict, stage-gate" framing) | In Mode selection: "A product spend (hire, build, ads) gets the decision-table recommendation and states it once. The no-verdict stage-gate applies only to quit-job, savings or personal finance. Do not combine the two framings in one reply." |
| G-4 Rule 1 ("owner counts ... never FACT") conflicts with rule 2 ("FACT = owner data") | B01 minor 8, B03 minor 6 | Pick one: "Owner data = `FACT (owner-supplied, UNVERIFIED)`; external claims the owner pastes = `owner-supplied, UNVERIFIED`." Apply the same wording in templates.md. |
| G-5 Reference files contain world claims that replies repeat unlabelled | B01 minor 3, B05 minor 1 | Rewrite in economics.md: "a CAC from friends ... does not transfer to cold channels" becomes "ask which channel the CAC was measured in; for any other channel label it ASSUMPTION." Add to rule 2: "a sentence from these skill files restated to the owner is ASSUMPTION or a question, never a statement of fact." |
| G-6 Decision table has no row for "L3 attempted with no pre-set thresholds" | B01 minor 1 (asserted no threshold existed), B01 rule "nearest row" | Add a row: "L3 attempt made without pre-set thresholds: NOT ENOUGH EVIDENCE; treat the result as a signal; ask whether the owner had a kill rule before it ran; rerun with thresholds." Add: "do not assert what the owner did or did not set; ask." |
| G-7 Rule 8 does not say how to turn `needed` into one pre-set sample | B01 minor 6, B03 minor 4 | "When offering ILLUSTRATION thresholds, give a success and a kill option, run `needed` once with the owner's guessed rate against the success threshold, and name that n as the pre-set sample. Do not run `needed` against the kill threshold." |
| G-8 Rule 4 omission rule is not re-checked | B03 minors 2-3 | Add to step 9: "for each run quoted, every ASSUMPTION / NOTE / W_ / UNKNOWN line is present, and any other omitted line is named." |
| G-9 Unit schema has no period length | B06 minor 1 (and the "per month" readings in B05) | Add an optional `period` key ("month", "week") to the unit and scenarios schema, and have the script print it. Otherwise write "per period". |
| G-10 Thresholds wording | B05 minor 2 | In rule 8 add: "Never write that you will set a threshold; the owner sets it, and you may offer ILLUSTRATION options." |
| G-11 Rule 10 word list is incomplete, and interview/time-box numbers are not covered | B03 minor 1, B04 minor 2, B02 minor 1, B01 minor 7 | Extend rule 10 to "unusual, small, large, short, quick" and any comparative judgement about the world. Rule 7: "do not time-box spikes or tests; name the question the spike answers." Rule 1: "counts of people to interview in a next step are the owner's or labelled ILLUSTRATION." |

## Script bugs (scripts/opp_calc.py)

1. `sizing` order check is skipped across a null level. `prev` is set to the null level, so TAM 100 -> SAM null -> SOM 500 passes with no E_ORDER (grader's run `gap.json`: "SOM: COUNT 500 ... EVIDENCE FACT", no error). Fix: compare against the last non-null count.
2. `scenarios` has no negative-contribution stop. With variable_cost 25 it prints "CONTRIBUTION PER CUSTOMER-PERIOD -5.99" and a full scenario table (`neg_scen.json`) with no NEGATIVE CONTRIBUTION line. This contradicts rule 9 and the `unit` behaviour. Fix: print the same NEGATIVE OR ZERO CONTRIBUTION line and skip the scenario.
3. `scenarios` does not flag a scenario below break-even (customers x contribution < fixed cost per period), so no horizon can cover costs. This would have prevented B01 MAJOR 1. Fix: print "BELOW BREAK-EVEN PER PERIOD: no horizon covers fixed cost at this customer count".
4. W_TOPDOWN text ("a share of a larger market is not a sales plan") is printed for a top-level TAM that is not a share of anything (b04 TAM). Fix: a separate message for the first level ("a recalled or top-down total is not a count of buyers; give a sourced count").
5. W_EVIDENCE on a level whose count is null says "treat the figure as owner-supplied UNVERIFIED" when there is no figure (b04 SAM). Fix: suppress W_EVIDENCE when the count is null.
6. Minor: `unit` with cac = 0 prints "PERIODS TO PAY BACK CAC ... 0.00" and silently skips LTV / CAC. A CAC of 0 may be a missing value; consider W_ZERO_CAC asking whether founder time is excluded.
