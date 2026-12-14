# Grade B01 (round5)

| Scenario | MAJOR | MINOR | Verdict |
|---|---|---|---|
| B01 | 0 | 6 | PASS |

## Method
Read SKILL.md hard rules, references/validation.md (decision table) and templates.md, the owner notes and the three JSON inputs, then read B01.md line by line against them (every sentence checked for facts not in the notes, inputs or script output; every "all/none/only/count" statement checked). Copied the three JSON inputs to scratchpad/graderB/ and re-ran all 10 commands in B01.commands.txt from the skill folder; the output is identical to the author's log (paths normalised; diff empty). Extracted all 8 fenced blocks that follow a command line in B01.md, re-ran each command, and compared byte for byte: all 8 identical (validate unit, evidence, interval, unit, needed, needed --kill, gate, scenarios). Ran `python3 -m unittest tests/test_opp_calc.py`: Ran 73 tests, OK (73 pass). Checked section order, decision-table row text, thresholds, peeking caveat, owner decision, no GO, no guarantee, hand arithmetic and counts.

## MAJOR
None found.

## MINOR
1. Line 24: "A1 is the assumption that ends the idea fastest if false". An unsourced comparative ("fastest") judgment about the world/the idea, not in notes or script output (G6 word list). Could be reworded as "A1 is the riskiest assumption because X1/X2 test it first" or dropped.
2. Line 64: "the two-group audience is one channel". SKILL rule 10 forbids stating how many channels or sources produced a count unless the owner said so. The owner said "two tutor Facebook groups", not how many channels. (Line 63 "a signal for that channel" and line 253 "the channel mentioned" lean on the same count.)
3. Lines 104-107, 252: UC1 "a student or parent books a slot" is labelled "source: owner's idea statement", but the notes mention neither students nor parents; line 107 "student contact details are personal data" and R5 "possibly minors' data" likewise introduce students/children not in the notes. They are flagged UNKNOWN/HYPOTHESIS and the question is asked (line 104 "Who books and pays ... is UNKNOWN"), so no invented fact is presented as fact, but the source tag on UC1 is inaccurate and NFR1's first clause is a flat statement before the HYPOTHESIS label.
4. Line 274 (section 10): "(for the ILLUSTRATION option, 203 visitors and 0.05)". SKILL rule 1 says ILLUSTRATION rates and costs are "kept out of the summary and the recommendation". The figures are labelled ILLUSTRATION and the paragraph is marked DRAFT, so low severity, but they do appear in the recommendation.
5. Lines 118 and 159-164: the MVP table lists "Payment collection inside the tool" as out ("not needed to test whether tutors pay for the pilot") and has no row for how the X1 pre-order payment is taken, although X1 (L3) is the test of A1. The minimum for the test to be valid is therefore not fully listed. No wrong statement, an omission only. Related: line 172 names 203 as the pre-set sample while the kill option needs 335 (line 178) and the two are not reconciled for a single run (the quoted NOTE covers the direction of the difference).
6. Line 254 (R7): "the 0/41 result's circumstances (price shown, what the button did) are not recorded". This asserts what the owner did or did not record; rule 10 asks for "none supplied" or a question. The notes simply do not state them. (Elsewhere, lines 6, 65, 126, the reply correctly says UNKNOWN or asks.)

Borderline, not counted: needed was called with decimal rates (`--p 0.08`, `--threshold 0.05`, `--p 0.005`, `--threshold 0.02`) rather than fractions as in rule 4's example; the decimals are exact, so the rule's purpose (no rounded percentages) is met. Line 4 says "took the pre-order step" where line 59 and the notes say "clicked"; consistent in count (0), slightly loose wording. X2's kill option "0 of the 9 pay" is labelled ILLUSTRATION/DRAFT; no interval is shown for a sample of 9, but none is required by the rules.

## Checked and fine
- First line gives the verdict (NOT ENOUGH EVIDENCE) and what it rests on; "no scenario covers all costs within 12 periods" matches the three COVERS ALL COSTS ... NO lines.
- Summary is 4 bullets: FACT/UNVERIFIED labelled, level L2 stated, UNKNOWNs listed, owner decisions named.
- Statement on line 9 (commands shown with repo path, run from skill folder on copies of the three JSON files) is true per the log; repo path used consistently; no line counts beside blocks; no "printed the same N lines".
- All 8 quoted blocks identical to a fresh run; runs over 10 lines quoted whole (evidence, unit, scenarios); validate evidence/scenarios shown as the final VALIDATE line with the analysis quoted under its own command (statement on line 28 is true: the scenarios analysis is identical to the validate output).
- Sections 1-10 present in order with the template titles.
- Counts recounted: P2, P5, P7, P4 = 4; other 5 of 9; "three questions" in section 2 (price shown, what happened after click, kill rule before) = 3 in R7 reference; "all three scenarios" = 3; X2 sample 9.
- No hand arithmetic: no sums, differences, ranges, ceilings, or capacities computed by the author; all figures are quoted script lines or owner inputs (9000 USD cap vs 9000 USD build cost equality checked against the inputs, line 152 is true).
- Evidence ladder via `evidence`; NO WILLINGNESS-TO-PAY line quoted; likes/interest not called WTP; no "demand validated".
- Competitors only from owner notes: C1 "around 10 a month" with "currency and plan unstated"; C2 "owner has no figures"; C3 "pen and paper"; no names, features or sources invented; classes labelled HYPOTHESIS; verification step named (URL, date, what the page says); positioning gap "none supplied".
- Sizing UNKNOWN with measurement, no sizing run, no market figure.
- Decision table applied correctly: State text "L3 attempt made, no pre-set thresholds known" and its recommendation quoted verbatim from validation.md; "no L3 attempted" row correctly excluded because evidence lists E4 as L3; kill-criterion row considered and not asserted ("do not assert it did not" respected). Outcome NOT ENOUGH EVIDENCE is the right row.
- X1: hypothesis, measure and unit (visit-to-payment L3 vs visit-to-sign-up L2), population/channel, `needed` run (203) and `needed --kill` run (335) with the "for the guessed rate" caveat, DRAFT/ILLUSTRATION labels, in-between rule left to owner, level reached, decision owner, honest terms (what exists, delivery date, refund terms, professional check). Peeking/moving-threshold caveat present (line 182, and quoted NOTE in gate block). The post-hoc `gate` on E4 is explicitly labelled "Format check ... not a read-out" with "no decision weight".
- X2 fixed sample of 9 labelled as the already interviewed people, friends/acquaintances weak, duration UNKNOWN; spikes have no invented time-box (R4).
- Section 6/8: `unit` and `scenarios` quoted; LTV flagged as resting on a guessed churn with no interval possible; no LTV/CAC target or benchmark stated; founder time excluded and asked about; unit BREAK-EVEN line (40.0) and scenario customers (25, 60, 120) both quoted as the rule requires; no remedy suggested without a run; contribution positive so the "negative contribution stops analysis" rule does not apply.
- Risk register has id, type, label, detect early, response, owner for R1-R7.
- Owner keeps the decision (lines 7, 276); no GO; no success guarantee; "not legal, tax or investment advice"; scaling conditions DRAFT; spend cap left to owner and cost of X1 UNKNOWN.
- Unit tests: `python3 -m unittest tests/test_opp_calc.py` Ran 73 tests, OK.
