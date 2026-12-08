# Affiliate economics

Convention (printed by the script): rates are fractions; clicks = impressions x CTR when not measured; orders = clicks x click-to-order when not measured; approved = orders x (1 - cancel/refund rate); commission after cancellation = approved x commission per order; net = commission after cancellation - (content cost + other cost). Owner's time is not priced unless the owner enters it.

## Three lines that must never be merged
1. Projected commission (model output from assumed or measured rates).
2. Approved commission (platform shows the order as approved/confirmed - ask what that status means and when it can still reverse).
3. Received commission (money paid out to the owner). Only this is income. Payout lag, minimum payout and clawbacks are UNKNOWN until read from the programme terms.

## Workflow
1. `validate FILE` -> fix every E_ line (typical: 3 typed for 3%, clicks above impressions, negative cost).
2. `funnel FILE` for a plan or a period; `breakeven FILE` for the volume needed; `series FILE` for weekly real rows (pending periods are excluded from approval rates and flagged).
3. State which inputs are measured (own data), pilot (small sample, give n), or owner estimates; a conversion rate estimated from few orders carries wide uncertainty: run `interval --clicks N --orders N` (95% Wilson) before trusting it; `samplesize` says how many clicks a test needs.
4. Sensitivity: re-run `funnel`/`breakeven` with the owner's own worse and better values for click-to-order and cancellation (the owner supplies the values; if they supply none, ask for them or label ILLUSTRATION). Say how many orders are needed before the rate is informative (use `samplesize` or the interval, not a rule of thumb). `breakeven` prints the volume needed at the supplied rates; it does not solve for the rates.
5. Several products: put them in a `products` list and run `compare FILE` (net contribution ranked, UNKNOWN products left unranked); the arithmetic ranks by net contribution only; fit, restrictions and merchant evidence also decide the shortlist (offers.md). Acquisition cost: `other_cost` holds ad spend, samples and other acquisition costs; the script does not compute cost per order or ROI, so say so rather than hand-divide.
6. Cost side: content production (tools, props, paid help), ads/boosts, sample products, platform fees if any. Time of the owner is a stated option, not hidden.

## Reading results
- Revenue per click = projected commission per click after cancellation (script line); compare it with cost per click only when paid traffic is used.
- A negative projected net at the owner's own rates is a finding, not a failure of the skill: say what would have to change (rate, price, cost) as a requirement.
- Never convert a projection into "you will earn". Phrase as "at these inputs the model gives ...".
