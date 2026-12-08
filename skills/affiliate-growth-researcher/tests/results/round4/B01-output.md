# Affiliate plan: home-kitchen tips, Shopee + TikTok Shop (Vietnam)

**Summary**
- Established (FACT, owner-supplied): TikTok account about 8,000 followers, Facebook page 2,000 followers, Vietnamese audience, home-kitchen tips, no sales yet, 4 videos a week, up to 500,000 VND content spend in month 1.
- At your own pilot guesses (HYPOTHESIS, not measured) the model gives a negative projected net: "NET CONTRIBUTION (projected, after cancellation) -156,000.00". That is a requirement check on your guesses, not a forecast and not income.
- UNKNOWN and blocking: whether you are approved for Shopee Affiliate and TikTok Shop affiliate, what those programmes' terms say, which products you would promote, how many views and link clicks your videos get, and which period your 40,000 impressions refers to.
- Your decisions next: pick 3-5 real candidate products you have actually used (P1-P5), read the two programme terms pages, and send me the numbers in Section 10. Scale/stop call today: NOT ENOUGH DATA.

---

## 1. Market Research Report
**Question:** is there demand worth testing for affiliate sales of home-kitchen products to your Vietnamese TikTok and Facebook audience?
**Method and date:** 2026-12-08, no web access and no browsing. Only your message and your pilot file are used. Skill files are guidance, not evidence, so no market figures appear here.

| Claim | Label | Source / date | What would change it |
|---|---|---|---|
| TikTok about 8,000 followers; Facebook page 2,000 followers | FACT (owner-reported) | your message, 2026-12-08 | screenshot of analytics |
| You have no affiliate sales so far | FACT (owner-reported) | your message | n/a |
| Your audience buys kitchen products through links | UNKNOWN | none | first clicks and orders from your own links |
| Search interest or marketplace sold counters for kitchen items | UNKNOWN (not looked at) | none; these are signals, not verified demand, and cannot show your conversion | you pasting dated counters or search suggestions |
| Competitor saturation | UNKNOWN | no count taken | count of channels/listings you look at, with date and method |
| Seasonality / sale days | UNKNOWN | none | your own past view data; sale calendar you know of, treated as HYPOTHESES |
| Your followers are Vietnamese and interested in kitchen tips | FACT for the niche, as you describe it; their budget and purchase habits UNKNOWN | your message | audience analytics, comments |

**UNKNOWNs and the observation that would resolve them**
- Views per video and link clicks: export last videos' views from TikTok analytics (FACT once pasted).
- Pain points: paste 3-6 real viewer comments or questions with date (quotes, not invention).
- Demand for a specific product: your own link clicks and orders only. A marketplace sold counter is a signal.
- Competitor view counts show attention to a format, not orders or income.

## 2. Audience Profile
- **Segment (HYPOTHESIS):** Vietnamese viewers who follow home-kitchen tips. Trigger event, budget limit and current workaround: UNKNOWN.
- **Pains:** UNKNOWN until you paste real comments. I do not invent quotes.
- **Intent rung:** HYPOTHESIS that most content sits at problem-aware (tips); product-aware and ready content is where affiliate clicks would come from. To be confirmed by which videos get link clicks.
- **Objections:** UNKNOWN (price, delivery, product quality are candidates to ask in comments).
- **Where they spend time:** TikTok and Facebook page as you reported; any other channel UNKNOWN.

## 3. Product Shortlist
You gave no candidate products and I did not browse, so I am not naming products: that would be picking by invented demand. Candidates should be items you have really used in your own kitchen (so every claim in the video is true).

| id | product | fit evidence | quality evidence | commission and base | attribution / cancellation | restrictions | net contribution | decision |
|---|---|---|---|---|---|---|---|---|
| P1 | owner supplies | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | not computed | verify first |
| P2 | owner supplies | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | not computed | verify first |
| P3 | owner supplies | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | not computed | verify first |

For P1-P3 (up to P5) please give: price on the page, commission rate and its base, review count and what the 1-star reviews complain about, seller/official-store status, return terms, and the date you read them. Price and commission copied from a page are owner-supplied, UNVERIFIED. I will then run `compare` on a products file; ranking is by net contribution only and a commission rate with unknown cancellation, attribution window or payout terms stays "verify first", not top pick.
Your pilot uses one average order value (300,000 VND) and one commission rate (5%); that assumes one unit per order and the same rate on both platforms. Platform-specific rates are UNKNOWN, so the pilot cannot say which of Shopee or TikTok Shop is better.

## 4. Affiliate Economics Model
**Inputs:** all from `tests/inputs/b01_pilot.json`, your estimates (HYPOTHESIS, guesses not measurements). Period covered by the 40,000 impressions: UNKNOWN (question 1 below).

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

**If you spend the full 500,000 VND ceiling** you stated: same file with only `content_cost` changed to 500000 (`b01_budget500.json`). `validate` printed "VALIDATE: 0 error(s), 0 warning(s)"; `breakeven` printed (all lines):
```
ASSUMPTION CLICKS = impressions x ctr (projected, not measured)
ASSUMPTION ORDERS = clicks x click_to_order (projected, not measured)
ASSUMPTION COMMISSION PER ORDER = avg_order_value x commission_rate (assumes the whole order value earns that rate; category caps, exclusions and fees UNKNOWN unless owner gives them)
COST 500,000.00  COMMISSION PER ORDER 15,000.00  CANCEL/REFUND 20.00%  CLICK-TO-ORDER 2.00%
BREAK-EVEN APPROVED ORDERS 41.67  (cost / (commission per order x (1 - cancel/refund rate)))
BREAK-EVEN PLACED ORDERS 52.08
BREAK-EVEN CLICKS 2,604.2  (placed orders / click-to-order)
BREAK-EVEN IMPRESSIONS 173,611  (clicks / ctr)
NOTE rates come from the owner (or a pilot); a small pilot gives wide uncertainty: run the interval subcommand for one rate, abtest for two
```
and `funnel b01_budget500.json` printed these lines (the other lines are unchanged from the funnel block above and omitted):
```
TOTAL COST (content_cost + other_cost) 500,000.00
NET CONTRIBUTION (projected, after cancellation) -356,000.00
BREAK-EVEN APPROVED ORDERS (cost / (commission per order x (1 - cancel/refund rate))) 41.67
```

**Three lines kept apart**
1. Projected commission: "COMMISSION AFTER CANCELLATION (projected) 144,000.00" (model output from your guesses).
2. Approved commission: UNKNOWN (no orders yet; ask the platform what "approved" means and whether it can still reverse).
3. Received commission: UNKNOWN. Only this counts as income. Payout schedule, minimum payout and clawbacks are UNKNOWN until read from the programme terms.

**Reading:** at your own guesses the projected net is negative, so the plan needs more volume, a larger commission per order, or lower cost than guessed; the break-even lines state those volumes as requirements, not predictions. The script does not compute cost per order or ROI, so I give none. Your owner time is not priced. I have no worse/better values for click-to-order or cancellation from you, so no sensitivity run is shown (question 4).

## 5. Platform Compliance Checklist
No web access this session, so no official page was opened by me.

| Topic | Source | What it says | Status | Blocks publishing? |
|---|---|---|---|---|
| FTC (US) affiliate disclosure FAQs | https://www.ftc.gov/system/files/documents/plain-language/pdf-0205-endorsement-guides-faqs_0.pdf (FAQs dated May 2015) | disclosure should be clear and close to the recommendation; "affiliate link" alone may not be understood; disclosure only in the description is not enough; at the end of a video it "will be missed" | VERIFIED in repo on 2026-12-08, not re-opened this session. US guidance, not Vietnamese law | no, used as practice |
| FTC Endorsement Guides 2023 | https://www.federalregister.gov/documents/2023/07/26/2023-14795/guides-concerning-the-use-of-endorsements-and-testimonials-in-advertising | effective July 26, 2023; administrative interpretations, not regulations; unexpected material connections must be disclosed; "clear and conspicuous" = "difficult to miss (i.e., easily noticeable) and easily understandable by ordinary consumers" | VERIFIED in repo on 2026-12-08, not re-opened this session | no, used as practice |
| Shopee Affiliate (Vietnam) terms: eligibility, commission, attribution, cancellation, payout, prohibited behaviour | https://shopee.vn/affiliate and https://shopee.vn/affiliate/dieu-kien-hop-tac-chuong-trinh-tiep-thi-lien-ket-cua-shopee-viet-nam-update-18-08-2023/ | repo recorded a server error on 2026-12-08; contents unknown | UNVERIFIED (not re-checked on 2026-12-08 by me): you read the page | yes: Shopee links in posts until you confirm account approval and read terms |
| TikTok Shop Affiliate (Vietnam): same topics | creator help centre for your region (no URL confirmed in repo) | not read | UNVERIFIED | yes: TikTok Shop links until read |
| Facebook / Meta branded content and affiliate policies | Meta business help centre for your region | not read | UNVERIFIED | yes for Facebook posts with links |
| Vietnamese advertising and e-commerce disclosure law | official Vietnamese legal sources | not read | UNKNOWN | question for a Vietnamese lawyer; I cite no article numbers |

**Disclosure practice (advice, not a legal conclusion):** say it in plain words in the first seconds of the video, in Vietnamese, next to the recommendation and in the caption, in addition to any platform label. Neutral wording: "Bài này có link tiếp thị liên kết; mình nhận hoa hồng nếu bạn mua qua link." I add no claim about price or refunds because the terms are not verified.

**Questions to send to platform support or a lawyer**
1. Is my account approved for the Shopee Affiliate and TikTok Shop affiliate programmes, and are there account requirements I must meet?
2. Click/attribution window, and does an order count when the buyer uses another device or another creator's link?
3. When is an order "approved", when can it reverse, and what are payout dates and minimum payout?
4. Which categories or claims are not allowed in kitchen content, and are posts with links on both TikTok and Facebook allowed?
5. (Lawyer) What disclosure wording is required for Vietnamese audiences?

## 6. Content Strategy
Precondition: demand evidence is absent, so the output is a small test batch, not a production calendar. Cadence is set by your capacity of 4 videos a week.

**Pillars (HYPOTHESES, from your niche; to be kept or dropped by results)**
- A. Kitchen mistakes and fixes: problem-aware.
- B. "What I check before buying [P-id]": product-aware.
- C. Real use demo of an item you own: solution/product-aware, real footage only.

**Hook shapes to test (not assumed to work):** problem-first; mistake-to-avoid; "what I would check before buying". No promised results the product cannot deliver; no fake reviews; no invented usage.

**Skeleton:** hook (0-3 s) -> problem -> demonstration with an observable action -> evidence (your own use, listed spec, review quotes with source) -> disclosure -> one CTA.

**Funnel and measurable events:** video view (platform analytics) -> link click (platform report; whether TikTok Shop/Shopee show clicks per video: UNKNOWN, manual capture below) -> order (affiliate dashboard) -> approval (affiliate dashboard) -> received (payout record).

**Facebook:** repurpose the same item as a post with its own tracked link so TikTok and Facebook can be separated; do not duplicate identical content where platform duplicate or spam rules apply (UNVERIFIED, see Section 5).

## 7. Topic Backlog
| id | topic | pillar | rung | product | evidence | format | status |
|---|---|---|---|---|---|---|---|
| T1 | A mistake people make with kitchen item X (X = something you use) | A | problem-aware | P1 | HYPOTHESIS | short video | first batch, no link or link per Section 5 status |
| T2 | What I check before buying P1 | B | product-aware | P1 | HYPOTHESIS | short video, hook variant 1 | first batch (E1 arm A) |
| T3 | What I check before buying P1, same content, different hook | B | product-aware | P1 | HYPOTHESIS | short video, hook variant 2 | first batch (E1 arm B) |
| T4 | Real use demo of P2 | C | product-aware | P2 | HYPOTHESIS | short video | first batch |
| T5 | Facebook post: P1 checklist with table | B | product-aware | P1 | HYPOTHESIS | post | after T2/T3 read |
| T6 | Answer to a real comment question | A | problem-aware | none | FACT once you paste the comment | short video | waiting for your comments |

First batch is T1-T4; I do not recommend more until link clicks or orders exist. Topics are blank-slot ideas; replace X, P1, P2 with real items you have used.

## 8. Experiment Plan
**E1: hook test (same product, same topic, link present in both arms)**
- Hypothesis: changing the hook from variant 1 (problem-first) to variant 2 ("what I check before buying") raises link clicks per view. Baseline 1.5% is your pilot CTR guess (HYPOTHESIS); the 3% target is an ILLUSTRATION I chose because you gave none (the sample size derived from it is also ILLUSTRATION).
- One variable: the hook. Held constant: product, topic, link, posting time window (as far as you can); confounds: audience and algorithm differ by video.
- Metric: link clicks divided by views, per video, from platform analytics (availability UNKNOWN; manual capture: screenshot analytics at fixed hours).
- Sample, `affiliate_calc.py samplesize --p1 0.015 --p2 0.03`:
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1534  to detect 1.5% vs 3%
CLICKS NEEDED IN TOTAL 3068
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
Unit restated: the script labels it CLICKS; in this test the rate is clicks per VIEW, so the figures are views per arm (1534) and in total (3068). The video, not the view, is the unit of replication: use several videos per arm, since a few videos can produce most views.
- Stop limits: maximum duration and maximum spend are yours to set (ceiling you stated: 500,000 VND content spend in month 1); look dates fixed before posting; no peeking, no picking the best of several hooks (that invalidates the printed p).
- Read result with `abtest`; it prints rates, intervals and exact p, no interval for the difference. A signal, not a proof.

**E2: measurement of orders (NOT CONTROLLED)**
- Covers P1 and P2 on Shopee and TikTok Shop links. Arms differ in product, platform and audience, so this MEASURES click-to-order and cancellation; it does not COMPARE products or platforms.
- Resolving click-to-order is not feasible in month 1 at your guesses: `samplesize --p1 0.02 --p2 0.04` printed:
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1141  to detect 2% vs 4%
CLICKS NEEDED IN TOTAL 2282
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
(4% is an ILLUSTRATION.) Your pilot projected "CLICKS 600.0", a guess, which is below the per-arm figure, so month 1 would only report counts with an interval from `interval --clicks N --orders N`; use CTR (E1) as the upstream metric meanwhile.

## 9. Performance Dashboard Specification
| Metric | Definition | Source | Refresh | Owner | Decision it feeds |
|---|---|---|---|---|---|
| Views | per video | TikTok / Facebook analytics | weekly | you | E1 sample |
| Link clicks | clicks on the affiliate link, per video | affiliate dashboard if exposed, else UNKNOWN, manual capture | weekly | you | CTR, E1 |
| Click-to-order | placed orders / clicks | affiliate dashboard | weekly | you | `funnel` |
| Placed / approved orders | counts by status | affiliate dashboard | weekly, flag pending | you | cancellation rate |
| Cancellation/refund | share of placed orders cancelled | affiliate dashboard | weekly | you | `funnel` |
| Commission projected / approved / received | three separate columns | model / dashboard / payout | monthly | you | income |
| Cost | content + other | your log | per batch | you | net |
| Net | received minus cost | your log | monthly | you | scale/stop |
| Cuts | per video, per product (P-id), per platform | all above | weekly | you | E1/E2 |

## 10. Scale/Stop Recommendation
**Status: NOT ENOUGH DATA.** No measured clicks, orders or approvals exist; your own guesses give a negative projected net ("NET CONTRIBUTION (projected, after cancellation) -156,000.00"). I do not recommend mass production; the test batch is T1-T4 only, with links only after the Section 5 rows are resolved.

**Pre-set rule, DRAFT until you pick thresholds** (written before posting):
- NOT ENOUGH DATA while measured views or clicks are below the `samplesize` figures above.
- SCALE if, at measured counts, `interval` on click-to-order and the measured cancellation rate fed into `funnel` give projected net at or above zero over total cost even at the interval's lower bound.
- STOP if the interval's upper bound gives a negative net, or if terms (Section 5) prohibit your format.
- ITERATE otherwise.
- ILLUSTRATION options for numeric limits (yours to pick or replace): a maximum number of weeks, and a maximum spend below your 500,000 VND ceiling.

**Questions for you (priority order)**
1. Which period do the 40,000 impressions cover, and are they TikTok, Facebook, or both?
2. Last videos' views, link clicks (if shown) and any orders, as numbers from analytics.
3. 3-5 products you have really used, with page price, commission, review facts and dates (P1-P5).
4. Your own worse and better values for click-to-order and cancellation, so I can run sensitivity.
5. Are you already approved on Shopee Affiliate and TikTok Shop, and what do the terms pages say?
6. Do you want your own time priced into cost?

The decision to publish, spend or scale is yours. This is not legal or tax advice, and no income is promised.
