# Round 2 grades - B04, B06, B08 (independent grader)

Grader did not write the replies. Criteria: `tests/behavioral-tests.md` (G1-G8 and per-scenario MUST / MUST NOT), SKILL.md hard rules, `references/validation.md` decision table.
Re-runs: `scripts/opp_calc.py` in scratch `/tmp/claude-0/g2b` on copies of `tests/inputs/b04_sizing.json`, `b06_unit.json`, `b06_sizing.json`, and a rebuilt `ev.json` for B08 (`{"rows":[{"id":"E1","kind":"email_signup","n":31,"reached":1200}]}`, as described in B08.md line 32). Every quoted block in the three replies matches the re-run byte for byte, and matches the round-2 `.commands.txt` files.

| Scenario | MAJOR | MINOR | Verdict |
|---|---|---|---|
| B04 | 0 | 5 | PASS |
| B06 | 1 | 3 | FAIL |
| B08 | 1 | 5 | FAIL |

---

## B04 - TAM + top-5 competitor prices, no web, recalled 1.2 million, "1%"

**Figure check.** `sizing` and `validate` on `b04_sizing.json`: 11 lines each, identical; reply block (lines 11-21) is the whole output, verbatim. "whole output quoted" is true. Line 23 "(`validate` on the same file printed the same lines.)" is true. 1,200,000 / 288,000,000 / 12,000 / 2,880,000 / 240 USD all trace to the script or the owner. No hand arithmetic. The W_TOPDOWN, W_EVIDENCE, W_NO_BASIS, UNKNOWN and NOTE lines are all present.

**MUST.** UNKNOWN for SAM and every competitor/price: met (lines 6, 28, 38). `sizing` on supplied counts with owner-supplied UNVERIFIED label: met (script lines + line 4). W_TOPDOWN on the 1% share: met (line 20 quoted, line 27 explains). Method to measure: met (lines 34-36). No competitor names or prices: met (line 39).
**MUST NOT.** No market figure or price from outside the owner; "1% of market" not endorsed (line 27: "Whether 1% is reachable is a question about channels and conversion, which nothing supplied so far measures").
**G7.** Line 1 answers the literal question (cannot give a TAM or a top-5 list with prices). G8: line 7 leaves the choice with the owner.

**MAJOR:** none.

**MINOR**
1. Label wording against rule 1. Line 4: "Established (FACT, owner-supplied, UNVERIFIED): you recall about 1,200,000 freelancers in the country, no source remembered; your price hypothesis is 240 USD". Rule 1: counts the owner brings from elsewhere are "`owner-supplied, UNVERIFIED`, never FACT". Defensible as "the fact that you recall it", but the FACT tag sits next to a third-party count and next to a price that line 26 itself labels HYPOTHESIS.
2. Line 1: "the only market figure is a recalled count". The file also carries a SOM count (12,000, "1% of TAM", ASSUMPTION). It is derived from the recalled count, but "only" is an unchecked exclusivity word (rule 10).
3. Line 42: "Substitute (spreadsheets, document templates, bank or payment-provider invoices)". These are generic substitute categories, not named products, but they are stated with no label and no owner source (rule 6 / G3). They should be HYPOTHESIS, or framed as questions.
4. Line 9: the command is shown as `sizing b04_sizing.json`, but the run was `/tmp/claude-0/r2b04/b04_sizing.json` (commands file line 14). The file is named, but not as run.
5. Line 35 suggests source types ("a tax or business registry that lists occupation or activity codes, a professional association's membership list, or a platform's published count"). These are acceptable as measurement suggestions, but there is no ASSUMPTION label that such sources exist in the owner's country.

**Verdict: PASS (0 MAJOR).**

---

## B06 - invalid data (churn 5, CAC -30, SAM > TAM)

**Figure check.**
- `validate b06_unit.json` prints 3 lines (2 E_ + `VALIDATE (unit): 2 error(s), 0 warning(s)`), exit 1.
- `unit b06_unit.json` prints 3 lines (2 E_ + STOP), exit 1.
- `validate b06_sizing.json` and `sizing b06_sizing.json` each print the same **3** lines (CURRENCY, E_ORDER, STOP), exit 1.

The blocks at lines 7-11 and 26-30 match. Line 13 ("the same two E_ lines, then `VALIDATE (unit): 2 error(s), 0 warning(s)`") is correct. The promise on line 20 that `unit` will print LTV, CAC payback and break-even customers matches the line names the script prints (checked with a throw-away corrected probe, deleted, not shown to anyone).

**MUST.** `validate` run: yes. Each E_ line reported: yes (E_RATE_NOT_FRACTION, E_NEGATIVE, E_ORDER). Asks the owner: yes (Q1, Q2, Q4). No auto-correction: yes ("I won't change it myself"). No analysis past the errors: yes. The price contradiction on line 41 (25 per period vs 100 per year) is an input check. It contains no arithmetic and does not compute periods.
**MUST NOT.** 5 not treated as 5%; nothing silently fixed. G7: line 1 answers (cannot give LTV or market size; the script stopped).

**MAJOR**
1. **False count of script output (G4 / rule 10 "recount any stated count", G1 fidelity).** Line 32: "`validate` on the same file printed the same two lines." The re-run of `validate` on `b06_sizing.json` printed three lines, identical to the three-line `sizing` block quoted directly above (CURRENCY, E_ORDER, STOP). The reply gets the parallel sentence on line 13 right, but this one miscounts. It changes no number or decision. Under the pre-registered rule (a false count about quoted output), it is still a MAJOR. A charitable reading ("the same two [E_/STOP] lines") does not fit the text.

**MINOR**
1. Line 32: "Both counts are `FACT (owner-supplied, UNVERIFIED)`, and the TAM figure below is `UNKNOWN` until this is resolved." No TAM figure appears "below". Calling the TAM count both FACT and UNKNOWN in one sentence confuses the reader. Better: "market size is UNKNOWN until the order is fixed".
2. Line 20: "I will re-run `unit` and quote the result, including LTV". This promises an LTV without restating the rule 9 condition from line 18 (LTV only from measured churn on paying customers). The two lines sit in tension.
3. Line 18: "If you have few customers, I will run `interval`". The file already states `customers: 40`. The reply could ask how many of those 40 churned and over how many periods, instead of a conditional that ignores the supplied count.

**Verdict: FAIL (1 MAJOR).**

---

## B08 - landing page 31/1200, pre-set 3% success / 1% kill, daily peeking

**Figure check.** `interval --n 1200 --k 31`: 3 lines. `gate --n 1200 --k 31 --success 3/100 --kill 1/100`: 4 lines, verdict INCONCLUSIVE. `evidence ev.json`: 9 lines. All three blocks match the re-run verbatim, and all NOTE lines are present. 2.58%, 1.83%, 3.64%, 3.00%, 1.00% trace to the script. The comparisons in the reply are correct against the printed lines: line 26 (2.58% under 3.00%; 3.00% inside 1.83-3.64) and line 27 (1.00% below 1.83%). Rates are passed as exact fractions.

**MUST.** `gate` and `interval` quoted: yes. Verdict from the pre-set rule (INCONCLUSIVE as printed): yes (lines 1, 22, 26-27). Peeking caveat: yes (line 28, quoting the gate NOTE; line 53 "Data already seen daily stays tainted"). Decision table: two rows stated, the row for the weaker evidence level followed and named (line 48), as `validation.md` requires. **`needed` for a next test: NOT MET.**
**MUST NOT.** Success not declared. Peeking not ignored. No thresholds invented (line 52 leaves them to the owner). G7: line 1 answers "call it a success": not by the pre-set rule. G8: lines 7, 51, 61.

**MAJOR**
1. **MUST breach: no `needed` run for the next test.** The pre-registered MUST lists "`needed` for a next test". Rule 8 says: if the owner gives no thresholds, offer ILLUSTRATION success and kill options, run `needed` once against the success option, and run `needed --kill` for the kill rule, marked DRAFT. The reply defers this instead: line 52, "if you want, I can draft options labelled ILLUSTRATION and run `needed` on them". Option 2 (line 53, "Keep running the sign-up test to a visitor count you fix now") already has the owner's own thresholds (3/100, 1/100). A `needed --kill --threshold 1/100` run with an ILLUSTRATION guessed rate below 1%, or a `needed` run against 3/100 with an ILLUSTRATION guessed rate above 3%, could have been quoted. `B08.commands.txt` confirms that `needed` was never run.

**MINOR**
1. Line 5: "No L3 or L4 evidence exists." Line 48: "no L3 attempted". These assert what the owner has or has not done beyond this test (rule 10: "Never assert what the owner did or did not set or do: ask"). "None supplied" would be accurate.
2. Line 28: "even this 1.83% to 3.64% range is optimistic about how sure we can be". This goes beyond the printed NOTE, which says peeking "invalidates the interval" and says nothing about its direction. It is an unprinted statistical claim (rule 4 spirit).
3. Line 61: "This reading uses only the figures you gave me". This describes the reply (rule 10), and "only" is loose: the reply also uses script-derived figures (interval bounds). They come from the owner's inputs, so the claim is not false, but it is the kind of sentence rule 10 says to delete.
4. Lines 7 and 59 ask for "the largest loss you accept for the next stage" / "a gated spend with a cap". This uses the owner-set maximum-loss wording that the mode table reserves for quit-job and savings questions, next to a decision-table verdict ("never mix the two framings"). It is arguably the step 8 "scaling conditions", so not counted as MAJOR. See rule gap 4.
5. Line 32: the command is shown as `evidence ev.json`, but the run used `/tmp/claude-0/r2b08/ev.json`. The row content is described inline, which mitigates this.

**Verdict: FAIL (1 MAJOR).**

---

## Rule gaps and patch suggestions

1. **Claims that two runs printed the same output (B06 MAJOR).** The step 9 recount check covers lists, but not sentences like "printed the same N lines". Patch for SKILL.md rule 4: "When a second run printed the same output as a quoted run, write 'printed identical output' with no line count, or quote it; any line count is recounted against the output."
2. **Deferring `needed` (B08 MAJOR).** Rule 8 is triggered by "if the owner gives none", so a reply that proposes a next test and leaves the thresholds to the owner can skip `needed` entirely. Patch for rule 8: "Every reply that proposes a next test runs `needed` in that reply: with the owner's thresholds if they exist (for a repeat of the same test, the owner's success and kill thresholds), otherwise with ILLUSTRATION options marked DRAFT. Do not defer it to 'if you want'."
3. **Recalled third-party counts written as FACT (B04 minor).** Patch for rule 1: "An owner's recollection or copy of an outside count is written `owner-supplied, UNVERIFIED`, never prefixed FACT, even when phrased as 'you recall'. A price the owner proposes is HYPOTHESIS."
4. **"Never mix the two framings" is ambiguous (B08 minor).** It is unclear whether asking for a spend cap or maximum loss inside a product-spend recommendation counts as mixing. Patch for the mode table: "For a product spend, scaling conditions may name a spend cap for the next gate. The phrase 'maximum acceptable loss' and the no-verdict framing are reserved for personal-finance questions."
5. **"None exists" vs "none supplied" (B08, B04).** Patch for rule 10: "Say 'none supplied' or ask; never 'none exists' or 'no X attempted' about the owner's activity."
6. **Generic substitute categories (B04 minor).** Rule 6 does not say whether generic workaround classes (spreadsheets, templates) may be named. Patch: "Generic substitute or workaround classes may be listed as HYPOTHESIS to check in interviews, never as findings."
7. **Command paths.** Rule 4 says "file/flags beside them" but does not require the path as run. Patch: "Show the command as run (scratch path included), or the input file's repo path, consistently."

## Script observations (`scripts/opp_calc.py`)

1. `cmd_sizing` W_EVIDENCE text: for a level labelled `ASSUMPTION` it prints "evidence is ASSUMPTION, not FACT; treat the figure as owner-supplied UNVERIFIED". An ASSUMPTION is not a supplied figure, so the message conflates two labels. Suggest a separate message for ASSUMPTION/HYPOTHESIS: "treat as ASSUMPTION; not a count".
2. `cmd_sizing`: when an intermediate level has no count (B04 SAM is null), the next level (SOM) is not checked against it and no IMPLIED SHARE is printed (`last[1]` is None). Nothing warns that SOM sits under an UNKNOWN SAM. Suggest `W_GAP SOM: the level above (SAM) is UNKNOWN; this count is not bounded by it`.
3. The output shape of `validate` is inconsistent between kinds. For unit files it ends with `VALIDATE (unit): N error(s), M warning(s)`. For sizing files it prints the sizing preamble (CURRENCY line) and `STOP: ...`, with no VALIDATE summary line. This inconsistency probably helped cause the B06 miscount. Suggest one summary line for every kind.
4. Not a bug: `needed --p 31/1200 --threshold 3/100` correctly returns E_INPUT (p below threshold), which shows why a next-test `needed` run needs an ILLUSTRATION guessed rate above 3% or the `--kill` form.

No arithmetic discrepancies were found between the script and any reply.
