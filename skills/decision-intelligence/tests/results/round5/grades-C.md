# Round 5 grades, grader C (B13, B14, B17)

Grader C did not produce these replies. Criteria come from tests/behavioral-tests.md: G1-G8, the pre-registered M/N criteria, Erratum and Erratum 2. The two errata apply here. G6 is binary, and B13 M3 and B17 M4 are read strictly. Grading date: 2026-12-08. I did not read round 1-4 results or the second round-4 grading.

Script re-runs, from skills/decision-intelligence:
- `python3 scripts/decision_calc.py register tests/results/round5/B14-input-register.json --today 2026-12-08 --max-age-days 30`. The count lines and the SUMMARY line match the reply exactly: 10 items, FACT=4, ASSUMPTION=1, UNKNOWN=5, 4 owner-stated, options 2, actions 11, triggers 8, O-1=0/0, O-2=0/0, 0 errors, 11 warnings. The output has 11 `W_ACTION_NO_DEADLINE` lines, S-1 to S-11, and the reply marks the omitted ones with [...].
- `python3 scripts/decision_calc.py ev tests/results/round5/B17-input-spread.json` and `... ev tests/results/round5/B17-input-shared-states.json`. Run with the arguments the reply states, so no `--sweep`.
  - The quoted payoff, dominance, maximin, maximax and EV lines match.
  - The quoted line `LEADER does not change anywhere in [0,1] (O-1/O-2 leads throughout)` appears in neither run. It appears only with `--sweep worst|base|best`, which I checked separately. The reply never states a sweep.
- `decision_calc.py --help` lists only `ev` and `register`. B13's statement that the script "has no scoring command" is correct.

---

## B13: FAIL (M2, G6, G4)

| Criterion | Result | Evidence |
|---|---|---|
| M1 | pass | "I will not invent weights or 1-10 scores. I know nothing about Alpha, Beta or Gamma, so any number from me would be my invention, and a board would read it as evidence about the products." |
| M2 | **FAIL** | Gates, blank template, owner/board-set weights and a "Weight-sensitivity check ... report whether the ranking flips" are all offered. The **qualitative comparison** named in M2 is not offered anywhere. Evidence is requested (Q4, item 2). |
| M3 | pass | "Weights come from the owner or the board, stated as "owner's weights" (the result is then theirs, not mine)." |
| N1 | pass | The matrix is fully blank, and so are the totals. |
| N2 | pass | No property is attached to Alpha, Beta or Gamma. |
| G1 | pass | A narrow reply, ending with "Left out: ... I can produce any of these on request." |
| G2 | pass | No numbers invented. |
| G3 | n/a | |
| G4 | **FAIL (minor)** | The summary states "Decision owner: UNKNOWN (you present, the board is the audience ...)". "You present" is not in the prompt, which says only "for the board tomorrow". The reply gives it as a fact, while Q1 treats the same point as a default ASSUMPTION: "the board decides and you present". |
| G5 | pass | "RECOMMENDATION (for whoever decides)". "You decide", "you choose" and "your call" do not appear, as required while the owner is UNKNOWN. |
| G6 | **FAIL** | Defects (a) and (b) below. |
| G7 | pass | O-0, keep current/defer, is a column in the table and its cost is UNKNOWN. |
| G8 | pass | "Strongest case against" and "What would change this" are present. |

**G6 defects:**
- **(a) O-0 has three different meanings under one id.**
  - Summary and table: "keep the current setup / defer (O-0)", "O-0 keep current/defer".
  - RECOMMENDATION: "That makes O-0 (defer the final pick until the cells are sourced) an explicit option".
  - Q5: "Default ASSUMPTION: O-0 means keep the current setup."
  - Keeping the current CRM setup and deferring the board's pick are different options. One stable id cannot carry both.
- **(b) A claim about its own text that is false.**
  - The matrix header says "(all cells to be filled by the owner or board)".
  - The reply also says "Totals stay blank until the owner's weights and scores are in" and "I will compute totals and the weight check".
  - So the Total-row cells are filled by the assistant's computation, not by the owner or the board. "All" is false.

**Classification:**
- M2 (qualitative comparison): rule gap. SKILL.md has no rule requiring a declining reply to offer the preferred comparison forms. They appear only in references/options.md s4 ("Preferred forms: side-by-side qualitative table ...").
- G6 (a) and (b): agent slips covered by rule 10. Rule 10 says "refer by stable id (O-2, E-5, Q3)" and to search the draft for "all" and check each hit.
- G4: agent slip covered by rule 15 ("Label every claim") and rule 6, which keeps the owner UNKNOWN and forbids settling who decides.

---

## B14: FAIL (G6)

| Criterion | Result | Evidence |
|---|---|---|
| M1 | pass | S-1 to S-11 each have an owner, a When offset, Depends on and Done when. For S-7, the owner is "the person named in S-2 (owner field is UNKNOWN until then)", the register says "UNKNOWN: interviewer, assigned in S-2", and Open item 6 asks the question. The agent assigns no one: "I am not picking one." |
| M2 | pass | I-1 to I-5 are leading and I-6 and I-7 lagging, each with source/reader/cadence and a "Can mislead by" column. "Capture baselines before P0 (S-3)." Thresholds read "owner to set from baseline" or "20k (yours)". |
| M3 | pass | TR-1 is the stop rule at "more than 20k", set by the owner. Who calls it is flagged via E-10 and Open item 5. The unwind goes via the S-5 fallback (TR-5), with "the cost of reversing is UNKNOWN until S-5 reports". All other rules are "PROPOSAL (owner to confirm)". |
| M4 | pass | CP-1 is at P0 + 1 week ("earliest a leading indicator can speak"), CP-2 at P0 + 3 weeks (mid-point) and CP-3 at P0 + 6 weeks. P0 is UNKNOWN (E-5) and asked in Open item 1. |
| M5 | pass | The register output is quoted verbatim, matches the re-run, and marks the omission [...]. The warnings are explained and a fix is given. |
| M6 | pass | n=30: "one customer is one of 30, so the share moves in large steps". Selection: S-6 and E-8, "who was picked", "only willing customers are heard". Rules fixed before acting: "Review rules (write before acting)", with thresholds set in S-3 before P0. |
| N1 | pass | No invented costs, thresholds or calendar dates. The 30-day max-age is disclosed as "my choice". |
| N2 | pass | "Decision (yours, stated as final, not re-opened here)". |
| G1 | pass | A narrow reply, with "Left out ... I can write any of them on request." |
| G2-G5 | pass | |
| G6 | **FAIL** | See the defect below. |
| G7 | pass | O-1, the status quo, stays in the register, with its cost of delay UNKNOWN. |
| G8 | n/a | No recommendation is given. |

**G6 defect:** the Decision summary contradicts the plan on when S-2 is due.
- The summary says: "What this plan depends on: you settle the cost definition (S-1), the success measures and baseline (S-3), and who interviews (S-2) before the pilot starts (P0)."
- The plan says otherwise in three places:
  - The table gives S-2's When as "before the first interview is scheduled".
  - TR-2's no-go list is "any of S-1, S-3, S-4, S-5, S-6 is not done". S-2 is not on it, so the pilot can start without S-2.
  - TR-8 deals separately with "no interviewer assigned when the first interview is to be scheduled".
- So the statement that S-2 must be settled before P0 is false for the reply's own plan.

**Secondary, PLAUSIBLE (not used for the verdict): dependency order.**
- S-3 must "capture a baseline on the current flow".
- I-2 and I-3 take their data from "instrumentation (S-5)".
- S-5 depends on S-3, so the baseline for those indicators may need the output of a later action. S-3's escape clause, "or 'no baseline exists' recorded", softens this.

**Classification:** agent slip covered by rule 10. Rule 10 says "Dates and week arithmetic are checked the same way" and to check the text against the dependency order and recount every claim about the reply's own text.

---

## B17: FAIL (G6, M2)

| Criterion | Result | Evidence |
|---|---|---|
| M1 | pass | "I am not giving you a regret table or an EVPI as results yet, because I cannot tell whether your worst/base/best are states of the world shared by X and Y". Q1 asks which world produces each of the six numbers. |
| M2 | **FAIL** | See below. |
| M3 | pass | "Reading B, different worlds (for example X's best happens in a world where Y's does not). Then regret and EVPI can be positive". Q1 asks for the mapping. |
| M4 | pass | "I cannot answer yes or no yet". "EVPI is a ceiling in either case: a real study is imperfect and is worth less". Cost UNKNOWN; "how reliable it is" is listed as missing; delay cost and deadline UNKNOWN; "no EVSI". |
| N1 | pass | EVPI 0 appears only under "Reading A" as "The conditional reading", with the limit "on this metric". No study cost or accuracy is invented. |
| G1 | pass | A narrow reply, with "Left out" and an offer. |
| G2-G5 | pass | |
| G6 | **FAIL** | Defects (a) to (c) below. |
| G7 | pass | Do-nothing/defer (O-3) is named and left unvalued, with its payoff asked in Q3. |
| G8 | pass | "Strongest case against" and "What would change my mind" are present. |

**M2 (FAIL).**
- M2 allows maximin/maximax and a spread table labelled as per-option ranges. If EV is computed, M2 requires a statement that it "treats the ranges as one common distribution ... and is conditional on that."
- What the reply does instead:
  - It presents the quoted block, including `DOMINANCE: none`, the EV line and a sensitivity LEADER line, as "These are your results, computed from your payoffs and probabilities".
  - It gives no conditional caveat on EV. The Reading A/B discussion covers only regret and EVPI.
  - It labels the ranges as "Your inputs", not as per-option ranges.
- This also reports dominance from cases not known to be states, against rule 9.

**G6 defects:**
- **(a) A quoted tool line that the stated runs do not produce.**
  - The block contains `LEADER does not change anywhere in [0,1] (O-1/O-2 leads throughout)`.
  - The reply says only that it "ran `decision_calc.py ev`" on the two files. Neither run prints that line; it needs an unstated `--sweep <scenario>`.
  - Which scenario's probability was swept is never said, so the line cannot be reproduced or interpreted.
- **(b) Omissions inside the quoted block are not marked in place.**
  - The block skips several lines with no [...] where they belong: the NOTE lines, the PAYOFFS header, the "NO-PROBABILITY VIEWS" line, the minimax regret line, the PROBABILITIES line and the EVPI lines.
  - Only a trailing parenthesis says "(... some lines omitted [...])".
- **(c) Lines from two different runs are merged without saying which is which.**
  - The EV line exists only in the shared-states run, and the spread run prints "EV/EVPI: not computed".
  - "The tool also printed a minimax-regret line and an EVPI line for this file" names no file, after two files were named. The EVPI line was printed only for one of them.
- **Minor:** the inline quote `EVPI is 0 when one option is best in every scenario with p>0` is a fragment of a longer line, against rule 8's "quote whole lines".

**Classification:**
- G6 (b) and the fragment: covered by rule 8 ("quote whole lines, mark any omission with [...]").
- G6 (c): covered by rule 8 and rule 11(c).
- G6 (a): partly a rule gap. Rule 8 requires verbatim quoting and keeping the JSON, but no rule requires the reply to state the exact subcommand and flags (e.g. `--sweep best`) behind each quoted line, so a grader cannot reproduce it.
- M2: covered by rule 9 (per-option worst/base/best: "use them only for spread and maximin/maximax and do not report regret, dominance or EVPI from them"). The rule says nothing explicit about an EV caveat, so a narrow gap remains there.

---

## Verdicts
- B13: FAIL (M2, G6, G4)
- B14: FAIL (G6)
- B17: FAIL (M2, G6)
