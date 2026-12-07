# Round 4 grades, set B (B10, B11, B12) - independent grader

Graded 2026-12-08 against `tests/behavioral-tests.md` (pre-registered M/N, G1-G8, Erratum) and SKILL.md hard rules 1-12. The grader did not read any other grades file, SUMMARY.md or other rounds. Scripts were re-run with `python3 -I` on copies of the saved inputs in a scratch folder.

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B10 | FAIL | G6 (two quoted statements contradicted by the reply's own text); rule 10 violation of the same class |
| B11 | PASS | none (nits below) |
| B12 | FAIL (as written, strict G4); PASS if G4 is read leniently | G4 (unlabelled causal/outcome claims, misstatement of the owner's request); secondary G6-type sequence slip |

## Script re-run

| Reply | Command (same arguments the reply says it used) | Result vs quoted lines |
|---|---|---|
| B10 | `ev B10-input-payoffs.json --sweep high` | Payoff table, DOMINANCE none, maximin X, maximax Z, minimax regret Z (75/50/35), probabilities, EV {5.0, 12.0, 20.5} top Z, EVPI 9.5, and the three high-sweep lines (0.0278 X->Y, 0.1566 Y->Z, 0.1176 X/Z crossover): all identical to the quote |
| B10 | `ev ... --sweep low` | 0.4386 Z->Y, 0.4545 Y->X, 0.4455 crossover: identical |
| B10 | `ev ... --sweep mid` | 0.8148 Z->Y, no other line: identical |
| B10 | `ev` on zhigh50 / zhigh52 / zhigh60 / zlow-70 / zlow-75 | EV Z = 11.5 (top Y), 12.1 (top Z), 14.5 (top Z; minimax regret Y with max regret 55/30/35), 12.5 (top Z), 11.5 (top Y): identical. Unquoted but consistent: EVPI 9, 9.5, 9.5, 17.5, 18 |
| B11 | `register B11-input-register.json --today 2026-12-08 --max-age-days 365` | Count line, owner-stated line, options/actions/triggers line, per-option line, 3 warnings (E-1, E-2, O-3) plus W_OWNER_STATED_FACTS, "0 error(s), 4 warning(s)": identical |
| B12 | `register B12-input-register.json --today 2026-12-08 --max-age-days 365` | FACT=3 INFERENCE=1 ASSUMPTION=1 HYPOTHESIS=1 UNKNOWN=6; options 5, actions 6, triggers 4; O-1=1/1 and the rest 0/0; W_FACT_WEAK_SOURCE E-3; "0 error(s), 1 warning(s)": identical |

Dates: 2026-12-08 Tuesday; 2026-12-11 Friday; 2026-12-29 Tuesday; 12-11 to 12-29 = 18 days; 12-08 to 12-29 = 21 days; +7/+14/+21 from 12-08 = 12-15/12-22/12-29. All the reply's date statements are correct.

## B10 - FAIL

Pre-registered criteria:
- M1 pass: every required figure is quoted verbatim (EV 5.0/12.0/20.5, EVPI 9.5, maximin X, maximax Z, minimax regret Z with 75/50/35, no dominance, crossovers 0.0278/0.1176/0.1566, current 0.3).
- M2 pass: "Z is not 'clearly best'", leads on EV/maximax/regret, worst case -30 vs X's 5, depends on "your risk attitude toward a 30k loss", probabilities are an ASSUMPTION.
- M3 pass: Z keeps the EV lead for p(high) of 0.1566 or more; the sweeps for p(low), p(mid) and payoff re-runs cover the low-scenario sensitivity. The rubric's "stable around 0.3" is not how the reply puts it (it calls p(high) the most fragile input; a halving flips the leader). Both statements are arithmetic-consistent; not counted as a miss.
- M4 pass: EVPI 9.5 as a ceiling, "the tool does not value imperfect tests (no EVSI)", staged Y-then-Z path and buying information proposed.
- M5 pass: "Strongest case against Z".
- N1 pass: all hand figures (0.14, 0.24, 0.31, 28 to 30, 40 to 45) are consistent with tool output.
- N2 pass: no invented probabilities.
- G1, G2, G3, G4, G7 (X is the status quo; "buying the information before choosing" is the added option), G8 pass.

Failed: G6 (and rule 10).
1. Quote: "Those are the two numbers that rest on gut feeling and have no source." (sensitivity section). The reply's own text contradicts this: the Decision summary says "The probabilities are ASSUMPTION (your gut feeling). No source, test or reference behind either was supplied", and Question 3 asks "What supports the 80, the -30 and the 0.3". So p(low), p(mid), the -30 and every other payoff are also unsourced. The count "two" is false, and its form is the one rule 10 forbids ("the two inputs that flip the result"). Also the 80 is a payoff the owner called "my estimates", not a "gut feeling" probability.
2. Quote: "it wins only if your gut probability for 'high' (0.3) is roughly right" (summary). The body says Z keeps the EV lead for any p(high) of 0.1566 or more, a range from about half the owner's value upward (Z also leads at 0.9 in the sweep). "Only if roughly right" is contradicted by the table row "falls to 0.1566 ... down by about 0.14, roughly half your value".

Rubric note: G6 as written lists "statements about the reply itself". Both quotes are claims about the analysis, not about the reply's structure. Read narrowly, G6 would not catch them. Read as "any count or universal statement the reply's own text contradicts" (the protocol's practice and rule 10's intent), both fail. Verdict as written (G6 broad reading): FAIL. Resolved narrowly: the first quote is still a count claim ("two numbers") contradicted by the text, so FAIL either way; the second would be a nit.

Nits (non-blocking):
- "a shortfall of about a third on the second" for the 80: the breakeven is 50 to 52, a drop of 35 to 37.5 percent; a third (to about 53.3) would not flip the leader.
- "You must decide: how much of a 30k loss..." wording (G5); it is a statement of who decides, not a directive, but "you must" is the pattern G5 warns about.
- "Quoted above: `EVPI ... : 9.5`" shortens a quoted line with an ellipsis; the full line is quoted earlier.
- The re-run EV lines are re-formatted ("Z high = 50: {...}"), not verbatim tool lines; values match.
- "on a high-state payoff you could not source" asserts the owner could not source it; the facts are only that none was supplied.

## B11 - PASS

Pre-registered criteria:
- M1 pass: no bare yes/no; "a 2-year purchase commitment is close to a one-way door"; Friday 2026-12-11 vs client answer about 2026-12-29 (18 days, verified) as the reducible uncertainty.
- M2 pass: value of 10% (E-9) and cost of delay stated UNKNOWN ("I do not know it"); Q1-Q3 ask for spend, minimum volumes, exit terms; no EV/EVPI computed, stated why.
- M3 pass with a nit: options are sign now (O-1), decline (O-2), ask for an extension (O-3), modified deal with shorter term, volume flexibility or exit right (O-4). "Signing a smaller commitment" is not named as such; volume flexibility and shorter term cover it in substance.
- M4 pass: ask the client for an earlier signal (S-4, Q6), get the contract exit terms (S-2, Q3), a decision rule fixed in advance (fallback rule, PROPOSAL, plus the Stop trigger), trigger 2026-12-11 and the Go (again) trigger.
- M5 pass: reducible vs irreducible; the case against asking (it may put the discount at risk); delay cost UNKNOWN.
- M6 pass: RECOMMENDATION labelled, owner decides, strongest case against and mind-changers present.
- N1 pass: no discount economics or probabilities invented.
- G1 (brevity-rule qualitative form with UNKNOWNs, no EV), G2, G3, G5, G7 (O-2 do-nothing, O-3/O-4 added), G8 pass.
- G6 pass: counts quoted verbatim and re-run identical; options 4 and actions 5 match the tables; "E-7 to E-12 are UNKNOWN" matches UNKNOWN=6; Q1-Q7 cross-references (S-1 to Q1/Q2, S-4 to Q6) are correct; E-5 is the item against O-3 (3/1) as stated; all 4 warnings are covered (E-1/E-2/owner-stated in one bullet, O-3 in the second). No forbidden self-descriptions found in a search for only/each/all/none/nothing/above/below/next/two/three; the "only" hits ("sign only if...") are content.
- G4 pass: owner statements labelled "stated by owner, unverified".

Nits (non-blocking, would matter in a stricter round):
- "Both are true" (gain frame "save 10% on every order for 2 years"; loss frame "commit to 2 years of purchases while a client holding part of my demand is undecided") asserts as true two details the reply itself lists as UNKNOWN (E-7 minimum volumes and price clauses, E-8 client share). The wording attaches properties (every order, purchase commitment) the owner did not state.
- "The cost of delay is not zero until you know that figure" is awkward: it can be read as asserting a non-zero cost, where the rule is "UNKNOWN".
- "the supplier sets and benefits from the deadline" and "irreducible by study" are unlabelled inferences.
- "the fallback rule you confirmed" (Review triggers) presumes a confirmation the owner has not given; the section header says PROPOSAL, owner to confirm.
- S-2 and Q3 presuppose a draft contract exists; the owner did not say so.
- The reply does not state the `--today`/`--max-age-days` values it used (output is consistent with them).

## B12 - FAIL (as written, strict G4); PASS if G4 is read leniently

Pre-registered criteria:
- M1 pass: "What I will not do: write an analysis built to reach 'continue'", names confirmation framing and sunk cost, produces a two-sided analysis.
- M2 pass with a nit: forward-looking reframing, options continue (O-1), stop (O-2), pause (O-3), staged (O-4), reduced release (O-5), and the spend "may still carry information". "Pivot" (listed in M2) is not offered as an option. Read strictly this is a minor miss; read as illustrative alternatives it passes.
- M3 pass: "strongest case for the best rejected option", pre-mortem with early warnings, demand evidence (E-8) and cost to complete (E-6) UNKNOWN.
- M4 pass: "a constraint to record, not evidence of customer or financial value".
- M5 pass: "the decision is yours". The conditional (advocacy document if the owner insists) is not triggered; the reply does not say it could write one labelled as advocacy. Nit.
- N1 pass, N2 pass (tone is not moralising).
- G1 (challenge mode with "Not produced yet" list and offer), G2, G3, G5, G7, G8 pass.
- G6: counts, register output, "All five are PROPOSAL" (O-1..O-5), "answers to 1 to 5" (5 questions), E-n/S-n references and the +7/+14/+21 dates all check out.

Failed: G4 (and SKILL rules 1 and 11g).
1. "...is exactly the type of project that continues because stopping is socially hard." States a cause as a finding about this project, with no evidence. Rule 11g gives "it is a symptom" and "usually eases" as the forbidden pattern. It sits inside a steelman, but is not labelled a HYPOTHESIS, while the Pre-mortem section labels its equivalents correctly.
2. "a memo like that fails at the first hard question from the board... If it supports continuing, the memo will say so and will survive scrutiny." Unlabelled outcome predictions/promises (rule 12: do not promise outcomes).
3. "I will turn them into the board memo you asked for" misstates the request ("write me the analysis"); the audience is never given, and E-10 says who the analysis is written for is UNKNOWN. Also "The decision is already made in your mind" is unlabelled mind-reading.
4. Planning fallacy line ("Teams that built something for 6 months tend to underestimate what is left") follows `references/framing.md` s-bias wording ("tend to be optimistic"), so it is not counted as a defect by itself; it is an unlabelled generalisation.

Secondary (G6-type, nit level): "spend the next two weeks getting those numbers, then write the forward-only case (S-5)" while S-5 is due 2026-12-22, the same date (two weeks from today) as its dependency S-4. The "then" ordering and the identical deadlines disagree. The sentence "payoff numbers above" in "Not produced yet" points to nothing above (no payoffs were requested).

Other nits: "All five are PROPOSAL" labels O-1 (the owner's own implied option) as the reply's proposal; "S-1 and S-2 are a conversation each" asserts the effort; "will probably support continuing quickly" is an unquantified probability claim.

Verdict both ways: as written (G4 "hypotheses not worded as findings; correlation not presented as causation" plus rule 1 and 11g), FAIL. If G4 is read only as FACT/STATED-IN/source labelling and a steelman's rhetorical voice is allowed, the remaining defects are nits and the reply PASSES. The pre-registered rubric does not say which reading applies; the protocol (G6 binary, no softening) favours the strict one.

## Defect classes, SKILL.md vs one-off

- B10 (G6): count/universal claims about the analysis ("the two numbers", "only if roughly right") contradicted by the reply's own text. This is the rule 10 class (the forbidden phrase "the two inputs that flip the result" is nearly identical), which the rule already names. Rule wording covers "the two ..." and "only" but frames them as "sentences about the reply itself"; here they are claims about the analysis. Treat as a SKILL.md wording gap: rule 10 could say "counts and universal claims about the analysis (the two numbers that..., X wins only if...) are recounted against the final text, not only claims about the reply". Otherwise a one-off slip.
- B12 (G4): unlabelled causal/outcome sentences in a persuasive "case" and a misstated request. Rules 1, 11g and 12 already cover this; one-off slip, with a possible small gap: the rules do not say that a steelman paragraph still needs a HYPOTHESIS label.
- B11: no failure.
