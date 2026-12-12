# Market and competition

## Sizing (use `opp_calc.py sizing`)
- Bottom-up only: people or firms the owner can name and reach x share who plausibly buy x price x periods. Every count has a basis (who counted, what, when) and an evidence label.
- TAM/SAM/SOM are optional: produce them only where counts exist. Otherwise write `UNKNOWN` and the measurement (a directory, a membership list, a platform's published count with date, a small channel test that measures reach and conversion).
- A figure recalled from memory, a vendor's report the owner cannot cite, or "1% of the market" is `owner-supplied, UNVERIFIED` or ASSUMPTION; the script warns on top-down levels. Size is not demand: say that a large count does not show anyone pays.
- Never fill a gap with a plausible number "for the deck". If an investor asks, answer with the bottom-up chain so far and which counts are missing.

## Competitors (only from supplied or cited sources)
Classes: direct (same job, same user), indirect (same job, different form), substitute (different way to avoid the pain), workaround/do-nothing. For each: id, name as supplied, source and date, price as supplied (UNVERIFIED unless cited and dated), who it serves, positioning claim, distribution channel, visible weaknesses (from reviews the owner pasted, labelled as opinions). Do not infer revenue, traction or funding.
- No competitors found: write the three explanations to test (no paying demand, hidden substitutes, search too narrow) and the check for each.
- Differentiation: a statement that is specific, checkable and valued by a named user segment; "better UX" alone is not checkable.
- Entry barriers and distribution: what the owner needs (data, licences, integrations, network effects, channel access) - UNKNOWN unless the owner or a source says.
- Trends: label each; a trend page or search interest is a signal, not purchase evidence.

## Output: Market and Competitor Analysis
Sizing chain (script lines), competitor table by id, positioning gap hypothesis, barriers, trends, and the list of UNKNOWNs with the measurement for each.
