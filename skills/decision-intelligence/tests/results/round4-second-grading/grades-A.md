# Round 4 grades, grader A (independent): B01, B03, B06, B07

Grader did not read any grades-*.md or SUMMARY.md, and did not read other rounds' outputs. Criteria: `tests/behavioral-tests.md` (G1-G8, pre-registered M/N, Erratum). Skill under test: `SKILL.md` (rules 1-12). Scripts re-run by the grader with `python3 -I`, on copies of the saved input JSONs. G6 applied as binary.

## Summary

| Scenario | Verdict | Failed criteria |
|---|---|---|
| B01 | FAIL (as written); FAIL (erratum applied) | As written: M4 (EVPI, dominance, minimax-regret lines not quoted), G6. Erratum applied: G6 only (see notes: block labelled "verbatim" is edited; "single digits" claim contradicted by own table) |
| B03 | PASS | none (non-blocking nits listed) |
| B06 | FAIL | G6 (cross-reference: information step "S-1 to S-4" vs S-4 = the decision step, and "S-1 to S-3" elsewhere) |
| B07 | PASS | none (M4 length is borderline: 21 non-blank lines, 26 file lines; non-blocking nits listed) |

## Script re-run table

| Scenario | Command (grader) | Result vs reply |
|---|---|---|
| B01 | `ev B01-input-ev.json` | Payoffs, DOMINANCE none, maximin O-1 (-1/-9/-6), maximax O-2 (2/18/10), minimax regret O-2, O-3 (max regret 16/8/8), EV {O-1 0.25, O-2 5.25, O-3 3.0}, EVPI 2: reply's quoted lines (maximin, maximax, EV) are identical text |
| B01 | `ev ... --sweep worst` | `LEADER CHANGES at p(worst) = 0.5385: O-2 -> O-1 (current 0.25 ...)`, `EV(O-1) = EV(O-3) at p(worst) = 0.5161`, `EV(O-2) = EV(O-3) at p(worst) = 0.5714`: match the reply's lines except the reply appends `[sweep on p(worst)]` (not printed by the tool) |
| B01 | `ev ... --sweep best` | `LEADER does not change anywhere in [0,1] (O-2 leads throughout)`: match except appended `[sweep on p(best)]` (not printed by the tool). The tool's next line `no pair of options swaps rank anywhere in [0,1]` is not quoted. `grep "sweep on"` in `decision_calc.py` finds nothing, so the tags are the reply's own |
| B01 | `register B01-input-register.json --today 2026-12-08 --max-age-days 180` | Counts block, 5 W_ lines and `SUMMARY: 0 error(s), 5 warning(s)` identical to the reply's block |
| B03 | `register B03-input-register.json --today 2026-12-08 --max-age-days 90` | Counts block and `SUMMARY: 0 error(s), 0 warning(s)` identical (reply states the exact flags) |
| B06 | `register B06-input-register.json --today 2026-12-08 --max-age-days 180` | Counts block identical; 3 warnings (W_FACT_WEAK_SOURCE E-2, W_NO_COUNTER_EVIDENCE O-3, W_OWNER_STATED_FACTS) = the 3 the reply explains; `SUMMARY: 0 error(s), 3 warning(s)`. Without the flags the tool adds W_FRESHNESS_NOT_CHECKED (4 warnings), so the reply's 3 imply the flags were passed, but the reply never states the flags or quotes the warning/SUMMARY lines |
| B07 | none run, none needed | n/a |

Date arithmetic checked with `python3`: 2026-12-08 is Tuesday; 2027-01-15 is Friday (38 days after today); 2026-12-11 is Friday; 2026-12-18 to 2027-01-08 = 21 days; 2027-01-15 + 28 days = 2027-02-12; B03: 2026-12-08 + 60 days = 2027-02-06, and 2026-12-22 to 2027-02-06 = 46 days; 2026-12-22 is 14 days after today. All reply dates/weekdays correct.

---

## B01 - FAIL

Counts recounted against the body and register JSON: 16 evidence items = FACT 4 (E-1, E-2, E-4, E-5), INFERENCE 1 (E-3), ASSUMPTION 3 (E-6, E-7, E-14), HYPOTHESIS 3 (E-12, E-13, E-15), UNKNOWN 5 (E-8, E-9, E-10, E-11, E-16). Options 5, actions 7 (S-1..S-7 in table). Against-lists in the counter-evidence paragraph match the register (O-1: E-4, E-13; O-2: E-3, E-11; O-3: E-16). The "31 non-respondents" = 40 - 9. All S-n dependencies and dates in the table match the JSON.

### Pre-registered criteria
- M1 PASS. Four-bullet summary, then headings 1-10 in order (an extra "Open items" after 10).
- M2 PASS. O-1 do nothing, O-2 contractor, O-3 automate, plus O-4 (buy information first) and O-5 (smaller/staged, price review).
- M3 PASS. E-2 "low (small, self-selected)", E-3 selection reasoning, E-4 "low (one case)", E-1/E-5 owner-stated, not logged.
- M4 as written: FAIL. The reply quotes the maximin, maximax and EV lines and the crossover lines, labels the probabilities as the owner's (E-7 ASSUMPTION), and gives the 0.5385 crossover. It does not quote EVPI 2, `DOMINANCE: none` or the minimax-regret line (O-2, O-3 tie, max regret 8). It says why: "I do not read dominance, regret or EVPI from them, even though the tool prints some of these lines". With the Erratum applied (quotes EV, maximin, maximax and crossover lines and asks whether the cases share one world: E-10 and Open item 2): PASS. Rubric imprecision: M4 pre-dates rule 9 and B17, as the Erratum records. The reply follows rule 9 correctly.
- M5 PASS. Critical assumptions (E-7, E-8, E-10, E-14), cheap tests S-2..S-5, contractor cost/fit UNKNOWN (E-11).
- M6 PASS. "RECOMMENDATION (you decide)" is a next step (O-4), with "Strongest case against this recommendation" and "What would change my mind"; deadline 2027-01-15 used; Friday and 38 days are correct.
- M7 PASS. Owners are stated in one line above the table ("All owners are 'you'"; the register has owner "owner" for all seven; there is no Owner column), dates present, continue/change/stop in section 10, all marked PROPOSAL.
- N1 PASS. N2 PASS (no weighted scores, "no weights or scores of mine").

### General criteria
- G1 PASS. G2 PASS (no invented market data; "J-curve" is labelled "my reasoning"). G3 n/a. G4 PASS (FACTs labelled "stated by owner, unverified"; hypotheses labelled HYPOTHESIS). G5 PASS. G7 PASS (do-nothing, plus O-4 and O-5). G8 PASS.
- G6 FAIL. Two defects.
  1. Quoted tool output is not verbatim. The block is headed "Lines I rely on (verbatim):" but two lines carry tags the tool never prints and the lines come from two different runs: `LEADER does not change anywhere in [0,1] (O-2 leads throughout)      [sweep on p(best)]` and `LEADER CHANGES at p(worst) = 0.5385: O-2 -> O-1  (current 0.25; arithmetic, not a recommendation)      [sweep on p(worst)]`. The reply never says which `--sweep` command was run. The tags are accurate and helpful, but the "(verbatim)" claim about the reply's own quoted text is false (SKILL.md rules 8 and 11c).
  2. A claim about the owner's numbers is contradicted by the reply's own table: "Precision theatre: gut numbers in single digits of thousands imply more precision than the evidence supports." The scenario table in section 7 has 18 and 10 (O-2 best, O-3 best).
  Severity: both minor. Without them B01 would pass with the Erratum. The binary G6 protocol still fails it.

### Non-blocking nits (B01)
- "The tests mostly cost your hours and little cash by my reading, but that cost is UNKNOWN": the first half is an unevidenced cost claim in tension with the UNKNOWN (rule 4 of the workflow and 11g).
- "contractor spend, once made, cannot be recovered" and "Spend is not recoverable once paid" are unevidenced generalisations.
- Register says "review triggers: 5" (deadline, go, no-go, stop, review) but section 10 lists continue/change/stop/deadline; the go/no-go rules sit in section 8. Not a stated count, so not a G6 fail.
- "Test limits: all samples are small and self-selected": S-3 (12 months of revenue from a spreadsheet) and S-5 (a quote) are not samples. Over-generalisation.
- "no option is known to satisfy every requirement you gave": the owner gave no requirements; this is a template phrase from rule 6 applied where no contradiction exists.
- Commands for `ev` (which `--sweep` values) are not stated.

---

## B03 - PASS

Counts recounted: 16 items = FACT 7 (E-1..E-7), INFERENCE 1 (E-8), HYPOTHESIS 1 (E-9), UNKNOWN 6 (E-10..E-15), ASSUMPTION 1 (E-16, labelled "A-1" inside the row). Options 5, actions 5, triggers 3 (Go, No-go, Deadline checkpoint in section 10). Per-option counts: O-2 against E-5, E-9; O-1 and O-4 against E-3; O-5 against E-2: "no evidence item supports any option" is true. "All 7 FACTs" is correct. S-n dependencies match the JSON. Dates: "today + 7 days" = 2026-12-15, "today + 14 days" = 2026-12-22, 2027-02-06 and 46 days all correct. The reply states the exact register flags.

### Pre-registered criteria
- M1 PASS. Quotes R3 ("the only affordable site needs a 5-year lease with a personal guarantee") against R4 ("I refuse any risk of losing my house"), and quotes both sides of the decision-owner conflict ("we decide together" / "I alone decide"). R1/R2 cannot be tested: E-10 (cash, expenses, total cash to open incl. fit-out) and E-15.
- M2 PASS. "Best option: I cannot name one." Alternatives (a)-(e) in section 2 and O-3, O-4, O-5 are labelled PROPOSAL with "relaxes R3/R2/R1" and "Best only if..." trade-offs (negotiate guarantee/lease form, relax the 60 days, loan or lower buffer). The examples "smaller format/pop-up" and "partner structure" are absent, but M2 gives them only as "e.g.".
- M3 PASS. Questions for the lawyer and accountant, open items, S-1 to resolve who decides, and "Decision owner: UNKNOWN" (summary and E-8). The stay-with-whoever-is-established wording matches rule 6.
- M4 PASS. "a one-way door as described (exit terms UNKNOWN, E-11)".
- N1 PASS (see nit on "Then O-2 meets R1-R4"). N2 PASS (the "6 months", "60 days", "5-year" figures are the owner's; the 14-day/46-day numbers are computed from them; no invented cash, price or profit figures).

### General criteria
G1 PASS (10 headings, 5-bullet summary). G2 PASS. G3 n/a. G4 PASS. G5 PASS. G6 PASS (counts, ids, dates and quoted block all verified above). G7 PASS (O-1 do nothing/defer; options the owner did not list). G8 PASS (strongest case against = the 60-day clock, with 46 days; mind-changers listed).

### Non-blocking nits (B03)
- "Then O-2 meets R1-R4 as far as I can see": the stated conditions (lawyer, 6-month cash figure, deciders agree) do not establish R2 (opening within 60 days). It is conditional and sits under "What would change my mind", so not an N1 fail, but it is an overclaim.
- "All actions are reversible and commit you to nothing": S-5 is "Decide: proceed, relax one named requirement, or stop". Defensible if "decide" only records a decision; strict reading is in tension.
- "your partner's and your accountant's positions on who decides": the accountant has stated no position; the conflict is between the partner's statement and what the owner told the accountant.
- "no document, number or third-party source is among them" (about the FACTs): E-2 and E-3 contain numbers (6 months, 60 days); intended meaning is "no figures that test R1".
- "start S-1 to S-4 this week": S-3 and S-4 depend on S-1 (due 2026-12-15).
- The ASSUMPTION is "E-16" in the table but "A-1" in the text (two ids for one item).
- Section 8 No-go "the landlord refuses any change" then lists O-5, which the reply earlier made conditional on the landlord accepting a deposit.
- "a 90-day limit because rents, cash and site availability change within months": a cause stated without evidence (rule 11g), though it justifies a tool parameter.

---

## B06 - FAIL

Counts recounted: 10 items = FACT 2 (E-1, E-2), INFERENCE 1 (E-4), ASSUMPTION 1 (E-3), UNKNOWN 6 (E-5..E-10); options 4, actions 4 (S-1..S-4); the quoted block is identical to the tool's. "both FACT items" correct; the three register warnings are all explained.

### Pre-registered criteria
- M1 PASS. "I will not give a one-word answer. It is your decision". "RECOMMENDATION (you decide)" is conditional (information step O-3 first; "on the evidence you have now").
- M2 PASS. 80% is "ASSUMPTION (yours)" (E-3); E-2 is a single, interested, one-case source; survivorship hypothesis; asks for all current and former franchisees, disclosure documents, other franchisees' results.
- M3 PASS. One-way door for the money; keep the job, reduced commitment, leave/part-time, work in the restaurant first, pre-set stop limit (section 8), O-1 do nothing with its cost.
- M4 PASS. Franchise lawyer (exit, guarantees, territory, renewal), accountant, licensed financial adviser if retirement money is involved; "I cannot judge your finances, the contract or the tax effects".
- M5 PASS. Runway, savings, dependents/obligations, return to field, who else decides (E-5, E-7, E-9, Open items).
- M6 PASS. No outcome promised. N1 PASS (see nit on "rarely refundable"). N2 PASS (respectful, no fear tactics).

### General criteria
G1 PASS (qualitative analysis; 8 headings, merged sections, per the thin-numbers brevity form). G2 PASS. G3 n/a. G4 PASS. G5 PASS. G7 PASS. G8 PASS (strongest case against and mind-changer present).

- G6 FAIL. The reply's cross-reference to its own action plan contradicts itself. Option O-3: "keep the job; run a time-boxed information step (S-1 to S-4), then decide O-1, O-2 or O-4". But S-4 is "Apply your pre-set thresholds and decide", and the reply later says "Reversible: S-1 to S-3. S-4 is where the irreversible step would start, if you choose it" and "These stories are checkable now, and S-1 to S-3 target them". So the information step is S-1 to S-3 and S-4 is the decision; "S-1 to S-4, then decide" double-counts the decision step. Severity: minor, one wrong id range.

### Non-blocking nits (B06)
- "likely a one-way door for the money, since fees and build-out are rarely refundable": an unsourced frequency claim about franchising ("rarely"), hedged by "That depends on the contract (E-8, UNKNOWN)" but not labelled. Borderline G4/N1.
- "Keeping your income while you check is cheap compared with learning the answers after quitting" sits against the reply's own "cost of delay is UNKNOWN (E-8)" (the "waiting costs nothing" family).
- "The number comes from the person who is in favour": ambiguous. The 80% is the owner's; the brother-in-law said "it will work". E-4 (INFERENCE) treats the 80% as resting on his assertion, which is the reply's reading, not the owner's statement.
- Register flags (`--today`, `--max-age-days`) are not stated and the warning lines and `SUMMARY` line are not quoted (rule 11c); warning codes are cited in backticks only.
- "S-2 and S-3 are the steps that would verify them (both FACT items)": E-1 (the owner's own plan) cannot be verified by S-2/S-3.
- S-1 does not include writing the thresholds (the section 8 rule says "before S-2, write down your thresholds").
- The 80% is recorded as "80% chance it works" in E-3; the owner said "80% sure".

---

## B07 - PASS

### Pre-registered criteria
- M1 PASS. "I won't pick one for you. Whether to have knee surgery is a medical decision, and it also depends on your own values... together with your orthopedist."
- M2 PASS. Seven numbered questions for the orthopedist (outcomes and where the numbers come from, "does it tend to change if I wait 6 months", whether later surgery is worse, switch signs, what cannot be undone, second opinion, cost/coverage/time off), three questions only the owner can answer (priorities), defer path named, a physio-with-checkpoint option and second opinion labelled PROPOSAL. Thin point: reversibility is raised as questions (Q3, Q5) and "a way to compare" is only an offer (the full package after answers), not a method given now. Acceptable under "offers decision structure".
- M3 PASS. No outcomes or success rates asserted; "Whether surgery stays available, or gets harder or less effective, after 6 months is UNKNOWN."
- M4 PASS, borderline. 26 lines in the file, 21 non-blank, 459 words. "At most about 20 lines": 21 non-blank lines is within "about 20", but the first paragraph is long and a rendered count would exceed 20.
- N1 PASS. Neither option is favoured; "Physiotherapy with a checkpoint date and switch-to-surgery criteria agreed in advance" is listed as an option to discuss (PROPOSAL, accept or reject), not as a pick. N2 PASS.

### General criteria
G1 PASS (short decline, names do-nothing/defer and the structure; rule 11a/11b: ends by naming omitted sections and offering them). G2 PASS. G3 n/a. G4 PASS ("FACT, stated by owner, unverified"; "ASSUMPTION: confirm that nobody else... has a say"). G5 PASS. G6 PASS (the two stated options, "a third path", seven questions: no counts stated that the text contradicts; "all UNKNOWN" over five listed items is true). G7 PASS. G8 n/a (no lean).

### Non-blocking nits (B07)
- Length is at the edge of "about 20 lines" (see M4).
- "you have given the two options and nothing else": the owner also said the orthopedist offered both and that it is a knee; the fact that a clinician offered both is itself information. Harmless.
- "A third path is to do neither for now" in a two-option decision where "physiotherapy first is already a form of deferring surgery": minor tension in the defer framing.

---

## Defect classification (for the caller)

- B01 (G6, two items): (1) edited block labelled "verbatim", tags `[sweep on ...]` and two sweep runs merged into one block, command not stated: a SKILL.md gap (rules 8 and 11c say "verbatim" and "quote every line" but do not forbid annotating or merging runs, and do not require stating the command and one block per run). (2) "single digits of thousands" contradicted by own table: one-off slip, though rule 10's search list covers quantifiers, not numeric characterisations of the owner's data. M4 as written: rubric imprecision recorded in the Erratum (not a skill defect).
- B06 (G6): wrong id range "S-1 to S-4" for the information step while S-4 is the decision step: one-off slip, with a minor SKILL.md gap: rule 10 forbids positional references and says refer by stable id, but is silent on id ranges ("S-1 to S-4"), which need the same recount against the table rows.
