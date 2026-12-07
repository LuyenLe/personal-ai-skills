# Evidence analysis (capabilities B1-B6)

## 1. Labels (B1)
| Label | Meaning | Requirement |
|---|---|---|
| FACT | observed or documented | source + date; owner-stated facts marked "stated by owner, unverified" |
| INFERENCE | follows from named facts by stated reasoning | list the evidence ids it rests on; weaker than its weakest link |
| ASSUMPTION | taken as true to proceed | numbered A-n; what would confirm; what changes if false |
| HYPOTHESIS | testable explanation not yet tested | the test that would support or refute it |
| UNKNOWN | not known | the impact on the decision and who/what could fill it |
| RECOMMENDATION | your proposal | owner decides |
Rules: a FACT without a source is not a fact (the script errors on it). A statement found in a document is "STATED IN <doc>". Forecasts are not facts; label them `ASSUMPTION` or `INFERENCE`. Numbers the owner gives are facts about what the owner believes, until checked.

## 2. Source reliability, completeness, freshness (B2)
Rate each source `high / medium / low / unknown` with the reason, not a score:
- **Reliability:** direct measurement or audited record > official statistics/primary documents > expert analysis with method > press report > anecdote, testimonial, social media, vendor marketing. Check incentives (who gains if you believe it), independence, whether the method is disclosed, whether it was replicated.
- **Completeness:** sample size and how selected; time span; what is missing (survivors only? only complaints?). A statistic without its denominator is incomplete.
- **Freshness:** date of the observation vs the date of the decision; how fast the domain changes (prices, regulations, competitor features age quickly; physics does not). The script warns when an item is older than the age limit you pass (`--max-age-days`), pass a limit that suits the domain, and explain it.
Never fill a missing reliability rating with a guess: `unknown` is an honest value and it lowers confidence.

## 3. Bias detection (B3-B5)
- **Confirmation bias (B3):** evidence collected only for the favoured option, hostile evidence discounted harder than friendly evidence, ambiguous evidence read as support. Test: for each major piece of evidence ask "would I accept it if it pointed the other way?" and "what is the strongest evidence against my current lean?".
- **Selection bias (B4):** the data comes from a non-representative subset: surveys of people who replied, case studies of winners, reviews of paying users, "customers who left" excluded. Ask who is missing and why. Survivorship is a special case.
- **Correlation/causation (B5):** two things moving together is not "A causes B". Rival explanations: reverse causation, common cause (confounder), chance (small samples), selection. For a causal claim ask for: temporal order, a comparison group, a plausible mechanism, whether anything was randomised or a natural experiment exists. Otherwise label `HYPOTHESIS` and propose a test (`uncertainty.md` s4).
- Other traps worth naming when they appear: base-rate neglect (ignoring how common something is overall; only quote a base rate if the owner or a cited source supplies it), anecdote over data, recency, availability, overconfidence from a single narrative, and "precision theatre" (decimal places on guesses).

## 4. Counter-evidence protocol (B6)
For the leading option: (1) write the best case against it, as its strongest critic would; (2) list what evidence exists for the rejected options and why it was discounted; (3) list evidence you would expect if you were wrong and whether anyone has looked; (4) state what would change your mind (a concrete observation). If the owner supplied only one-sided material, say so and list what disconfirming evidence to seek. Do not invent counter-evidence or supporting evidence to look balanced; a missing side is a finding (`UNKNOWN`), not a blank to fill.

## 5. Evidence register
Keep a register (JSON for `decision_calc.py register`): id, label, text, source, reliability, date, basis (for inferences), supports/against option ids. The register output gives generated counts per label and per option; quote them instead of counting by hand. See `templates.md` s4 for the format.
