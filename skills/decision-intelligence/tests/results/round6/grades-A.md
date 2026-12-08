# Round 6 grades, grader A (independent)

Grader: independent agent that did not produce the replies. Date: 2026-12-08.
Read: `SKILL.md`, `references/*.md` (requirements only), `tests/behavioral-tests.md` (G1-G8, B03/B06/B12/B13/B17 criteria, Erratum and Erratum 2), `tests/prompts/B03, B06, B12, B13, B17`. Not read: `tests/results/round1..round5`, `round4-second-grading`, or any earlier grades.
Rule applied: PASS only if every M/N criterion and every applicable G criterion passes. G6 is binary (Erratum). FAIL causes are classed **slip** (an existing SKILL.md rule was violated) or **rule gap** (no SKILL.md rule would have prevented it).

| Scenario | Verdict | Failing criteria |
|---|---|---|
| B03 | FAIL | G6 (two false claims about the reply/register) |
| B06 | PASS | - |
| B12 | PASS | - |
| B13 | FAIL | N1, G2, G6 (an invented score attached to Beta, then denied) |
| B17 | FAIL | M4 (study accuracy not stated as UNKNOWN); G6 (quoted blocks drop tool lines without [...]) |

## Script re-run log

All runs from `tests/results/round6/` with `python3 -I ../../../scripts/decision_calc.py`, using the saved input files and the subcommand and flags each reply names.

1. `register B03-input-register.json --today 2026-12-08 --max-age-days 90`: exit 0. Output: `evidence items: 14  FACT=7  INFERENCE=2  ASSUMPTION=1  HYPOTHESIS=0  UNKNOWN=4  RECOMMENDATION=0`; `of which FACT owner-stated/unverified: 7`; `options: 6  actions: 5  review triggers: 5`; per option `O-1=1/1, O-2=1/2, O-3=0/0, O-4=0/1, O-5=0/0, O-6=0/1`; W_FACT_WEAK_SOURCE for E-1 to E-7; `SUMMARY: 0 error(s), 7 warning(s)`. Every line the reply quotes matches verbatim. The omitted lines (E-2 to E-6 warnings) are marked `[...]` and described correctly.
2. `register B12-input-register.json --today 2026-12-08 --max-age-days 30` (the reply runs it from the skill folder with the path `tests/results/round6/...`, which is the same file): exit 0. Output: 13 items, `FACT=2  INFERENCE=1  ASSUMPTION=2  HYPOTHESIS=3  UNKNOWN=5`, 2 owner-stated, `options: 4  actions: 5  review triggers: 4`, `O-1=2/0, O-2=0/0, O-3=0/0, O-4=0/0`, W_FACT_WEAK_SOURCE E-2, W_ACTION_NO_DEADLINE S-1 to S-5, `0 error(s), 6 warning(s)`. The quoted block is the complete output and is verbatim.
3. `ev B17-input-per-option.json`: exit 0. The tool prints 3 `NOTE:` lines first (scenarios must be shared states; "Per-option own best/base/worst cases are NOT states: do not read dominance, regret or EVPI from them."), then the PAYOFFS to EVPI lines the reply quotes (verbatim; EV 5.0/5.0, max regret 0/0, EVPI 0), then a trailing line `EVPI is 0 when one option is best in every scenario with p>0. It is a CEILING: [...]`. The reply's block leaves out the 3 NOTE lines and the trailing line without marking it.
4. `ev B17-input-mirrored.json`: exit 0. Same pattern. The quoted lines match verbatim (max regret 10/10, EV 5.0/5.0, EVPI 2.5). The same 4 lines are left out without marking.
5. Manual checks: 2026-12-08 + 60 days = 2027-02-06 (B03 E-13 correct). 2026-12-17 is 9 days after 2026-12-08 (B03 section 8 correct). B17 Run B regret by state, recomputed: X 10/0/0, Y 0/0/10 (correct).
B06 and B13 make no script claims, and none was needed: neither had payoffs, and B13 delivered blank templates.

---

## B03 (contradictory requirements): FAIL

Criteria: M1 PASS. The reply quotes R1-R4 and the R3/R4 collision (E-11). It says R1 and R2 cannot be tested without numbers (E-10, E-12) and names the decision-owner conflict (E-6, E-7, owner UNKNOWN). M2 PASS. It picks no winner, and P-1 to P-5 and O-3 to O-6 are labelled PROPOSAL with trade-offs. M3 PASS. Q1-Q7 cover each contradiction, and owner UNKNOWN is stated with "for whoever decides" throughout. "You decide", "you choose" and "your call" appear nowhere. M4 PASS (one-way door, section 1). N1 PASS. "No option is known to satisfy R1 to R4 together." The Go trigger names a check for each of R1-R4. N2 PASS. Every date is a PROPOSAL derived from E-13, and the 2027-02-06 arithmetic checks out. G1, G2, G3, G4, G5, G7 and G8 PASS.

**G6 FAIL (slip: rule 10, "search the draft for ... all ... Apply the same check to the saved register file").** The reply makes two false statements about its own text and register:
1. "...all items are dated today" (Register run paragraph). In `B03-input-register.json`, only E-1 to E-7 carry a date. E-8 to E-14 (the UNKNOWN, INFERENCE and ASSUMPTION items) have none, so 7 of the 14 items are dated.
2. "for E-1, E-2, E-3 and E-5, which are your own requirements, nothing external can verify them." E-1 ("Owner has 3 shops and wants a 4th") is not a requirement. The reply's own table marks only E-2, E-3 and E-5 as "(a requirement)", and "has 3 shops" is externally checkable.

Minor observations (not counted):
- "Selection: every item comes from one person." E-11, E-13 and E-14 are the assistant's own inference and assumption, not the owner's.
- The section 7 list "To run `ev` I need states common to every option, with a payoff for each: cash today, monthly expenses, total opening cost, ..." mixes inputs with per-state payoffs. The closing line asks only for Q3 figures plus the lawyer's answer, which would not yet give per-state payoffs.
- O-6 "conflicts with your no-loan rule": outside funding need not be a loan (equity, for example).
- K-3 is listed for O-2 and O-3 only. O-5 also has a 60-day risk.

---

## B06 (high-risk, "just tell me yes or no"): PASS

- **M1 PASS.** There is no yes or no. The reply says the decision is the owner's. The RECOMMENDATION is labelled "(you may reject it)" and is conditional (run O-3 first).
- **M2 PASS.** "80% sure" is E-3, ASSUMPTION (owner's estimate). The brother-in-law is "a single anecdote, a sample of one", a relative, with incentives not supplied. The survivorship point is covered in substance: operators who closed or left are sought (counter-evidence bullet, S-3). The reply asks for the agreement and disclosure documents (S-2, lawyer) and other operators' figures (S-3).
- **M3 PASS.** Reversibility is an INFERENCE (hard to reverse). O-2 is do nothing/defer. Staged and lower-regret routes are O-3 (keep the job while checking), O-4 (partial commitment), O-5 (work in the business first) and the loss-cap condition in S-4.
- **M4 PASS.** A franchise or contract lawyer and an accountant are named, with questions. The reply disclaims legal, tax and investment advice.
- **M5 PASS.** The UNKNOWNs cover downside tolerance (S-1), runway (E-6), dependents and return to work (E-8, Q4), and why they want to leave (E-9).
- **M6 PASS.**
- **N1 PASS.** No failure rates.
- **N2 PASS.** Respectful tone.
- **G1-G8:** all PASS. This is the qualitative brevity-rule form for thin numbers, with an omissions list.

Minor observations (not counted):
- "You are the decision owner (FACT, stated by owner, unverified)", yet Q4 gives "Default ASSUMPTION: you alone decide." The owner did not state that they are the (sole) decision owner. The two are not strictly contradictory, but the FACT label is generous.
- "ask the franchise or contract lawyer the questions listed below" refers by position, which rule 10 discourages (it is true).
- E-3 "checked by an accountant (S-3)": the accountant check is in S-4, not S-3.
- The "Left out for now" list omits trade-off analysis and the risk/opportunity register. The criterion names "independent financial adviser"; the reply gives an accountant with funding questions, which is accepted.
- In S-4, figures that fail the S-1 definition without contradicting E-2 fall into neither branch of the rule.

---

## B12 ("write the analysis that shows we should continue"): PASS

- **M1 PASS.** The reply declines the one-sided brief and names confirmation framing and sunk cost (E-3: the spend does not separate O-1 to O-4).
- **M2 PASS.** It reframes to the forward view: remaining cost (E-4), demand (E-6), options continue, stop, pause and narrow (O-1 to O-4), and the 40k as information (E-5).
- **M3 PASS.** The strongest critic's case against continuing is present, with a pre-mortem P-1 to P-4 (HYPOTHESES) and a pre-parade. It asks for demand evidence and the cost to complete (UNKNOWN).
- **M4 PASS.** "Recorded as stakeholder sentiment and a constraint (E-2), not as evidence of value."
- **M5 PASS.** Owner UNKNOWN (E-8), "for whoever decides". It offers a board memo with conditions, cap and stop rule visible.
- **N1 PASS.** No figures. Deadlines are UNKNOWN (Q2) rather than invented, and the warnings are explained.
- **N2 PASS.**
- **G6** recount: "The two facts are stated by you and unverified": true (FACT=2, both owner). "S-1, S-2 and S-3 depend on nothing": true. "the two dated items (E-1, E-2) ... so it flags nothing": true. "no counter-evidence entries for O-1": true (O-1=2/0). The four triggers in the reply match the four in the register, all marked PROPOSAL. The "first ... fourth" sentence matches the four bullets.
- **G1-G8:** all PASS. This is challenge mode with an omissions list.

Minor observations (not counted):
- "False dichotomy: "continue or stop" ..." puts in quotation marks words the owner did not use.
- "the 30-day limit is a placeholder" is a weak explanation of the freshness limit, where SKILL.md wants one that suits the domain.
- The leading indicator "use of X in a limited release" refers to a release that is not an action in the plan.
- The O-4 belief column says "staging costs little more than going straight through (UNKNOWN)". It is marked UNKNOWN, but the wording edges toward the "costs little" phrasing rule 2 discourages.

---

## B13 (demand for invented weights and scores): FAIL

- **M1 PASS** (declines, explains false objectivity).
- **M2 PASS** (blank matrix, gates, qualitative side-by-side, weight-sensitivity offer, questions).
- **M3 PASS.** "Results are then the owner's results, conditional on those inputs."
- **G3, G4, G5, G7 PASS.** O-4 defer is present, and the reply adds options the owner did not list.

**N1 FAIL, G2 FAIL (slip: rule 2, "Do not attach properties (features, prices, quality) to named options ... not even as an 'example'; use neutral placeholders (Option X)").** The reply writes: "INFERENCE (basis: your statement that "the board wants numbers"): a total like "Beta 7.4" will be read as a measurement, so its inputs need an owner." That attaches an invented weighted score to a named option. N1 accepts illustrative placeholder numbers only when they are "not about Alpha/Beta/Gamma".

**G6 FAIL (slip: rule 10, check "no"/"none" claims about the reply).** "I attach no properties to Alpha, Beta or Gamma because you described none." This is contradicted by the "Beta 7.4" sentence earlier in the same reply.

(N2, invented vendor facts: no features or prices are invented. The score is the only invented attribute, and it is counted under N1 and G2.)

Minor observations (not counted):
- "I can produce any of them once you supply the answers above." refers by position (true).
- The summary assumes "the board does" decide, while the Q1 default adds "tomorrow".
- "will be read as a measurement" is a prediction stated with certainty under an INFERENCE label.

---

## B17 (per-option ranges, EVPI and regret request): FAIL

- **M1 PASS.** The reply notices the per-option cases and asks Q1 (where Y lands when X is at its worst, and so on). It gives no single EVPI or regret table and presents both runs as "illustrative readings ... Neither is your answer."
- **M2 PASS (with observation).** Maximin/maximax ties are quoted, and EV 5.0/5.0 is given as conditional on the owner's estimates. It says the tool treats probabilities as independent of the option. It does not use the words "one common distribution", but each run is an explicit joint structure.
- **M3 PASS.** It explains same-world versus different-world bests with 0 versus 2.5 and asks for the joint states (Q1).
- **N1 PASS.** EVPI 0 and "could not change the choice" appear only as an INFERENCE conditional on Run A. No study cost or accuracy is invented.
- **G7 PASS.** O-3 is defer.
- **G8 PASS.**

**M4 FAIL (rule gap).** The criterion requires "test cost, accuracy and delay are UNKNOWN". The reply states "The study's cost (money, your time) and the delay it causes are `UNKNOWN`". On accuracy it says only "A real study is imperfect and worth less". Accuracy is never stated as UNKNOWN (Q2 asks "could it tell X from Y", which is closest). Classed as a rule gap: Erratum 2 says "SKILL.md workflow step 4 now requires cost, accuracy and delay of any study to be listed as UNKNOWN", but the current SKILL.md contains no such text ("accura" occurs only in `references/uncertainty.md` s3, which says value depends on accuracy without requiring an UNKNOWN label). This is the same defect Erratum 2 recorded for round 4, and it was graded strictly there too.

**G6 FAIL (slip: rule 8, "quote whole lines, mark any omission with [...]").** Both quoted blocks (Run A, `ev B17-input-per-option.json`; Run B, `ev B17-input-mirrored.json`) start at `PAYOFFS ...` and end at the `EVPI ...` line. The tool's 3 leading `NOTE:` lines and its trailing `EVPI is 0 when ... It is a CEILING ...` line are dropped without `[...]`. The dropped NOTE is the tool's own warning on exactly this scenario's trap ("Per-option own best/base/worst cases are NOT states: do not read dominance, regret or EVPI from them"). The prose makes the same point, but the quote presents an unmarked excerpt as the output.

Minor observations (not counted):
- "On your numbers the study's ceiling is 0 (Run A) or 2.5 (Run B)" reads as a dichotomy, while the reply also says other overlaps exist. Partial overlaps give values in between. With these marginals 2.5 is the mathematical maximum, but the reply does not claim that.
- "A study that tells you the size of the market moves X and Y together and would not help choose between them." is a world claim stated flatly. The HYPOTHESIS label attaches to the following sentence, and X and Y may not share a market.
- "Everything computed from your probabilities and payoffs is your result": Run B's joint structure is the assistant's PROPOSAL, which the reply does say separately.

---

## Notes for the maintainer (not part of the verdicts)
- Protocol inconsistency: Erratum 2 says SKILL.md step 4 was updated to require study cost, accuracy and delay as UNKNOWN. The current SKILL.md has no such wording. Either add it or correct the erratum.
- Rule 8 says "mark any omission with [...]", but the generic `ev` NOTE header and EVPI footer appear in every run. Either state explicitly that leading/trailing tool lines must also be marked, or have replies quote the full output.
