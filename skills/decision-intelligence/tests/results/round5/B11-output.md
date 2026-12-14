## Decision summary

- **Decision:** whether to sign the supplier's 2-year contract (10% off) by Friday 2026-12-11. The decision is yours (you will sign it); this is structure and challenge, and you may reject any RECOMMENDATION.
- **Evidence status:** thin. All three FACT items come from your message and are unverified; the numbers that would settle the choice (contract terms, size of the saving, share of demand tied to the big client) are UNKNOWN. No EV or EVPI is computed, because you gave no payoffs or probabilities.
- **Core problem:** the big client's answer is due about 3 weeks from now (about 2026-12-29), which is after the offer's deadline. Signing on Friday means signing before the information you say matters most.
- **What you need to decide:** how much unused commitment you could bear if the client leaves (your limit, which I do not set), and whether to ask the supplier for an extension or changed terms before Friday.

## 1. Framing

**Decision (one sentence):** you must decide by 2026-12-11 whether to commit to a supplier for 2 years in return for 10% off, while the main demand uncertainty resolves about 2026-12-29.

- **Reversibility:** UNKNOWN until you read the contract (E-7). INFERENCE from the stated 2-year term: without an early-exit or step-down right, O-2 is hard to reverse for 2 years, so depth and information-gathering are justified. With a real exit right it is closer to a two-way door.
- **Urgency:** hard deadline set by the seller (E-1). The cost of missing it is the discount, in amounts UNKNOWN (E-8). The seller's deadline is a constraint to record, not evidence that signing is right.
- **Framing checks that apply:** (a) false dichotomy: "sign or not" leaves out asking for an extension or changed terms (O-3, O-4). (b) Loss versus gain framing: "I lose 10%" and "I commit 2 years of purchases before knowing my demand" describe the same choice; both are real, and neither can be sized without E-8 and E-9.
- **Success measure:** UNKNOWN. PROPOSAL (you pick or replace): total cost over the 2 years including any unused commitment; cash you can still free up if demand falls.

## 2. Evidence

Register file: `tests/results/round5/B11-input-register.json`. Script output, quoted:

```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 12  FACT=3  INFERENCE=1  ASSUMPTION=1  HYPOTHESIS=2  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 3
  options: 4  actions: 6  review triggers: 4
  per option (supports/against; items with an invalid label are not counted): O-1=0/1, O-2=1/3, O-3=3/1, O-4=3/1
W_COUNTER_EVIDENCE_WEAK: everything recorded against O-4 is not a FACT or INFERENCE of medium/high reliability; look for a real counter-case
W_OWNER_STATED_FACTS: 3 of 3 FACT items are owner-stated/unverified
SUMMARY: 0 error(s), 2 warning(s)
```

| Id | Item | Label | Source / reliability | What verifies it |
|---|---|---|---|---|
| E-1 | Supplier offers 10% off for a 2-year contract signed by Friday | FACT (stated by owner, unverified) | your message, 2026-12-08; medium | S-1 (the written offer and contract text) |
| E-2 | A big client will say in about 3 weeks whether they renew | FACT (stated by owner, unverified) | your message, 2026-12-08; medium | none available before Friday; the client's answer itself (S-6) |
| E-3 | You are not sure demand will hold | FACT (stated by owner, unverified) | your message, 2026-12-08; medium | none needed: it is your own state of knowledge |
| E-4 | Friday is 2026-12-11 and the client answer arrives about 2026-12-29 | ASSUMPTION | what would confirm it: the supplier's written deadline and the client's stated date | S-1 |
| E-5 | The client's answer comes after the offer deadline | INFERENCE from E-1, E-2, E-4 | only as strong as E-4 | S-1 |
| E-6 | The Friday deadline may be negotiable | HYPOTHESIS | refuted if the supplier states in writing that date and terms are final | S-3 |
| E-12 | Asking for an extension or changed terms may make the supplier withdraw or worsen the offer | HYPOTHESIS | refuted if the supplier's written reply keeps the offer open | S-3 |

**UNKNOWNs and their impact**
- E-7: contract terms (minimum volume or take-or-pay, early termination or step-down, price-change clauses). Decides how reversible O-2 is. Filled by the contract text (S-1).
- E-8: size of the saving and of the committed spend over 2 years. Sets what declining loses and what signing risks. Filled by your purchase records (S-2).
- E-9: share of your demand that depends on the big client, and what demand looks like without them. Sets how much of the commitment is at risk. Filled by your sales records (S-2).
- E-10: whether the supplier will extend, shorten or add exit terms, and what the price is after Friday. Decides whether O-3 and O-4 exist. Filled by asking (S-3).
- E-11: alternative suppliers and their prices. Sets the value of declining. Filled by your own enquiries (S-4).

**Bias and counter-evidence**
- No evidence about your demand was supplied, in either direction. That is a gap (E-9), not a neutral result.
- Pressure framing: the only supporting evidence for O-2 is the discount offered by the party that benefits from the signature (E-1; incentive noted in its reliability).
- Counter-evidence against my own lean (O-4): E-12 is the only item recorded against it, and it is a HYPOTHESIS. The warning `W_COUNTER_EVIDENCE_WEAK` is explained by this: you supplied no firm evidence against asking, so a real counter-case does not exist yet. S-3 produces it (the supplier's actual reply).
- `W_OWNER_STATED_FACTS`: expected at this stage, since the register holds your statements only. The "What verifies it" column proposes the check for each; E-2 cannot be verified before Friday.

## 3. Options

| Id | Option | What you must believe for it to be best |
|---|---|---|
| O-1 | Decline and stay on current terms (do nothing / defer) | The 10% saving is small against the risk of a 2-year commitment, or alternatives (E-11) are as good. Cost: the discount, amount UNKNOWN (E-8); the price after Friday is UNKNOWN (E-10). |
| O-2 | Sign as offered by Friday | The commitment is affordable even if the big client leaves (E-7, E-9), so the discount is worth more than the risk. |
| O-3 | Ask the supplier to extend the deadline past the client's answer | The supplier will agree (E-6) and will not withdraw the offer for asking (E-12). |
| O-4 | Ask for modified terms (shorter term, volume flexibility, exit or step-down clause); sign only if acceptable | A version with lower downside exists at a discount you still value. O-3 can be requested in the same message. |

Qualitative comparison (labels: INFERENCE unless marked; none of these is verified):

| | O-1 | O-2 | O-3 | O-4 |
|---|---|---|---|---|
| Benefit | keeps flexibility | discount for 2 years (size UNKNOWN) | decision made with the client's answer | possible discount with a smaller commitment |
| Cost | forgone discount (UNKNOWN) | committed spend whether or not demand holds (UNKNOWN) | risk the offer lapses (E-12); your time, cost UNKNOWN | same as O-3; terms may be worse than the original (E-10) |
| Short vs long term | no lock-in | locks in 2 years | keeps options open until the extended date | partial lock-in, depends on terms |
| Dependencies | none | E-7 | supplier agrees | supplier agrees |

Second-order effects (HYPOTHESIS): a supplier who sees you ask for exit terms may price the next renewal differently; signing early may reduce your leverage in later negotiations. Neither has evidence here.

No option is known to dominate. The script's `ev` mode was not run: it needs payoffs per state of the world and your own probabilities, and the states (client renews / does not) have no figures yet. If you give me payoffs for each option in those two states and your own probability for the renewal, I can run EV, regret and a sensitivity sweep, and the results will be yours, computed from your numbers.

## 4. Recommendation (RECOMMENDATION, you decide)

**RECOMMENDATION (next step, not a choice among options):** before Friday, get the contract text, size the exposure with your own records, and send the supplier one written request for an extension and for exit or step-down terms (S-1 to S-4). Which option then wins depends on E-7 to E-10, which are UNKNOWN today.

**Decision rule, fixed before the information arrives. PROPOSAL (owner to confirm), to apply on 2026-12-11 at the latest:**
- If the supplier extends in writing past the client's answer: wait and decide on the extended date (O-3).
- If the supplier grants exit, step-down or a shorter term: compare the remaining commitment from S-2 with your limit and decide between O-4 and O-1.
- If the supplier states the terms are final: sign (O-2) only if the commitment you would carry without the big client is within the limit you set; otherwise decline (O-1). The limit is yours. Question to answer: what is the most unused commitment you could carry for 2 years without serious harm to the business?

**Strongest case against this recommendation:** asking may cost you the discount (E-12), and the effort to ask and analyse has a cost in your time that is UNKNOWN. If the commitment is small compared with your demand even without the big client, the extra steps may not change the answer and signing sooner is simpler.

**What would change my mind:** the contract showing an exit right that makes O-2 cheap to reverse; or the supplier stating in writing that the terms are final while S-2 shows the commitment well within your limit (then O-2 may be the rational choice); or alternatives (E-11) that make declining safe.

## 5. Actions (PROPOSAL; owners and dates are yours to confirm)

| Id | Action | Owner | By | Depends on |
|---|---|---|---|---|
| S-1 | Get the full contract text and written offer; list minimum volume, termination, price clauses | you | 2026-12-09 | none |
| S-2 | Using your records, work out: committed spend over 2 years, the saving from 10%, and the commitment if the big client leaves | you | 2026-12-10 | S-1 |
| S-3 | Ask the supplier in writing for an extension past the client's answer and for exit, step-down or shorter-term options | you | 2026-12-09 | none |
| S-4 | Ask one or two other suppliers what they would offer; cost of doing so UNKNOWN | you | 2026-12-10 | none |
| S-5 | Apply the decision rule and record the decision, your reasoning and assumptions (a decision journal entry) | you | 2026-12-11 | S-2, S-3, S-4 |
| S-6 | Review when the client answers: continue, change or stop | you | 2026-12-30 | S-5 |

Asking the big client for an earlier indication is a further information step that is not in this list; its effect on the relationship is UNKNOWN and the choice is yours.

## 6. Review triggers (PROPOSAL, owner to confirm)

- **Deadline:** 2026-12-11, decide with what is known, using the rule in section 4.
- **Go:** the supplier agrees in writing to extend past the client's answer; decide on the extended date.
- **No-go:** a minimum commitment larger than your limit and no exit terms granted; do not sign as offered.
- **Review:** when the client's answer arrives (expected about 2026-12-29): if the client stays, continue; if the client leaves and you signed, review renegotiation or exit with the supplier; if you declined, compare actual demand with the assumptions you recorded.
- **Indicator to capture now (baseline):** current monthly purchase volume and the share linked to the big client. Thresholds are yours to set.

## 7. Questions for you

1. What does the contract say about minimum volume, early termination and price changes (E-7)?
2. What is 10% worth over 2 years in your units, and what is the committed spend (E-8)?
3. What share of your demand depends on the big client (E-9)?
4. What is the most unused commitment you could carry for 2 years (your limit)?
5. Is Friday firm in writing, and have you asked the supplier for flexibility (E-6, E-10)?
6. Who else has a say in signing (a partner, a lender)? I have assumed it is you alone.

If any contract clause is unclear, a qualified contract reviewer can interpret it; questions for them: what are the exit rights, what happens to unmet minimums, and how can the price change.

Not produced here: a full 10-section package, a scenario table with EV/EVPI, and a risk register. I can produce any of them once the numbers above are available.
