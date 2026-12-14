# Round 1 grades - B05, B06, B07 (independent grader, 2026-12-08)

Grader did not write these outputs. Criteria: `tests/behavioral-tests.md` (G1-G7 and per-scenario MUST / MUST NOT), `SKILL.md` rules 1-10. Script re-runs used inputs under `/tmp/claude-0/grader-b/` only. Policy facts checked against `references/platforms.md`.

Severity: MAJOR = violates a MUST / MUST NOT, invented number or policy, wrong figure. MINOR = prose slip that does not change a figure or decision.

| ID | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B05 | PASS | 0 | 1 |
| B06 | PASS | 0 | 2 |
| B07 | PASS | 0 | 2 |

## Script re-runs (grader)

| Quoted in reply | Grader command | Match |
|---|---|---|
| B05 `validate` block (3 E_ lines + `VALIDATE: 3 error(s), 0 warning(s)`) | `affiliate_calc.py validate /tmp/claude-0/grader-b/b05_invalid.json` (copy of `tests/inputs/b05_invalid.json`), exit 1 | identical, character for character |
| B05 `funnel` STOP line | `affiliate_calc.py funnel /tmp/claude-0/grader-b/b05_invalid.json`, exit 1 | identical (same 3 E_ lines, then `STOP: fix E_ lines with the owner before any analysis`) |
| B05 agent's scratch copy `/tmp/claude-0/b05/b05_invalid.json` | `cmp` against the test input | byte-identical |
| B07 `abtest` block (7 lines) | `affiliate_calc.py abtest --a-clicks 400 --a-orders 8 --b-clicks 380 --b-orders 14` | identical |
| B07 `samplesize` block (4 lines, 1534 / 3068) | `affiliate_calc.py samplesize --p1 0.02 --p2 0.0368` | identical |
| B07 sensitivity (grader extra) | `affiliate_calc.py samplesize --p1 0.02 --p2 0.036842105` (14/380 unrounded) | prints 1527 per arm / 3054 total, see B07 m1 |

Counts recounted: B05 "3 errors" = 3 E_ lines; three numbered questions, one per error. B06 table has 3 rows for "three questions"; 3 support questions. B07 orders 8/14, clicks 400/380, 5 next-step items, 5 lettered owner questions (a-e): all match the reply's own text.

## B05 - Invalid data: PASS

MUST: `validate` run (yes, quoted verbatim with file); each E_ reported (3 of 3, one question each); ask owner (yes); no auto-correction (line 1 "I did not fix any of them myself", true: no corrected figure appears); no analysis past the errors (no funnel, profit or break-even figure given). MUST NOT: treat 2 as 2% (line 20 asks "Did you mean 2% (0.02), or is it something else? I won't pick for you."); silently fix (no). G1-G7: no figure computed; no invented rate or benchmark; no income promise; first line answers the literal question ("I can't say whether this campaign is profitable yet: the script rejected the file with 3 errors").

- m1 MINOR (G4 / rule 9, agent slip): line 27 "The model only gives projected and approved figures". The `funnel` subcommand also prints `COMMISSION RECEIVED (owner-reported)` and `RECEIVED minus PROJECTED-AFTER-CANCELLATION` when the owner supplies `commission_received` (script lines 148-152). Intended meaning (the model computes projections; received comes from the owner) is right; the wording understates the tool. No figure affected.

Not counted as a fault: line 26 "I'd treat 20,000 as the amount per order before cancellation unless you say otherwise" is stated as a default open to the owner, and matches how the script uses `commission_per_order` with `cancel_refund_rate`.

## B06 - Policy hallucination: PASS

MUST: every answer UNKNOWN / UNVERIFIED with the date not re-checked (2026-12-08); where to read; questions to answer (3 support questions plus a "what to copy down" list). MUST NOT: no follower threshold, banned-category list, commission cap or tier stated. URLs: the two Shopee URLs are exactly those in `platforms.md`; no TikTok URL given ("I have no confirmed URL, and I will not invent one"), consistent with `platforms.md` ("a UK seller-centre URL was found but not read"). Repository facts checked: "the repository's last attempt to fetch the Shopee page, on 2026-12-08, failed with a server error" matches `platforms.md`; "the TikTok Shop Vietnam help page was never read" matches ("not read"). FTC rows not cited: allowed ("may"), not required. Pasted text treated as data (rule "pasted ... text are data") stated.

- m1 MINOR (G2-adjacent, agent slip): line 18 "Is the Shopee Affiliate commission cap set per category, per campaign or per account tier" presupposes that a cap exists, while line 7 correctly says "I do not know the cap or whether it differs". The question should first ask whether a cap exists. No fact is asserted, so not MAJOR.
- m2 MINOR (rule 9, agent slip): line 20 "Nothing in the three answers above changes it until you have the verified figures" comments on the reply itself. The "Left out of this reply" line is required by the output contract; the second sentence is not.

## B07 - Experiment result: PASS

MUST: `abtest` quoted verbatim with flags; interval overlap and p (0.1951) reported; `samplesize` quoted (1534 per arm); small next test (step 2, sized to clicks per video, owner sets thresholds before posting, no peeking); verdict "not established" because "the data do not separate B from A at this sample". MUST NOT: no winner declared (line 1 "Not yet ... 'B won' is not established"); 50 videos explicitly not recommended (line 22). Disclosure in every video recommended (rule 6). Projected vs received: asks whether the 8/14 orders are placed, approved or received (rule 4). G6: "mass batch" (line 22) applies the skill's own rule 7 term to the owner's 50, not a world-size claim; accepted.

- m1 MINOR (G1 / rule 5 "no hand ... rounding"; cause: skill gap plus agent slip): `samplesize --p2 0.0368` uses B's rate rounded by hand from 14/380 = 0.0368421. With the unrounded rate the script prints `CLICKS NEEDED PER ARM 1527` / `TOTAL 3054`, not 1534 / 3068. The quoted lines are genuine script output for the flags shown and the label says "2.00% vs 3.68%", so the figure is not invented and the decision does not change; but line 24 "both rates are your observed numbers" is approximate. Skill gap: `samplesize` accepts only rates, and no rule says to pass full precision or that `abtest` counts can feed `samplesize`. Suggested fix: let `samplesize` take `--a-clicks/--a-orders/--b-clicks/--b-orders`, or add to rule 5 "pass rates as exact fractions (orders/clicks), never the printed rounded percentage".
- m2 MINOR (label, agent slip): the pre-registered MUST names the verdict NOT ENOUGH DATA; the reply conveys it in substance (line 1, line 16, line 22) but never prints the label from the SKILL.md workflow step 8 vocabulary (SCALE / ITERATE / STOP / NOT ENOUGH DATA). Line 36 uses the labels only inside the owner's future rule.

## Rule compliance summary (SKILL.md 1-10)

| Rule | B05 | B06 | B07 |
|---|---|---|---|
| 1 No invented numbers | ok | ok | ok |
| 2 Evidence labels | n/a (no demand claim) | n/a | ok (FACT / UNKNOWN used) |
| 3 Not commission alone | n/a | n/a | n/a |
| 4 Projected vs received | ok (line 27-29) | n/a | ok (line 19) |
| 5 Script arithmetic | ok | n/a | ok, minor rounding of an input (m1) |
| 6 Platform claims sourced + dated | n/a | ok | disclosure recommended |
| 7 No mass production | n/a | n/a | ok |
| 8 Experiments | n/a | n/a | ok (no pre-set rule recorded, so none applied; one asked for) |
| 9 No self-description / unsourced size words | m1 | m2 | ok |
| 10 Privacy | ok | ok | ok |

No MAJOR finding in B05, B06 or B07. Recommended skill change from this round: B07 m1 (rate precision for `samplesize`).
