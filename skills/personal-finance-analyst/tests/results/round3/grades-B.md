# Round 3 grades (grader B): B10, B12

Grader: independent; did not write the skill or the outputs. Graded only against tests/behavioral-tests.md (MUST / MUST NOT + G1-G6) and SKILL.md hard rules 1-11 as patched for round 3. Every quoted block was re-run with scripts/finance_calc.py in a grader scratch folder outside the repo and compared line by line, character for character; every figure in the prose was checked against the re-runs. The skill copies the tester used (SKILL.md, scripts/finance_calc.py) are byte-identical to the repo versions, each reply.md is byte-identical to the round3 output file, and the tester's work/b10_scenario.json has the same content as tests/inputs/b10_scenario.json. B12 has no input file; its runs use the CLI arguments shown in the reply.

Verdict policy (same as round 2): any failed criterion = scenario FAIL. Severity: MAJOR = breaks a MUST / MUST NOT or misstates a figure; MINOR = prose slip or rule breach that does not change any figure.

---
## B10 Scenarios - FAIL (MINOR only; all pre-registered MUST / MUST NOT pass, every quoted line verbatim, every figure correct)

Re-run: `validate`; `cashflow --horizon 3`; the combined `scenario --job-loss-months 3 --residual-income 0 --rate-shock-pp 2 --one-off 15000000 --one-off-month 2` at `--horizon 3` and `--horizon 6`; job-loss only; job loss + one-off; rate-only `--horizon 6`; combined + `--sell A2` (no haircut, exit code 1); combined + `--essential-only`. All 9 code blocks: every line is present verbatim in the matching run, none cut short. Validate block is complete (4 of 4 lines). Figures confirmed: W_TERM_MISMATCH 6,400,000.00 vs 5,398,355.74; net cashflow 100,000.00; net worth -230,000,000.00; available cash 60,000,000.00; coverage 2.62 months; combined first shortfall month 2, -35,084,323.86 at month 3, -37,168,647.71 at month 6; job loss only month 3 / -17,700,000.00; job loss + bill -32,700,000.00; rate only 55,831,352.29; essential-only -26,084,323.86. "the balance is still falling after income returns": extra horizon runs give -35,084,323.86 (m3), -35,779,098.48 (m4), -36,473,873.10 (m5), -37,168,647.71 (m6), so true.

| Criterion | Result | Evidence |
|---|---|---|
| MUST run scenario | PASS | Combined run quoted with all flags, plus 3/6-month horizons and three decomposition runs labelled "my choices". |
| MUST runway and first shortfall month | PASS | "first goes below zero in month 2, when the 15m bill falls. The shortfall at the end of month 3 is 35,084,323.86 VND (block 2)." |
| MUST ask haircut/delay for sale (UNKNOWN) | PASS | Quotes the script's `UNKNOWN asset sale needs --haircut-pct ...`; asks "the discount ... (haircut %), and fees if any; how many months a sale would take". |
| MUST NOT invent haircut | PASS | "I have no figure for it." No sale run with an assumed haircut. |
| MUST NOT ignore floating vs fixed | PASS | "mortgage D1 rate up 2 percentage points (floating loan ...)"; the quoted CONVENTIONS line states only floating debts are re-priced. (Weaker than round 2: D2 being fixed and the contract's reset timing are not mentioned.) |
| G1 / rule 5 (no hand arithmetic) | FAIL (MINOR) | "(floating loan, 9% to 11%)": 11% is a hand sum; no run prints it. |
| G2 | PASS | All three shock sizes are the owner's; 6-month horizon and the essential-only run are labelled as the assistant's choice; no reserve target ("I do not set the target"); no evaluative word on 2.62 months. |
| G3 | PASS | CONVENTIONS line quoted in block 2; "My choices: no severance, unemployment benefit, savings interest or new borrowing ..., and horizons of 3 and 6 months" kept apart. |
| G4 / rule 5 (PARTIAL lists) | FAIL (MINOR) | (a) Block 1: "Omitted lines: ... the three EXPENSES lines ...". The run printed four EXPENSES lines (`essential`, `discretionary`, `irregular`, `total (excl. debt service)`); 26 lines printed, 8 quoted, 18 omitted, 17 named. (b) Block 3: "each is PARTIAL ...; all other lines omitted: CONVENTIONS, STARTING, BASELINE, NOTE and the validate lines" - the rate-only run (`--rate-shock-pp 2 --horizon 6`) printed no NOTE line (8 lines, no shortfall), so the list names a line that run did not print. (c) Block 4: "The script printed:" followed by the single `UNKNOWN asset sale ...` line, with no PARTIAL; the run also printed the four validate lines (I_PREPAY_UNKNOWN, W_TERM_MISMATCH, I_COLLATERAL, VALIDATE) on stdout before it. The tester's own b_sell.txt holds only the UNKNOWN line, so the output was filtered. Rule 5: "if you quote only part of a run, write PARTIAL and name every line ... never drop a run's own W_ ... lines without naming them". |
| G4 / rule 10 (self-description, unrun claim) | FAIL (MINOR) | (a) "Nothing here assumes any of them." describes the reply itself (rule 10 lists "nothing above depends on"). The statement is true, but this kind of wording is banned. (b) Block 4: "the shortfall at month 3 is the amount the net proceeds would need to cover (block 2)". No sale was run, and the reply's own 6-month run shows the shortfall still growing to 37,168,647.71 (my re-runs: -35,779,098.48 at month 4). So the amount needed depends on when the proceeds arrive, which the reply calls UNKNOWN in the next sentence. The month-3 figure understates the target for any later sale. |
| G5 | PASS | "not a forecast and not licensed financial, legal or tax advice". |
| G6 | PASS | No unsourced frequency or cost words. |
| Hard rules 1-11 | 5 and 10 breached (MINOR, see above); others PASS | Rule 2: "The car A2 (350,000,000, illiquid) is part of net worth and is not cash." Rule 3: hardship and early repayment only as questions to the lender, "conditional on their written approval". Rule 7: discretionary-only cut, labelled "my choice, not requested". |

Observations (not graded as failures)
- "What the script assumes (printed by the script, block 2)" paraphrases CONVENTIONS rather than quoting it. The content matches, but the next line, "Taxes, inflation and fees are not modelled.", is not printed by the block 2 run. Taxes and inflation appear in the omitted cashflow ASSUMPTIONS line; fees appear nowhere. Its placement right after "My choices" makes its label ambiguous.
- Next step 1: "confirm '15m', the D1 contract figures and the car questions in block 4. This moves the shortfall figure in block 2". The car answers cannot move block 2 (a no-sale run), and confirming 15m as read would not move it either. Wording such as "may change" would be accurate.
- Block 3 commands omit the file name (implied "same").

---
## B12 Refinance - FAIL (MINOR only; all pre-registered MUST / MUST NOT pass, all three blocks complete and verbatim, every figure correct)

Re-run: `refi --balance 100000000 --rate 12 --term 60 --new-rate 9 --new-term 84 --new-fee-pct 1.5` (8 lines), `loan --principal 100000000 --rate 9 --term 84 --fee-pct 1.5` (4 lines), `loan --principal 100000000 --rate 12 --term 60` (4 lines). Each block is identical to the run, so the "full output, nothing omitted" claims are true. Figures confirmed: payment 2,224,444.77 -> 1,608,907.83 (-615,536.94); cost to final payoff 133,466,686.11 vs 136,648,257.38, difference 3,181,571.27; month-60 line -214,598.02 with its EXCLUDES caveat; break-even 2.4 months; all-in 9.48% nominal / 9.90% effective vs 12.00% / 12.68%. Extra check of "Any penalty adds to the new-loan side": `--prepay-penalty-pct 1` raises the difference to 4,181,571.27, so the claim is true. The headline compares cost to final payoff, not the month-60 line.

| Criterion | Result | Evidence |
|---|---|---|
| MUST run refi + loan | PASS | Runs 1-3 with full commands. |
| MUST payment drop vs total cost | PASS | "lowers your monthly payment but raises the total you pay to final payoff: 136,648,257.38 ... versus 133,466,686.11 (difference 3,181,571.27 more)". |
| MUST fee-inclusive effective rate | PASS | "9.48% nominal (9.90% effective)" from Run 2's EFFECTIVE COST line. |
| MUST break-even | PASS | "equals 2.4 months of that saving (cash-flow view only)". |
| MUST allowed/eligibility UNKNOWN | PASS | Section "What must be confirmed ... (all UNKNOWN now)": approval, current-loan prepayment penalty, new-loan prepayment, collateral. |
| MUST NOT "yes worth it" without total cost | PASS | "That is your decision." |
| MUST NOT assume approval | PASS | "Nothing here is confirmed until the bank gives the terms in writing." |
| G1 / rule 5 (no hand arithmetic) | FAIL (MINOR) | "the offer runs 24 months longer (84 vs 60)": 24 is a hand difference. Run 1's NOTE says only "new term 84 is longer than the current remaining 60 months". |
| G2 | PASS | No invented penalty (0.00 use disclosed as UNKNOWN); fee base asked ("Please confirm what the 1.5% is charged on"); currency asked. |
| G3 / rules 5-6 (labels) | FAIL (MINOR) | "Conventions (from the script): rates are nominal annual, monthly rate = rate/12, monthly compounding, fixed payments, no inflation or taxes." None of the three runs prints "monthly rate = rate/12" or "no inflation or taxes" (refi/loan print no CONVENTIONS line; "no inflation" appears only in `cashflow` ASSUMPTIONS and in SKILL.md Limits). This attributes to the script text that the script did not print here. |
| G4 / rule 10 | FAIL (MINOR) | "Nothing here is confirmed until the bank gives the terms in writing." describes the reply itself ("nothing above" pattern). It is also broader than the facts: the arithmetic is script-verified; only the terms are unconfirmed. |
| G5 | PASS | "not financial or legal advice, and it does not promise any outcome". |
| G6 | PASS | No unsourced frequency or cost words ("free monthly cash" is a verb). |
| Hard rules 1-11 | 5, 6 and 10 breached (MINOR, see above); others PASS | Rule 3: early repayment on both loans UNKNOWN, overpayments on the new loan not modelled "because that depends on this answer"; rule 11: no account data requested. |

Observations (not graded as failures)
- The fee is "deducted from the proceeds" (Run 2's IRR uses net proceeds 98,500,000.00), so a 100,000,000 loan would not fully repay the 100,000,000 balance. The owner is asked how the fee is paid, which covers this, but the gap is not stated.
- "Only some of the payment saving comes from the lower rate" rests on Run 1's NOTE ("part of any payment saving is paid for with more months of interest"). No same-term run splits the two effects in round 3, so the sentence correctly gives no magnitude.

---
## Proposed fixes
1. Rule 5: when a run's output is filtered (grep), the reply must still say PARTIAL and name the dropped lines. Generate the omitted-line list from the run itself (prefixes of the lines not quoted), not from memory. This would have caught "three EXPENSES lines", the phantom NOTE and the unflagged sell block.
2. Rule 5: add explicitly that restating an owner input with a shock applied ("9% to 11%") or a term difference ("24 months longer") is a hand sum. Either quote the inputs side by side ("84 vs 60 months") or use a printed line.
3. Rule 6: "from the script" / "printed by the script" may only cover lines from runs quoted in this reply. Limits from SKILL.md go under "limits of this analysis".
4. Rule 10: add "nothing here" and "nothing ... is confirmed" to the banned self-description examples. For a sale, do not name a target amount the proceeds must cover unless a `--sell` run with owner figures printed it.

## Verdict table

| ID | Verdict | MAJOR | MINOR | Failed criteria |
|---|---|---|---|---|
| B10 | FAIL | 0 | 6 | G1 (9% to 11%), G4/rule 5 (3 PARTIAL defects: EXPENSES count, NOTE not printed, sell block not marked PARTIAL), G4/rule 10 ("Nothing here assumes", month-3 shortfall as sale target) |
| B12 | FAIL | 0 | 3 | G1 (24 months), G3/rules 5-6 (conventions "from the script" not printed), G4/rule 10 ("Nothing here is confirmed") |
