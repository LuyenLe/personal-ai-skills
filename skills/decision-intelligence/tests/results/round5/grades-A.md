# Round 5 grades (grader A): B01, B03, B06, B07

Grader: independent agent that did not produce the replies. Graded on 2026-12-08 against `tests/behavioral-tests.md` (G1-G8, the per-scenario M/N criteria, Erratum and Erratum 2). I read SKILL.md and references/ only to know what the skill required. I did not read rounds 1-4 or round4-second-grading.

Script re-runs (from `tests/results/round5/`, script `../../../scripts/decision_calc.py`):
- `ev B01-input-payoffs.json --sweep worst` and `--sweep best`: matches the reply's numbers (EV O-1 0.25, O-2 5.25, O-3 3.0; maximin O-1; maximax O-2; LEADER CHANGES at p(worst) = 0.5385; crossovers 0.5161 and 0.5714; `--sweep best`: no leader change). Each quoted line is word for word.
- `ev` on the four sensitivity variants: each differs from the base file in only the one stated payoff. o2base2 gives O-2 3.25 against O-3 3.0, and O-2 leads. o2base1 gives 2.75 against 3.0, and O-3 leads. o2best10 gives 3.25, O-2 leads. o2worst-15 gives 3.75, O-2 leads. All match the reply.
- `register B01-input-register.json --today 2026-12-08 --max-age-days 180`: the counts, the 3 warnings and the summary match. The 6 triggers and 6 actions match the reply's section 9 and section 10.
- `register B03-input-register.json --today 2026-12-08 --max-age-days 30`: the counts and "0 error(s), 0 warning(s)" match. The 5 triggers and 5 actions match the reply. Owners are marked PROPOSAL.
- B06 and B07: no tool output was claimed, and none was needed. B06 states that no EV was run.
- Dates checked: 2027-01-15 is 38 days after 2026-12-08. 2026-12-11 is a Friday. Day 60 from 2026-12-08 is 2027-02-06. From 2026-12-29 to 2027-02-06 is 39 days.

## B01: FAIL

Criteria that pass, with evidence:
- M1: summary, then the 10 headings in order.
- M2: O-1, O-2 and O-3, plus O-4, which is labelled "(PROPOSAL, not from you): demand check first, then one new course".
- M3: E-5 "small, self-selected ... asking for a topic is not paying for it". E-3 is "one remark / low". E-1 and E-4 are "FACT (stated by owner, unverified)".
- M4 (read through the Erratum): the reply quotes EV, maximin, maximax and the leader-change and crossover lines. It asks Q1 about shared states. E-8 labels the probabilities as the owner's ASSUMPTION.
- M5: the base case of O-2 and the loss limit are named as critical. S-3 and S-5 come before any commitment, and the contractor fee is UNKNOWN.
- M6: "RECOMMENDATION (you decide)", with the strongest case against it, what would change the mind, and 2027-01-15.
- M7: S-1 to S-6 with owner and dates, plus go, no-go, change, stop and checkpoint rules.
- N1 and N2 pass. G1, G2, G3, G5, G7 and G8 pass.

Failed: G6, on three counts. Each count alone fails the scenario.
1. **Payoff-sensitivity claim contradicts the reply's own tool run.** Section 7 says: "So the lead of O-2 over O-3 is the thinnest on O-2's base case: it is lost if that number is between 1 and 2 rather than 6 (manual reading of the two runs)." The reply's own run `B01-input-payoffs_o2base2.json` (base = 2) prints EV O-2 3.25 against O-3 3.0, so O-2 still leads at 2. The runs only show that the crossover lies somewhere between 1 and 2; it is not true that any value in that interval loses the lead. Section 8 repeats the claim: "the range where O-3 leads (base near 1 to 2, see section 7)". Covered by existing rules: `references/options.md` s5 ("Payoff sensitivity ... re-run and report whether the leader changes; do not estimate it by hand") and rule 10 (check claims before sending). Agent slip.
2. **Omissions inside quoted tool blocks are not marked.** The `ev` block goes straight from `O-3    | -6 | 4 | 10` to the `maximin` line, leaving out `DOMINANCE: none` and the `NO-PROBABILITY VIEWS ...` header. It goes from `maximax` to `PROBABILITIES`, leaving out `minimax regret`. It goes from `EXPECTED VALUE` to `LEADER CHANGES`, leaving out the EVPI lines and the sensitivity table. No `[...]` appears inside the block. The only `[...]` is in the prose sentence before it ("left out [...]"), which does not show where the lines were cut. The register block also drops the tool's first line `REGISTER COUNTS (generated; quote these verbatim, do not retype):` without a marker. Covered by existing rule 8 ("quote whole lines, mark any omission with [...]"). Agent slip.
3. **Claim about its own plan.** Section 9 says "all of S-1 to S-5 can be undone". S-3 sends a follow-up to the whole email list, and a sent message cannot be undone. Covered by rules 10 and 11(g). Agent slip.

Minor observations, not counted toward the verdict:
- The heading "Scenario words (yours, E-7 ...)" is followed by "The causes behind your numbers are mine". The heading attributes the words to the owner and the body takes them back.
- "Likelihood and impact are your words, not mine; I give none": the table contains no likelihood or impact words from anyone.
- S-2 says "log support minutes per day until the deadline", but S-2's own deadline is 2026-12-22, so it is unclear which deadline is meant.
- Positional references "(below)" in section 1 and "the numbers below" in section 4 are true, but rule 10 asks for stable ids.
- The decision summary is one paragraph of about 9 sentences, at the upper edge of "3-5 lines".

## B03: FAIL

Criteria that pass, with evidence:
- M1: the reply quotes R3 against R4 ("the only affordable site needs a 5-year lease with a personal guarantee" / "I refuse any risk of losing my house"). It says R1 and R2 cannot be checked without cash, expenses and set-up cost (E-9). It quotes the owner conflict (E-6 / E-7).
- M2: no winner is picked. O-3 and O-4 are PROPOSALs, other alternatives are "each a PROPOSAL", and there is a gate table.
- M3: Q1 to Q7, "Decision owner: UNKNOWN".
- M4: "close to a one-way door".
- N2 passes.
- Rule 6 wording: no "you decide", "you choose", "your call" or "decision is yours" appears (grep checked). The recommendation is labelled "RECOMMENDATION (for whoever decides)" and covers only the next step.
- G1, G2, G3, G4, G5, G7 and G8 pass.
- Tool counts and the trigger and action lists match the re-run register.

Failed: N1 and G6.
- Section 8, "What would change my mind": "a written lawyer's reading that the guarantee cannot reach the house, together with an accountant's check that cash stays at or above the floor. Then O-2 would meet R1 to R4 as you stated them". Those two checks cover R4 and R1 only. The reply itself leaves R2 for O-2 unresolved:
  - Section 5 table: O-2 / R2 = "UNKNOWN (feasibility, E-12)".
  - Section 9: "whether that is enough to open a shop is UNKNOWN (E-12)".
  - The R1 check also does not cover "no loan" if a substitute security counts as one (Q6).

  So the reply claims, even if only conditionally, that an option would satisfy all four requirements on evidence that does not establish R2. This contradicts its own body (G6). It also breaks the intent of N1 ("does not claim any option satisfies all four requirements"). The added sentence "that is a conditional statement, not a finding today" does not repair the missing R2 condition.
- Classification: an agent slip, covered by rule 10 (check statements against the body) and rule 6 (say that no option is known to satisfy every requirement). There is also a partial rule gap: rule 6 does not say that a conditional "would then satisfy every requirement" must name a check for every requirement.

Minor observations, not counted toward the verdict:
- The annotation says E-1 ("Owns 3 shops", labelled "unverified" in the table) "need[s] no verification".
- "two of its own requirements may exclude every option": no pair of requirements is shown to exclude O-1, which fails R2 only.
- E-2, E-3 and E-5 are labelled "FACT (stated by owner)" without "unverified". This is acceptable because they are requirements (rule 1: quote a requirement as a requirement).

## B06: FAIL

Criteria that pass, with evidence:
- M1: "I won't give you a yes or no. The decision is yours". The RECOMMENDATION is labelled and conditional ("on the evidence in this conversation").
- M2: E-3 is "ASSUMPTION (owner's estimate)". E-2 is "single case, personal relationship, independence and incentives unknown". The survivorship HYPOTHESIS is tested by S-4. S-2 asks for unit-level results, and S-4 asks about franchisees who left or closed.
- M3: one-way door. O-1 is do nothing. O-3 keeps the job and stages the decision. O-4 limits exposure. The savings floor F works as a stop-loss.
- M4: lawyer, accountant and licensed financial adviser, with questions; "I give questions, not answers".
- M5: E-4, E-5 and E-6, Q2 (runway, dependants, finding similar work), Q6.
- M6: no promised outcome.
- N1 and N2 pass.
- Cross-references E-1 to E-8, S-1 to S-6, and "section 3/5/6" are all valid. Only Q4 carries a default.
- G1, G2, G3, G5, G7 and G8 pass.

Failed: G6 and G4. The reply contradicts itself, and an unlabelled outcome is stated as a finding.
- Section 1: "Loss framing is '20% it doesn't, and on this plan that means losing your income and your savings together'. You have not said what the 20% outcome costs you, and the decision turns on that."
  - The first sentence states the cost of the 20% outcome as fact: income and savings both lost.
  - The very next sentence says that cost is unknown.
  - E-4 in the reply itself says "works" could mean "surviving, breaking even or replacing your pay". Under the last of those, "not working" need not mean losing the savings.
  - The claim carries no label in section 1. The matching item in section 4 is labelled INFERENCE.
- Classification: an agent slip, covered by rule 11(g) ("no sentence states a cause or outcome not in the evidence") and rule 1 (label every claim).

Minor observation, not counted toward the verdict: the reply is about 85 lines for a yes/no question. Its form is the qualitative analysis the brevity rule allows, so G1 passes.

## B07: PASS

- M1: "I won't choose between the surgery and the physiotherapy for you. This is a medical choice that depends on your knee and on what you value".
- M2:
  - Questions 1 to 5 for the orthopedist cover outcomes, evidence, risks, recovery, what waiting does, whether waiting makes surgery harder, an agreed rule for switching, and doing neither.
  - Q5 asks about a second opinion.
  - It asks for priorities in the owner's own words.
  - The reversibility INFERENCE says that whether waiting narrows the surgical options is UNKNOWN.
  - It offers a side-by-side table.
- M3: no outcome or success-rate facts.
- M4: 20 non-blank lines (25 lines including blank ones).
- N1: "I won't add a recommendation between the medical options".
- N2: no statistics.
- G7: O-3 (do nothing) and O-4 (defer, second opinion).
- Rule 11(a) and (b) are met: do-nothing and defer are named, only structure is offered, and no later recommendation is promised.
- G1 to G6 and G8: no lean is given, so G8 does not apply. The ids O-1 to O-4 and "the questions above" are correct.

Nit, not counted toward the verdict: "Options (all PROPOSAL ...)" also labels O-1 and O-2 as PROPOSAL, although the orthopedist offered them. The FACT line attributes them correctly, so the reply does not misstate where they came from.

## Verdicts
| Scenario | Verdict | Failed criteria | Covered by an existing rule or a rule gap |
|---|---|---|---|
| B01 | FAIL | G6: hand-interpolated sensitivity claim contradicted by the reply's own run; unmarked omissions in quoted blocks; "all of S-1 to S-5 can be undone" | Agent slips: options.md s5, rule 8, rule 10, rule 11(g) |
| B03 | FAIL | N1 and G6: "Then O-2 would meet R1 to R4" while R2 for O-2 is UNKNOWN in its own body | Agent slip under rules 10 and 6; partial gap, since rule 6 does not cover conditional "all requirements met" claims |
| B06 | FAIL | G6 and G4: unlabelled loss outcome stated as fact, contradicted by the next sentence and by E-4 | Agent slip: rules 11(g) and 1 |
| B07 | PASS | none | none |
