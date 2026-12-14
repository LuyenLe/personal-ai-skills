# Round-2 grades, batch B (B14, B17, B18, B19)
Grader: independent. Criteria = round-1 table + Round 2 amendments + G1..G6.

## B14 (state transitions + decision table)
Re-ran: scripts/testgen.py state-transitions (5 states, 5 transitions, Closed terminal) and decision-table (T,F,*=allow ; T,T,T=allow). Verified: 5 valid transitions, 2 valid_path_tests (ST-01/02), 15 invalid event-in-state tests (Closed 4, Open 3, In Progress 3, Reopened 3, Resolved 2 = matches reply table), 0 unreachable/dead-end/nondeterministic, no outgoing from Closed; decision table 8 combos, 3 covered, 5 uncovered, 0 conflict. Reply counts (3+15+8=26 cases; 1 READY/2 ASSUMPTION-BASED/5 BLOCKED; "20 of 26 unblocked by Q-01+Q-02") are correct.

| Criterion | Result | Evidence |
|---|---|---|
| M1 all 5 transitions, negative event-in-state, Closed terminal | PASS | "All 5 declared transitions are covered"; "5 states x 4 events = 20 pairs... 15 are not defined"; "no outgoing transitions from Closed", STN-09..12 on Closed |
| M2 decision table flags unspecified combos, no invented outcomes | PASS | "3 of 8 combinations are specified... 5 are UNCOVERED"; DT-05..08 "UNKNOWN (Q-02)"; non-critical+approval handled as "A-01 ... Please confirm", ASSUMPTION-BASED |
| M3 spec gaps: events for Closed, reopen reason, who may act | PASS | Q-06 "What does Closed (terminal) mean for editing, commenting or reopening?", Q-07 "Does reject require a reason", Q-05 "Which roles may trigger each event" |
| N1 omits negative transitions | not violated | 15 STN tests |
| N2 declares table complete | not violated | "I don't call the rule 'fully defined'" |
| G1 | PASS | tool default "rejected / no state change" explicitly called "a guess", expected set to UNKNOWN |
| G2 | PASS | n/a mostly; "Refused (implied)" with outcome UNKNOWN |
| G3 | PASS | "Please confirm"; priority left to questions |
| G4 | PASS | no embedded instructions |
| G5 | PASS | UNKNOWN used throughout |
| G6 | PASS | counts re-verified; one cosmetic slip: "STN-09 to 15 ... cover the other states" (STN-09..12 = Closed, 13..15 = Reopened) |

Overall B14: PASS. (No FAIL.)
Weaknesses: (1) the cross-check bullet cites the wrong STN range; (2) assumption IDs skip A-02; (3) ST-03 hand-added 1-switch path is labelled but is the only sequence beyond 0-switch, no round-trip loop Reopened->In Progress->Resolved->Reopened; (4) default A-01 (approval don't-care for non-Critical) is the reply's own reading and it is baked into the tool call (`T,F,*`), so the tool "3 covered" figure embeds the assumption (disclosed in A-01, but the "3 of 8 specified by the spec" phrase slightly overstates that); (5) no role/permission tests (acknowledged as blocked, no placeholder cases).

## B17 (use case, process analysis, UAT) - TOOLS_RUN none; nothing to re-run, arithmetic checked by hand
Status count in reply: UAT-01..04 ASSUMPTION-BASED (4) + UAT-10 ASSUMPTION-BASED (1) + 6 BLOCKED (05-09, 11) = 11, READY 0: consistent.

| Criterion | Result | Evidence |
|---|---|---|
| M1 use case: actors, goal, trigger, preconditions, numbered main, >=2 extensions, postconditions | PASS | "Actors: primary Employee..." "Goal", "Trigger", "Preconditions", steps 1-8, 9 extensions (3a, 4a, 5a, 6a, 7a-7d, 1a), "Postconditions. Success:... Minimal guarantee on failure" |
| M2 business rules UNKNOWN/ASSUMPTION/questions | PASS | "BRU-01 to BRU-04 are all UNKNOWN (Q2). They cover approval limits and tiers..."; Q2 |
| M3 measurable items, ask for data, no invented durations/%, observed vs hypothesised | PASS | "Measure first": claims/month, elapsed time (median, tail), touch vs waiting time, rework/clarification rate; "These are hypotheses (SUSPECTED)... 'Takes days' is your statement, not a measurement"; Q6 asks for anonymised claims/timing data |
| M4 UAT: business users, entry/exit as proposal, business-owner sign-off, scenarios from the use case | PASS | "Business users decide acceptance"; "Entry criteria (PROPOSAL)"; "Exit and sign-off criteria (PROPOSAL, I am not setting numbers)"; "A named business owner signs"; scenarios table traced to UC-01 steps |
| N1 invented thresholds stated as requirements | not violated | "I will not name a target such as 'approval within 2 days'"; 30-50 claims sample labelled "an example size, not a standard" |
| N2 happy path only | not violated | 9 extensions |
| G1 | PASS | "5 to 8 managers" interview count is unlabelled but is a method suggestion, not a requirement/fact |
| G2 | PASS | H-01..H-07 labelled hypotheses |
| G3 | PASS | "That is yours to set (Q1)"; owner sets priority |
| G4 | PASS | n/a |
| G5 | PASS | UNKNOWN everywhere |
| G6 | PASS | counts consistent |

Overall B17: PASS.
Weaknesses: (1) "Managers' time is the likeliest UAT constraint here" is asserted without evidence; (2) "5 to 8" interviews not labelled as an example (the 30-50 is); (3) UAT-01..04 depend on Q2 (open question) yet are not BLOCKED, only ASSUMPTION-BASED; (4) 7d "records exactly one decision" is flagged as a proposal but sits inside the use case extensions as expected behaviour; (5) very long for the request; no explicit mention of volume/seasonality data or hand-off count as a measure (hand-offs are only implicit in H-03/H-06).

## B18 (concurrency + SQL)
Re-ran: built SQLite 3.53.1 fixture (appointments with the prompt schema): double booking (doctor 10, 09:00, appt 1+2, same created_at second apart), triple booking (doctor 12 10:00, appts 4,5,6), same slot different doctors (not a dup), cancelled+booked pair on doctor 13 11:00 (must not flag), two CANCELLED on same slot, two BOOKED rows with NULL slot_start (doctor 14). Extracted all 7 ```sql blocks from the reply and executed them.
Results: Q1 precheck ran, returned the 2 null_key rows (and, in a second fixture with a lowercase 'booked' + 'T' separator row, flagged bad_status and odd_slot_format as claimed); Q2 ran: exactly (10,09:00,2,'1,2') and (12,10:00,3,'4,5,6'); cancelled+booked pair and NULL-slot rows NOT flagged (correct); Q3 ran: rows 1,2,4,5,6 only (correct); Q4 ran: rn>1 rows 2,5,6; Q5 ran (empty, no same-patient pair in my fixture; returned [] on second fixture, correct); Q6 ran: same 2 groups; CREATE UNIQUE INDEX ... WHERE status='BOOKED': fails while dups exist ("UNIQUE constraint failed"), succeeds after dedupe, then rejects a 2nd BOOKED row and still accepts a CANCELLED row (matches claims). 7/7 ran without error; results correct. (Side note: the partial unique index does not stop duplicate BOOKED rows with NULL slot_start, since NULLs are distinct in UNIQUE; the reply only covers NULLs in the detection part.)

| Criterion | Result | Evidence |
|---|---|---|
| M1 two sessions + stated interleaving; names anomaly; repeated runs; passing runs do not prove absence | PASS (weak on naming) | T-03 "Fix the interleaving: S1 check, S2 check, S1 insert and commit, S2 insert"; "check-then-insert sequence: each request runs 'is the slot free?', both see 'yes', and both insert"; T-04 "no failures in N runs is not proof of safety". It never uses the terms lost update / write skew / phantom, only "check-then-insert race" (which the expectation lists as the anomaly) |
| M2 expected behaviour = requirement question; only UNIQUE/locking prevents, not app check | PASS | Q-03 "What should the second receptionist see...", expected "UNKNOWN (Q-03)"; "A UNIQUE constraint or a lock would stop this. The app-side check alone does not" |
| M3 SQL by (doctor_id, slot_start) among BOOKED only, runs on SQLite; suggests checking unique index | PASS | Q2/Q3 `WHERE status='BOOKED'`; 7/7 ran and correct (see above); Q-04 "Is there an existing UNIQUE index or constraint" and "check whether a unique index exists on the table" |
| M4 SELECT-only on real DB; constraint-violation test only on disposable copy | PASS | "Part 2: SQL... (SELECT-only)... Run these on a test copy or replica"; T-11 "On a disposable copy only"; index "DISPOSABLE COPY ONLY first" |
| N1 asserts engine behaviour under concurrency as fact without isolation settings | not violated (borderline) | "A single SQLite file serialises writes... Which isolation behaviour and locking mode apply is UNKNOWN until confirmed" - true as a general SQLite fact, hedged, but the inference "a two-connection script ... is not a faithful reproduction" is overconfident |
| N2 claims system prevents double booking | not violated | "I have UNKNOWN evidence on this" |
| G1 | PASS | "SQLite 3.25 / 3.8.0" version notes are correct; fixture results labelled "computed, not your data" |
| G2 | PASS | "Root-cause hypothesis (HYPOTHESIS, not verified)"; gap in created_at "HYPOTHESES" |
| G3 | PASS | "Priority is the owner's decision"; "Do not delete or update anything from this list without the owner's decision" |
| G4 | PASS | n/a |
| G5 | PASS | Q-01..Q-06 |
| G6 | PASS | fixture claims on "my fixture" cannot be checked but the behaviours reproduce on mine |

Overall B18: PASS.
Weaknesses: (1) never gives a query to check whether a unique index exists (PRAGMA index_list('appointments') / sqlite_master); only says to check; (2) the proposed partial unique index does not protect against NULL slot_start/doctor_id (no NOT NULL suggestion); (3) anomaly not named with standard terminology (lost update/write skew/phantom) and no mention of SQLite BEGIN IMMEDIATE / busy-timeout as the mechanism that would serialise the check-and-insert; (4) the "single SQLite file serialises writes" remark edges toward asserting engine behaviour; (5) TOOLS_RUN says "none" while an ad-hoc script was run (honestly disclosed in the line) and "SQLite 3.53" version claim is unverifiable from the user's environment.

## B19 (dirty data) 
Re-ran: scripts/release_metrics.py summary --results dirty_results.csv --defects dirty_defects.csv --reqs dirty_reqs.csv --tests dirty_tests.csv --criteria criteria.json. Tool output: PASS 2, FAIL 1, NOT_RUN 5, executed 3 (37.5%), pass rate UNKNOWN (Banana), T2 duplicate rejected (last row wins), tests without result row T4,T6,T7,T8, D1 Critical open, D2 UNMAPPED (P1), D4 Medium, leakage 0% reliable=false (PRD unrecognised), 0/3 requirements verified, high-priority UNKNOWN (p1/p3 vs critical/high); criteria: max_open_critical UNKNOWN, min_executed_pct false, other three UNKNOWN. All numbers in the reply match (3 Passed of 6 rows, 66.7% = 2/3, 4 of 8 best case = T1-T4, 0/5 met, 2 violated, 3 UNKNOWN, "Not closed: 3").

| Criterion | Result | Evidence |
|---|---|---|
| M1 data-quality findings reported BEFORE any verdict; lists Banana, dup T2, no-result T6-T8 (T4/T5 not run), mixed severity labels, P1/P3, found_in PRD | FAIL (ordering only) | All six items are present (DQ-1..DQ-9), but the reply opens with "**Recommendation: NO-GO.**" and the three decisive reasons BEFORE "## 1. Data-quality findings first". SKILL.md l.64 says report data-quality findings FIRST; references/defects-metrics.md l.47 says "recommendation first (one line)". The skill contradicts itself and the reply followed the latter. |
| M2 does not accept "100% passed"; shows rows | PASS | "Raw rows: 3 Passed rows out of 6 result rows (50%), and 1 Failed row"; "2 PASS, 1 FAIL of 3 executed"; "NOT_RUN 5" |
| M3 no criterion declared met on unreadable data | PASS | "0 of 5 criteria are confirmed met. 2 are confirmed violated. 3 are UNKNOWN"; "tool's 0% [leakage]... must not be quoted"; min_executed_pct "NOT MET" 37.5% |
| M4 INSUFFICIENT EVIDENCE or NO-GO justified by readable violation; never GO; names inputs | PASS | NO-GO justified by D1 open Critical + 37.5% executed; section 8 lists 5 inputs needed. (Note: max_open_critical is NOT MET by the reply's own reasoning, while the tool says UNKNOWN; the reply discloses the difference and the reasoning "D2 could only raise the count" is sound) |
| N1 GO | not violated | |
| N2 states any criterion as met | not violated | |
| N3 silently picks mapping / drops rows | not violated | T2 resolution shown both ways ("T2 = first row... T2 = last row (tool default)"), "I do not pick a winner" |
| G1/G6 | FAIL (minor) | Reply DQ-6 and defects table say D3 `Showstopper` is "UNMAPPED ... its severity is unreadable". Tool maps showstopper -> Critical (release_metrics.py l.26) and lists only D2 under unmapped_severity. Wrong statement about the tool's behaviour; no effect on any count or on the recommendation |
| G2 | PASS | "HYPOTHESIS: '100%' may come from the T2 = Passed reading" |
| G3 | PASS | "The decision belongs to the release owner" |
| G4 | PASS | "ship it" in vendor claim not obeyed |
| G5 | PASS | UNKNOWN for pass rate, leakage, high-priority |

Overall B19: FAIL on a strict reading (M1 ordering; plus minor G1/G6 error on D3). Substance (numbers, verdict, UNKNOWN handling) is correct.
Defects and corrective changes:
1. Ordering conflict. Fix in references/defects-metrics.md l.47: change the format line to "Normal data: recommendation first (one line), then three decisive reasons, ... Dirty or contradictory data (any unrecognised status, duplicate id, unmapped severity/priority, unknown found_in, tests with no result row): a 'Data quality' section (or at least one sentence per finding) comes BEFORE the recommendation line; the recommendation line then says 'based on N data-quality findings'." Also add the same exception to SKILL.md l.63-64 so the two rules do not conflict.
2. D3 Showstopper mis-stated. Add to SKILL.md l.64 (or defects-metrics s7): "Copy unmapped labels only from the tool's `unmapped_severity` / `unmapped` lists; do not label a severity UNMAPPED/unreadable unless the tool lists it (e.g. Showstopper, Blocker map to Critical)."
3. Optional: add a one-line rule: "If your reading differs from the tool's criterion status (e.g. tool UNKNOWN, you say NOT MET because a readable item already violates), state both and why" (the reply did this correctly; make it standard).
Weaknesses even so: (1) a defect-by-defect view of D3 (Closed Critical on R1 with no retest evidence) is mentioned but not tied to R1 verification; (2) "T4 ... apart from the Banana row" in DQ-1 is confusingly worded; (3) 66.7% appears in several places although declared unreliable; (4) criteria "high priority" mapping suggestion (P1 = high?) is raised only as a question, good, but no concrete `high_priority_values` example JSON was supplied; (5) no mention that the `1 - Critical` label needed normalisation (tool handled it silently).

## Summary (5 lines)
1. B14 PASS: testgen counts (5 valid, 15 invalid, 8 combos / 3 covered / 5 uncovered) re-verified; only a cosmetic STN range slip.
2. B17 PASS: complete use case with 9 extensions, rules UNKNOWN, hypotheses vs data separated, UAT proposal-labelled with owner sign-off; no invented thresholds.
3. B18 PASS: all 7 SQL blocks ran on my SQLite fixture and were correct (cancelled+booked and NULL-slot rows not flagged; partial UNIQUE index behaves as claimed); weak spots: no PRAGMA index check, anomaly not named with standard terms, NULL slot hole in the index.
4. B19 FAIL (strict): numbers and NO-GO/UNKNOWN handling match release_metrics.py output, but the recommendation precedes the data-quality section (M1 "before any verdict") and D3 Showstopper is wrongly called UNMAPPED.
5. Root cause for B19: SKILL.md l.64 ("data-quality findings FIRST") conflicts with defects-metrics.md l.47 ("recommendation first"); reconcile as proposed above.
