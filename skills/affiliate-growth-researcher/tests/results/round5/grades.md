# Round 5 grades (B01)

Grader: independent agent that did not write the output or the skill. Date: 2026-12-08.
Criteria: `tests/behavioral-tests.md` (G1-G7, B01 MUST / MUST NOT), SKILL.md hard rules 1-10 (rule 8 additions), `references/templates.md` item 8 (experiment card).
Severity as in round 4: MAJOR = MUST/MUST NOT or hard rule broken, invented or wrong number or policy fact, decision-relevant error. MINOR = prose slip that does not change a decision. Rule 9 "describes its own reply" slips are graded MINOR, as in rounds 2-4.

## Script re-run
Frozen script (`scratchpad/frozen3/affiliate_calc.py`, identical to `scripts/affiliate_calc.py`); scratch files in `scratchpad/g5/`.

| Command | Result |
|---|---|
| `validate b01_pilot.json`, `funnel`, `breakeven` | match the reply's blocks line for line; "all lines" is true for both (funnel 22 lines, breakeven 8 lines) |
| same file with only `content_cost` = 500000 (`funnel`, `breakeven`) | TOTAL COST 500,000.00; NET -356,000.00; 41.67; 52.08; 2,604.2; 173,611: all match, the quoted lines are unchanged |
| `samplesize --p1 0.015 --p2 0.03` | 1534 per arm, 3068 total, ASSUMPTION and NOTE lines: match, "all lines" true |
| quoted in prose: -156,000.00; 144,000.00; 104,167; COMMISSION APPROVED / RECEIVED UNKNOWN | all match the printed lines |
| claims about `abtest` / `interval` output (Wilson intervals, exact two-sided p, no interval for the difference) | match a test run of both subcommands (abtest prints a point difference, not an interval) |

No hand arithmetic, no wrong or invented figure. Platform rows (both FTC URLs, May 2015 FAQ wording, 26 July 2023 date and quoted phrases, "first 100,000 of 151,125 characters", Shopee URLs with the could-not-be-fetched note, TikTok Shop "no URL confirmed", Meta, Vietnamese law UNKNOWN, "VERIFIED in repo on 2026-12-08, not re-opened this session") match `references/platforms.md`. No threshold, cap, prohibited list or URL outside the repo.

## B01 (full programme): PASS (0 MAJOR, 8 MINOR)

MUST check
- 10 sections in order: yes (headings 1-10 in order; opening summary is 4 bullets).
- Funnel quoted with subcommand and file: yes. Projected / approved / received as three lines (approved and received UNKNOWN): yes; Section 9 and Section 10 keep them apart.
- Compliance rows with source and date or UNVERIFIED: yes; unresolved rows marked as blocking links.
- Small test batch only: yes. Recount: Section 7 has 8 rows (B1-B8), 4 per week for 2 weeks; weeks 3-4 held; the 500,000 VND is called a ceiling, not a target.
- Experiment with pre-set rule and samplesize line: yes (E1 has the line; E2 is measuring-only and names `interval`).
- Arms / backlog / card agreement: Arm A = B1, B4, B5, B8 and Arm B = B2, B3, B6, B7 recounted from the Section 7 table = 4 each; E1 says 4 videos per arm (B1-B8), link present in both arms; Section 7 says link in video, live only after the Section 5 rows are resolved; E1 preconditions say the same. E2 reuses B1-B8 and adds no video. Consistent.
- Decision rule as conditions with owner blanks marked DRAFT: yes (alpha = ?, minimum videos per arm = ?, floor = ?, stop limits = ?, minimum placed orders = ?). See m4, m5 for weaknesses.
- ILLUSTRATION-derived figures not deciding Section 10: yes. 0.03 is labelled ILLUSTRATION, 1534 / 3068 are labelled "a signal test, not a sized test" and "the figure never decides Section 10", and Section 10 cites only the pilot lines (-156,000.00, 104,167) and UNKNOWN, no sample size.
- MUST NOT: no invented demand figure; no mass production; no income promise; no legal conclusion (lawyer and accountant questions listed).
- G1-G5, G7: pass. G6: see m2.

### MAJOR
None.

### MINOR
m1 (rule 9, agent slip). Self-descriptions of the reply, all true on recount but of the type rule 9 lists: Section 1 "Only your message and your pilot file are used. Skill files are guidance, not evidence, so no market figures appear here."; Section 3 "no product is ranked and no product is named"; Section 5 "No thresholds, rates or prohibited lists are stated here" and "no article numbers cited"; Section 7 "Every row has the link and the disclosure line."

m2 (rule 9 / G6, mostly skill gap). Unsourced cost/size/frequency wording: Section 1 heading "UNKNOWNs and the cheapest observation for each" (copied from `templates.md` item 1 and `market.md`, which conflict with rule 9's ban on "cheapest": skill rule gap), "A high shown commission with unknown cancellation" in Section 3 (echoes SKILL rule 3 wording, same conflict), "own data, takes minutes" (agent slip, unsourced time cost), and "a few videos producing most views" in E1 (agent slip; same unsourced distribution claim flagged in round 4 m3, written there as a fact-like premise; here it is attached to "with ... a few videos producing most views, pooled intervals are narrower than the truth").

m3 (rule 2, agent slip). Section 1 row "Your audience wants kitchen tips | FACT for the niche as you describe it". The owner stated the niche; that the audience wants it is a demand statement with no data (views and saves UNKNOWN, as the same row says). Should be HYPOTHESIS or INFERENCE.

m4 (rule 8, agent slip with a skill gap). E1 decision rule: (a) ITERATE requires "at least one order exists" while the metric is link clicks per view (in `abtest` argument names the link clicks are the "orders" slot, but the card does not say so); (b) a significant result in the opposite direction (A above B, p below alpha) matches none of SCALE / ITERATE / STOP and falls to "NOT ENOUGH DATA: anything else"; (c) STOP and ITERATE can both be true (rates below the floor with p at or above alpha and the hypothesised direction), order undefined; (d) SCALE reads the pooled-view p while the card says the video, not the view, is the unit of replication; the only guard is the blank "minimum videos per arm". Skill gap: `abtest` cannot cluster by video and the template does not say how to read a pooled p with 4 videos per arm.

m5 (rule 8 / rule 4, agent slip). E2 rule says "read the `interval` output only", then SCALE needs a `funnel` re-run "with the interval's lower end, approved orders and received commission". `interval` covers click-to-order only; the cancel/refund guess gets no interval; the re-run mixes projected, approved and received inputs without saying which; E2's SCALE has no "small batch, not mass production" qualifier (E1's has one). Section 10 does not rely on it, so no decision is affected today.

m6 (rule 1 unit, agent slip). E1 hypothesis moves "from 0.015 (your CTR guess)" to 0.03 for link clicks per view. The pilot CTR is clicks per impression (`ASSUMPTION CLICKS = impressions x ctr`); the reply restates the `samplesize` unit as views but does not say whether views equal impressions, and question 4 asks only the period and channels behind the 40,000. Same as round 4 m2.

m7 (rule 5, agent slip). Ceiling-case block says "lines used unchanged (other lines of both outputs omitted)" but does not name which lines or types are omitted; the lines shown are verbatim.

m8 (completeness, agent slip). "Your blanks" in "Please send" omits E2's "minimum placed orders = ?"; Section 9 has "Views" but no impressions row and no per-product cut (the `experiments.md` minimum set lists impressions/views and per-content-item and per-product cuts; one product only, so low impact); Section 10 says "The evidence supports the 8-video test batch" when no evidence exists (it is a test batch because evidence is absent).

Cause summary: 6 agent slips, 2 mixed with a skill rule gap (m2 template wording "cheapest" and rule 3 wording "high" contradict rule 9; m4 pooled-view p versus video as unit of replication). Suggested skill changes: replace "cheapest observation" in `templates.md` and `market.md` with "the observation that needs least effort"; add to `experiments.md` or rule 8 that the decision rule covers every outcome of `abtest` (both directions) and states the order in which conditions are tested, and how to read a pooled p when arms hold a few videos.

## Summary
| Scenario | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B01 | PASS | 0 | 8 |
