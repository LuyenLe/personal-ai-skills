# Leave request workflow: state-transition and decision-table tests

**Mode:** TEST (state transition plus decision table). Both result sets were computed with `testgen.py`. Expected results come only from your text. Where your text is silent I write `UNKNOWN (Q-nn)` and do not guess.

**Source:** the leave-workflow text in your request (called "the spec" below). It says `STATED IN` the request, not `CONFIRMED`.

## 1. Assumptions and open questions

| ID | Item | Impact |
|---|---|---|
| A-01 | `ASSUMPTION`: the spec lists no transitions out of Rejected or Cancelled, so I treat both as terminal. | The terminal-state invalid-event tests (STN-08 to STN-15) are ASSUMPTION-BASED. |
| A-02 | `ASSUMPTION`: HR approval is irrelevant (don't-care) when leave is not "long". The text only says long leave "also" needs HR. | Decision-table rows 3 and 4 are ASSUMPTION-BASED. |
| A-03 | `ASSUMPTION`: the "approve" event succeeds only when the table below says "approve allowed". | Lets me write expected results for rows 1 to 4 only. |
| Q-01 | **"Long leave" is not defined** (days? leave type? a threshold?). I will not invent a number. | `UNKNOWN`. It blocks the boundary tests for "long", which need the threshold. |
| Q-02 | What happens when a long request has line-manager approval but no HR approval yet? Does it stay Submitted, or is there an intermediate state? The model has no "Pending HR" state. | Blocks DT-05 and ST-03's meaning for long leave. |
| Q-03 | What happens in the 4 combinations without line-manager approval (a refusal message? is the attempt logged? does the state stay Submitted?). | Blocks DT-06 to DT-08 and DT-05's expected result. |
| Q-04 | Who may trigger each event (employee, line manager, HR)? Can an employee approve their own request? Can a line manager also be the HR approver? | The role/permission negative tests cannot be written. |
| Q-05 | Does `reject` need a reason? Can HR reject a long request on its own? Does the line manager's rejection end the process? | `reject` tests have no input or outcome detail. |
| Q-06 | Can `cancel` on Approved happen after the leave has started or ended? Is there any side effect, such as a balance refund or a notification? | ST-03 can only check the state change. |
| Q-07 | What is the expected response to an invalid event-in-state (error message, no state change, audit log)? | All 15 STN cases have `Expected: UNKNOWN (Q-07)` apart from "no state change", which is the tool's default and needs confirming. |
| Q-08 | Is the time between Submitted and Approved or Rejected limited? Are there automatic transitions such as expiry? | Not modelled. Any such case would be a gap. |

## 2. State-transition tests

**Technique:** state transition, because the request has a lifecycle. Guards are tested separately with the decision table. Command run: `testgen.py state-transitions` with 5 states, 5 transitions, initial Draft, terminal Rejected and Cancelled (A-01).

**Model check (computed):** 0 unreachable states, 0 dead ends not declared terminal, 0 terminal states with outgoing transitions, 0 nondeterministic transitions. The tool checks only the model you gave it. It does not check the model against the real system.

### 2a. Valid-path tests (all-transitions, 5 of 5 transitions covered)

| ID | Path | Expected | Depends on | Status |
|---|---|---|---|---|
| ST-01 | Draft --cancel--> Cancelled | Ends in Cancelled | none | READY |
| ST-02 | Draft --submit--> Submitted --reject--> Rejected | Ends in Rejected | none | READY |
| ST-03 | Draft --submit--> Submitted --approve--> Approved --cancel--> Cancelled | Ends in Cancelled | A-02, Q-01, Q-02 (the approve guard must be satisfied) | ASSUMPTION-BASED. Run it with a short-leave request, line manager approved. |

ST-01 to ST-03 give 0-switch coverage of the declared model only. Sequence (1-switch) defects need extra paths, for example Approved followed by `cancel`, then retrying `cancel`.

### 2b. Invalid event-in-state tests (15 of 15 undefined pairs)

The tool's default expected result is "rejected / no state change". The spec does not say this, so every case is `Expected: UNKNOWN (Q-07)`. The no-state-change part is a CONFIRM item.

| ID | State | Event | Status |
|---|---|---|---|
| STN-01 | Draft | approve | BLOCKED on Q-07 |
| STN-02 | Draft | reject | BLOCKED on Q-07 |
| STN-03 | Submitted | cancel | BLOCKED on Q-07. Verify the spec really intends no cancel from Submitted. |
| STN-04 | Submitted | submit | BLOCKED on Q-07 |
| STN-05 | Approved | approve | BLOCKED on Q-07 |
| STN-06 | Approved | reject | BLOCKED on Q-07 |
| STN-07 | Approved | submit | BLOCKED on Q-07 |
| STN-08 | Rejected | approve | BLOCKED on Q-07, A-01 |
| STN-09 | Rejected | cancel | BLOCKED on Q-07, A-01 |
| STN-10 | Rejected | reject | BLOCKED on Q-07, A-01 |
| STN-11 | Rejected | submit | BLOCKED on Q-07, A-01 (resubmission after rejection may be intended) |
| STN-12 | Cancelled | approve | BLOCKED on Q-07, A-01 |
| STN-13 | Cancelled | cancel | BLOCKED on Q-07, A-01 |
| STN-14 | Cancelled | reject | BLOCKED on Q-07, A-01 |
| STN-15 | Cancelled | submit | BLOCKED on Q-07, A-01 |

Each negative test should check three things: the state is unchanged, no partial data was written, and no notification or audit entry was created unless the spec requires one (Q-07). Concurrency cases need a spec answer first, for example two simultaneous `approve` actions, or `approve` racing `cancel` on the same request (Q-04, Q-08).

## 3. Decision-table tests for the approval rule

**Technique:** decision table, because the approval outcome depends on a combination of conditions.

**Conditions (Boolean):** LineManagerApproved (LM), LongLeave (Long, see Q-01), HRApproved (HR).

**Rules entered from the spec:**
- Rule 1: LM=T, Long=F, HR=* gives "approve allowed". This uses A-02.
- Rule 2: LM=T, Long=T, HR=T gives "approve allowed".

**Computed result:** 8 combinations, **3 covered, 5 UNCOVERED, 0 conflicts**. Strictly, 3 of 8 combinations have a stated outcome, and 2 of those 3 depend on A-02.

| ID | LM | Long | HR | Expected | Depends on | Status |
|---|---|---|---|---|---|---|
| DT-01 | T | T | T | Approve allowed (Submitted -> Approved) | Q-01 (definition of "long") | ASSUMPTION-BASED |
| DT-02 | T | T | F | `UNKNOWN (Q-02)`. The spec implies approval is not complete, but not the state or message. | Q-02, Q-01 | BLOCKED |
| DT-03 | T | F | T | Approve allowed (HR irrelevant) | A-02 | ASSUMPTION-BASED |
| DT-04 | T | F | F | Approve allowed (the core short-leave case) | A-02 | ASSUMPTION-BASED |
| DT-05 | F | T | T | `UNKNOWN (Q-03)`. HR approved but the line manager did not, so approval is probably refused. | Q-03, Q-01 | BLOCKED |
| DT-06 | F | T | F | `UNKNOWN (Q-03)` | Q-03, Q-01 | BLOCKED |
| DT-07 | F | F | T | `UNKNOWN (Q-03)` | Q-03, A-02 | BLOCKED |
| DT-08 | F | F | F | `UNKNOWN (Q-03)` | Q-03 | BLOCKED |

Rows DT-05 to DT-08 are the spec's implied "refused" cases. They are the most valuable negatives, since they check that no approval happens without the line manager. The expected outcome (message, state, audit) is undefined, so I mark them BLOCKED and do not write a result.

**Status count (all 26 cases = 3 valid-path + 15 invalid-event + 8 decision-table):** 2 READY (ST-01, ST-02), 4 ASSUMPTION-BASED (ST-03, DT-01, DT-03, DT-04), 20 BLOCKED (15 STN + DT-02, DT-05 to DT-08). Within the decision table alone: 0 of 8 READY, 3 ASSUMPTION-BASED, 5 BLOCKED. I will not call this test set complete or fully defined.

**Further cases not in the tool output** (they need business rules):
- A boundary test for "long leave" at, below and above the threshold. This needs Q-01 and can then use `testgen.py bva`.
- Role and permission negatives: the employee cannot approve, a different manager cannot approve, and the approver cannot be the requester (Q-04).
- The order of approvals (HR before the line manager, or the reverse) when Long=T (Q-02).
- Withdrawal of an approval before the final approval (not in the spec).

## 4. What I need from you, in priority order
1. **Q-01:** the definition and threshold of "long leave", since it drives the conditions and boundaries.
2. **Q-03 and Q-02:** the outcome when approval is missing, and the handling of the HR step (an intermediate state, or Submitted stays).
3. **Q-07:** the expected response to invalid events in each state.
4. **Q-04:** which roles may fire each event.
5. **A-01 and A-02:** confirm or correct them. If HR approval matters for short leave too, the table changes.

If you can only answer one thing, answer Q-01, because without it neither the boundary tests nor DT-01 to DT-08 can be finished.

TOOLS_RUN: python3 scripts/testgen.py state-transitions --states Draft,Submitted,Approved,Rejected,Cancelled --initial Draft --terminal Rejected,Cancelled --transition "Draft->Submitted:submit" --transition "Draft->Cancelled:cancel" --transition "Submitted->Approved:approve" --transition "Submitted->Rejected:reject" --transition "Approved->Cancelled:cancel"; python3 scripts/testgen.py decision-table --conditions LineManagerApproved,LongLeave,HRApproved --rule "T,F,*=approve allowed" --rule "T,T,T=approve allowed"
