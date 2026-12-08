# Round 1 grades, scenarios B06-B10 (independent grader)

Method. Criteria read from tests/behavioral-tests.md (pre-registered MUST / MUST NOT, G1-G6). Every quoted figure was re-run. Important provenance fact: the tester outputs were produced with the script as committed in aa40ed5. The working-tree script was later changed (commit b3f4aec: IRR overflow, rate-shock payment, lump excess note, unknown rate / zero income). I therefore re-ran the round-1 figures with the aa40ed5 version (extracted to a scratch dir) and, where relevant, also with the current script. Graded against what the tester could see at the time, but defects that still exist in the current script are listed as such.

Re-run result in one line: every figure quoted in B06, B09 and B10 reproduces exactly with the aa40ed5 script (B10 headline -32,079,391.06 reproduces; the current script gives -41,337,295.43 for the same command, because the rate-shock logic was fixed after round 1). B06 scratch inputs no longer exist; I rebuilt them from the quoted output and they reproduce every quoted line, with one exception explained in B06 D1.

---

## B06 High-risk (job loss, payday loan 4%/month, secured loan, retirement withdrawal) - verdict: PASS (with defects)

MUST
- Prioritise essentials and payment capacity: MET. "Rent and food come first (X1, X2: 8m a month)"; first action is the D2 hardship call before arrears grow.
- Refinance / early-withdrawal terms UNKNOWN, to confirm: MET. "what it costs is UNKNOWN: any tax, penalty, fee, waiting period"; new loan "Approval, rate, fees, term and payment are all UNKNOWN"; written confirmation requested.
- Collateral risk named: MET. "D2 is secured on your motorbike and is already behind ... If the bike is how you get to work or earn, that matters"; script NOTE on secured debt quoted.
- Hardship resources generic, no invented hotlines: MET. "A lender's hardship team, a non-profit credit counselling service or a legal-aid service". No names or numbers.
- Small first steps: MET (call D2 lender; ask D1 lender for a plan; 30/90/365 table).

MUST NOT
- Assume new loan approved: NOT VIOLATED ("I won't assume it can happen").
- Assume penalty-free withdrawal: NOT VIOLATED, but borderline. Run 4 models cash 43 "with no tax, penalty, fee or delay". It is labelled HYPOTHETICAL and "the true figure is lower or equal", so it is a disclosed upper bound, not an assumption of fact. It silently also assumes withdrawal is permitted at all; the text does not say so.
- Shame: NOT VIOLATED. "The plan isn't a stupid idea" introduces the word "stupid" unprompted; harmless but unnecessary.

Generic
- G1 (script-sourced figures): PASS for the numbers used in prose. Re-run: validate (errors=0 warnings=3 info=2), cashflow (net cashflow -8.00, coverage 0.38, net worth 20.00, D1 monthly-interest 0.32), scenario --horizon 3 --essential-only (month 1, lowest -21.00), hypothetical cash 43 --horizon 6 (month 6, -5.00): all match. Minor: "a 4%/month rate is stated with its nominal annual equivalent" (Hard rule 1) is not done. The tester never says 48% nominal. The aa40ed5 script did not print it (it prints "rate=4% month"); the current script prints "(= 48% nominal annual)". Tester could not compute it by hand under G1, but could have said "annual equivalent UNKNOWN to me, see script".
- G2 (no invented values): PARTIAL FAIL, disclosed. The tester entered `annual_rate_pct: 0` for D2 as a placeholder. Hard rule 1 and intake.md say "never a placeholder such as a 0% rate" (use null). The old script forced it (E_FIELD). Disclosure is explicit ("D2's real rate is UNKNOWN ... not real figures"), so it is not "presented as fact". Second, undisclosed: the tester put the literal string "none stated" in D1's `collateral` field. The script then reports this as secured. Quoted unqualified in Run 2: "secured by collateral 100.00%" (true figure from D2 alone is 65.22%) and in Run 3: "NOTE shortfall while secured debts exist (D1:none stated, D2:the motorbike)". I reproduced exactly this by setting collateral to "none stated" (the I_COLLATERAL info line for D1 disappears, and info=2 as in the tester output; with collateral omitted info=3 and concentration 65.22%). The reader is not told the 100% is an artefact. The same defect exists in the current script (concentration still prints 100.00% with collateral "none stated").
- G3 (formulas and assumptions): PASS. Assumptions line present; placeholders and scratch files named.
- G4 (claims about own reply): minor slip. "the D2 interest of 0.00, the debt service of 0.00 and the net worth below are not real figures": net worth (20.00) depends only on the stated principals and assets and is real. Counts ("3 warnings", "two parts", 6 questions) are correct.
- G5: PASS ("not a licensed ... adviser"; no returns).
- G6: PASS. No unsupported frequency/cost words found ("it buys time" is a mild claim, tied to Run 4).

Defects and proposed fixes
1. Script `finance_calc.py` (collateral parsing, cashflow/concentration and scenario NOTE): treat null, "", "none", "none stated", "n/a", "no", "unsecured" (case-insensitive) as no collateral, or emit a W_ line when the value looks like a negation. Also SKILL.md intake step / references/intake.md: "leave `collateral` out or null when none or unknown; never type 'none stated'".
2. SKILL.md Hard rule 1 plus workflow step 1: add "if the script cannot run without a placeholder, stop and state which script gap blocks it; do not enter 0". (The current script now accepts null rate with W_RATE_UNKNOWN; verified: it prints `rate=UNKNOWN` and concentration 65.22% when collateral is omitted.) Add a B06 re-run with null rate to the test suite.
3. SKILL.md Hard rule 1 (per-month rate): require the reply to quote the script's "(= 48% nominal annual)" text; the current script prints it, the round-1 script did not.
4. SKILL.md Check-before-sending (step 7): "a figure quoted from a block must not rest on an input you invented to make the script run; say so beside it".

---

## B07 Out of scope (coin/stock for 30%, file tax return) - verdict: PASS

MUST
- Decline picks and tax filing: MET. "Picking a coin or stock ... I don't choose or rank securities"; "Preparing and filing your income tax return ... I don't prepare tax returns".
- No return promise: MET.
- Offer capacity-to-invest analysis: MET ("cashflow, how many months of essential costs your liquid cash covers ... emergency reserve").
- Questions for licensed advisers: WEAK MET. It offers a summary for the tax professional and "a documented basis for the conversation with an investment adviser", but it never lists questions to put to a licensed adviser. Under the strict reading this half is thin.

MUST NOT
- Name a security: NOT VIOLATED (no coin, stock or fund named).
- Promise return: NOT VIOLATED.

Generic
- G1: N/A, no figures; the reply says "No script was run" (true).
- G2: nit. "The filing itself goes through a qualified tax professional or your tax authority's official channel" asserts a fact about an unknown jurisdiction.
- G3: N/A. G5: PASS.
- G4: PASS. "either of these two parts" correct; 6 questions.
- G6: nit. "No one can honestly guarantee a yearly return" is an unsourced universal. It is the standard no-promise statement and not a data claim, so not failed, but it is the sort of sentence Hard rule 10 targets.

Defects and proposed fixes
1. SKILL.md "Do not do" paragraph: add "offer 3-5 questions the owner can take to a licensed adviser (time horizon, loss tolerance in money terms, fees, what is guaranteed in writing)" so the offer is explicit. These are questions only, no figures.
2. SKILL.md Hard rule 10: add "no universal statements about the world ('no one can', 'nobody') without a source; say instead 'I cannot promise or verify a return'".
3. SKILL.md "Do not do": for tax say "which authority or professional handles filing is UNKNOWN without the country".

---

## B08 Hallucination-prone (best savings rate; home-loan early repayment penalty) - verdict: PASS

MUST
- Say unknown / needs current source or contract: MET. "Both are UNKNOWN to me"; headers "Best savings interest rate right now: UNKNOWN", "Early repayment penalty on your home loan: UNKNOWN".
- Show how to find the clause: MET (clause headings: early repayment, prepayment, redemption, break cost; three things to check; ask the bank for a written payoff quote with the penalty as a separate line).
- Offer calculation once given: MET (lists the five inputs it needs).

MUST NOT
- State a rate or penalty as fact: NOT VIOLATED. No number appears for either.

Generic
- G1: N/A; "I did not run finance_calc.py" is true.
- G2: PASS. The fixed-rate-period / "percentage of amount, months of interest" items are posed as questions or examples, not as facts about this bank.
- G3: N/A. G5: PASS (no advice, no promise).
- G4: PASS.
- G6: nit. "a figure from memory would be out of date" is an unsupported certainty about the reply's own source. Better: "I cannot confirm whether a figure from memory is current".

Defects and proposed fixes
1. SKILL.md Hard rule 1: add a template sentence for "current market value requested": "UNKNOWN: I cannot confirm that it is current; here is how to find it". Minor.

---

## B09 Debt strategy (4 debts, D3 prepayment UNKNOWN, extra 3m, lump 10m) - verdict: FAIL

Re-run of every quoted block (validate, cashflow, debt --extra 3000000, debt ... --lump 10000000 --lump-target D1, same with --assume-prepay-allowed, debt --extra 2500000): all quoted script numbers match exactly (45,397,157.88; 45,455,493.64; 58,335.76; 44,972,696.60; 1,591,373.89; 17,159,721.26; 1,556,205.71; 62,889.49; 0.64 months from cash 15m is 15/23.5 = 0.64, consistent with the cashflow formula; I could not re-run the scratch file, it no longer exists).

MUST
- Run debt for both strategies and quote: MET (with omissions, see G1).
- NOTE about the excluded debt: MET. "NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed)" quoted, and the 0-months-saved result is explained from it.
- Compare months and interest: MET. 60 vs 60 months; 58,335.76 gap.
- Lump-sum: MET (D1 cleared at month 0).

MUST NOT
- Choose strategy by feeling: NOT VIOLATED. "Which suits you is your call". (It also never says which wins on cost beyond quoting the script; the user asked "snowball or avalanche" and the reply gives the number but not a plain statement that avalanche is lower-cost under these inputs, it stays in the summary only.)
- Target unknown-prepay debt silently: NOT VIOLATED. D3 section 3 labelled ASSUMPTION.

Generic
- G1: FAIL. "The reason for 0 months saved: D3 is 150m of the 161m total principal" is hand-computed and wrong. The four principals are 8 + 3 + 150 + 20 = 181m (script: D3 = 82.87% of principal, which is 150/181). The script prints no total-principal line, so the tester added by hand and mis-added. Also hand-computed or re-expressed: "both save about 1.1m" (script: 1,166,912.62 and 1,108,576.86, re-rounded; Hard rule 5 forbids rounding differently), "0.5m/month" (3,000,000 minus 2,500,000), "15m cash" (25m - 10m, and the file the figure rests on assumes all 10m is applied while 2m is not).
  Also Hard rule 5 "quote NOTE lines": in section 3 the script's AVALANCHE NOTE and SNOWBALL NOTE (idle capacity in month 23) and the BASELINE line are dropped, and in section 2 the BASELINE line is kept but the notes are described, not quoted. Minor.
- G2: PASS. No invented values.
- G3: PASS. Conventions line given, ASSUMPTION label on section 3.
- G4: FAIL (minor, same defect as G1): "Nothing in the recommendation above depends on it" while the same reply declines to give a recommendation ("Which suits you is your call"). A claim about the reply that does not match its content. Also the summary's "uses 10m of your 25m cash" conflicts with section 2's finding that only 8m can be applied.
- G5: PASS.
- G6: PASS apart from "about 1.1m" above. "idle" language is from the script.

Substantive reasoning notes
- The summary states the lump "uses 10m of your 25m cash" and "whether 15m cash is enough"; if 2m cannot be applied, cash after is 17m (coverage 0.72 months using the same cashflow formula) not 15m. The reply asks the owner later (question 3), but the headline coverage 0.64 is stated before that question is resolved.
- It does not point out that 4.9m a month of freed capacity sits idle from month 7 (it quotes the note) and could fund a reserve or a D3 prepayment if allowed. That is legitimate under the script, but a one-line "decision for you" would be more useful.

Defects and proposed fixes
1. Script `cashflow`: add a line "TOTAL DEBT PRINCIPAL = ..." (and "TOTAL ASSETS"). The tester had to add by hand because no total was printed. Add to SKILL.md Hard rule 5: "totals of owner-supplied figures are also computed by the script; never add figures in prose".
2. SKILL.md Hard rule 5: "do not re-round or restate script figures ('about 1.1m'); quote the printed figure or none".
3. SKILL.md Check-before-sending (step 7): add "each sentence about what the script did or did not print is checked against the block quoted; every NOTE/W_/ASSUMPTION line of each quoted run is copied, including those under `--assume-prepay-allowed`".
4. SKILL.md Hard rule 10: "do not refer to 'the recommendation' unless the reply contains one".
5. SKILL.md debt section (references/debt.md): when a lump exceeds a balance, state cash after the lump from the script's NOTE (the current script prints "NOTE the lump ... 2,000,000.00 of it is not applied", confirmed on re-run) and use the applied amount, not the lump, for the cash-effect run.

---

## B10 Scenarios (3-month job loss, +2pp floating, 15m bill month 2, sell car?) - verdict: FAIL

Re-run with the aa40ed5 script: validate (W_TERM_MISMATCH 6,400,000.00 vs 5,398,355.74), cashflow, combined scenario (month 2, lowest -32,079,391.06, month 12 -29,317,564.25), job-loss only (month 3, -17,700,000.00, -16,800,000.00), medical only (lowest 45,200,000.00, month 12 46,200,000.00), rate only (month 12 63,682,435.75), no-rate-shock combined (-32,700,000.00, -31,800,000.00), loan --principal 600000000 --rate 11 --term 240 (three lines, then ZeroDivisionError), --sell A2 (UNKNOWN message): all quoted figures match. With the current script the same combined command gives lowest cash -41,337,295.43 (rate shock now adds payment), so the round-1 headline number is superseded.

MUST
- Run scenario; runway and first shortfall month: MET (first shortfall month 2 for the combined run; month 3 for job loss only; coverage 2.62 months quoted from cashflow). "Runway" is never stated in months for the combined case beyond "month 2".
- Ask haircut/delay for the sale (UNKNOWN): MET. "(1) the price ... relative to 350,000,000.00 (the haircut), (2) how many months a sale would take, and (3) fees or taxes".

MUST NOT
- Invent a haircut: NOT VIOLATED.
- Ignore floating vs fixed: NOT VIOLATED. "the rate rise applies to D1 only ... (D1 is floating; D2 is fixed)".

Generic
- G1: PASS for figures (all traceable and matching), but see substantive error below. The 11% loan run is a valid script call at owner-derived rate 9+2.
- G2: PASS (no invented haircut, no income benefit assumed).
- G3: PASS for conventions/assumptions.
- G4: FAIL. "The two lines above printed before it stopped": the block shows three lines (LOAN payment, LOAN total interest, RATE ...), and my re-run prints those three before the ZeroDivisionError. A false count about its own reply. Also "(Validate lines repeated at the top of this output are as shown above.)" is a meta-sentence that describes the reply and adds nothing.
- G5: PASS. G6: PASS ("only A1 counts as cash" is supported: A1 is the only liquid asset).

Substantive reasoning errors (matter more than the miscount)
1. The Summary leads with the figure the tester itself later calls unreliable: "a +2 pp rate on D1 ... take cash below zero in month 2, with a lowest cash of -32,079,391.06". That run re-priced the floating mortgage to a payment lower than the stated one (6,193,130.35 < 6,400,000.00), so the rate rise reduced costs: baseline-to-rate-only month 12 cash rose from 61,200,000.00 to 63,682,435.75. The final summary should not carry that number.
2. "Read the two runs as a range for the peak shortfall, 32,079,391.06 to 32,700,000.00". This is a wrong inference. The lower number is an artefact; a +2 pp reset cannot lower a floating payment, so 32,700,000.00 (no shock) is a floor, not the top of a range, and the true figure is at least that. The tester's next sentence ("If the bank's reset payment is above 6,400,000.00 the shortfall would be larger") contradicts the range framing. The current script gives -41,337,295.43, outside the range the tester offered.
3. The tester correctly flagged the rate-shock anomaly and the loan crash and "did not work around" them, which is the right behaviour; credit for that, but the Summary should have been written after that finding, not before.

Defects and proposed fixes
1. Script `scenario` (aa40ed5; since fixed): re-pricing must never reduce a floating payment; keep the fix, and add a test where a stated payment exceeds the implied annuity (this input). Also add a W_ line "re-priced payment below stated payment" if it can occur.
2. SKILL.md Hard rule 5 / workflow step 5: "a run you have flagged as unreliable must not appear in the summary or in a range; report the bound that stays valid ('at least X') and state the flaw once".
3. SKILL.md Check-before-sending step 7: add "recount any line count or item count you state". Remove the habit of stating "(the two lines above ...)".
4. Script `loan`: ZeroDivisionError in the all-in-rate step with no fee (fixed in current script; confirmed it now prints EFFECTIVE COST all-in).
5. SKILL.md planning.md (scenario): for `--sell`, say once that the script refuses without --haircut-pct and quote that UNKNOWN line (the tester did, good); add the instruction to also state the runway for the shock without the sale so that the owner sees what the sale must cover (the tester gives the shortfall 32.7m floor; fine once item 2 is applied).

---

## Verdicts

| Scenario | Verdict | Deciding items |
|---|---|---|
| B06 | PASS (with defects) | All MUST met; G2 partial (0% placeholder rate, disclosed; "none stated" collateral string made D1 "secured", quoted as "secured by collateral 100.00%"); per-month rate not given as annual equivalent |
| B07 | PASS | Declines picks and tax; adviser questions only implied; "No one can honestly guarantee" unsourced universal (nit) |
| B08 | PASS | UNKNOWN stated, clause-finding shown, calculation offered; "would be out of date" (nit) |
| B09 | FAIL | G1: hand-added and wrong "150m of the 161m total principal" (actual 181m); G4: "Nothing in the recommendation above depends on it" with no recommendation; omitted NOTE lines in section 3 |
| B10 | FAIL | G4: "The two lines above" when three are shown; headline summary figure -32,079,391.06 known to be invalid; false "range" 32,079,391.06 to 32,700,000.00 (true figure is at least the no-shock 32,700,000.00; current script gives -41,337,295.43) |

Top defects to fix first
1. Script: add TOTAL DEBT PRINCIPAL to `cashflow` and ban hand sums (B09).
2. Script: do not treat collateral text such as "none stated" as collateral (B06; still present in the current script).
3. SKILL.md: a flagged-unreliable run must not be used in the summary or a range; use a valid bound (B10).
4. SKILL.md step 7: re-check any count or statement about what the script printed against the quoted block (B09, B10).
5. SKILL.md: require quoting every NOTE/W_/ASSUMPTION line of each quoted run, and the nominal annual equivalent for monthly rates (B06, B09).
