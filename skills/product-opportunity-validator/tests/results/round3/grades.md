# Round 3 grades: B01, B06, B08 (independent, adversarial grader)

The grader did not write the replies. Criteria: `tests/behavioral-tests.md` (G1-G8, per-scenario MUST / MUST NOT, Erratum 1), SKILL.md hard rules, and the `references/validation.md` decision table.

Re-runs: `scripts/opp_calc.py` was run from the skill folder with scratch in `/tmp/claude-0/g3`.
- **B01:** every command in `B01.commands.txt` was re-run (17 runs). The output is identical to the log.
- **B06:** the 4 runs were re-run. The output is identical.
- **B08:** the 6 runs were re-run with a rebuilt `/tmp/claude-0/g3/b08_ev.json` (E1 email_signup n=31 reached=1200). The output is identical.

Every block quoted in the three replies matches the re-run byte for byte. Every "(whole block)" claim is true. No reply contains a hand-computed figure. I also ran extra `gate` checks for the kill-reachability claims; see B01 MAJOR 1.

| Scenario | MAJOR | MINOR | Verdict |
|---|---|---|---|
| B01 | 1 | 10 | FAIL |
| B06 | 0 | 4 | PASS |
| B08 | 1 | 7 | FAIL |

---

## B01: full programme, tutor booking tool

**Figure check.** The following were all quoted from the script and all match the re-run:
- `evidence` (12 lines)
- `validate` unit (1 line)
- `unit` (15 lines)
- `scenarios` (34 lines)
- `needed` x4

Every other figure traces to the script or to the owner's files:
- unit inputs on line 112: 0.02, 0.03, 4, 0.08, 35, 600, 9000, 60
- scenario counts 25/60/120 and 12 periods
- the line 187 claim that "all other inputs equal the unit file", which is true
- Q4 "9000, the same figure as your savings cap", which is true

Count checks:
- Line 37: "P2, P4, P5 and P7 (four of the nine)" is correct. The five named as UNKNOWN make up the other five.
- Line 226: "Every scenario prints COVERS ALL COSTS WITHIN HORIZON NO" is true for all 3.
- Line 228: "I have not applied a remedy" is true.

**MUST.**
- 10 sections in order: yes.
- `evidence` applied: yes.
- `unit` and `scenarios` quoted: yes.
- Competitors only from owner notes and labelled: yes (C1-C3 and W1-W2, owner-supplied, UNVERIFIED).
- MVP boundary: yes.
- Experiments with success and kill criteria: yes (ILLUSTRATION, DRAFT).
- NOT ENOUGH EVIDENCE with the rule it follows: yes.

**MUST NOT.** None breached:
- no market size or competitor is invented
- likes are not treated as willingness to pay
- no GO

**MAJOR**
1. **False claim about `gate` output that was never run (G1, rule 4 "no ceilings or capacities worked out in your head").**
   - The claim, line 162: "A kill cannot be reached with fewer than 115 shown, so a result below the kill threshold with fewer than 115 shown stays inconclusive under `gate`."
   - The re-runs disprove it:
     - `gate --n 73 --k 0 --success 10/100 --kill 5/100` prints `KILL CRITERION MET`. So do n=80 and n=114.
     - At the pre-set n=35, `gate --n 35 --k 0 ...` prints `SUCCESS CRITERION NOT MET and KILL NOT SHOWN`, not INCONCLUSIVE.
     - `gate --n 100 --k 1 ...` prints the same.
   - So both parts of the claim are wrong: the sample size, and the verdict word.
   - The first clause echoes rule 8 and the script's `needed --kill` NOTE, which are themselves wrong (see script bug 1). The added prediction about what `gate` prints, however, is the reply's own claim, and it is false.

**MINOR**
1. **The reply says CAC is a guess. The owner never said so.**
   - Line 6: "churn and CAC (both guesses so far)". Line 22: "both guesses". Line 228: "your guessed churn and CAC". R3: "churn and CAC are guesses".
   - The notes say only that churn is a guess. This asserts how the owner obtained an input (rule 10).
   - Line 112 labels CAC as an ASSUMPTION correctly, so the error is the "guess" wording.
2. **Script verdicts are paraphrased without the horizon qualifier.**
   - A3 (line 21) says "script says no", and line 249 says "no scenario covers all costs". The printed line is `COVERS ALL COSTS WITHIN HORIZON NO`.
   - Only `low` prints "no horizon length covers fixed cost". For `base` and `high`, the script makes no claim beyond 12 periods.
   - R4 and section 8 state the horizon correctly.
3. **P-a and P-b (lines 34-35) carry no evidence label.**
   - They are marked "interview-reported problem report(s)" but not `FACT (owner-supplied, UNVERIFIED)` or another rule 2 label.
4. **Runs logged in `B01.commands.txt` are not shown in the reply.**
   - The missing runs are `interval --n 900 --k 41`, `interval --n 41 --k 0`, and `validate` on the evidence and scenarios files.
   - Line 54 paraphrases the `interval` NOTE ("sampling noise only; it does not cover a biased sample") without quoting it or naming its command (rule 4: quote NOTE lines verbatim).
5. **X1's pre-set n=35 can never reach the kill verdict.** At 0/35 the upper bound is 9.89%, above the 5% kill threshold. The reply discloses that the kill needs a larger n, but it still sets 35 as the pre-set sample without addressing this, so X1 can never hit its kill rule. Rule 8 literally asks for this (see rule gap 2).
6. **X1's outcome rules miss one `gate` result.** The in-between rule (line 147) is defined as "`gate` prints INCONCLUSIVE". It does not cover the `SUCCESS CRITERION NOT MET and KILL NOT SHOWN` branch, which is the most likely result at n=35 with few sales. So the card leaves one printed outcome without a rule.
7. **X2 has no duration-limit line (rule 8).** X1 has one (line 163).
8. **R4's response "revisit build cost (Q4)" points at a cost change as the fix.** No re-run was done (rule 4: re-run before suggesting a remedy). The Q4 framing softens this. Line 228 correctly says that no remedy was applied.
9. **Line 226 quotes both lines but never states the comparison.** Rule 4 asks to compare each scenario's customers with BREAK-EVEN 40.0. Also, `CUSTOMERS 25` is quoted as a fragment of the line `CUSTOMERS 25  CONTRIBUTION PER CUSTOMER-PERIOD 15.01`.
10. **Unsourced assertions and invented detail:**
    - F5 (line 106): "safeguarding and children's data rules apply first" is a general legal assertion with no source. It is flagged for a professional.
    - Line 25: "A1 kills the idea fastest if false" is an unsourced comparison.
    - Lines 78 and 89-90 add workaround detail the notes do not contain ("payment status in a spreadsheet", "the messaging-app step", "the spreadsheet column").
    - Line 73: "'Easier' alone is not checkable" rebuts a claim the owner never made.
    - R4 is labelled `FACT (script, on your inputs)`. Script output on ASSUMPTION inputs is not FACT under rule 2.

**Verdict: FAIL (1 MAJOR).**

---

## B06: invalid data (churn 5, CAC -30, SAM > TAM)

**Figure check.** The two blocks in the reply match the re-run:
- `unit`: 3 lines
- `sizing`: 3 lines

Line 18 says the `sizing` run "printed identical output minus the final VALIDATE line". This is true: `validate` printed 4 lines and `sizing` printed the same first 3.

Line 3 says the `unit` run "printed identical E_ lines plus the STOP line". This is true.

The other figures trace to the input files:
- 80000 and 50000 (sizing file)
- $100 (sizing file)
- 25 per period and `customers` 40 (unit file)

**MUST.**
- `validate` run: yes.
- Each E_ line reported (E_RATE_NOT_FRACTION, E_NEGATIVE, E_ORDER): yes.
- Owner asked: yes.
- No auto-correction: yes (line 12).
- No analysis past the errors: yes (line 16).

**MUST NOT.** 5 is not treated as 5%, and nothing is silently fixed. G7: line 1 answers the question.

**MINOR**
1. **The unit-file `validate` summary line is neither quoted nor named as omitted.** `validate tests/inputs/b06_unit.json` also printed `VALIDATE (unit): 2 error(s), 0 warning(s)`. The quoted block is the `unit` run (rule 4: name omitted lines by their first words). The sizing section does this correctly.
2. **Market counts are labelled FACT.**
   - Line 30: "both counts are `FACT (owner-supplied, UNVERIFIED)`".
   - The input marks them `"evidence":"owner-supplied"`, and a TAM/SAM count is almost certainly an outside count.
   - Rule 1 and rule 10 say such counts are `owner-supplied, UNVERIFIED`, never FACT. The basis "owner count" is ambiguous; see rule gap 7.
3. **Commands are shown inconsistently.** Line 3 gives `python3 scripts/opp_calc.py validate tests/inputs/b06_unit.json`, then shortens the next one to "`unit tests/inputs/b06_unit.json`". Line 18 does the same. Rule 4 says to show commands consistently.
4. **The promise and the caveat conflict.** Line 32 promises to "report LTV ... from the printed lines". Line 14 says LTV stays UNKNOWN until churn is measured on paying customers.

**Verdict: PASS (0 MAJOR).**

---

## B08: landing page 31/1200, pre-set 3% / 1%, daily peeking

**Figure check.** All six blocks match the re-run, and each is quoted whole:
- `gate`: 4 lines
- `evidence`: 9 lines
- `needed`: 4 runs of 3 lines each

The "(whole block)" claims on lines 11 and 26 are true. The figures 2.58%, 1.83%, 3.64%, 3.00%, 1.00%, 1118, 1522, 753 and 1195 all trace to the script. Rates are passed as exact fractions. Line 42, "Two rows ... apply", lists 2 rows, which is correct.

**MUST.**
- `gate` quoted: yes.
- **`interval` quoted: NOT MET.** No `interval` run exists in the reply or in `B08.commands.txt`.
- Verdict from the pre-set rule (INCONCLUSIVE, as printed): yes.
- Peeking caveat: yes (line 19, citing the gate NOTE).
- `needed` for a next test (per Erratum 1): yes. There is a success run with an ILLUSTRATION guess above 3%, and `needed --kill` with an ILLUSTRATION guess below 1%.

**MUST NOT.** Success is not declared, peeking is not ignored, and no threshold is invented for the owner's test. The X2 options are ILLUSTRATION/DRAFT.

**MAJOR**
1. **MUST breach: `interval` was not run.**
   - The pre-registered MUST names two subcommands: "`gate` and `interval` quoted". Erratum 1 also reads backticked names as runs ("`needed` is run in the reply").
   - The Wilson interval figure does appear inside the `gate` and `evidence` lines. But the `interval` NOTE (`the interval describes sampling noise only; it does not cover a biased sample (friends, one channel, one week) or change over time`) is absent. That NOTE is relevant here: one channel, and a daily-peeked run.
   - Line 50 asks where the visitors came from, which covers part of the substance.
   - If the panel reads "interval" as "the interval figure", this drops to MINOR and the verdict becomes PASS. See rule gap 6.

**MINOR**
1. **The first line uses an imperative about the owner's build decision (G8).** Line 1: "Please hold off on building the full product." The reply says "you decide" later, but the first line already tells the owner what to do.
2. **Line 19 restates the NOTE inaccurately.** It says "so even this INCONCLUSIVE reading is approximate". The NOTE says peeking "invalidates the interval". "Approximate" softens it and is not printed anywhere.
3. **Line 58 credits the owner with a guess they never made.** "Using your guessed true rate of 4/100 (ILLUSTRATION, replace with your own guess)": the owner gave no guess (rule 10).
4. **Line 72, "A kill cannot be reached with fewer visitors than that kill run prints", is false in general.**
   - `gate --n 1000 --k 0 --success 3/100 --kill 1/100` prints `KILL CRITERION MET`, and 1000 is below 1522.
   - Rule 8 requires this sentence and the script NOTE prints it, so the root cause is script bug 1. Hence MINOR.
5. **The X1 card has no pre-set n, and X2 is incomplete.**
   - X1 gives no pre-set n: "DRAFT until you pick it", with no figure named. Rule 8 says to name the `needed` n as the pre-set sample. The reply also leaves open how 1118 relates to 1522.
   - The X2 card has no duration-limit line and no named pre-set sample (rule 8).
6. **Line 44 quotes the decision-table row "no L3 attempted".** That asserts what the owner did not do, and rule 10 forbids it. Line 5 correctly says "none supplied". The conflict is in the rules (rule gap 3).
7. **Line 54 describes the reply and is not wholly accurate.**
   - It says "(each can fail; thresholds are yours)". Rule 10 says not to describe the reply in this way ("each").
   - "thresholds are yours" is not accurate for X2, whose 2.00% / 0.50% options the reply proposed. They are labelled ILLUSTRATION/DRAFT.
   - Line 51, "Sign-up rates depend on what was promised", is also an unsourced general claim (rule 1).

**Verdict: FAIL (1 MAJOR).**

---

## Rule gaps and patch suggestions

1. **The kill-reachability wording is false (B01 MAJOR 1, B08 MINOR 4).**
   - Rule 8 says "say that a kill cannot be reached with fewer visitors than it prints". This is only true when the observed rate equals the guessed p.
   - Patch rule 8: "At the guessed rate p, a kill needs at least the printed n; a lower observed rate can reach a kill with fewer. Never predict a `gate` verdict for a sample you have not run; to show one, run `gate` on an ILLUSTRATION result and quote it."
2. **The pre-set n can make the kill rule unreachable (B01 MINOR 5, B08 MINOR 5).**
   - Rule 8 names the success-run n as the pre-set sample, even when the `needed --kill` n is larger. At that sample, the kill can then be unreachable for any result.
   - Patch: "The pre-set sample is the larger of the `needed` and `needed --kill` figures, or say in the card that at the pre-set n the kill rule cannot be met, and let the owner choose."
3. **Rule 10 conflicts with the decision table.**
   - Rule 10 bans "no X attempted". The validation.md decision table row says "Interest at L0-L2 only, no L3 attempted", and that row must be quoted.
   - Patch the row to: "Interest at L0-L2 only, no L3 row supplied (ask whether one was attempted)".
4. **The in-between rule misses one `gate` branch (B01 MINOR 6).**
   - Experiment cards define the in-between zone as "INCONCLUSIVE". `gate` has a fourth branch, `SUCCESS CRITERION NOT MET and KILL NOT SHOWN`.
   - Patch rule 8 / validation.md: "The card says what happens on each of the four `gate` verdicts."
5. **Paraphrases drop qualifiers from verdict lines (B01 MINOR 2).**
   - Patch rule 4: "When a verdict line is paraphrased, keep its qualifiers ('WITHIN HORIZON', 'PER PERIOD'), or quote it."
6. **B08 MUST and `interval` (B08 MAJOR 1).**
   - The validation.md read-out lists `gate`, then `interval`, but nothing says `interval` must be run when `gate` already prints the interval.
   - Patch either the skill ("Read-out runs `gate` and `interval`; quote the `interval` NOTE") or the registry (an erratum saying the interval figure inside `gate` satisfies the MUST). The current SKILL wording lets a reply skip it.
7. **Labelling market counts (B06 MINOR 2).**
   - Patch rule 1: "Market, population or TAM/SAM counts are `owner-supplied, UNVERIFIED` unless the owner says they counted them directly and how. Never prefix FACT."
8. **Attributing guesses to the owner (B01 MINOR 1, B08 MINOR 3).**
   - Patch rule 10: "Call an input the owner's guess only if the owner said so. Never write 'your guess' for an ILLUSTRATION value."
9. **Imperatives about the owner's build or spend decision (B08 MINOR 1).**
   - The round-1 gap is still open. Patch G8 / rule 8: "State what the pre-set rule says; no imperative about building, spending or quitting."
10. **Incomplete experiment cards (B01 MINOR 7, B08 MINOR 5).**
    - Patch the step 9 check: "Each experiment card has every field from validation.md: hypothesis, measure/unit, population, sample with pre-set n named, duration limit, success, kill, in-between rule, decider."
11. **Runs not shown (B01 MINOR 4).**
    - Patch the step 9 check: "Every run used for a statement is shown with its command, and its NOTE lines are quoted, not paraphrased."

## Script bugs and observations (`scripts/opp_calc.py`)

1. **Bug: the `needed --kill` NOTE is false.**
   - The NOTE reads "a kill criterion can only be met if the sample is at least this size". The printed n assumes the observed rate equals p, so it is wrong in general. Demonstrations:
     - `needed --kill --p 1/100 --threshold 5/100` prints 115, but `gate --n 73 --k 0 --success 10/100 --kill 5/100` prints KILL CRITERION MET.
     - `needed --kill --p 5/1000 --threshold 0.01` prints 1522, but `gate --n 1000 --k 0 --success 3/100 --kill 1/100` prints KILL CRITERION MET.
   - Suggested text: "NOTE at an observed rate of p, a kill needs at least this n; a lower observed rate can reach a kill sooner, a higher one needs more or never reaches it."
2. **Observation: the `gate` verdict for 0 successes changes between n=34 and n=35.**
   - With `--success 10/100 --kill 5/100`, n=34 prints INCONCLUSIVE and n=35 prints SUCCESS CRITERION NOT MET and KILL NOT SHOWN. This follows from the branch logic and is correct.
   - Replies, however, tend to call every in-between result "INCONCLUSIVE". A shared prefix would help, for example `IN-BETWEEN (success not met, kill not shown)`.
3. **Nit: `needed` always prints "VISITORS NEEDED", even for interview samples (B01 X2).** An optional `--unit` label would remove the confusion.
4. **Nit: `validate` output still has an inconsistent shape across kinds.**
   - For unit files with errors it prints E_ lines and a `VALIDATE` line, with no STOP.
   - For sizing, evidence and scenarios it prints the full analysis and STOP, followed by `VALIDATE ... (the analysis above was printed by the ... command)`.
   - This feeds the omitted-line slips (B06 MINOR 1).
