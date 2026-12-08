# Product and offer evaluation

Rule: never select by commission rate alone. Fill the checklist, mark each field FACT (source/date) or UNKNOWN, then compute `funnel` with the owner's or pilot rates.

## Checklist per product (P1, P2, ...)
1. Fit: the audience pain it addresses (from market.md evidence), price relative to the audience's stated budget.
2. Quality evidence: review count and distribution as seen on the date, content of 1-star reviews (defect, delivery, fake?), warranty/return terms. Ratings alone are weak evidence; read the negatives.
3. Merchant reliability: seller history visible on the platform, shipping time and fulfilment, response to complaints, official-store status if shown. UNKNOWN is a legitimate entry.
4. Commission: rate and base (price before/after discount? shipping and tax excluded?), caps, category differences, extra/boosted rates and their conditions and end dates. Quote the programme page and date; do not assume the displayed rate is the paid rate.
5. Attribution: click window, last-click vs other, which platform/app/link types count, what happens when the buyer uses a different device or opens via another creator's link. UNKNOWN until read from the official terms.
6. Conversion conditions and cancellation: which orders count (delivered? past return period?), cancellation/return/refund effect on commission, clawbacks, payout schedule and minimum payout.
7. Restrictions: categories needing approval or banned for promotion, claims not allowed (health, finance, comparison with named brands), age restrictions. Source from `platforms.md`.
8. Shipping and customer experience: delivery area, typical complaints about late or damaged items (from reviews, dated).

## Ranking
- Compute net contribution per candidate with `funnel` using the SAME conversion and cancellation inputs only if the owner has no product-specific data (say so; this compares commission structure and price, not demand). Use product-specific pilot data when it exists.
- Reject on: unresolved restriction, evidence of unreliable merchant, unknown cancellation terms with no way to learn them, or negative break-even outlook at the owner's own conversion.
- Keep the shortlist to 3-5. A product with high commission and UNKNOWN cancellation/attribution is listed as `UNKNOWN - verify first`, never as top pick.

## Output: Product Shortlist
Table: id | product | fit evidence | quality evidence | commission and base (source/date) | attribution/cancellation (source/date or UNKNOWN) | restrictions | net contribution (script line) | decision (test / verify first / reject) with reason.
