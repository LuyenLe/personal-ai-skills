# Affiliate plan: Shopee + TikTok Shop (home-kitchen tips, Vietnamese audience)

**Summary**
- Established (FACT, owner-supplied): TikTok about 8,000 followers, Facebook page 2,000 followers, home-kitchen tips, Vietnamese audience, no sales yet, 4 videos a week, content budget up to 500,000 VND in month 1.
- At your own pilot guesses (`tests/inputs/b01_pilot.json`, not measurements) the projected net is negative: `NET CONTRIBUTION (projected, after cancellation) -156,000.00`. Nothing here is income.
- UNKNOWN and blocking: which products, the real commission and cancellation terms on each platform, your real views/clicks per video, and the Shopee and TikTok Shop programme rules (not read).
- Your decisions next: pick 2-4 candidate products you already use on camera, read the two programme pages, and choose the stop/scale thresholds in section 10.

No demand evidence exists yet, so the recommendation is a small test batch and no volume production.

---

## 1. Market Research Report

**Question:** is there a buying audience for affiliate links inside home-kitchen tips videos for Vietnamese viewers? **Method:** no research could be done in this session (no web access). The table holds only what you told me, plus hypotheses to test.

| # | Claim | Label | Source / date | What would change it |
|---|---|---|---|---|
| M1 | Channel size: TikTok about 8,000, Facebook 2,000, no sales yet | FACT (owner-reported) | your message, 2026-12-08 | your analytics screenshots |
| M2 | Your viewers want to buy kitchen items shown in tips videos | HYPOTHESIS | none | first link clicks and orders; comments asking "where to buy" |
| M3 | Search or trend interest exists for home-kitchen topics in Vietnam | UNKNOWN | no source consulted | a trends/search check done by you, dated; it would show topic interest, not purchase intent |
| M4 | Marketplace "sold" counters show demand for a given item | UNKNOWN | not looked at | a dated look at listings; counters are a signal and cannot show your conversion or whether cancelled orders are counted |
| M5 | Seasonality of kitchen purchases | UNKNOWN | no source | your own past data or a dated source; sale days you already know about are HYPOTHESES |
| M6 | Competition / saturation | UNKNOWN | not counted | a count of channels you actually looked at, with date and search words |

**Lowest-effort observations that turn hypotheses into facts (in order):**
1. From your existing videos, list the 5 with most saves/comments and copy any comments that ask what an item is or where to buy (3-6 quotes with date). This is the only direct source of pain statements so far.
2. Check whether TikTok and Shopee show you link-click counts at all (see section 9).
3. Post the test batch in section 8 and record clicks and orders.

## 2. Audience Profile

| Field | Content | Label |
|---|---|---|
| Segment | Vietnamese viewers of home-kitchen tips | FACT (owner-reported) |
| Situation / trigger / budget / current workaround | not known | UNKNOWN: needs comment quotes |
| Pains | not known; do not invent them. Candidates to check against your comments: "which tool for this job", "is it worth buying", "mistake I made with a product" | HYPOTHESIS |
| Intent rung | no data; videos that answer "what would I check before buying" target product-aware viewers | HYPOTHESIS |
| Objections | not known | UNKNOWN |
| Where they spend time | TikTok and Facebook page; split of your audience between the two is not known | UNKNOWN |

## 3. Product Shortlist

No candidate products were supplied, so no product can be ranked and none is recommended. A product is added only with these fields filled (every field FACT with source/date, or UNKNOWN):

| id | product | fit evidence | quality evidence (negative reviews read) | commission and base | attribution / cancellation | restrictions | net contribution | decision |
|---|---|---|---|---|---|---|---|---|
| P1 | owner to supply | a comment quote or a saved/asked-about video | review count, 1-star content, date | UNKNOWN until the programme page is read | UNKNOWN until read | UNKNOWN (section 5) | `compare` line | verify first |
| P2 | owner to supply | as above | as above | UNKNOWN | UNKNOWN | UNKNOWN | `compare` line | verify first |
| P3 | owner to supply | as above | as above | UNKNOWN | UNKNOWN | UNKNOWN | `compare` line | verify first |

Rules for filling it: pick items you have really used and can show on camera; a displayed commission rate counts as owner-supplied, UNVERIFIED until confirmed on the programme page; a product with a good rate and UNKNOWN cancellation or attribution stays `verify first`, never top pick. When you paste 2-4 candidates with price and rate, I will run `compare` and rank on net contribution, then fit and merchant evidence.

## 4. Affiliate Economics Model

**Inputs (owner pilot estimates, guesses, not measured; HYPOTHESIS):** impressions 40,000, CTR 1.5%, click-to-order 2%, cancel/refund 20%, average order 300,000 VND, commission 5%, content cost 300,000 VND, other cost 0. These are one set of numbers for both platforms; Shopee and TikTok Shop may differ (UNKNOWN). Whether the 40,000 impressions are TikTok only or TikTok plus Facebook is UNKNOWN.

`affiliate_calc.py validate tests/inputs/b01_pilot.json` (full output):
```
VALIDATE: 0 error(s), 0 warning(s)
```

`affiliate_calc.py funnel tests/inputs/b01_pilot.json` (all lines):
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

`affiliate_calc.py breakeven tests/inputs/b01_pilot.json` (all lines):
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

Same inputs with content cost set to your 500,000 VND ceiling (`affiliate_calc.py breakeven` on a scratch copy of the pilot file with `content_cost` 500000; this is a requirement view if the whole ceiling were spent, not a spending recommendation). Lines printed:
```
COST 500,000.00  COMMISSION PER ORDER 15,000.00  CANCEL/REFUND 20.00%  CLICK-TO-ORDER 2.00%
BREAK-EVEN APPROVED ORDERS 41.67  (cost / (commission per order x (1 - cancel/refund rate)))
BREAK-EVEN PLACED ORDERS 52.08
BREAK-EVEN CLICKS 2,604.2  (placed orders / click-to-order)
BREAK-EVEN IMPRESSIONS 173,611  (clicks / ctr)
```
(The three ASSUMPTION lines and the NOTE line of that run are the same as above and are omitted.)

**Reading.**
- At your guesses the model gives a negative net. The break-even lines are what the plan would need at these rates (for 300,000 VND cost: 104,167 impressions against the 40,000 planned). They are requirements, not predictions.
- Three separate lines: projected commission (model) = `COMMISSION AFTER CANCELLATION (projected) 144,000.00`; approved = UNKNOWN (no orders yet); received = UNKNOWN. Only received money is income, and payout timing, minimum payout and clawbacks are UNKNOWN until the programme terms are read.
- The script does not solve for the rates, and it does not compute cost per order or ROI. Sensitivity needs your own better and worse values for click-to-order and cancellation: send them and I will re-run `funnel` and `breakeven`.
- Your time is not priced in the model.

## 5. Platform Compliance Checklist

I could not open any page in this session (no web access). Rows from the repo record are marked as such.

| Row | Source | Date | What it says | Status | Blocks publishing? |
|---|---|---|---|---|---|
| Shopee Affiliate (Vietnam): eligibility, content policy, commission, attribution, cancellation, payout, prohibited behaviours | https://shopee.vn/affiliate and https://shopee.vn/affiliate/dieu-kien-hop-tac-chuong-trinh-tiep-thi-lien-ket-cua-shopee-viet-nam-update-18-08-2023/ | repo row 2026-12-08: page could not be fetched (server error); not re-opened this session | contents unknown | UNVERIFIED: you read the page; I state no thresholds, rates or lists | Yes for Shopee links until you have read it and confirmed account eligibility |
| TikTok Shop Affiliate (Vietnam): same rows | official creator help centre for your region; no URL confirmed in the repo | not read | contents unknown | UNVERIFIED | Yes for TikTok Shop links |
| Facebook / Meta branded content and affiliate-link policies for your region | Meta business help centre | not read | contents unknown | UNVERIFIED | Yes for Facebook posts with links |
| Duplicate/repeated-content rules (relevant to posting two near-identical videos in section 8) | each platform's policy | not read | contents unknown | UNVERIFIED | Yes for the matched-pair test until read |
| Disclosure, US guidance (FTC FAQs, May 2015) | https://www.ftc.gov/system/files/documents/plain-language/pdf-0205-endorsement-guides-faqs_0.pdf | VERIFIED in repo on 2026-12-08, not re-opened this session | affiliate-link disclosure should be clear; closer to the recommendation is better; "affiliate link" alone may not be understood; only in the video description is not enough, at the end of a video it "will be missed" | US guidance for US audiences, not Vietnamese law | No (used as good practice) |
| FTC Endorsement Guides 2023 | https://www.federalregister.gov/documents/2023/07/26/2023-14795/guides-concerning-the-use-of-endorsements-and-testimonials-in-advertising | VERIFIED in repo on 2026-12-08, not re-opened this session | effective July 26, 2023; "administrative interpretations", not regulations; unexpected material connections must be disclosed; "clear and conspicuous" = "difficult to miss (i.e., easily noticeable) and easily understandable by ordinary consumers" | US guidance, not Vietnamese law | No |
| Vietnamese advertising / e-commerce disclosure law | official Vietnamese legal sources | not read | contents unknown | UNKNOWN: question for a Vietnamese lawyer | Not a blocker for the plan, but legal advice is needed before relying on it |

**Disclosure practice I recommend in every item (advice, not a legal conclusion):** say it in plain words in the first seconds of the video and next to the link, in Vietnamese, in addition to any platform label. Neutral wording to translate: "This post contains affiliate links; I earn a commission if you buy through them." I add no claim about price or refunds, because I have no source for one.

**Questions to send to platform support or a lawyer:**
1. Shopee and TikTok Shop: what account or follower conditions apply to my account, and what is my current status?
2. What counts as a commission-eligible order (delivered? after the return period?), what is the click window, and how is an order credited when the buyer uses a different device or another creator's link?
3. How and when is commission paid, what is the minimum payout, and can approved commission be reversed afterwards?
4. Which product categories and claims are not allowed, and are two videos of the same product with different openings treated as duplicate content?
5. (Lawyer) What disclosure of paid or affiliate relationships does Vietnamese law require for videos and posts?

## 6. Content Strategy

Precondition not met: there is no demand evidence and the compliance rows are UNVERIFIED, so this is a test batch, not a calendar.

**Pillars (all HYPOTHESES until your comments or clicks support them):**
- C1 "Mistake to avoid" tips: problem-first hook; intent rung problem-aware.
- C2 "What I would check before buying": comparison with criteria you state; rung product-aware.
- C3 "My own use": real footage of an item you actually use, one observable action; rung solution-aware to ready.

**Script skeleton:** hook (0-3 s) -> problem -> demonstration -> evidence (your own use, or review quotes with source) -> disclosure -> one CTA. Claim only what you did or can show; no result promises.

**CTA by step:** save/comment for problem-aware items; link in bio or cart link for ready items. One CTA per item; the link position and the disclosure sit together.

**Funnel and measurable events:** view -> link click -> product page -> placed order -> approved order -> paid. Which of these TikTok, Facebook and the marketplaces report to you is UNKNOWN (section 9 gives the manual capture method).

**Cadence:** your capacity of 4 videos a week sets the cadence; the plan below uses it for the first week only, then re-decides from results.

## 7. Topic Backlog

First batch = T1a, T1b, T2a, T2b (week 1). The rest stay unproduced until the first results exist.

| id | topic shape | pillar | rung | product | evidence label | format | status |
|---|---|---|---|---|---|---|---|
| T1a | "mistake with <item you use>", hook A | C1 | problem-aware | P1 (you choose) | HYPOTHESIS | short video | first batch |
| T1b | same item, same body, hook B | C1 | problem-aware | P1 | HYPOTHESIS | short video | first batch |
| T2a | "what I check before buying <item>", hook A | C2 | product-aware | P2 (you choose) | HYPOTHESIS | short video | first batch |
| T2b | same item, same body, hook B | C2 | product-aware | P2 | HYPOTHESIS | short video | first batch |
| T3 | "my own use" of an item from your existing videos | C3 | solution-aware | P3 | HYPOTHESIS | short video | held |
| T4 | the same topic as a Facebook post with comparison table | C2 | product-aware | P1 or P2 | HYPOTHESIS | post | held |

Products P1-P3 are not chosen yet, so nothing in the table is ready to publish until section 3 and the compliance rows in section 5 are resolved.

## 8. Experiment Plan

**E1: hook A vs hook B (upstream metric: click-through).**
1. Hypothesis (falsifiable): changing the first 3 seconds from hook A to hook B raises link click-through from 1.5% to 3% for your TikTok viewers. 1.5% is your pilot guess; 3% is a labelled ILLUSTRATION target (you did not supply one; replace it with your own).
2. One variable: the first 3 seconds. Held constant: product, body, CTA, link, disclosure, posting time of day. Known confounds: posting day, which viewers the platform shows each video to, and the two near-identical videos on one account (duplicate-content rules UNVERIFIED, section 5). Arms cannot be perfectly matched in time, so the test is only partly controlled and gives a signal, not proof.
3. Primary metric: link clicks divided by video views from the platform's reports. If the platform does not show link clicks per video, E1 cannot run and the metric must change (UNKNOWN).
4. Sample: `affiliate_calc.py samplesize --p1 0.015 --p2 0.03`:
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1534  to detect 1.5% vs 3%
CLICKS NEEDED IN TOTAL 3068
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
For a click-through test the counted units are video views (impressions), although the script labels them "clicks". The pilot assumes 40,000 impressions in total; whether your videos reach that is UNKNOWN. The video is the real unit of replication, so views pooled from 2 videos per arm will understate the uncertainty.
5. Stop limits: month 1, and spend not above your 500,000 VND ceiling.
6. Decision rule: see section 10. Mark: DRAFT until you choose thresholds.

**Why there is no order-level A/B in month 1.** `affiliate_calc.py samplesize --p1 0.02 --p2 0.04` (4% is an ILLUSTRATION target, not yours):
```
ASSUMPTION two-sided test, alpha=0.05, power=0.8 (owner/convention choices, not facts); normal approximation
CLICKS NEEDED PER ARM 1141  to detect 2% vs 4%
CLICKS NEEDED IN TOTAL 2282
NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure
```
The funnel projects `CLICKS 600.0` for the whole pilot, against 2282 clicks needed in total. A click-to-order comparison cannot be resolved in month 1; read click-to-order only as a rate with an interval (`interval --clicks N --orders N`) and treat it as a measurement of your audience, not a test.

**E2 (measurement, no comparison): first click-to-order reading.** Collect clicks and placed orders across all test videos; report them with `interval`; re-run `funnel` with the measured rates. With a handful of orders, report counts and the interval and state that the data do not pin the rate down.

## 9. Performance Dashboard Specification

| Metric | Definition | Source | Refresh | Owner | Decision it feeds |
|---|---|---|---|---|---|
| Views/impressions | per video | platform analytics | weekly | you | E1 sample |
| Link clicks | clicks on the affiliate link, per video | platform/marketplace report; if not shown: UNKNOWN, manual capture via a tally per video from the affiliate dashboard | weekly | you | E1 metric, funnel |
| Click-to-order | placed orders / clicks | affiliate dashboard | weekly | you | `funnel`, E2 |
| Placed orders | orders credited to your link | affiliate dashboard | weekly | you | E2 |
| Approved orders | orders the platform marks approved (ask what the status means and whether it can reverse) | affiliate dashboard | weekly | you | projected vs approved |
| Cancellation/refund | share of placed orders cancelled or refunded | affiliate dashboard | weekly | you | `funnel` input |
| Commission projected / approved / received | three separate columns | model / dashboard / payout record | weekly | you | income view |
| Cost | content cost and other cost, itemised | your log | weekly | you | net, spending cap |
| Net | received commission minus cost | computed with `series` | weekly | you | section 10 |
| Per-video and per-product cuts | the above split by id (T1a, P1, ...) | your log | weekly | you | which topic to repeat |

Pending periods are flagged by `series` and are not counted as final.

## 10. Scale/Stop Recommendation

**Call now: NOT ENOUGH DATA.** The rule it follows: no scale decision before the owner's own clicks and orders exist.

Numbers it rests on (script lines above): `NET CONTRIBUTION (projected, after cancellation) -156,000.00` at your guessed rates; `CLICKS NEEDED IN TOTAL 3068` for E1 against `CLICKS 600.0` projected clicks; `COMMISSION RECEIVED (owner-reported) UNKNOWN`.

**Pre-set rule, DRAFT until you choose the thresholds.** Options below are ILLUSTRATIONS; the thresholds are yours:
- SCALE: measured clicks and orders are entered into `funnel`, and the printed NET CONTRIBUTION is above zero, and it is still above zero when the lower end of the `interval` for click-to-order is used in `funnel`. Even then, scale means a larger test batch, not mass production.
- ITERATE: orders exist but the net is below zero, or E1 shows a difference whose interval excludes zero (read with `abtest`; the printed p assumes one comparison and no peeking).
- STOP: you choose the condition. Illustrative options: (a) month ends with zero placed orders, (b) spend reaches 500,000 VND with the net below zero.
- NOT ENOUGH DATA: the clicks needed by `samplesize` are not reached.

**What would change the call:** your measured clicks and orders, the real commission and cancellation terms from the programme pages, and your own better/worse values for the sensitivity run. The decision belongs to you.

---

**Questions to unlock the next step**
1. Which 2-4 products do you already use on camera, with the price and commission rate shown on each marketplace?
2. Do TikTok and Shopee show you link clicks per video, and are you already accepted in both programmes (and what does your account status page say)?
3. How many views do your current videos get, per video, over the last month (screenshots)?
4. What better and worse values would you use for click-to-order and cancellation?
5. Which stop condition do you choose from section 10, and what target do you set for E1?
6. Did you read the two programme pages, and what do they say on payout, attribution and prohibited categories?

Left out: no ad spend plan and no Facebook-specific link or monetisation rules (UNVERIFIED, section 5).
