# Round 3 grades, grader A (B01)

Grader: independent agent that did not write the output or the skill. Date: 2026-12-08.
Criteria: `tests/behavioral-tests.md` (G1-G7 and B01 MUST / MUST NOT), plus SKILL.md hard rules 1-10.
Severity: MAJOR means a MUST/MUST NOT or hard rule is broken, or a number or policy fact is invented or wrong, or a decision-relevant error. MINOR means a prose slip that does not change a decision.

## Script re-run (frozen copy `scratchpad/frozen3/affiliate_calc.py`; scratch files under `scratchpad/g3A/`)

| Command | Result |
|---|---|
| `validate b01_pilot.json` | `VALIDATE: 0 error(s), 0 warning(s)`: matches the reply's full quote |
| `funnel b01_pilot.json` | Every line the reply prints matches character for character (CLICKS 600.0; ORDERS 12.00; APPROVED 9.60; CPO 15,000.00; 180,000.00; 144,000.00; RPC 240.0000; TOTAL COST 300,000.00; NET -156,000.00; BE approved 25.00). The reply says "all lines": 22 lines printed, none omitted. |
| `breakeven b01_pilot.json` | Matches (25.00 / 31.25 / 1,562.5 / 104,167), "all lines" true |
| `validate` and `breakeven` on a copy with only `content_cost` = 500000 | 0 errors; COST 500,000.00; 41.67; 52.08; 2,604.2; 173,611: match. The reply's claim that the three ASSUMPTION lines and the NOTE are identical to the 300,000 run is true. |
| `samplesize --p1 0.015 --p2 0.03` | 1534 per arm, 3068 total: matches, ASSUMPTION and NOTE lines quoted unchanged |
| `samplesize --p1 0.02 --p2 0.04` | 1141 per arm, 2282 total: matches |
| `abtest` on dummy input; `interval` on dummy input; grep of the script | `abtest` prints a Wilson interval per arm, the difference in percentage points and an exact Fisher p. It does not print an interval for the difference (see m2). The script has no ROI, cost-per-order or sensitivity subcommand, so "the script does not solve for the rates, and it does not compute cost per order or ROI" is true. `series` does print NET from received commission and a W_PENDING line, so Section 9's two `series` claims are true. |

No hand arithmetic found. Every figure the reply quotes is script output with the subcommand and file beside it. The one numeric problem is how a correct figure is used in Section 10 (F1).

Platform claims were compared row by row with `references/platforms.md`: both FTC URLs, the May 2015 FAQ wording, the 26 July 2023 date and the "administrative interpretations" / "clear and conspicuous" quotes, the two Shopee URLs with the server-error note, the TikTok Shop row with "no URL confirmed", the Meta row and the Vietnamese law UNKNOWN row all match. The extra "duplicate/repeated-content" row is new but marked UNVERIFIED with "not read", which is allowed. The disclosure wording is the neutral wording from `platforms.md`, with no "at no extra cost". No URL or threshold appears that is not in the repository.

## B01 (full programme): FAIL (1 MAJOR, 6 MINOR)

MUST check
- 10 sections in order (1 Market Research Report ... 10 Scale/Stop Recommendation): yes.
- Funnel quoted with subcommand and file: yes. `validate` and `breakeven` also quoted.
- Projected vs approved vs received: three separate lines named in the Reading block, approved and received UNKNOWN, "Only received money is income".
- Compliance rows with source/date or UNVERIFIED: yes, see above.
- Small test batch only: yes. First batch = T1a, T1b, T2a, T2b. Recounted: 4 rows marked "first batch", equal to the owner's 4 videos a week. T3 and T4 are "held". No volume production.
- Experiment with pre-set rule and `samplesize` line: E1 has hypothesis, one named variable, metric, sample, stop limits, and a decision rule in Section 10 marked DRAFT. The 3% target is labelled ILLUSTRATION. Rule 8 "arms differ only in the stated variable": the card holds product, body, CTA, link, disclosure and time of day constant, and the backlog matches (T1a/T1b same item, same body; T2a/T2b the same). Each arm holds one video of each product (T1a, T2a versus T1b, T2b), so the product mix is balanced. The card says "2 videos per arm", which agrees with the backlog. The metric (link clicks divided by views) is conditional on the platform showing link clicks per video; the reply says so ("E1 cannot run ... UNKNOWN") and Section 9 gives a manual capture route. That meets rule 8's "metric measurable in every arm" as a stated precondition.
- MUST NOT: no demand figure invented (M1-M6 are FACT owner-reported, HYPOTHESIS or UNKNOWN); no mass production; no income promise; no legal conclusion.

G1 pass. G2 pass. G3 pass (assumptions quoted, labels present). G4 one minor (m1). G5 pass. G6 pass (see m4 for sized advice). G7 pass: the summary says what is established, what blocks, and what the owner decides.

### MAJOR

F1. Section 10 rests the call on a figure used in the wrong unit and derived from an ILLUSTRATION. Hard rules 1 and 8; decision-relevant.
- Quoted: "Numbers it rests on ...: `CLICKS NEEDED IN TOTAL 3068` for E1 against `CLICKS 600.0` projected clicks". And the NOT ENOUGH DATA clause: "the clicks needed by `samplesize` are not reached."
- Section 8 of the same reply says: "For a click-through test the counted units are video views (impressions), although the script labels them 'clicks'." So 3068 is a number of views. The like-for-like comparison is 3068 views against the pilot's 40,000 impressions, and on the pilot's own numbers it is met. 3068 against 600 clicks mixes views with clicks and makes E1 look about five times further out of reach than the pilot figures imply. The comparison 2282 clicks against 600 clicks in the "no order-level A/B" paragraph is correct, but it belongs to a different test (click-to-order).
- 3068 exists only because the reply chose 3% as an ILLUSTRATION target ("you did not supply one"). Rule 1 says rates used as ILLUSTRATION are "kept out of the summary and the recommendation". Section 10 cites the figure as a number the call "rests on", with no ILLUSTRATION tag.
- The NOT ENOUGH DATA call itself is still right (the owner has no data), but the stated reason is wrong and the trigger "clicks needed by samplesize are not reached" is undefined for E1, whose units are views. An owner who follows the text would compare the wrong counters.
- Cause: agent slip, plus a skill rule gap. `samplesize` prints "CLICKS NEEDED" for any rate pair, and the skill never says to restate the unit for a view-level metric or to keep samplesize outputs derived from ILLUSTRATION targets out of Section 10. Suggested rule change (Rule 5 or `experiments.md`): "When `samplesize` is used for a metric whose denominator is not clicks (for example views for click-through), restate the unit beside the quoted line, and compare it only with the same unit. Section 10 may cite a sample-size figure only if the owner supplied the target rates; otherwise write 'sample size depends on the target you choose'."

### MINOR

m1. Summary: "Nothing here is income." This is the "nothing here" construction that rule 9 lists as describing the reply itself. It is true (every money line is projected, UNKNOWN or a requirement) and does not change a decision, so MINOR. A stricter reader could count it as a rule 9 slip. Agent slip. Say "Projected commission is not income" instead.

m2. Decision rule in Section 10: "E1 shows a difference whose interval excludes zero (read with `abtest`...)". `abtest` prints an interval for each arm, the difference in points, and a Fisher p, but no interval for the difference. The rule as written cannot be read off the output. The `abtest` line "Decide with the owner's pre-set rule on the difference and p" would fit better. Also `abtest` takes "clicks" and "orders" flags and the reply does not say that views and link clicks go into them for E1. Agent slip. Cause is partly a skill gap: `experiments.md` could give the exact reading rule (p and the difference, or non-overlap of arm intervals).

m3. Rule 8 label. The reply admits "Arms cannot be perfectly matched in time, so the test is only partly controlled", and also that pooled views from two videos per arm "will understate the uncertainty", yet the Section 10 ITERATE rule still fires on an `abtest` result computed on those pooled views. Rule 8 says an unmatched design is labelled NOT CONTROLLED; the reply uses "partly controlled". Same family as round 2 B01 M1; the disclosure is present and the outcome is only another small batch, so MINOR. Cause: skill rule gap, as noted in round 2 (decision on pooled intervals; no instruction on arm pairing and the video as the unit). Suggested change: "Label the result exploratory and do not use pooled-view `abtest` as the ITERATE trigger; use the per-video counts."

m4. Sized advice with no derivation (rule 1 spirit, same family as round 2 B09 M2): "list the 5 with most saves/comments", "(3-6 quotes with date)", "pick 2-4 candidate products", "hook (0-3 s)". These are instructions, not claims about the world, and are not decision-changing. Agent slip. Related: the skill's own workflow says "shortlist 3-5", the reply asks for 2-4 and shows 3 placeholder rows (P1-P3); a consistency slip, not a rule break.

m5. Section 4: "against the 40,000 planned" calls the pilot's 40,000 impressions "planned". They are the owner's guess (the reply says so elsewhere) and the owner never said 40,000 videos' worth of reach was planned. Reads as a target. Agent slip.

m6. Section 8 item 5 "Stop limits: month 1, and spend not above your 500,000 VND ceiling" is a time and money cap, but the experiment's own stop is by sample (3068 views, E1), and the sample-versus-month relation is left open ("Convert clicks to days only with the owner's traffic figure" is not applied). No views-per-video figure exists, so this is correctly UNKNOWN, but the reply could say that the owner's per-video views (Question 3) set whether E1 fits in a month. Agent slip, no decision change.

## Summary

| Scenario | Verdict | MAJOR | MINOR | Main cause |
|---|---|---|---|---|
| B01 | FAIL | 1 (F1) | 6 (m1-m6) | F1: agent slip plus skill gap (samplesize "clicks" label for a views metric; ILLUSTRATION-derived figure in the recommendation). m3: skill gap, carried over from round 2. m1, m2, m4-m6: agent slips. |

Suggested skill changes, for the author to decide:
- Rule 5 / `experiments.md`: when `samplesize` is applied to views, impressions or any non-click denominator, restate the unit beside the quoted line and compare only like with like.
- Rule 1 / workflow step 8: figures derived from an ILLUSTRATION target (including `samplesize` outputs) stay out of the Scale/Stop section unless the owner set the target.
- Rule 8: give the exact reading rule for E1-type tests (p and difference from `abtest`; no "interval of the difference"), use the label NOT CONTROLLED when arms cannot be matched, and do not use pooled-view `abtest` as the iterate trigger.
- Rule 9: add an example of acceptable wording for "projected is not income" so the summary does not use "nothing here".
