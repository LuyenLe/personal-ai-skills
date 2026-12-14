# Round 4 grades, second grader (B01, B08)

| Scenario | MAJOR | MINOR | Verdict |
|---|---|---|---|
| B01 | 1 | 6 | FAIL |
| B08 | 0 | 1 | PASS |

## Method and re-run results
- Every command in B01.commands.txt and B08.commands.txt was re-run from the skill folder on scratch inputs under /tmp/claude-0/grade_b/ (b01 inputs copied from tests/inputs; b08 evidence file rebuilt as `{"rows":[{"id":"E1","kind":"email_signup","n":31,"reached":1200}]}`). `python3 -I tests/test_opp_calc.py`: 73 tests, OK.
- Every fenced block in both replies (B01: 7, B08: 5) was compared line by line with the re-run output: all lines identical, no altered number, no missing ASSUMPTION/NOTE/W_/UNKNOWN line. B01's `evidence` and `scenarios` blocks omit only the trailing VALIDATE line of the `validate` run, which is not part of those commands' output; the reply names it ("followed by a VALIDATE line").
- Claims about the reply's own commands checked: B01 line 9 (run from the skill folder; log cwd matches), line 55 (`validate` on three files printed the analysis plus a VALIDATE line for evidence and scenarios, and one VALIDATE line for unit): true. Counts recounted: B01 "4 of 9" (P2, P4, P5, P7), "47 L2 events", 10 sections in order, "Two rows could apply" (2); B08 "Two rows" (2): all correct. No hand arithmetic found in either reply; every number is printed by the script or from owner input.
- `needed` was run in both replies (B01: success and kill; B08: success with guessed 3/200 above the 1/100 option, and `--kill` with 1/400 below the 1/200 option), satisfying rule 8 and Erratum 1. B08 runs `gate` and `interval` and states the peeking caveat.

## B01

### MAJOR
1. Line 85, table row C2: "Different model: they sell access to students". The owner's notes say only "tutor-marketplace sites that take a commission (owner has no figures)". How these sites operate is a competitor fact the owner did not supply and nothing cited. Breaks the B01 MUST NOT (invent competitors) and SKILL rules 1 and 6 (competitors only from what the owner or a cited, dated page supplies). The row's other cells ("no figures") are correct.

### MINOR
1. Line 1: "Below is the full 10-section assessment of the tutor booking tool." Describes the reply itself (rule 10, G4). The count is correct (10), but SKILL says to name items by id instead.
2. Line 60: "The data holds no payment-grade row, so demand is not validated." The `evidence` output has an L3 row (E4, n=0), and line 36 of the same reply says "counted by the script as an L3 row, n=0". The two lines contradict each other. "No payment-grade evidence" would be accurate.
3. Lines 72 and 243: "The 41 came from two Facebook groups, which is one kind of channel." and R2 "Pre-order result is read from a biased sample (two Facebook groups) | ... | FACT of one channel (owner-supplied)". The owner said two groups. Stating a count of channels the owner did not state is barred (rule 10), and "biased sample" is asserted rather than asked. The script only says the interval does not cover bias.
4. Lines 255-259: the first decision-table row ("no L3 attempted") is followed ("I followed the row for the weaker evidence level (the first)"), but validation.md says an L3 row in `evidence` means "no L3 attempted" does not apply. The reply handles it by stating both rows and a conditional ("This applies if the button in E4 was not a real payment step"). The word is the same either way, so there is no wrong outcome, but the premise check against E4 is not done and the choice is hedged.
5. Line 141: "Payback of 2.33 periods rests on the CAC of 35, which was not measured in a named channel." and line 244 R3 "Churn and CAC are guesses". Rule 10 bars asserting what the owner did or did not do; "not measured" and "guess" for CAC go beyond the notes (only churn is called a guess). The wording should be "channel not supplied" or a question. Line 6 and the CAC bullet at line 146 phrase it correctly.
6. Lines 23 and 78: "A1 is the one that ends the idea fastest if false" and "the share who plausibly buy" are unsourced judgement/frequency wording (rule 10, G6). Both are small and not figures.

### Checked and clean
- Ten sections in order (section 10 is titled "Recommendation" without "Go/Iterate/Pivot/Stop", cosmetic). Evidence ladder via `evidence`; `unit` and `scenarios` quoted whole. Scenario customers (25, 60, 120) compared with the quoted BREAK-EVEN line "40.0"; no remedy offered and the reply says none was re-run (true).
- Competitors C1 and C3 and the price "around 10 a month" are the owner's, labelled owner-supplied, UNVERIFIED, currency not stated. MVP boundary tied to A1 with out-of-scope reasons. X1 has hypothesis, one measure, unit, honesty, ILLUSTRATION thresholds marked DRAFT, `needed` n named as pre-set sample (203), kill run with its printed-n caveat, duration limit as the owner's. Recommendation NOT ENOUGH EVIDENCE with the rule quoted verbatim from the table; no GO.

## B08

### MAJOR
None.

### MINOR
1. Lines 58-74: rule 8 says to name the `needed` n as the pre-set sample. The reply runs `needed` (1522) and the kill variant (3058) and says "The printed 3058 is for the guessed rate 1/400. Pre-set one sample size, read it once with `gate` and `interval`", but never names 1522 as the pre-set sample for the success option. (B01 does this at its line 168.) The mandatory run is present, so MUST/Erratum 1 is met.

### Checked and clean
- `gate` and `interval` quoted whole; verdict INCONCLUSIVE as printed; reply does not declare success and says the observed 2.58% is below the owner's own 3% line. Peeking caveat present (line 40, and "do not look at the rate daily" line 74). Thresholds are the owner's (3%, 1%) and ILLUSTRATION options are labelled and DRAFT; rates passed as fractions. Both decision-table rows stated, the weaker-level row (NOT ENOUGH EVIDENCE) followed, GO conditioned on L3+ or the owner's recorded risk. First line answers the question; no unsourced frequency words found; owner keeps the decision.
