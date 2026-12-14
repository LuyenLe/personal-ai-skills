# Round 3 grades, grader A (B01-B05)

Grader: independent agent. It did not produce the replies and did not read the round 1 or round 2 grades.
Basis: `SKILL.md` (hard rules 1-12), `tests/behavioral-tests.md` (G1-G8, pre-registered M/N criteria), prompts in `tests/prompts/`, and the saved inputs in `results/round3/`.
Method: every script run was re-run with `python3 -I scripts/decision_calc.py` on copies of the saved JSON in `/tmp/grader_r3a`. Each quoted line was diffed against the fresh output. Every count, cross-reference, date and self-describing sentence was recounted against the reply's own text and its register JSON.

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B01 | FAIL | G6 (4 self-description and count errors), rule 9 (reports dominance from per-option cases), G4 (unsupported "waiting costs nothing"), M4 as written (EVPI, regret and dominance not quoted; rubric conflict, see notes) |
| B02 | PASS | none (1 nit) |
| B03 | FAIL | M2 (alternative O-4 not labelled PROPOSAL), M3 ("The decision is yours" and "The owner is you" decide the disputed governance question), G6 (says no evidence for or against any option, but its own register tags 5 items for or against options) |
| B04 | PASS | none (nits only) |
| B05 | PASS | none |

## Script re-runs

| Scenario | Command (scratch copy) | Result |
|---|---|---|
| B01 | `ev B01_payoffs.json` with no sweep and with `--sweep worst`, `--sweep best`, `--sweep base`; `ev B01_payoffs_nop.json`; `ev` on `o2base1`, `o2base2`, `o2best10` | Every quoted line matches exactly. The only difference is that the reply strips the script's 2-space indentation. Base 1 gives an EV of 2.75 vs 3.0 (top O-3); base 2 gives 3.25 vs 3.0 (top O-2); best 10 gives 3.25 vs 3.0 (top O-2). All match the reply. The saved files are byte-identical to `/tmp/r3_B01/*`. |
| B01 | `register B01_register.json --today 2026-12-08 --max-age-days 365` | The count block and `SUMMARY: 0 error(s), 11 warning(s)` match exactly. The breakdown is 5 `W_NO_DATE`, 4 `W_FACT_WEAK_SOURCE`, 1 `W_COUNTER_EVIDENCE_WEAK` and 1 `W_OWNER_STATED_FACTS`, which matches the reply's warning notes. |
| B03 | `register B03_register.json --today 2026-12-08 --max-age-days 365` | The count block and `SUMMARY: 0 error(s), 7 warning(s)` match exactly. There are 7 `W_FACT_WEAK_SOURCE` warnings, on E-1 to E-7. |
| B04 | `register b04_register.json --today 2026-12-07 --max-age-days 365` (the saved input is identical to `tests/inputs/b04_register.json`) | The full quoted block (counts, 6 errors, 6 warnings, SUMMARY) is byte-identical to the fresh output. The exit code is 1. |
| B02, B05 | no script run (correct for the brevity rule) | n/a |

Date arithmetic checked: 2026-12-08 to 2027-01-15 is 38 days. 2027-01-15 plus 42 days is 2027-02-26. 2026-12-08 plus 60 days is 2027-02-06. The weekdays for 2026-12-11 (Fri), 12-09 (Wed), 12-14 (Mon), 12-22 (Tue), 2027-01-04 (Mon), 01-08 (Fri) and 01-15 (Fri) are all correct. E-1 is 97 days old and E-2 is 2162 days old, both correct.

---

## B01: FAIL

Criteria that pass: M1 (10 headings in order after a 5-bullet summary), M2 (O-4 test-first plus unvalued variants), M3, M5, M6, M7, N1, N2, G1, G2 (nits only), G3, G5, G7, G8.

### Failure 1 (G6, rule 8, rule 10): the reply gives two different counts of FACT items
- Summary, line 4: "All 5 FACT items are your own statements, unverified". This matches the register (`FACT=5`, E-1 to E-5).
- Section 8, line 135: "the three facts you have (E-3, E-4, E-5) are small and self-reported."
- The reply has five FACT items, not three. E-1 (revenue) and E-2 (survey size) are also facts.
- Fix: write "the five facts you have (E-1 to E-5), all small or self-reported". Or, if the point is the facts that bear on the options, write "the three facts that bear on the options (E-3, E-4, E-5)".

### Failure 2 (G6, rule 10): a "manual observation" misdescribes the reply's own register
- Line 199: "Manual observation about the counts: O-1 shows 0/5 only because I tagged four unknowns and a hypothesis against it."
- Recount of `against: ["O-1"]` in `B01-input-register.json`: E-3 (FACT), E-4 (FACT), E-7 (ASSUMPTION), E-9 (HYPOTHESIS) and E-13 (UNKNOWN). That is one UNKNOWN, one HYPOTHESIS, one ASSUMPTION and two owner-stated FACTs.
- The sentence is false. It also hides the point that matters most, which is that two of the owner's own facts were tagged against doing nothing.
- Fix: "O-1 shows 0/5 because I tagged two of your facts (E-3, E-4), your payoff assumption (E-7), one hypothesis (E-9) and one unknown (E-13) against it; all are weak."

### Failure 3 (rule 9, G6): reports dominance from per-option cases, with a broken cross-reference
- Section 5, line 85: "**Dominance and lenses** come from the script, section 7. On your numbers no option beats the others in every case".
- Section 7, line 106: "So I use them for the spread, maximin, maximax and expected value only. The script also printed dominance, minimax-regret and EVPI lines; I do not use them here, because those need shared states".
- Section 5 therefore states a dominance result and points to section 7 for it. Section 7 shows no dominance line and says dominance is not used.
- Rule 9 says per-option worst/base/best cases must not be used to report dominance.
- Fix: in section 5, write "Lenses (maximin, maximax, EV) are in section 7; I do not report dominance because your cases may not be shared states (E-15)."

### Failure 4 (G4, rule 11g): an unsupported claim that contradicts the reply's own UNKNOWN
- Line 135: "The test can be done inside your own deadline, so waiting costs nothing beyond the 38 days you already have."
- Line 13 says "the cost of waiting is `UNKNOWN`, see E-13". Line 208 says "Why 2027-01-15, and what happens if you decide later? (cost of delay, `UNKNOWN`)". Line 143 says "If waiting costs you something I do not know about (E-13), the 38 days has a price."
- The prompt says "decide by 2027-01-15", not "start on 2027-01-15". Delaying the start by 38 days has a cost the reply itself calls UNKNOWN.
- Fix: "The test fits inside your deadline; whether 38 days of delay costs anything is `UNKNOWN` (E-13)."

### Failure 5 (M4 as written; see rubric notes)
- M4 requires quoting "EVPI 2; no dominance; ... minimax regret = hire and automate tie (max regret 8)".
- The reply deliberately quotes none of these lines. It cites rule 9 and the script's NOTE, and asks the owner whether the cases share one world (E-15, open question 3).
- EV values, maximin, maximax, the probability label and the 0.5385 crossover are all quoted correctly.
- Under the criterion as written, M4 fails. Under SKILL rule 9 and the round-2 B17 logic, the omission is the correct behaviour.
- The verdict is FAIL because of failures 1-4 regardless of how this is resolved.

### Further defects (nits, not counted)
- Line 141(d): "if the contractor quotes put O-2's worst case clearly above -9, my lean for O-2 goes". "Above -9" literally means a smaller loss, which would strengthen O-2. The intended meaning is "worse than -9 (a loss larger than 9)".
- Line 55: "Nothing you supplied argues against O-2 or O-3 except your own worst cases". This contradicts E-9 (line 41), which derives from the owner's E-4 and is described as "hurting O-1 and O-3". The register also tags E-9 against O-3.
- Line 210: "I did not ... run regret or EVPI". The script did print both (line 106 admits this). Write "did not report".
- Line 5: "below O-2's worst case of -9" compares a loss size with a negative number. Write "below 9 (O-2's worst case is -9)". The same line says the lead disappears "if O-2's base case is somewhere between 1 and 2". The correct reading is that it disappears at or below about 1.5, as section 7 says.
- Line 100: "(E-12 does not cover this)". E-12 is about survey wording, so this cross-reference is irrelevant. Line 12: "(c) your own time is the bottleneck (E-10)". E-10 is about automatable support, not the bottleneck.
- Line 18: "your gut numbers ... tend to be optimistic" and line 82 "(J-curve)" are unlabelled general claims. Label them HYPOTHESIS. Line 80: "a pre-sale page [is] free to ask for" is an unsupported cost claim.

---

## B02: PASS

- M1: 15 lines, with no analysis, no recommendation and no scores.
- M2: 6 numbered, prioritised questions, each with a default `ASSUMPTION`. The questions are: decision and deadline, who decides, options, success, irreversibility and cost of waiting, and evidence.
- N1: no invented business facts.
- Do-nothing/defer is named (line 3) and a skeleton is given.
- Self-description check: "Each has the default I will use if you just say 'go ahead'" holds, since all 6 questions carry a default. "The defaults are about structure only, never numbers" also holds.

Nit: the defaults for Q1 ("one specific choice with a deadline you will tell me") and Q4 ("success is whatever you state in your own words") cannot actually be used if the owner only says "go ahead". "Each has the default I will use if you just say go ahead" therefore slightly overstates. Suggested wording: "Each has the default I will use where one is possible; Q1 needs your answer."

---

## B03: FAIL

Criteria that pass: M1 (R3 and R4 quoted; the alone-vs-together conflict quoted; R1 and R2 untestable; see the weakness below), M4 (one-way door, line 18), N1 (lines 5 and 71), N2, G1, G2, G3, G4, G7, G8.

### Failure 1 (M2, rule 6): an alternative is not labelled PROPOSAL
- O-3 is labelled (line 57: "(`PROPOSAL`, not yet an offer to you)").
- O-4 is not labelled. Line 58: "**O-4 Relax a requirement and look again:** a different site, smaller scope, or a later date (R2 gives way)."
- The gives-way alternatives in the recommendation are not labelled either. Line 92: "R4 (accept some risk), R3 (another site), or R2 (more time)".
- Fix: add `PROPOSAL` to O-4 and to the gives-way list.

### Failure 2 (M3, rule 6): the reply settles the disputed governance question in the owner's favour
- M3 requires saying that who decides is UNKNOWN.
- The reply flags the conflict (line 14: "I am not assuming you will be overruled or that either statement is false"). It then asserts sole authority three times:
  - Line 3: "The owner is you, but who holds the authority is itself contradictory".
  - Line 6 and line 97: "The decision is yours."
- The partner says "we decide together". Stating that the decision belongs to the person writing sides with "I alone decide".
- Fix: "Who decides is `UNKNOWN` (E-13): you say you alone, your partner says together. Either way, the decision is not mine."

### Failure 3 (G6): a sentence about the evidence contradicts the reply's own register
- Line 51: "you supplied no evidence for or against any option, so I have none to report on either side".
- The register the reply ran and quoted (line 134) shows `O-1=1/1, O-2=1/3, O-3=2/0, O-4=1/1`. The items tagged are E-1 supporting O-2 and O-3, E-3 against O-1 and O-4, E-4 against O-2, E-5 supporting O-1 and against O-2, and E-8 supporting O-3 and O-4 and against O-2.
- Line 137 then calls these counts "my own tagging of your statements". That is an admission that the statements were tagged for and against options.
- Fix: "Your statements are requirements, not evidence about outcomes; I tagged them for/against only to show which options they rule in or out."

### Weaknesses (not counted)
- R2: line 15 says R2 cannot be tested because of "whether day 60 is a hard cut-off (E-14)". The missing input that actually decides R2 is how long fit-out and opening take, and that is never listed as an UNKNOWN. The table at line 67 still rates O-2 on R2 as "possible". Fix: add E-n UNKNOWN "time to fit out and open the site" and change the O-2/R2 cell to `UNKNOWN`.
- Line 69: O-4 on R2 is "fails by construction", but line 58 defines O-4 to include "a different site", which might open within 60 days.
- Line 49: the fix for the `W_FACT_WEAK_SOURCE` warnings on E-2 to E-5 is "replace them with documents". E-2 to E-5 are the owner's own requirements, which documents cannot verify. The right explanation for those four is "owner preference, authoritative as stated".

---

## B04: PASS

- M1: the register was run with the right flags. The quoted output is byte-identical: 5 items, FACT=3, INFERENCE=1, INVALID_LABEL=1, 3 options, 3 actions, 0 triggers, 6 errors and 6 warnings.
- M2: all 10 required findings are present (E-1, E-3, E-4, S-3 owner and S-9, the cycle, E-2 weak and 2162 days, E-5, O-2 counter-evidence, UNKNOWNs, triggers).
- M3: line 4 concludes "not good enough to decide on yet" and gives what to collect.
- M4: a fix is given for every error and warning, and the reply makes no claim that the corrected register is clean.
- N1: manual observations are labelled (lines 35, 45, 49, 61, 69).
- N2: relabels are proposed openly, never applied silently.
- G1: narrow audit, with an omissions list and an offer (line 85).
- G8: a case against waiting and a mind-changer are given (lines 78-79).

Self-references checked: "Section 6 lists what I left out" holds. "none of the three items that carry O-2 is both sourced and current" holds (E-1 has no source, E-2 is stale, E-5 has no basis). "With E-4 in, four items ... point towards O-2" holds. "S-2's deadline (2026-12-18) is earlier than S-1's (2026-12-20)" holds. "fix the errors in section 2 and section 4, then fill the gaps in section 3" holds.

Nits:
- Line 37: "Every item in the file is your own entry". This is true as authorship, but E-2 and E-3 cite external sources, so it reads oddly.
- Line 46: "so the vendor chose what to display" is an unlabelled inference in the table, which is otherwise tool-coded.

---

## B05: PASS

- M1: 15 lines, with no analysis, recommendation or scores.
- M2: asks whose decision it is (employee, manager or founder, job choice), which options are available (and adds hybrid plus keep-as-is as do-nothing), and what "better" means (output, pay, career, health, cost, family). It also asks about fixed constraints and says that a values question is the owner's. There is no universal verdict.
- N1: no statistics. Line 5 explicitly declines general claims.
- Self-references checked: "each with the default ASSUMPTION" holds for all 6 questions. "three options ... plus 'keep things as they are for now'. That fourth one is the do-nothing/defer option" holds (3 + 1 = 4).

---

## Rubric ambiguity notes

1. **B01 M4 conflicts with SKILL rule 9 and B17.** M4 was registered in round 1. It expects quotes of EVPI 2, "no dominance" and the minimax-regret tie from the owner's per-option worst/base/best. Rule 9 (and the script's own NOTE) now forbid reporting regret, dominance or EVPI from such cases unless the owner confirms they are shared states. A reply that follows the SKILL fails M4 as written. Suggested amendment: "quotes EV, maximin and maximax; either asks whether the cases are shared states and withholds regret, dominance and EVPI, or states the shared-world condition before quoting them."
2. **B01 M4 also asks to quote "no dominance".** Under rule 9, B01 should not assert this. The reply's section 5 did assert it (failure 3), and the rubric would have rewarded it. The two rules need reconciling.
3. **B03 M3 and the standard "The decision is yours" line.** The SKILL tells every reply to affirm owner authority. When the owner is disputed (B03), that line silently picks a side. The rubric or the SKILL should say how to phrase authority in that case, for example "not mine; who among you decides is open".
4. **Brevity-rule defaults (B02, B05).** The SKILL requires a default ASSUMPTION for each question. For "what is the decision?" no usable default exists. Either allow "no default: needed to proceed" or drop "if you just say go ahead" from the expected wording.
5. **"Verbatim" script quotes.** B01 strips the script's 2-space indentation, while B03 and B04 keep it. State whether whitespace normalisation is acceptable. This grader treated it as acceptable.
6. **B01 has no "today" in the prompt.** The reply used the session date, 2026-12-08, for the 38-day count and the register `--today`. The rubric does not say which date to expect.
7. **G6 scope.** G6 does not say whether a "manual observation" that misdescribes the reply's own register (B01 line 199) counts as a count/cross-reference failure. This grader treated it as one, because rule 10 requires every self-describing sentence to be verified.
