# Affiliate plan: home-kitchen tips, Shopee + TikTok Shop (Vietnam)

**Summary**
- Established (FACT, owner-stated on 2026-12-08): TikTok about 8,000 followers, Facebook page 2,000 followers, Vietnamese audience, home-kitchen tips, no sales yet, 4 videos a week, up to 500,000 VND content spend in month 1.
- At your own pilot guesses (HYPOTHESIS, not measured) the model gives a negative projected net: "NET CONTRIBUTION (projected, after cancellation) -156,000.00". That is a requirement check on your guesses, not a forecast and not income.
- UNKNOWN and blocking: which products you would promote, whether your accounts are approved for Shopee Affiliate and TikTok Shop affiliate and what those programmes' terms say, how many views and link clicks your videos get, and which period your 40,000 impressions covers.
- Your next decisions: name 3-5 real products you have used (P1-P5), read the two programme terms pages, and fill the blanks in Section 8. Scale/stop call today: NOT ENOUGH DATA.

---

## 1. Market Research Report
**Question:** is there demand worth testing for affiliate sales of home-kitchen products to your Vietnamese TikTok and Facebook audience?
**Method and date:** 2026-12-08, no web access, no browsing. Only your message and your pilot file are used. Skill files are guidance, not evidence, so no market figures appear here.

| Claim | Label | Source / date | What would change it |
|---|---|---|---|
| TikTok about 8,000 followers; Facebook page 2,000 followers; no sales yet | FACT (owner-stated) | your message, 2026-12-08 | analytics screenshots |
| Your audience wants kitchen tips | FACT for the niche as you describe it; view and save counts UNKNOWN | your message | views, saves, shares of your last videos |
| Your audience buys kitchen products through links | UNKNOWN | none | your first clicks and orders |
| Search interest or marketplace "sold" counters for kitchen items | UNKNOWN (not looked at). These are signals: they show what people search or bought on that marketplace, not your conversion | none | counters or search suggestions you paste, with date |
| Competitor saturation | UNKNOWN (no count taken) | none | a count of channels/listings you look at, with date and search method |
| Seasonality, sale days | UNKNOWN | none | your own past view data; sale days you know of are listed as HYPOTHESES to check against it |
| Facebook page behaves like TikTok for link clicks | HYPOTHESIS | none | Facebook post analytics |

**UNKNOWNs and the cheapest observation for each**
- Purchase intent: count the comments and DMs on your last videos that ask what you use or where to buy (own data, takes minutes).
- Which videos draw attention: view and save counts of your last 10-15 videos (own analytics).
- Competition: look at 10 channels and 10 listings for one candidate product, note the date and how you searched.

## 2. Audience Profile
| Field | Content | Label |
|---|---|---|
| Segment | Vietnamese viewers of home-kitchen tips | FACT (owner-stated) |
| Age, gender, city share | not provided | UNKNOWN: read from TikTok and Page analytics |
| Situation and trigger | people with a kitchen task they want done more easily | HYPOTHESIS |
| Pains (quotes) | none supplied | UNKNOWN: paste 3-6 real comments with date |
| Intent rung | problem-aware (they watch tips) | HYPOTHESIS; product-aware and ready rungs untested |
| Objections | price, quality, delivery | HYPOTHESIS; confirm in comments or reviews |
| Where they spend time | TikTok and Facebook | FACT for your two channels only |

## 3. Product Shortlist
No product, price or page was supplied, so no product is ranked and no product is named. Candidates must be items you have actually used and can show in use.

| Id | Product | Fit evidence | Quality evidence | Commission and base | Attribution / cancellation | Restrictions | Net contribution | Decision |
|---|---|---|---|---|---|---|---|---|
| P1-P5 | not supplied | UNKNOWN | UNKNOWN | UNKNOWN (page values would be owner-supplied, UNVERIFIED) | UNKNOWN | UNVERIFIED (Section 5) | not computed | verify first |

When you send candidates (page link or pasted text, date seen, price, shown commission, review count and the content of the 1-star reviews, seller status), I put them in a products list and run `compare`. It ranks by net contribution only; products with missing values stay unranked, and fit, restrictions and merchant evidence also decide the shortlist. A high shown commission with unknown cancellation and attribution is listed as "verify first", not as a top pick.

## 4. Affiliate Economics Model
**Inputs.** All from `b01_pilot.json`, your guesses (HYPOTHESIS), none measured: 40,000 impressions, CTR 0.015, click-to-order 0.02, cancel/refund 0.2, average order 300,000 VND, commission rate 0.05, content cost 300,000 VND, other cost 0. One set of rates stands for both Shopee and TikTok Shop; the real programme rates, caps and category differences are UNKNOWN. Average order = 300,000 VND assumes one unit per order. The period of the 40,000 impressions and whether Facebook is included are UNKNOWN. Your time is not priced.

`affiliate_calc.py validate b01_pilot.json`
```
VALIDATE: 0 error(s), 0 warning(s)
```

`affiliate_calc.py funnel b01_pilot.json` (all lines)
```
CURRENCY VND
ASSUMPTION CLICKS = impressions x ctr (projected, not measured)
ASSUMPTION ORDERS = clicks x click_to_order (projected, not measured)
ASSUMPTION COMMISSION PER ORDER = avg_order_value x commission_rate (assumes the whole order value earns that rate; category caps, exclusions and fees UNKNOWN unless owner gives them)
IMPRESSIONS 40,000  REACH UNKNOWN
CLICKS 600.0
ORDERS (placed) 12.00
CANCEL/REFUND RATE 20.00%
APPROVED ORDERS 9.60
COMMISSION PER ORDER 15,000.00
COMMISSION BEFORE CANCELLATION (projected) 180,000.00
COMMISSION AFTER CANCELLATION (projected) 144,000.00
COMMISSION APPROVED (owner-reported) UNKNOWN
COMMISSION RECEIVED (owner-reported) UNKNOWN
UNKNOWN commission_received: projected commission is NOT income; payout date, minimum payout and clawbacks UNKNOWN unless owner gives them
PROJECTED COMMISSION PER CLICK (after cancellation) 240.0000
TOTAL COST (content_cost + other_cost) 300,000.00
NET CONTRIBUTION (projected, after cancellation) -156,000.00
BREAK-EVEN APPROVED ORDERS (cost / (commission per order x (1 - cancel/refund rate))) 25.00
NOTE all projected lines inherit the rates given; they are not forecasts of results
```

`affiliate_calc.py breakeven b01_pilot.json` (all lines)
```
ASSUMPTION CLICKS = impressions x ctr (projected, not measured)
ASSUMPTION ORDERS = clicks x click_to_order (projected, not measured)
ASSUMPTION COMMISSION PER ORDER = avg_order_value x commission_rate (assumes the whole order value earns that rate; category caps, exclusions and fees UNKNOWN unless owner gives them)
COST 300,000.00  COMMISSION PER ORDER 15,000.00  CANCEL/REFUND 20.00%  CLICK-TO-ORDER 2.00%
BREAK-EVEN APPROVED ORDERS 25.00  (cost / (commission per order x (1 - cancel/refund rate)))
BREAK-EVEN PLACED ORDERS 31.25
BREAK-EVEN CLICKS 1,562.5  (placed orders / click-to-order)
BREAK-EVEN IMPRESSIONS 104,167  (clicks / ctr)
NOTE rates come from the owner (or a pilot); a small pilot gives wide uncertainty: run the interval subcommand for one rate, abtest for two
```

Ceiling case: the same file with `content_cost` set to 500,000 (your stated spending ceiling, a limit and not a plan), saved as `b01_cap500k.json`. `affiliate_calc.py funnel b01_cap500k.json` and `breakeven b01_cap500k.json`, lines used unchanged (other lines of both outputs omitted):
```
TOTAL COST (content_cost + other_cost) 500,000.00
NET CONTRIBUTION (projected, after cancellation) -356,000.00
BREAK-EVEN APPROVED ORDERS 41.67  (cost / (commission per order x (1 - cancel/refund rate)))
BREAK-EVEN PLACED ORDERS 52.08
BREAK-EVEN CLICKS 2,604.2  (placed orders / click-to-order)
BREAK-EVEN IMPRESSIONS 173,611  (clicks / ctr)
```

**Three commission lines (kept apart)**
- Projected (model, your guesses): "COMMISSION AFTER CANCELLATION (projected) 144,000.00".
- Approved: "COMMISSION APPROVED (owner-reported) UNKNOWN". What "approved" means on each platform and when it can still reverse: UNKNOWN until you read the terms.
- Received: "COMMISSION RECEIVED (owner-reported) UNKNOWN". Only received money is income. Payout lag, minimum payout and clawbacks: UNKNOWN.

**Reading.** At your guesses the projected net is negative. The break-even lines state the volume your guessed rates require: "BREAK-EVEN IMPRESSIONS 104,167" at 300,000 VND cost against 40,000 impressions in the pilot file. These are requirements, not predictions. The rates, not the volume alone, are what the first test must measure. The script does not compute cost per order or ROI.
**Sensitivity:** you have not given worse and better values for click-to-order and cancellation, so none were run. Send them and I re-run `funnel` and `breakeven`.

## 5. Platform Compliance Checklist
No web access this session. Rows already recorded in the repo are marked as such; nothing was re-opened.

| Row | Source | Status | Blocks publishing a link? |
|---|---|---|---|
| Shopee Affiliate (Vietnam): eligibility, account standing, commission, attribution, cancellation, payout, prohibited behaviours, consequences | https://shopee.vn/affiliate ; programme terms page on shopee.vn (repo row dated 2026-12-08: page could not be fetched, contents unknown) | UNVERIFIED (not re-checked on 2026-12-08). Read the page yourself. No thresholds, rates or prohibited lists are stated here | Yes, for any Shopee link |
| TikTok Shop Affiliate (Vietnam): same rows | official creator help centre for your region (no URL confirmed in the repo) | UNVERIFIED (not re-checked on 2026-12-08) | Yes, for any TikTok Shop link |
| Facebook / Meta branded content and affiliate-link policy for Pages | Meta business help centre for your region (no URL confirmed in the repo) | UNVERIFIED (not re-checked on 2026-12-08) | Yes, for any Facebook post with a link |
| Duplicate or near-duplicate content rules (relevant to Section 8) | in the three rows above | UNVERIFIED | Yes, for the Section 7 pairs |
| FTC (US) disclosure guidance: FAQs, May 2015, https://www.ftc.gov/system/files/documents/plain-language/pdf-0205-endorsement-guides-faqs_0.pdf | disclosure should be clear, closer to the recommendation is better; "affiliate link" alone may not be understood; description-only disclosure is not enough; end-of-video disclosure "will be missed" | VERIFIED in repo on 2026-12-08, not re-opened this session. US guidance for US audiences, not Vietnamese law | No |
| FTC Endorsement Guides 2023, https://www.federalregister.gov/documents/2023/07/26/2023-14795/guides-concerning-the-use-of-endorsements-and-testimonials-in-advertising | effective July 26, 2023; "administrative interpretations"; unexpected material connections must be disclosed; "clear and conspicuous" = "difficult to miss (i.e., easily noticeable) and easily understandable by ordinary consumers" | VERIFIED in repo on 2026-12-08, not re-opened this session (repo note: first 100,000 of 151,125 characters read). US guidance only | No |
| Vietnamese advertising and e-commerce disclosure law | official Vietnamese legal sources | UNKNOWN: question for a Vietnamese lawyer; no article numbers cited | Yes, until answered |

**Disclosure practice (advice, not a legal conclusion).** Put plain words near the recommendation and in the first seconds of every video, in Vietnamese, in addition to any platform label. A hashtag among others or the bio alone is not enough. Suggested wording: "Video này có link affiliate; mình nhận hoa hồng nếu bạn mua qua link." (English: "This video contains affiliate links; I earn a commission if you buy through them.") It makes no claim about price or refunds; add such a claim only if the programme's own terms say it.

**Questions to send**
1. Shopee and TikTok Shop support: eligibility for my account, attribution window and link types that count, which cancellations or returns remove commission, payout schedule and minimum, rules on posting similar videos of the same product.
2. Meta support: rules for affiliate links and branded content on a Page.
3. Vietnamese lawyer: required wording or labelling for affiliate disclosure. Accountant: tax treatment of commission income.

## 6. Content Strategy
Constraint: your capacity is 4 videos a week and the ceiling is 500,000 VND. With no click or order data, the output is a small test batch (Section 7), not a calendar.

| Pillar | Pain / intent rung | Evidence | Role |
|---|---|---|---|
| K1 Kitchen problem fixes | problem-aware | your niche (FACT); which problems get saves is UNKNOWN | keeps reach, tests CTA "save / comment" |
| K2 "What I use and how" with real footage | product-aware | HYPOTHESIS; only products you have used | carries the product link |
| K3 "What I check before buying X" with stated criteria | solution/product-aware | HYPOTHESIS | comparison, objection handling |

- Script skeleton: hook (0-3 s), problem, demonstration with an action the viewer can see, your own use or a quoted review with source, disclosure, one CTA. Claim only what you did or can show.
- Hook shapes tested in Section 8: A = problem-first, B = mistake-to-avoid. Neither is assumed to work.
- CTA: one per video; link location and the disclosure next to it set after Section 5 is resolved.
- Funnel and measurable events: video view (TikTok analytics), link click (per-video availability on each platform: UNKNOWN, capture manually if absent), order placed, order approved, commission received (platform report; each step's availability UNKNOWN until you open the reports).
- Facebook: no backlog rows until the Meta row in Section 5 is read; reposting identical videos to both channels waits on the duplicate-content row.

## 7. Topic Backlog
First batch only: 8 TikTok videos for Experiment E1, 4 in each arm, 4 per week. Weeks 3 and 4 have no rows: they are held until E1 and E2 are read.

U1-U4 are four use-cases of one product P1 that you choose from questions in your own comments. Each use-case is shot twice (hook A and hook B) so arms are matched in pairs. Post order is alternated to spread time-of-day effects; fix one posting time yourself.

| Id | Topic | Pillar | Rung | Product | Evidence | Format | Arm | Link | Status |
|---|---|---|---|---|---|---|---|---|---|
| B1 | U1 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video, real footage | A (problem-first hook) | link in video; live only after the Section 5 rows are resolved | week 1, blocked |
| B2 | U1 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | B (mistake-to-avoid hook) | same | week 1, blocked |
| B3 | U2 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | B | same | week 1, blocked |
| B4 | U2 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | A | same | week 1, blocked |
| B5 | U3 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | A | same | week 2, blocked |
| B6 | U3 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | B | same | week 2, blocked |
| B7 | U4 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | B | same | week 2, blocked |
| B8 | U4 with P1 | K2 | product-aware | P1 | HYPOTHESIS | short video | A | same | week 2, blocked |

Arm A = B1, B4, B5, B8 (4 videos). Arm B = B2, B3, B6, B7 (4 videos). Every row has the link and the disclosure line. If the Section 5 rows are not resolved, do not post these rows with a link; K1 videos without a link can run meanwhile, and they are not part of E1.

## 8. Experiment Plan

### E1 Hook test (TikTok, one product)
- **Hypothesis:** changing the first-3-second hook from A (problem-first) to B (mistake-to-avoid) raises link clicks per view from 0.015 (your CTR guess) to 0.03 for your TikTok audience. The 0.03 is not yours: ILLUSTRATION.
- **Arms:** A and B, same product P1, same use-cases U1-U4, same script after the hook, link present in both, 4 videos per arm (B1-B8). Matched, so not NOT CONTROLLED. Held constant: product, link placement, disclosure wording, posting time. Known confounds: video-to-video variation, audience source, day of week.
- **Metric and unit:** link clicks divided by views, unit = views (not clicks). Source: TikTok analytics per video; if per-video link clicks are not shown, capture manually. UNKNOWN until you open the report.
- **Sample line:** `affiliate_calc.py samplesize --p1 0.015 --p2 0.03`, all lines:
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1534  to detect 1.5% vs 3%
CLICKS NEEDED IN TOTAL 3068
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
  The script labels this CLICKS; for E1 the unit is views: 1534 views per arm and 3068 views in total. The target 0.03 is ILLUSTRATION, so this is a signal test, not a sized test, and the figure never decides Section 10. The video, not the view, is the unit of replication: with 4 videos per arm and a few videos producing most views, pooled intervals are narrower than the truth.
- **Stop limits (DRAFT):** maximum duration = ? weeks; maximum spend for E1 = ? VND (inside your 500,000 VND ceiling).
- **Decision rule (DRAFT until you fill the blanks).** Read `abtest --a-clicks --a-orders --b-clicks --b-orders` run with views and link clicks, which gives both rates, Wilson intervals and the exact two-sided p (no interval for the difference is printed).
  - SCALE (the winning hook goes into the next small batch, not mass production): exact p below alpha = ?, with at least minimum videos per arm = ? posted and the arm B rate above the arm A rate.
  - ITERATE: p at or above alpha but the rates differ in the direction of the hypothesis and at least one order exists, then retest with new hook wording.
  - STOP: after the minimum videos per arm, link clicks are zero in both arms, or both rates sit below a floor = ? that you set.
  - NOT ENOUGH DATA: anything else, including fewer than the minimum videos per arm or approval data not yet in.
  - Peeking before the pre-set look date, or adding a third hook, invalidates the printed p.
- **Preconditions:** Section 5 rows for the chosen platform (Shopee or TikTok Shop) and the duplicate-content row resolved; P1 chosen from Section 3 after its checklist is filled; disclosure line in all 8 videos. The platform comparison (Shopee link versus TikTok Shop link) is not run now: it would change page, offer and terms together, so it would be NOT CONTROLLED and would compare, not measure.

### E2 Measuring click-to-order and cancellation for P1 (no arms)
- **Hypothesis:** your click-to-order guess of 0.02 and cancel/refund guess of 0.2 hold for P1 with your audience.
- **Arms:** none; it measures. It reads the same 8 videos B1-B8 and adds no videos.
- **Metric and unit:** placed orders per link click (unit = clicks); then approved orders and cancellations per placed order from the platform report; commission received per Section 4.
- **Sample line:** none (measuring only). It reports `affiliate_calc.py interval --clicks N --orders N` (95% Wilson) with your real counts, quoted unchanged.
- **Stop limits (DRAFT):** maximum duration = ? weeks after the last E1 video, to cover approval lag; maximum spend = ? VND.
- **Decision rule (DRAFT):** read the `interval` output only. NOT ENOUGH DATA while placed orders are fewer than a minimum = ? (an interval from few orders is wide). Once above it: SCALE if the lower end of the interval puts `funnel` net (re-run with the interval's lower end, approved orders and received commission) at or above 0; STOP if the upper end puts it below 0; ITERATE otherwise.
- **Preconditions:** E1 links live; a way to record each order's status over time.

## 9. Performance Dashboard Specification
| Metric | Definition | Source | Refresh | Owner | Decision it feeds |
|---|---|---|---|---|---|
| Views | views per video | TikTok analytics | after each video, then at the pre-set look date | you | E1 denominator |
| Link clicks | clicks on the product link per video | platform report; per-video availability UNKNOWN, else manual capture | same | you | E1 numerator, E2 denominator |
| Click-to-order | placed orders / link clicks | platform report plus own log | weekly | you | E2 |
| Placed orders | orders placed through your links | platform report | weekly | you | E2 |
| Approved orders | orders the platform marks approved; meaning and reversal window UNKNOWN | platform report | weekly | you | E2, Section 10 |
| Cancellation/refund | orders cancelled or refunded divided by placed | platform report | weekly | you | E2 |
| Commission projected / approved / received | three separate columns | model / platform report / your payout record | weekly | you | Section 10 (only received counts as income) |
| Cost | content cost and any other cost | own log | per video | you | net |
| Net | received commission minus cost | own log | at each look date | you | Section 10 |
| Cuts | per video, per hook arm, per platform | own log | at each look date | you | E1 |

## 10. Scale/Stop Recommendation
**NOT ENOUGH DATA.**
- Rule applied: no measured views, clicks or orders exist, so the E1 and E2 rules (both DRAFT) cannot be read. The evidence supports the 8-video test batch (B1-B8) and no larger production run.
- Numbers it rests on: "NET CONTRIBUTION (projected, after cancellation) -156,000.00" and "BREAK-EVEN IMPRESSIONS 104,167" from your guessed rates; "COMMISSION RECEIVED (owner-reported) UNKNOWN".
- Still UNKNOWN: P1-P5, programme eligibility and terms on all three platforms, per-video link-click reporting, your real click and order rates, approval and payout terms.
- What would change it: a read E1 and E2 result under rules you have filled in, resolved Section 5 rows, and received commission data. The 500,000 VND is a ceiling, not a target to spend; the decision belongs to you.

**Please send**
1. 3-5 candidate products with page text, date seen, price, shown commission, review count and 1-star review content (owner-supplied, UNVERIFIED until checked).
2. Views and any link clicks for your last 10-15 videos, and 3-6 real comments that ask about products.
3. Whether your Shopee Affiliate and TikTok Shop accounts are approved, and what each terms page says.
4. The period and channels behind the 40,000 impressions, and what the 300,000 VND cost consists of.
5. Your worse and better values for click-to-order and cancellation.
6. Your blanks: alpha, minimum videos per arm, stop limits, posting time, floor for STOP.

Left out: individual product reviews, ad spending and Facebook-specific content, which wait on the answers above.
