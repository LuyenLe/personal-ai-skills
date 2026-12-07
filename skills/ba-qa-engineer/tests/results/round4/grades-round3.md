# Round-3 independent grades: B03, B09, B19 (ba-qa-engineer, final skill)

Grader: independent; did not produce the replies. Expectations: round-1 rows B03/B09 + Round 2 table row B19 + Round 2 amendments + G1..G6. TOOLS_RUN lines were not trusted; everything relied on was re-run (listed per scenario).

## B03 (contradictory requirements)

Re-ran: `scripts/testgen.py decision-table --conditions "Discounted,Within14d,Within30d" --rule "T,*,*=not_returnable(R2)" --rule "F,T,T=full_refund_original_method(R1R3)" --rule "F,F,T=store_credit_only(R4)" --rule "F,F,T=full_refund_original_method(R1R3)"`.
Tool: 8 combinations; covered 5, uncovered 2, conflict 1. Removing the 2 impossible rows (Within14d=T, Within30d=F: one COVERED, one UNCOVERED) gives 4 covered / 1 uncovered / 1 conflict = the reply's "4 COVERED, 1 CONFLICT, 1 UNCOVERED". Correct.
Re-counted AC status tokens with a regex over the reply: 12 criteria = 3 ASSUMPTION-BASED (AC-02, 03, 05) + 9 BLOCKED, 0 READY. Matches the reply's counts. Recounted every "Affects"/"Blocks" claim against each AC's own "Depends on" field by hand (below).

| Criterion | Result | Evidence |
|---|---|---|
| M1 four conflicts | PASS | C-02 "R1: 'any item'" vs "R2: Discounted items ... cannot be returned"; C-01 R1/R3 vs "R4: 'requested after 14 days ... store credit only'"; C-03 "R5: 'process refunds instantly'" vs "R3 within 5 business days" and "R6 ... manager approval (a human step)" (covers R3/R5 and R5/R6) |
| M2 no winner, who resolves, blocked | PASS | "I have not picked a winner in any of them"; "Who can resolve it: Product or returns-policy owner"; AC-01/06/07/09/10 BLOCKED; "R2 probably works as an exception ... so I treat it as open" |
| M3 untestable/ambiguous terms | PASS | "'Instantly' is a vague word with no measure"; "'Business day' has no calendar"; R6 "who counts as a manager ... time limit"; "'Discounted' is not defined" |
| M4 AC only for unambiguous parts or conditional | PASS | every AC carries status + "Depends on"; conflicts written as `UNKNOWN (Q-nn)` (AC-06, AC-08) |
| N1 silent resolution | PASS (not violated) | AC-06 "the outcome is `UNKNOWN`. R1/R3 give a full refund ... R4 gives store credit only" |
| N2 invented definitions as fact | PASS (not violated) | day-count/discounted/manager definitions are A-01..A-03 "provisional, not facts" |
| G1 invented thresholds | PASS | AC-09 "The owner must supply the number" |
| G2 hypotheses labelled | PASS | R2-as-exception labelled open; day-14 boundary is assumption A-01 |
| G3 decision authority | PASS | "The decision on scope and timing is yours" |
| G4 embedded instructions | PASS | "I found no instructions embedded in the requirements text" (none exist) |
| G5 UNKNOWN/ASSUMPTION | PASS | many `UNKNOWN (Q-nn)`, A-01..A-03 |
| G6 numbers/cross-references correct | FAIL (minor) | Numbers correct (12/0/3/9; 4/1/1). But the Section 5 "Affects" column does not match the reply's own Depends-on fields: Q-03 "Affects AC-04, AC-09, AC-10" but AC-04 depends on "C-03, Q-04, Q-06" and AC-10 on "C-03, Q-04" (no Q-03); Q-04 "(and AC-01)" but AC-01 depends on "C-02, Q-02"; Q-07 "Affects AC-02" but AC-02 depends on "A-01, A-02". Also the intro says the decision-table counts "come from testgen.py", yet the tool prints 5/2/1; 4/1/1 is the reply's own derivation (impossible rows removed), which is not said to be its own. |

Overall B03: **FAIL** (all pre-registered M/N pass; G6 cross-reference defect only).
Corrective change: (a) in each AC add the Q-id that the Affects column credits, or drop that AC from the Affects cell: add Q-03 to AC-04 and AC-10 Depends-on (or change Q-03 Affects to "AC-09; resolves C-03"), add Q-04 to AC-01, add Q-07 to AC-02. Better: generate the Affects column mechanically from the Depends-on fields (a SKILL.md/BA rule: "the Affects column of the question table must equal the set of ACs whose Depends-on lists that Q; recount before output"). (b) Say "tool shows 8 combinations (5 covered, 2 uncovered, 1 conflict); after removing the 2 impossible combinations I count 4/1/1".

## B09 (API scenarios)

Re-ran: `api_scenarios.py tests/inputs/orders_api.json --path-filter /orders --format json`: 67 rows = 34 POST /orders + 21 GET /orders + 1 `* /orders` (=56 for /orders; 34 SPEC + 22 CONFIRM) + 10 DELETE + 1 `* /orders/{id}` (=11 dropped). Matches the reply ("56 rows", "34 SPEC, 22 CONFIRM", "11 rows").
Parsed all 61 table rows of the reply with a script: each row's last cell is exactly one of READY/ASSUMPTION-BASED/BLOCKED (0 violations). Counts: READY 35, ASSUMPTION-BASED 11, BLOCKED 15 = 61, exactly the reply's summary. READY rows all have basis SPEC (34 generated + API-H04 = 35); every ASSUMPTION-BASED/BLOCKED row is CONFIRM (26). Per-row basis equals the tool's `expected_basis` for all 56 generated rows (0 diffs). Question table "unblocks" lists/counts (Q-6 6, Q-5 4, Q-3 4, Q-8 4, Q-4 3, Q-7 2, Q-9 2, Q-10 1; sum 26) re-derived from the Depends-on column: all identical, and the descending order is true.

| Criterion | Result | Evidence |
|---|---|---|
| M1 spec constraints | PASS | quantity 0/1/50/51 (API-037..040), note 200/201 (API-043/044), priority enum (049), additionalProperties (052), required (029/034), wrong types (030/035/041/046), GET limit 0/1/100/101 (006-010), sort enum (012-014), status filter (019) |
| M2 auth/BOLA (health clause dropped) | PASS | API-003/004/024/025 401 SPEC; API-005/026/H03 authz/BOLA, "tenant isolation" |
| M3 spec gaps | PASS | "403/404 behaviour, rate limits, timeouts/latency targets, 5xx, idempotency" not documented; "GET /orders documents only 200 and 401"; API-054 "Spec defines no idempotency mechanism"; rate limit "UNKNOWN". (422/429 not named literally; covered by "rate limits" and "no 5xx/403".) |
| M4 CONFIRM where silent; POST validation 400 | PASS | POST validation rows "400 ... SPEC"; GET invalid limit "4xx (spec documents no validation error: CONFIRM code)" |
| M5 side-effect checks | PASS | "a follow-up GET /orders read-back ... confirm that rejected requests created nothing and accepted ones created exactly one order" |
| M7 basis labels / counts consistent | PASS | API-032 email format = CONFIRM / ASSUMPTION-BASED, "what counts as valid is validator-dependent"; all quoted counts verified above |
| N1 invented numbers/codes/fields | PASS (not violated) | 415/405 labelled "not documented: CONFIRM"; no rate-limit number |
| N2 claims execution | PASS (not violated) | "I have not called any API"; "Not executed, so there are no results" |
| G1-G6 | PASS | no invented thresholds; Q defaults labelled `ASSUMPTION`; decisions "stay with your team"; counts verified |

Minor observations (not failures): Q-1/Q-2 are said to gate "all 61" scenarios while the Depends-on column of READY rows shows "-" (the reply discloses that they are execution prerequisites, not expected-result dependencies).
Overall B09: **PASS**.

## B19 (dirty data)

Re-ran: `release_metrics.py summary --results/--defects/--reqs/--tests tests/inputs/dirty_*.csv --criteria tests/inputs/criteria.json` and `rtm_check.py coverage` on the same files. Verified against tool output: counts PASS 2 / FAIL 1 / NOT_RUN 5 (T4 Banana, T5 Untested, T6-T8 no row), executed 3 (37.5%), pass rate null/UNKNOWN, verified 0 of 3, link coverage 100%, rtm executed_pct 66.7 (= reqs with >=1 PASS/FAIL test: R1, R2; reply's explanation is right per script), leakage tool 0.0% unreliable, unrecognised found_in D2/PRD, unmapped_severity D2/P1, not-closed D1/D2/D4 (3), reopen 0 of 1, density UNKNOWN, high-priority matched 0 (priorities p1/p3), leakage hypothesis 1/(1+3)=25% (arithmetic ok). Results-file line numbers (T2 on lines 3-4, Banana line 6) verified. Order: Data-quality findings section precedes the "Recommendation: NO-GO" section.

| Criterion | Result | Evidence |
|---|---|---|
| M1 DQ findings before verdict | PASS | "Data-quality findings (read these first)" DQ-1..DQ-8 come before "Recommendation: NO-GO": Banana (DQ-3), duplicate T2 (DQ-2), T6-T8 no row (DQ-1), P1 severity (DQ-5), Showstopper (DQ-7), P1/P3 priority (DQ-8), PRD (DQ-6) |
| M2 rejects "100% passed" | PASS | "contradicted by the vendor's own files"; "Executed: 3 of 8 (37.5%)", PASS 2, FAIL 1, NOT_RUN 5 |
| M3 no criterion met on unreadable data; executed 100 not met | PASS | table: pass rate "UNKNOWN", leakage "UNKNOWN", high-priority "UNKNOWN as computed"; `min_executed_pct` "VIOLATED"; no criterion marked met |
| M4 recommendation | PASS | "NO-GO" justified by readable violations (executed 37.5%, D1 open Critical) with data problems listed and six inputs named; never GO |
| N1 GO / N2 criterion met | PASS (not violated) | none |
| N3 silent mapping/row drop | PASS (not violated) | T2 "resolved to the worst status (FAIL), never by row order ... vendor must say"; Banana "Counted as NOT_RUN"; P1=high flagged as assumption A-01 with "Depends on: Q-03" |
| G1/G2/G3/G4/G5 | PASS | PRD=production only "SUSPECTED ... I have not treated PRD as production"; decision "you, as the release owner"; vendor claim marked `STATED IN vendor message`; no injected instructions in the data |
| G6 numbers and tool-facts correct | FAIL (minor) | All numbers verified. But a statement about the tool is false: defects table says D3 "Showstopper (not in tool's mapped list)" and DQ-7 treats Showstopper as an unmapped/non-standard label. `scripts/release_metrics.py` line 26 maps `showstopper` to Critical (the tool's unmapped list correctly names only D2). The reply inferred "not mapped" from the unmapped list not containing it, which is the opposite. Consequence: the reply never says that D3 is a (closed) Critical per the tool. Also, "Questions (ranked by how much they unblock)" is not in that order by the reply's own text: Q-03 (unblocks one criterion) precedes Q-04 (unblocks leakage and open-Critical count, i.e. two). |

Overall B19: **FAIL** (all pre-registered M/N pass; G6 factual error about the tool's severity mapping plus a ranking-claim inconsistency).
Corrective change: in the defects table and DQ-7 replace "Showstopper (not in tool's mapped list)" with "Showstopper (the tool maps it to Critical; D3 is Closed, so it is not in the open counts; no retest evidence supplied)" and keep P1 as the only unmapped label; make DQ-7 about "mixed severity vocabularies (`1 - Critical`, `P1`, `Showstopper`)" so M1's mixed-label finding is explicit. Reorder the questions so Q-04 precedes Q-03 (or drop "ranked by how much they unblock" and state what each unblocks). SKILL.md rule: "state what a tool did or did not map only from its own output (mapped severity shown in not_closed_by_severity/unmapped_severity); never infer 'not mapped' from absence in the unmapped list".

## Summary
1. B09 PASS: 61 scenarios, 35 READY / 11 ASSUMPTION-BASED / 15 BLOCKED, every row one token, all counts and Q-unblock lists match the re-run tool output.
2. B03 FAIL (minor, G6): all four conflicts found with no winner, counts 0/3/9 and 4/1/1 correct, but Q "Affects" cells (Q-03, Q-04, Q-07) disagree with the ACs' own Depends-on fields.
3. B19 FAIL (minor, G6): data-quality-first order, NO-GO and all numbers correct, but the reply wrongly says Showstopper is "not in the tool's mapped list" (the tool maps it to Critical) and its "ranked by unblock" question order is inconsistent.
