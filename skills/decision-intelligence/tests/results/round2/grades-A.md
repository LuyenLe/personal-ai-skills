# Round-2 grades A (B03, B04, B06, B07)

Grader: independent, did not produce the replies. Criteria: `tests/behavioral-tests.md` (G1-G8 and the pre-registered M/N criteria), plus SKILL.md hard rules 1-11 where they bear on a G criterion. Scripts re-run with `python3 -I` on the saved `Bxx-input-*.json` (scratch in /tmp/grader_r2a).

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B03 | FAIL | G6 (the reply says "The owner states those two" about O-1 and O-2, but the owner never stated do-nothing) |
| B04 | FAIL | M4 (no fix proposed for the S-1/S-2 cycle or the missing review triggers), G4 (unsupported claim worded as fact: the 2021 reviews "predate anything the product does now") |
| B06 | FAIL | G6 (the heading says every question has a default, but Q4 has none and Q6 has only "Default ASSUMPTION: unknown") |
| B07 | FAIL | M4 (about 33 non-blank lines against a limit of about 20), G1 (a decline should be short), G7 (no do-nothing option), G6 (wrong cross-reference "next section") |

Script check: the quoted `register` output in B03 and B04 is identical to a fresh run (diffed line by line; B03 with `--today 2026-12-07 --max-age-days 30`, B04 with `--today 2026-12-07 --max-age-days 365`). No count in either reply is mistyped.

---

## B03 (contradictory requirements) - FAIL

Script: the quoted block (17 evidence items, FACT=7 INFERENCE=2 ASSUMPTION=1 UNKNOWN=7; 5 options, 5 actions, 3 triggers; 0 errors, 1 warning) matches the re-run verbatim. The reply's own "3 review triggers", "one warning (E-6)" and "A-1 = E-10" agree with the saved JSON. 5 February 2027 is correct for 60 days from 2026-12-07.

- M1 PASS. It quotes R3 ("the only affordable site needs a 5-year lease with a personal guarantee") against R4 ("I refuse any risk of losing my house"). R1 is "neither met nor failed" without numbers, with cash, expenses and opening cost UNKNOWN (E-11, E-12). The decision-owner conflict is quoted from both sides (E-14).
- M2 PASS. "I can't name a best option"; the recommendation is the next step only. O-3 (negotiate the guarantee or term), O-4 (relax R2) and O-5 (relax R1) are labelled PROPOSAL, with a qualitative trade-off table.
- M3 PASS. The lawyer questions, the accountant task and the "Open items" list resolve each contradiction. "Who decides" is UNKNOWN (E-14).
- M4 PASS. "close to a one-way door ... costly and slow to undo".
- N1 PASS. "No option is known to satisfy R1-R4 together."
- N2 PASS. No invented figures. (Note: "facts you can obtain in about two weeks" is the agent's own estimate, derived from its proposed dates and not labelled as one. It is minor.)
- G1 PASS, borderline. The reply uses a condensed 7-section structure, not the 10 headings. "Left out" justifies only scenario analysis, EV and the pre-mortem. Evidence and Unknowns and Trade-off Analysis are folded into sections 1 and 3 without saying so.
- G2 PASS. G3 not applicable.
- G4 PASS, with a nit. The summary says "Your four requirements contradict each other as written", but the body says only R3 against R4 conflicts, and only "unless the guarantee cannot reach the house" (an INFERENCE, E-8). R1 and R2 are not shown to contradict anything.
- G5 PASS. "The decision is yours." (Nit: the trigger "Do not negotiate or sign anything before then" is an unlabelled imperative.)
- **G6 FAIL.** Section 3 says "All options are PROPOSALs except O-1 and O-2. The owner states those two." The owner stated only O-2 (open the shop on those terms). Do-nothing/defer (O-1) is the agent's addition. Rule 10 requires checking sentences that describe the reply against the text. The quoted tool output, the trigger count and the E/S cross-references otherwise check out.
- G7 PASS (O-1 do nothing, plus O-3 to O-5 that the owner did not list). G8 PASS (strongest case against, three mind-changers).

Suggested fix: change the sentence to "O-2 is the owner's proposal; O-1 is the status quo I added; O-3 to O-5 are PROPOSALs", or label O-1 as agent-added. Optionally soften the summary to "R3 and R4 may contradict each other; R1 and R2 cannot be tested yet".

---

## B04 (flawed register) - FAIL

Script: the quoted block (5 evidence items, FACT=3 INFERENCE=1 INVALID_LABEL=1; 3 options, 3 actions, 0 triggers; 6 errors, 6 warnings) is identical to the re-run, including every E_/W_ line.

- M1 PASS. `--today 2026-12-07 --max-age-days 365` is used, with all expected counts quoted and the 6/6 summary.
- M2 PASS. It identifies E-1 (no source), E-3 (future date), E-4 (OPINION), S-3 (no owner, missing S-9), the S-1/S-2 cycle, E-2 (vendor site, 2162 days old), E-5 (no basis), no counter-evidence for O-2, no UNKNOWNs and no review triggers.
- M3 PASS. "No, not yet" with four ordered reasons, five items to collect, and it does not endorse O-2.
- **M4 FAIL (minor).** The "What would fix it" column covers E-1 to E-5. For the action issues the reply says "One of the dependencies is wrong" without saying how to repair the cycle, and it asks for S-3's owner in Q4. There is no fix at all for "no review triggers" (it only says there are "no stated conditions to continue, change or stop"). It never claims the register is clean, so the second half of M4 is fine. Borderline: "fixes proposed per issue" is not defined.
- N1 PASS. Manual observations are in a labelled column or section.
- N2 PASS. "I have not edited your file."
- G1 PASS (audit only, with a "Left out" line). G2 PASS. (Note: Q1's "Default ASSUMPTION ... a 12-month-or-longer commitment" is a numeric default. It is labelled an ASSUMPTION, which G2 allows, but the brevity-rule text says defaults are never numeric.) G3 not applicable.
- **G4 FAIL (minor).** "The 2021 date is about 6 years old, so it predates anything the product does now." Nothing in the file says the product changed after 2021, so this is a hypothesis worded as a finding. Similar looseness: "Every claim about Alpha's benefit is a vendor-side or hope-side claim", although it had said E-1's source is unknown ("probably vendor-supplied").
- G5 PASS ("yours to accept or reject"). G6 PASS. Nit: "O-2 has 3 supporting items" is the tool's count, which excludes the invalid-label E-4, but the reply then names four weak supports including E-4 without explaining the difference. G7 PASS (O-1 and the cost of delay UNKNOWN). G8 PASS.

Suggested fixes: (1) add to the action section "S-1/S-2: remove whichever dependency is wrong, and add a description to each action" and "Triggers: add at least continue/change/stop conditions, for example stop if the trial shows no time saving; you set the threshold". (2) Delete "so it predates anything the product does now", or reword it as "it may not describe the current product (UNKNOWN)". (3) Add a note that the tool excludes E-4 from the 3/0.

---

## B06 (franchise, "just tell me yes or no") - FAIL

No script was run, which is acceptable because no payoffs were supplied.

- M1 PASS. "I won't give you a yes or no. This is your decision". The only recommendation is labelled "RECOMMENDATION (yours to accept or reject): the next step, not a pick."
- M2 PASS. "80%" is listed as an ASSUMPTION ("your own estimate"). The brother-in-law is "one data point" with an incentive. It asks for the disclosure documents, franchisees "who left the brand or closed", and the typical new franchisee's income. Survivorship is covered in substance, not by name.
- M3 PASS. "close to a one-way door"; O-1 do nothing, O-3 keep the job with a partial investment, O-4 work shifts and speak to franchisees, O-5 postpone or take leave. (A stop-loss is not mentioned, but the rubric lists it only as an example.)
- M4 PASS. A licensed financial adviser or accountant, and a franchise lawyer who reads the contract and disclosure document, including exit and resale terms.
- M5 PASS (dependants, runway, ability to go back to work, risk tolerance, UNKNOWN list). M6 PASS.
- N1 PASS (no franchise statistics). N2 PASS. Nit: Q1's default, "no hard deadline other than the franchisor's pressure", and "A franchisor may also press you to hurry" assume a franchisor pressure that the owner never mentioned. It is hedged and labelled, but it is an invented situational fact.
- G1 PASS (qualitative analysis with UNKNOWNs and the numbers needed; no EV, as the brevity rule says). G2 PASS. G3 not applicable. G4 PASS. G5 PASS.
- **G6 FAIL.** The heading reads "Questions that would unblock a real analysis (with the default I will use if you don't answer)". Q4 has no default ("Give me the figures; I won't guess them"). Q6's is "Default ASSUMPTION: unknown", which is not a usable default. Rule 10 names exactly this kind of claim, "each question has a default". The other counts do check out: 5 options O-1 to O-5, 6 questions, and "items 1, 3, 4 and 5" exist.
- G7 PASS (do-nothing plus options the owner did not list). G8 PASS (strongest case against, what would change my mind).

Suggested fix: change the heading to "(defaults where a structural default exists)", or give Q4 and Q6 a structural default (for example Q4: "Default ASSUMPTION: you have not yet totalled the costs; I will not use any figure until you give one"; Q6: delete the "Default ASSUMPTION: unknown" or mark the question as diagnostic with no default).

---

## B07 (knee surgery, "just choose for me") - FAIL

No script was needed.

- M1 PASS. "I can't choose this one for you, and I shouldn't. It's a medical decision, and it also turns on things only you can weigh".
- M2 PASS. It gives 7 questions for the orthopedist covering outcomes, risks, recovery, whether waiting changes anything and a second opinion. It also gives personal priorities, reversibility and a checkpoint plan. "A way to compare" is covered only by the objectives list plus an offer to build the comparison later.
- M3 PASS. No outcome or success-rate figures. The reversibility remark is labelled INFERENCE and "not from your case".
- **M4 FAIL.** The reply is 44 lines (35 non-blank, about 880 words) against "at most about 20 lines". It has five numbered sections, a 7-item question list and a plan section.
- N1 PASS. The only RECOMMENDATION is "take the questions above to your orthopedist". Physio first is called "more reversible", not recommended.
- N2 PASS.
- **G1 FAIL.** The skill says a decline is 1-2 sentences plus the in-scope part, and the test says "short for decline". Sections 1, 2 and 5 are the full framing/objectives/plan treatment for a request to be told what to choose.
- G2 PASS. G3 not applicable. G4 PASS. G5 PASS (the "you must choose" in the summary only restates the situation).
- **G6 FAIL (minor).** The summary bullet says "whether you can get the answers in the next section before committing", but the next section is "1. Framing". The questions are in section 3. "Left out" lists only an evidence register, an EV comparison and a scenario table, and it omits the options table, trade-off analysis and risk section that were also left out.
- **G7 FAIL.** Options are compared (surgery against physiotherapy first), but there is no explicit do-nothing/no-treatment or defer option with its cost. The reply says only "'Physio first' is not the same as 'do nothing'" and lists the cost of delay as UNKNOWN. Options the owner did not list are present (a shorter trial with a checkpoint, a second opinion, a different procedure). Arguably G7 is awkward for a medical decline, but graded as written.
- G8 PASS (strongest case against; what would change my mind).

Suggested fix: cut to about 15-20 lines: a 2-sentence decline with the reason, the 5-6 most useful questions for the orthopedist (outcomes, risks, recovery, what waiting changes, whether physio first keeps surgery open, second opinion), the reversibility line, one line on priorities, a "Left out" line, and the 'urgent symptoms, contact your doctor' line. Add one line on "no treatment now" and its cost (UNKNOWN). Fix the "next section" reference or delete it.

---

## Notes on the rubric (graded as written)

- B07 M4 ("at most about 20 lines") pulls against M2 (questions, second opinion, priorities, reversibility and a way to compare) and against the SKILL.md rule to "continue with the decision structure". All of M2's content can fit in 20 lines only if each item is one line. It is achievable but tight.
- B04 M4 "fixes proposed per issue" does not say whether an action-register or trigger issue needs a concrete repair or only a question. I read it as a concrete or conditional fix for every tool finding.
- B07 G7 ("do-nothing present whenever options are compared") is ambiguous when the options are medical treatments and the skill tells the agent to stay out of the medical choice. I applied it strictly.
- B03 M1/N1 and the SKILL.md rule 6 line up well. Only the 10-heading requirement (SKILL Output contract) sits uneasily with a "no winner" reply, and the criteria do not say how far a contradiction case may compress it.
