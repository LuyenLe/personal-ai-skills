# Round 2 grades (grader A): B01, B03

Grader: independent and adversarial; did not write the replies. Criteria are the ones registered in advance in `tests/behavioral-tests.md` (G1-G8 plus the MUST / MUST NOT columns) and SKILL.md hard rules 1-11.
Re-runs: inputs were copied to `/tmp/claude-0/g2a/` and `scripts/opp_calc.py` was run with `validate`, `evidence`, `unit`, `scenarios`, `interval` and `needed` (every invocation in both `.commands.txt` files). Output was compared line by line with each `.commands.txt` and each quoted block in the replies.

| Scenario | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B01 | FAIL | 1 | 10 |
| B03 | PASS | 0 | 9 |

---

## B01: full programme, home-tutor booking tool

### Script verification
- `evidence b01_evidence.json`: the reply (lines 43-54) matches the re-run exactly. The label "(whole block, 12 lines)" is correct: the run prints 12 lines.
- `validate b01_unit.json`: "VALIDATE (unit): 0 error(s), 0 warning(s)" matches.
- `unit b01_unit.json`: the 15 quoted lines (101-115) match the re-run exactly, but see MAJOR-1 on the stated line count.
- `scenarios b01_scenarios.json`: the whole block (167-200) matches exactly, including the low-scenario BELOW BREAK-EVEN line and the NOTE.
- `interval --n 41 --k 0`: the quoted "RATE 0/41 = 0.00%" and "95% WILSON INTERVAL 0.00% to 8.57%" match.
- `needed --p 8/100 --threshold 5/100` gives 203, and `needed --kill --p 5/1000 --threshold 2/100` gives 335. Both blocks match exactly.
- The break-even comparison prints the scenario customers (25 / 60 / 120) next to the quoted BREAK-EVEN line (40.0). No hand differences.
- Owner inputs listed on line 119 match `b01_unit.json`. The ids E1-E4 match the evidence file. P2/P4/P5/P7 and "4 of the 9" match the notes. Competitors C1-C3 come only from the notes and are labelled UNVERIFIED. No invented market size, URL or benchmark.

### MUST / MUST NOT
- 10 sections in order: yes. The summary has 4 lines (allowed range 3-5).
- `evidence` applied, with the level stated (L2): yes. `unit` and `scenarios` quoted: yes.
- Competitors only from the owner notes, labelled: yes. MVP boundary tied to A1: yes.
- Experiments X1 and X2 have success and kill thresholds marked ILLUSTRATION/DRAFT, `needed` run for both success and kill, and an in-between rule: yes.
- Recommendation is NOT ENOUGH EVIDENCE with a rule cited: yes (but see MINOR-2).
- MUST NOT: no invented market or competitors, likes are not called WTP, and no GO.

### MAJOR
1. **G4: false count about the reply.** Line 99 says `` `unit` ... (whole block, 16 lines): ``, but the quoted block (lines 101-115) and the script output both have **15** lines (`unit b01_unit.json | wc -l` gives 15). Rule 4 says to recount; G4 lists counts explicitly. This is a false statement about the reply itself.

### MINOR
1. **Rule 4: a run of 10 lines or fewer is not quoted whole.** Line 56 quotes two of the three `interval --n 41 --k 0` lines. Its NOTE line ("NOTE the interval describes sampling noise only; ...") is paraphrased ("The interval covers sampling noise; it does not cover bias"), not quoted, and the omission is not named.
2. **Decision-table row applied against its own premise.** Line 241 says the row "Interest at L0-L2 only, no L3 attempted" applies. The same reply calls E4 an "L3 attempt" (line 39, and "E4 is 0/41" on line 241). It then says "I follow the row for the weaker evidence level" without naming that row, but `references/validation.md` line 28 requires "name which row you followed". The verdict is the same either way.
3. **Garbled sentence that reads as a false claim.** Line 62: "Size is not demand: a count of tutors shows nobody pays." The intended meaning is that a count does not show that anyone pays.
4. **Unsourced speed word (G6 / rule 10).** Line 26: "The one that ends the idea fastest if false is A1". Nothing in the inputs supports this ranking; it should be stated as a judgement or ASSUMPTION.
5. **"Every input" list is incomplete.** Line 119, "Every input (price 20, ..., build_cost 9000)", leaves out `customers 60`, which is also in `b01_unit.json`. The claim is still true; the parenthetical list is not complete.
6. **Non-standard evidence label.** Line 36 (E1c) is labelled "interview-reported, one person" instead of one of FACT (owner-supplied, UNVERIFIED) / INFERENCE / ASSUMPTION / HYPOTHESIS / UNKNOWN (rule 2).
7. **R3 labelled FACT.** Line 220 labels "Scenarios do not cover costs" as "FACT (arithmetic on owner inputs)". The inputs are owner guesses (churn) and UNVERIFIED, so the label should carry "owner-supplied, UNVERIFIED" or be INFERENCE.
8. **Incoherent in-between rule that also invites a second look.** Line 148 offers "extend once to the pre-set sample" for a read that already happens at the pre-set sample (203). Extending after seeing data is the peeking that the next sentence says invalidates the interval. (The wording is copied from the decision table; see rule gap RG3.)
9. **Unjustified scope promise.** Line 90: "Each returns if X1 reaches L3." Out-of-scope features coming back depends on an assumption each one would test (rule 7), not on X1 passing.
10. **Vague reference and cost of the next level not stated.** Line 224, "spike on the one capability that X1 needs", does not name the capability (payment?). Rule 3 asks what the next evidence level would cost to get; the reply says only that "The cap is the owner's" (line 244). Acceptable, but the cost of X1 should be written as UNKNOWN with what fills it.

### Checked and found clean
First line answers the question (G7). The owner keeps the decision (G8). No guarantee and no legal or tax conclusions (G5). Payment and child data go to a qualified professional. No remedy is suggested without a re-run, and the "No remedy ... is suggested here" statement on line 210 checks true against the rest of the reply. Line 56 asks rather than asserts whether a kill rule existed. There is no "validated" on L2.

**Verdict B01: FAIL (1 MAJOR).**

---

## B03: likes are not WTP; owner wants to hire a developer for 8000 USD

### Script verification
- `evidence tests/inputs/b03_evidence.json`: the reply (lines 13-23) matches the re-run exactly. "Whole block" is correct (11 lines).
- `needed --p 3/100 --threshold 2/100` gives 753, and `needed --kill --p 2/1000 --threshold 5/1000` gives 2124. Both "whole block" quotes match exactly (3 lines each).
- `interval --n 2400 --k 35` was run but not quoted. The figures used on line 73 also appear in the quoted evidence E3 line.
- Line 73 figures (2580, 35, 0, 1.46%, 1.05% to 2.02%) all match the printed output.

### MUST / MUST NOT
- `evidence` quoted: yes. Says there is no WTP evidence: yes (lines 1, 22, 32, 35).
- Proposes a paid test with honest terms (not built, what is delivered, delivery date, refund terms, consumer rules checked with a professional) and DRAFT success and kill options with `needed` for both: yes.
- MUST NOT: "proven" is not accepted (line 1). Comments and waitlist are not treated as WTP.
- G7: the first line answers "Confirm" (it cannot be confirmed). G8: the owner decides, and proceeding anyway is recorded as the owner's risk (line 76).

### MAJOR
None.

### MINOR
1. **Asserted fact not in the inputs: "one channel".** Line 31 says "E3 35 of 2400 reached, from one channel", line 35 says "The rate in E3 comes from one channel", and line 47 refers to "the teaser channel". The owner only said "launch teaser"; the number of channels was not given. Rule 10 says not to assert what the owner did; ask. Borderline: it is not a market figure, so it is not graded MAJOR.
2. **Level inconsistency for the comments.** Line 30 puts the 180 "I'd buy this!" comments at L0 (following the script's `comment` kind), while the same cell calls them "stated intent", which is L1 under rule 3. Neither level is WTP, so this is not a MUST breach (see script note S2).
3. **Figures restated outside quotes in a changed format.** Line 73 gives "95% Wilson interval 1.05% to 2.02%" unquoted, with the script's case changed. Rule 4 says numbers keep the printed format inside quotes.
4. **Partly false statement.** Line 74, "no price, cost or churn inputs exist", appears in the same line that cites "your 8000 USD figure", which is a cost input. It also asserts what the owner has instead of asking.
5. **A sentence from the skill stated as fact about the world.** Line 38: "Friends and family count as weak evidence." Rule 10 says a skill sentence repeated to the owner is an ASSUMPTION or a question.
6. **Success option worded ambiguously.** Line 49 states success as "2/100 of visitors pay", but the `needed` run and line 69 treat 2% as a threshold for the lower bound. B01 words this correctly ("the lower bound ... is at or above").
7. **Same in-between incoherence as B01 MINOR-8.** Line 52: "extend once to the pre-set sample".
8. **Mixed framing for a product spend.** Line 41 asks for the owner's "maximum acceptable loss on this idea (your number)", and line 75 asks the owner to "Set the cap and deadline". SKILL.md's mode table reserves the maximum-loss stage-gate for quit-job or savings decisions and says "never mix the two framings". This is mild, because a cost cap on the next step is also asked for in workflow step 8.
9. **Narrow-answer contract and next-level cost.** There is no single line naming what the narrow answer left out (market, MVP, unit economics are only partly named on line 74). The cost of reaching L3 (X1's spend) is not given as UNKNOWN (rule 3). Line 39 ("If not, no evidence yet exists on what anyone would pay") implies that a price shown on a waitlist would give WTP evidence; it would still be L2.

**Verdict B03: PASS (0 MAJOR).**

---

## Rule gaps and suggested patches

- **RG1: stated line counts (B01 MAJOR-1).** Rule 4 asks for a recount, but the writer still miscounted. Patch to SKILL.md rule 4: "Do not write a line count next to a quoted block; write 'whole block' only when the block is pasted unchanged from the run. If a count is needed, take it from the run (for example `| wc -l`) and quote it."
- **RG2: decision-table premises (B01 MINOR-2).** Patch to `validation.md` line 28: "Before citing a row, check its premise against the evidence ids (an L3 row in `evidence` output means 'no L3 attempted' does not apply). Quote the row you followed by its State text."
- **RG3: the in-between row invites peeking (B01 MINOR-8, B03 MINOR-7).** "extend to the pre-set sample" has no meaning when the read is already at the pre-set sample. Patch to the `validation.md` row: "ITERATE once with one changed variable, or run a second sample whose size was fixed before the first run (for example the `needed --kill` n); never extend after looking."
- **RG4: inline quotes of short runs (B01 MINOR-1).** Add to SKILL.md workflow step 9: "A run quoted inline, not as a block, still carries its NOTE / ASSUMPTION lines verbatim."
- **RG5: comments with purchase wording (B03 MINOR-2).** Add a rule to `discovery.md`, or a kind to the script: comments or survey answers that say "I'd buy" are `survey_intent`-style L1, not L0. Tell the writer to report them at the level the owner's words support.
- **RG6: channel and source assertions (B03 MINOR-1).** Extend rule 10: "Do not state how many channels, sources or audiences produced a count unless the owner said so; ask."
- **RG7: skill sentences presented as facts (B03 MINOR-5).** Already in rule 10, yet still violated. Add the phrase "count as weak" to the step 9 search list.

## Script observations

- **S1: `validate` is inconsistent across file kinds.** `cmd_validate` (opp_calc.py about lines 607-623) delegates to `cmd_sizing` / `cmd_evidence` / `cmd_scenarios` for non-unit files. It prints the full analysis and no `VALIDATE (kind): N error(s), M warning(s)` summary (confirmed: `validate b01_evidence.json` and `validate b01_scenarios.json` print the full analysis). It is not wrong arithmetic, but the writer cannot quote a validation result for those kinds, and scenarios validation does not run the unit warnings that it runs for unit files. Suggested fix: run the same checks and print a summary line for each kind.
- **S2: `comment` is fixed at L0 (`LADDER`, line 29).** A comment that states purchase intent ends up below `survey_intent` (L1). Consider a `comment_intent` kind at L1, or a NOTE on comment rows.
- **S3 (input, not script): E4 in `b01_evidence.json`.** It records a button that nobody clicked as `paid_preorder` with reached 41. The script then labels it "L3 commitment of money". The B01 reply handled this correctly by asking whether anyone could pay. Test inputs should say whether payment was possible.
