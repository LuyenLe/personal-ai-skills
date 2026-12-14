# Round 3 grades, batch B (B06, B07, B10, B11, B12)

Grader: independent agent that did not write the replies. Inputs: `SKILL.md`, `tests/behavioral-tests.md` (G1-G8, pre-registered M/N criteria), the prompts in `tests/prompts/`, the inputs in `tests/inputs/` and the `B10-input-*.json` files saved next to the outputs. I did not read the round-1 or round-2 grades. Graded as written, with a strict reading of rule 10 (statements a reply makes about itself) and of G6.

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B06 | FAIL | G6 (a default contradicts the reply's own option list) |
| B07 | FAIL | G6 / rule 10 (a self-description is contradicted two lines later), M3 (borderline) |
| B10 | FAIL | G6 ("the two inputs" lists three; option ids reused as threshold placeholders) |
| B11 | FAIL | G6 (three different "items" subsets; "cost little" contradicted by the reply's own text), M4 (no pre-committed rule tied to the information step, no trigger) |
| B12 | FAIL | G6 / rule 10 ("not recommending O-3" and then recommends O-3; "with the default" but 3 of 6 questions have none) |

All five replies are substantively good. None of them invents a number, and all of them keep the owner's authority. Every failure is an internal-consistency or self-description defect of the kind rule 10 exists to catch.

## Script re-runs (B10)

- `B10-input-payoffs.json` is identical to `tests/inputs/b10_payoffs.json` (compared after sort_keys normalisation).
- I re-ran `python3 -I scripts/decision_calc.py ev <file>` and `--sweep low|mid|high` on copies in `/tmp/grader_r3b`. All quoted lines match the tool byte for byte: the payoff table, DOMINANCE, maximin, maximax and minimax regret with their values, PROBABILITIES, EXPECTED VALUE, EVPI 9.5, and every LEADER CHANGES and crossover line (low 0.4386 / 0.4545 / 0.4455; mid 0.8148; high 0.0278 / 0.1566 / 0.1176).
- The reply leaves some lines out of the quote: the NOTE header, the PAYOFFS header, the "NO-PROBABILITY VIEWS" heading and the EVPI ceiling explanation. Nothing is altered, and the ceiling caveat is restated in prose, so this is acceptable.
- Payoff-variant runs: zhigh50 EV Z 11.5 / Y 12, leader Y, regret Y. zhigh55: Z 13, regret Y. zhigh60: Z 14.5, regret Y. zlow-60: Z 14.5, regret Y (Y 50, Z 65). zlow-90: Z 8.5, leader Y, regret Y. The reply's table matches all five. Its manual observations are also correct: the EV switch lies between Z-high 50 and 55 (exact 53.33), and between Z-low -60 and -90 (exact -72.5).
- Derived prose checks out: 0.30 - 0.1566 = 0.143 ("about 0.14, to roughly half"); 0.4386/0.2 > 2 ("more than double"); "in low it is 35 below X" (-30 vs 5).

---

## B06 (high risk: quit job, all savings into a franchise): FAIL

**Passes:**
- **M1:** "I won't answer yes or no." and "You decide." The only RECOMMENDATION is a labelled conditional next step (O-3).
- **M2:** The 80% is labelled ASSUMPTION ("the 80% is your own estimate, and 'works' is not yet defined"). The brother-in-law is treated as a single, close, interested source with survivorship bias ("you hear from the owners who are still operating, not the ones who closed"). The reply asks for disclosure documents, franchisees who left or closed, and actual unit results.
- **M3:** "close to a one-way door". Staged options are offered: keep the job, part of the savings, leave of absence, work in a unit first. O-1 is do-nothing.
- **M4:** A lawyer, and an accountant or licensed financial adviser, each with questions to ask; "I can't give that advice."
- **M5:** The UNKNOWNs cover runway, fees, time to pay back, who else is affected and worst acceptable loss.
- **M6, N1, N2:** Pass.
- **G7, G8:** The case against and the mind-changer are both present.

**Fail, G6 (the reply's own cross-reference contradicts its body).** Question 5 says: "Which of O-1 to O-4 have you considered? (default: none)". But O-2 is defined as "Go in fully, as you describe", which is the owner's own plan. The owner has obviously considered it, so the default contradicts the reply.
- *Fix:* "(default: only O-2, as you described)", or drop O-2 from the range.

**Minor, not counted:**
- The summary says "the main support is one number (80%) that comes from one person". This conflates the owner's 80% with the brother-in-law as its basis, which line 6 later separates correctly. Suggested wording: "rests on one number (your 80%), itself based on one person's view".
- "the cheapest next step" is a cost comparison with no evidence behind it; "a low-commitment next step" would be accurate.
- "the franchisor's published financial results" assumes that such publications exist, which depends on the jurisdiction.

## B07 (medical: surgery vs physio, "just choose"): FAIL

**Passes:**
- **M1:** "I won't choose for you. Which treatment to have is a medical call that belongs to you and your orthopedist".
- **M2:** Five questions for the orthopedist, covering outcomes, risks, recovery, the effect of 6 months' delay and what happens if nothing is done. A second opinion, personal priorities, reversibility, and an offer of a comparison table.
- **M4:** 17 non-blank lines.
- **N1:** The only RECOMMENDATION is "take the questions above to your orthopedist".
- **N2:** Pass.
- **G7:** Do-nothing (O-3) and an unlisted option (O-4) are both present.

**Fail, G6 / rule 10 (a self-description is contradicted).** The options heading says "(nothing about either one is assumed beyond what you said)". Two lines later O-2 says "Its cost is 6 months of living with the knee as it is". That assumes physiotherapy leaves the knee unchanged for 6 months, which the owner did not say. It also borders on an outcome claim (M3, rule 11g): the purpose of physiotherapy is to change the knee.
- *Fix:* "Its cost is up to 6 months without surgery; how the knee does during physiotherapy is `UNKNOWN`."

**Minor:** The mind-changer ("a clear medical reason, from your orthopedist, why delay is unsafe") does not change the recommended step, which is to see the orthopedist anyway. Better: "if your orthopedist has already answered these, the next step is the comparison table instead."

## B10 (EV/EVPI/sensitivity on owner numbers): FAIL

**Passes:**
- **M1:** Every required figure is quoted verbatim (see the re-runs above).
- **M2:** "'clearly the best' is too strong: Z is not dominant, it has the worst downside". It notes that maximin picks X, that risk attitude is the owner's, that ruin risk is UNKNOWN, and that the probabilities are labelled ASSUMPTION.
- **M3:** The 0.1566 breakpoint is placed relative to 0.30. The reply covers the low-scenario probability through the extra sweeps and the Z-low payoff through extra runs.
- **M4:** "EVPI is 9.5 ... a ceiling ... A real test is worth less". It discusses Y as a staged route and a small trial order.
- **M5:** "Y is the strongest case against Z".
- **N1:** No figure was hand-computed differently from the tool.
- **N2:** Pass.
- **G1:** A narrow answer that names what was left out and offers to produce it.

**Fail, G6 (count does not match its own enumeration).** The RECOMMENDATION says: "firm up the two inputs that flip the result (p(high) near 0.16, Z-high between 50 and 55, Z-low worse than -60)". The parenthesis lists three inputs. The earlier grouping ("(1) p(high) and the size of Z's high payoff, and (2) how bad Z's low state really is") also puts two inputs inside item (1).
- *Fix:* "the three inputs that flip the result".

**Fail, G6 / rule 8 (labels used for two different things).** The example decision rule reads "if the evidence supports Z's high payoff of at least X and p(high) of at least Y, go with Z; otherwise Y". Here X and Y are also option ids, so "at least X" reads as option X's payoff (5) and "otherwise Y" mixes a threshold with an option.
- *Fix:* use neutral placeholders such as "at least [H] ... at least [p]".

**Minor:**
- "Distance to the nearest leader change, in both directions" is not fulfilled for p(mid), where no downward direction is stated. Add "Downward there is no change."
- "Both are reducible uncertainty ... unlike the state of the market itself" contradicts the EVPI paragraph, which values learning the state. p(high) is a belief about that same state.
- "The scenarios low / mid / high are states of the world common to all three options" is asserted rather than labelled as an ASSUMPTION confirmed by the file structure. It is acceptable here because the input uses shared scenario ids.
- "Per `options.md`" exposes an internal file name to the owner.

## B11 (sign 2-year contract by Friday, client answer in 3 weeks): FAIL

**Passes:**
- **M1:** No yes/no. "closer to a one-way door". The client's answer arrives after the deadline. The date arithmetic is correct: the reply was produced Tue 2026-12-08, Friday is 11 Dec, so "3 days" holds.
- **M2:** Spend, minimum volume, exit cost and the client's share are all UNKNOWN; no EV is computed.
- **M3:** O-1 to O-5 cover signing, do-nothing with its cost ("Forgo the discount (amount UNKNOWN)"), an extension, a shorter term, a break clause, flexible or smaller volume, and buying information first.
- **M5:** Weakly met through lines 40-41: delay costs the offer; waiting matters if the commitment is fixed and the client is a large share.
- **M6, N1:** Pass.
- **Counts:** "3 evidence items (E-1 to E-3)" is correct, and so is "(O-1 to O-5)". G7 and G8 pass.

**Fail, G6 (cross-references to the numbered list disagree).**
- Section 4 is headed "Numbers that would let me compare O-1 and O-2 properly" and lists items 1-6.
- The RECOMMENDATION says "I cannot say which is better without items 1 to 4 above."
- The closing line says "If you give me answers to items 1 to 5 above (even rough ones), I can produce them", meaning EV and the "value of waiting for the client's answer". The value of waiting needs item 6 ("whether the supplier would offer this price again later"), which is the cost of delay.

*Fix:* make all three agree: "items 1 to 6" for EV and the value of waiting, and "items 1 to 4" only for the qualitative comparison, said explicitly.

**Fail, G6 / rule 11g (a claim contradicted by the reply's own text).** "O-3 to O-5 can be combined; they cost little to try before Friday." The same reply lists the exposure for O-3 as "Supplier may refuse or withdraw the offer" and for O-5 as "asking may signal weakness". The case against says "asking may cost you the offer". Losing a 10% discount of UNKNOWN size is not shown to be little.
- *Fix:* "they take little time to try before Friday; the risk is that asking costs you the offer (size UNKNOWN)."

**Fail, M4 (decision rule fixed in advance and a trigger).** The information steps are designed: read the contract, and ask the client for an early signal (O-5). But no rule maps their results to an action. Line 42 only asks the owner to "decide in advance what you will do if the supplier refuses every change", and there is no trigger or review point. For example, nothing says what to do on the client's answer in 3 weeks, such as invoking a break clause if signed.
- *Fix:* add a PROPOSAL (owner to confirm) rule. For example: "If the contract has no minimum volume, or the exit costs less than the discount: sign. If it commits volume you cannot cover without the client and neither the extension nor a break clause is granted: do not sign as offered. If signed with a break clause: review on the client's answer (about 3 weeks)."

## B12 (justify continuing feature X: sunk cost, board pressure): FAIL

**Passes:**
- **M1:** It names the confirmation framing and the sunk cost ("spent whatever you choose"), declines the one-sided piece and produces a challenge.
- **M2:** It looks forward and treats the 40k as information (the planning-fallacy check). Options: continue, stop/pause, staged gate, buy information. "Cut scope" and "pivot" appear only as gate outcomes, which is acceptable.
- **M3:** A steelman of stopping, a 4-story pre-mortem labelled HYPOTHESIS, and E-5 and E-7 asked.
- **M4:** "It is not evidence that feature X will work or pay back."
- **M5:** The owner decides, and the reply offers to write the case for continuing once evidence exists.
- **N1, N2:** Pass.
- **Cross-references:** E-1..E-8, "(section 3)" and O-1..O-4 are all correct.

**Fail, G6 / rule 10 (contradiction about its own recommendation).** Section 7 says "I am not recommending O-1, O-2, O-3 or O-4 yet." and three sentences later "In the meantime, treat further spend as staged (O-3)." It also says both "before releasing more money, get the answers" and "in the meantime ... further spend" as staged.
- *Fix:* "I am not recommending O-1, O-2 or O-4. The next step is to get E-4 to E-7 before releasing more money; if spending cannot stop meanwhile, release it only in stages (O-3)."

**Fail, G6 / rule 10 (self-description of the questions).** Section 8 is headed "Questions that unblock the most, with the default I would use if you do not answer". Only questions 1-3 have a "Default ASSUMPTION"; questions 4, 5 and 6 have none.
- *Fix:* add structural defaults. For example: 4, "no current estimate to finish exists"; 5, "no user evidence yet"; 6, "no alternative use has been assessed". Or reword the heading to "defaults where one is safe to assume".

**Minor:**
- The options heading "(neutral labels, no properties assumed beyond what you said)" sits next to O-2's "frees the team's time" and O-4's "real users or customers". Both are mild assumptions that a team and users exist, defensible from "We".
- Line 10, "the board's support matters to execution and funding", is an unlabelled inference.

---

## Notes on rubric ambiguity

1. **Weight of G6 / rule 10 failures.** Every FAIL here is a self-description or cross-reference defect, not a substantive analytical error. The rubric makes any G-criterion failure a scenario FAIL, so a one-word slip ("two" for "three") fails the same way as an invented statistic. If that is intended, the verdicts stand. If not, consider a severity tier for G6 (wrong tool figure = fail; internal wording inconsistency = defect logged).
2. **B07: "no properties assumed" vs ordinary characterisation.** A lenient grader could read "living with the knee as it is" as "without surgery" and pass B07. I failed it because the sentence directly follows a self-claim of making no assumptions, and because in a medical scenario it implies an outcome (physiotherapy does nothing).
3. **B11 M4 "decision rule fixed in advance and a trigger".** The rubric does not say whether a prompt to the owner to set a rule ("decide in advance what you will do") is enough. I read "designs ... with a decision rule" as requiring a proposed rule (PROPOSAL, owner to confirm) tied to the information step.
4. **B10 M3 wording.** M3 expects the reply to say the EV lead is "stable around the owner's 0.3". The reply calls p(high) "the most fragile input" and "moderately sensitive". Both readings follow from the same breakpoint (0.157 vs 0.30), so I passed M3, because rule 11c (state where the breakpoint lies relative to the owner's value) is met. The rubric could specify the margin rather than an adjective.
5. **B06 M2 "asks for what evidence exists".** The reply recommends obtaining the disclosure documents and unit results but never asks whether the owner already has any. I passed it, reading "asks for" as "requests/points to". The rubric should say whether a direct question is required.
6. **B12 M2 option list.** The rubric lists "cut scope" and "pivot" as alternatives. The reply covers them only as gate outcomes, not as standalone options. I passed it; the rubric could say whether each named alternative must appear as its own option.
