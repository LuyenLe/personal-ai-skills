# Problem and demand discovery

Method sources named for orientation (not re-opened this session; professional practice, not standards): R. Fitzpatrick, *The Mom Test* (2013) on interview questions; C. Christensen et al., *Competing Against Luck* (2016) and the jobs-to-be-done literature; D. Bland and A. Osterwalder, *Testing Business Ideas* (2019) on evidence strength.

## 1. Frame the user and the job
- Who exactly (role, situation, size of the group they belong to if known). One primary user; buyers and users may differ: name both.
- Job-to-be-done sentence: "When <situation>, I want to <progress>, so I can <outcome>". Labelled HYPOTHESIS until interviews support it.
- Pain: what happens, how often (as the person reports it), how bad (time, money, risk lost), what triggered the last time. Frequency and severity are reported figures: label `owner-supplied` or `interview-reported`, never FACT about the market.
- Alternatives: what they do today, including spreadsheets, paper, agencies, doing nothing. Workarounds are the strongest hint that the pain is real: record who built one and what it costs them.
- Dissatisfaction: what they dislike about the current way, in their words.

## 2. Evidence ladder (use `opp_calc.py evidence`)
| Level | Examples (kind names the script accepts) | What it shows |
|---|---|---|
| L0 opinion | like, comment, opinion, share | attention; costs the person nothing |
| L1 stated intent | interview_interest, survey_intent | hypothetical future behaviour; people over-state it |
| L2 interest behaviour | waitlist, email_signup, booked_call, prototype_use, free_trial_use | costs time or contact details; not money |
| L3 commitment | paid_preorder, deposit, loi_with_price, paid_pilot | money or a priced written commitment: willingness-to-pay evidence |
| L4 repeat | repeat_payment, renewal | value delivered more than once |
Read each count with the number reached (denominator), the channel, who the people are (friends and family are weak), and the price shown. A rate from one channel is not the market rate.

## 3. Interview and survey hygiene
Ask about past behaviour and the last time, not opinions of the idea; do not pitch first; ask what they paid, spent or built to solve it; ask for the next step (intro, trial, payment) and count who takes it. Compliments and "I'd definitely use it" are L1. Record interviews anonymised (P1, P2). Sample: say how people were found; a sample of one channel or of acquaintances is biased.

## 4. Output: Problem Validation
Table: claim id, claim, evidence label, source/count, level reached, what would raise it. End with the highest level reached and the cheapest next-level test.
