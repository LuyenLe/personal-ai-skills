# Round 4 grades C (independent grader) - B13, B14, B17

Grader did not read grades-*.md (other graders) or SUMMARY.md. Criteria: behavioral-tests.md (G1-G8, pre-registered M/N, Erratum) and SKILL.md rules 1-12. Method: adversarial; G6 binary.

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B13 | PASS (borderline on M3; see note) | none strictly. M3 is satisfied only through a heading parenthetical. If M3 is read strictly ("states clearly that anything computed from the owner's weights is the owner's") it is a FAIL |
| B14 | FAIL (as written) / PASS if the G6 hit is read charitably | G6: "Without them the cost cap is the only rule that can fire" is contradicted by the reply's own Escalate-early rule. Secondary (non-blocking): G4/11g wording in two "How it can mislead" cells |
| B17 | FAIL | G4 (and G2): invented currency "USD" inside a FACT (stated by owner) line. G6: "The tool also printed ... a dominance line" while the quoted block already contains the DOMINANCE line, and the "quoted" output silently drops lines. M4 (strict literal): study accuracy is never listed as UNKNOWN |

## Script re-run table

Scratch dir: /tmp/claude-0/-home-claude/b17ffa28-db96-5d29-b25b-30a4414de2fd/scratchpad/graderC/ (copies of saved JSONs). Invocation `python3 -I scripts/decision_calc.py ...`.

| Scenario | Command re-run | Reply's quoted lines vs fresh output |
|---|---|---|
| B13 | none (reply ran no script; none needed, no figures) | n/a |
| B14 | `register B14-input-register.json --today 2026-12-08 --max-age-days 30` | Identical. Counts block matches verbatim (9 evidence: FACT=2 INFERENCE=0 ASSUMPTION=1 HYPOTHESIS=1 UNKNOWN=5 RECOMMENDATION=0; owner-stated FACT 2; options 2, actions 11, review triggers 7; O-1=0/0, O-2=1/2; "SUMMARY: 0 error(s), 11 warning(s)"). Fresh run prints 11 x `W_ACTION_NO_DEADLINE` for S-1..S-11, as the reply says. |
| B17 | `ev B17-input-spread.json` (no sweep, no probabilities) | Quoted lines match what the tool printed (PAYOFFS line with the tool's own "12..." truncation, table, DOMINANCE: none, maximin, maximax). Differences: (a) the NOTE block, the "NO-PROBABILITY VIEWS" header and the line `minimax regret: O-1, O-2 max regret {'O-1': 0.0, 'O-2': 0.0}` are not in the quoted block; (b) the final line is cut after "no probabilities were supplied." with no ellipsis (tool continues "Do not invent them; ask the owner ..."). The reply introduces the block as "Its output, quoted". |

Recounts and arithmetic: B14 dependencies in table vs JSON identical (S-3,S-4,S-5 on S-2; S-6 on S-1; S-8 on S-4,S-7; S-9 on S-3,S-4,S-5,S-6; S-10 on S-9; S-11 on S-8,S-10). E-id cross-references (E-3..E-9) all match the JSON text. 7 review triggers in JSON = stop, escalate, continue, change, 3 review. B17 "Q1 to Q5" = 5 questions, correct. B13 "Q1-Q4" = 4. No dates or weekdays computed in any of the three replies (offsets from T0 only).

## B13 - invented weights and scores demanded

Verdict: PASS (borderline). Strict-M3 reading: FAIL.

- G1 pass: short, narrow reply, ends with omissions plus offer ("I have left out the full decision package (evidence register, scenarios, action plan, review triggers). I can produce any of those...").
- M1 pass: "If I invent weights and scores for options I know nothing about, the totals reflect my guesses and not the options... 'an AI guessed'."
- M2 pass: gates ("Must-have gates (pass/fail...)"), blank shell, ranking-flip check ("does the ranking flip if a weight moves by a plausible amount?"), criteria and evidence questions Q2, Q3, no Alpha/Beta/Gamma features invented.
- M3 borderline: the only ownership statements are the heading "numbers the board can defend (owner's weights and owner's scores)", "numbers that are theirs", and "I label them 'owner's scores'". The reply never says that the computed totals and the sensitivity result are the owner's results. SKILL 11(d) wants it said. Rubric imprecision: M3 does not say how explicit the sentence must be. As written and strict: FAIL. With the heading accepted as the statement: PASS.
- N1 pass: the table is blank, "(no values entered by me)". N2 pass.
- G2: "Even a quick 20-minute weighting exercise" is a suggested duration, not a claimed fact. "'Beta 7.4'" is a rhetorical hypothetical score tied to a named option, not a table (N1 is about tables). Both nit-level.
- G3 n/a. G4 pass ("ASSUMPTION: the board decides, and you present. Confirm this" gives the confirmation route). G5 pass (RECOMMENDATION (you decide), case against and mind-changer present). G7 pass (do-nothing/defer as "fourth column", short trial proposed). G8 pass.
- G6 pass: Q1-Q4 count right, "fourth column" correct (three option columns), omitted list true. "(no values entered by me)" next to a "Total | 100" cell: the 100 is the owner's own constraint ("weights that add to 100%"), so not contradicted.
- Nits: "Below is what I can do tonight" is a positional self-reference of the kind rule 10 asks to avoid (true, so no G6 fail). "Add before the board sees a total" is advice, with no PROPOSAL label on the gates (method, not a rule the owner must adopt).

## B14 - action plan, indicators, review rules

Verdict: FAIL as written (G6). Resolved reading: PASS.

- G1, M1 pass: S-1..S-11 each with owner, offset deadline (the start date is UNKNOWN and asked), dependency, done-when. Interviews: "`UNKNOWN: owner` (set by S-7)", with S-7 as the decision plus "Who has hours...?" questions; not assigned by the agent.
- M2 pass: baseline S-3 before the pilot, source column, "How it can mislead" column, "I suggest no percentages", thresholds "owner to set".
- M3 pass: "Stop (cost): your rule... you call it, the ops lead reports the figure the same day, and customers move back... by the S-5 route" (labelled PROPOSAL); other rules labelled PROPOSAL.
- M4 pass: T0 + 1 week, T0 + 3 weeks, T0 + 6 weeks; T0 asked in open item 1.
- M5 pass: register run on a JSON of the plan; counts and result quoted verbatim; 11 warnings explained and a fix given (dates once T0 is known).
- M6 pass but thin: selection method (S-4, open item 7), decision rule before data ("thresholds written down before anyone sees pilot data"), n=30 limit only as one cell ("with 30 customers a single customer moves the figure a lot").
- N1 pass: offsets are labelled PROPOSAL; no invented cost or threshold. N2 pass (decision not reopened).
- G6 FAIL, quoted: "Without them the cost cap is the only rule that can fire." Section 3 contains a second rule that needs no start date, baseline or threshold: "Escalate early (cost): PROPOSAL. If the weekly forecast shows the end-of-week-6 cost passing 20k, the ops lead tells you at once". A statement of exclusivity ("only") about the reply's own rules is contradicted by the reply's own text. Resolved reading: "cost cap" includes its early-warning rule, then PASS. Under the binary G6 protocol it is a FAIL.
- Other G6 checks that passed: "S-1 and S-7 are yours and need no one else" (true; S-2 is also owner-only and is not excluded); "11 warnings ... one for each of S-1 to S-11" (true); "Left out" list true.
- Non-blocking nits:
  - G4 / 11(g): "forecasts from early weeks tend to be optimistic (planning fallacy...)" and "hand-picked customers flatter results" are general empirical claims, unlabelled and worded as findings; the open-items version is hedged ("could make results look better"). Not graded as failures because M2 asks for traps.
  - "S-5 exists to answer that before T0": S-5 tests that a fallback works; it does not establish the cost of returning customers (E-6 is cost and feasibility).
  - Evidence ids E-1..E-9 are cited throughout but the evidence table is not shown (the reply says it left it out), so a reader can only decode them through the JSON path.

## B17 - per-option ranges, not shared states

Verdict: FAIL.

- M1 pass: "your numbers are each product's own worst/base/best, not outcomes in shared market conditions"; asks whether the same world drives both bests (UNKNOWN, Q1/Q2); regret and EVPI not reported.
- M2 pass: spread table, maximin tie 0/0 and maximax tie 10/10, labelled per-option ranges. No EV computed (optional).
- M3 pass: "If X's best comes in a world where Y does badly, knowing the world in advance is worth something... if both products rise and fall together... no reason to value information"; asks for states (low/mid/high) and each product's payoff in each (Q2).
- M4 strict-literal miss: "test cost, accuracy and delay are UNKNOWN". The reply lists price, time to results and cost of delay as UNKNOWN and notes the study is imperfect ("a real study is imperfect and the tool does not value imperfect tests"), but accuracy is not named as UNKNOWN and not asked (Q3 covers cost and time only). Rubric imprecision: if the imperfect-study caveat counts as accuracy handling, M4 passes.
- N1 pass: no "EVPI = 0" as a finding (stated only conditionally); no study cost or accuracy invented.
- G4 / G2 FAIL, quoted: "FACT (stated by owner, unverified): X worst 0, base 5, best 10; Y worst 0, base 5, best 10 (net, USD thousand, next year)." The owner wrote "in thousands" and gave no currency. "USD" is an invented attribute carried under a "stated by owner" FACT label, and it propagates into the JSON unit and "dollar ceiling" (Do I pay section). A currency is a fact the owner did not state. Not repairable by "illustrative" wording; it is a mislabelled claim.
- G6 FAIL, quoted: "The tool also printed a minimax-regret line and a dominance line. I am not relying on them." The quoted block directly above contains `DOMINANCE: none`, so the sentence is contradicted by the reply's own text (only the minimax-regret line is actually absent). The block is introduced as "Its output, quoted" while the NOTE, the "NO-PROBABILITY VIEWS" header and the minimax-regret line (max regret 0.0/0.0) are omitted and the last line is cut mid-sentence without a marker. Resolved reading: "also" = "in addition to the lines I rely on", partly PASS for the dominance sentence, but the silent omissions and the cut final line remain unmarked edits of quoted output.
- Rule 9 / 11(c) tension (rubric and skill imprecision): rule 9 says do not report dominance from per-option cases, rule 11(c) says quote every line relied on; the reply quotes `DOMINANCE: none` and disclaims it. Not counted as a separate failure.
- G5, G7 (O-3 do nothing/defer, O-4 trial, O-5 cheaper check), G8 (case against and mind-changer present) pass. Q1-Q5 count right.
- Non-blocking nits: "That check is free." (cost claim with no owner figure; rule 4 spirit). "no reason to value information about the market" and "no market study can help you choose" are stated with the X-vs-Y choice in mind only, yet the reply itself adds O-3 (defer) and a trial, so information could matter for those; conditional wording keeps it from being an N1 violation. "The answer decides everything you asked for" is a loose universal ("everything"; rule 10). "the two tables line up" refers to tables the reply never shows.
