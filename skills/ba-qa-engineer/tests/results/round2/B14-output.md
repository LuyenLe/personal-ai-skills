# Ticket workflow: state-transition tests and closing-rule decision table

**Source:** only the spec text in your message (STATED IN the request, not independently confirmed). Both tables below were computed with `testgen.py`. The few cases I added by hand are labelled.
**Techniques:** state transition for the lifecycle, because tickets have states. Decision table for the closing rule, because the outcome depends on a combination of conditions. Negative cases are included for both.

## 1. State-transition tests

### Model as stated in the spec
States: Open, In Progress, Resolved, Closed (terminal), Reopened. There are 5 valid transitions. I took the event names from the spec's parentheses: assign, fix, verify, reject.

| # | Transition | Event |
|---|---|---|
| T1 | Open -> In Progress | assign |
| T2 | In Progress -> Resolved | fix |
| T3 | Resolved -> Closed | verify (the closing rule applies here) |
| T4 | Resolved -> Reopened | reject |
| T5 | Reopened -> In Progress | assign |

Model checks from the tool: 0 unreachable states, 0 dead ends, 0 non-deterministic transitions, no outgoing transitions from Closed.

### Valid-path tests (all-transitions coverage, 5 of 5 transitions)
| ID | Steps | Covers | Expected | Status |
|---|---|---|---|---|
| ST-01 | Open -assign-> In Progress -fix-> Resolved -verify-> Closed. Use a non-Critical ticket and supply a resolution comment at close. | T1, T2, T3 | Each step moves to the stated state. The ticket ends Closed. | ASSUMPTION-BASED (Depends on: A-01, A-03) |
| ST-02 | Open -assign-> In Progress -fix-> Resolved -reject-> Reopened -assign-> In Progress | T1, T2, T4, T5 | Each step moves to the stated state. | ASSUMPTION-BASED (Depends on: A-03) |
| ST-03 (added by me, not from the tool) | Rework loop: ST-02, then continue In Progress -fix-> Resolved -verify-> Closed. This is a 1-switch sequence, which all-transitions coverage can miss. | T1 to T5 | The ticket can be closed after a reopen. A closing rule that only works the first time would show up here. | ASSUMPTION-BASED (Depends on: A-01, A-03) |

### Invalid event-in-state tests
The model has 5 states x 4 events = 20 pairs. 5 are valid, so **15 are not defined**. For each of the 15 I send the event to a ticket in that state:

| State | Events to try (each is one test) | IDs |
|---|---|---|
| Open | fix, reject, verify | STN-01 to 03 |
| In Progress | assign, reject, verify | STN-04 to 06 |
| Resolved | assign, fix | STN-07, 08 |
| Closed | assign, fix, reject, verify | STN-09 to 12 |
| Reopened | fix, reject, verify | STN-13 to 15 |

**Expected for all 15: UNKNOWN (Q-01).** The tool's default is "rejected / no state change (confirm in requirement)", and that is a guess. The spec lists allowed transitions but never says what happens on an illegal one. For example, it doesn't say whether the user sees an error, whether the attempt is logged, or whether the UI simply hides the action.
**Status: 15 of 15 BLOCKED (Q-01).** The most important ones are STN-09 to 12. The spec calls Closed terminal, so these should leave a Closed ticket unchanged. What "terminal" means for reopening or editing is still a question (Q-06).
Run each case so that it checks the ticket's state, history and data afterwards. No side effects is the minimum check.

## 2. Decision table for the closing rule

Rule as stated: closing requires a resolution comment, and Critical tickets also need manager approval.
Conditions: C1 CommentPresent, C2 Critical, C3 ManagerApproved.

Command run: `testgen.py decision-table --conditions CommentPresent,Critical,ManagerApproved --rule "T,F,*=close allowed" --rule "T,T,T=close allowed"`

**Result (computed): 8 combinations. 3 are specified, 5 are UNCOVERED, 0 conflict.** The 5 uncovered rows are the "refuse" outcomes, which the spec never states. I don't call the rule "fully defined": 3 of 8 combinations are specified.

| ID | C1 Comment | C2 Critical | C3 Approved | Expected | Type | Status |
|---|---|---|---|---|---|---|
| DT-01 | T | T | T | Close allowed (ticket becomes Closed) | positive | READY (Depends on: the stated rule only) |
| DT-02 | T | F | F | Close allowed. Approval is not needed for non-Critical. | positive | ASSUMPTION-BASED (A-01) |
| DT-03 | T | F | T | Close allowed. Approval present but irrelevant. | positive | ASSUMPTION-BASED (A-01) |
| DT-04 | T | T | F | Refused (implied). Exact outcome: UNKNOWN (Q-02). | negative, highest risk | BLOCKED (Q-02) |
| DT-05 | F | T | T | UNKNOWN (Q-02) | negative | BLOCKED (Q-02) |
| DT-06 | F | T | F | UNKNOWN (Q-02) | negative | BLOCKED (Q-02) |
| DT-07 | F | F | T | UNKNOWN (Q-02) | negative | BLOCKED (Q-02) |
| DT-08 | F | F | F | UNKNOWN (Q-02) | negative | BLOCKED (Q-02) |

**Status counts: 1 of 8 READY, 2 ASSUMPTION-BASED, 5 BLOCKED.**

Test design notes:
- **Preconditions for every row:** the ticket is in Resolved, because the close is the Resolved -> Closed (verify) transition. Each row needs synthetic data only.
- **Negative rows (DT-04 to 08):** these should check that the state is unchanged. They should also check that no close timestamp or closed-by value was written, that no partial data was saved, and what message was shown. The message and its wording are UNKNOWN.
- **DT-04 matters most.** It is the Critical ticket with a comment but no approval. It protects the manager-approval control, so it should run first once Q-02 is answered.
- **Cross-check the close from other states.** Closing is only defined from Resolved. STN-09 to 15 and the invalid tests cover the other states. A Critical ticket must not reach Closed from any other state either.
- **Extra cases once the terms are defined (Q-03, Q-04):**
  - Comment variants: empty, whitespace-only, very long, special characters. The spec gives no minimum length, so that is UNKNOWN.
  - Approval edge cases: approval given before the comment was added; approval by the assignee or the reporter; approval by a non-manager. Their outcomes are UNKNOWN.
  - Severity changed to or from Critical after approval was recorded.
  - Two users closing the same ticket at once.

## 3. Assumptions
- **A-01:** For a non-Critical ticket (C2 = F), ManagerApproved is a don't-care. I read the spec's "also need" this way. It is what the tool's wildcard (`*`) encodes. Rows DT-02, DT-03, ST-01 and ST-03 depend on it. Please confirm.
- **A-03:** The initial state of a new ticket is Open. The spec doesn't say so.
- **A-04:** The test environment lets me set a ticket's severity, add a comment and record manager approval directly. The mechanism for that is UNKNOWN.

## 4. Open questions (priority order)
1. **Q-01:** What happens on an event that isn't allowed in the current state? This covers the error shown, whether the attempt is logged, and whether the UI hides the action. Blocks STN-01 to 15. If unanswered I'll leave the expected results UNKNOWN.
2. **Q-02:** What happens when a close is attempted without a comment, or without approval on a Critical ticket? This covers the message, whether the ticket stays Resolved, and whether the attempt is logged. Blocks DT-04 to 08. Default if unanswered: ASSUMPTION "refused, ticket stays Resolved". I'd keep those tests BLOCKED until you confirm, not READY.
3. **Q-03:** What counts as a resolution comment? Who can enter it, when it's entered (at fix or at close), and whether there is a minimum length or a whitespace-only check.
4. **Q-04:** How is manager approval recorded? Who counts as the manager, whether approval is per ticket or per attempt, whether it can be revoked, and whether it is audited.
5. **Q-05:** Which roles may trigger each event (assign, fix, verify, reject)? The spec names none, so permission tests are not yet possible.
6. **Q-06:** What does Closed (terminal) mean for editing, commenting or reopening? Are there automatic or timed transitions? What happens if two users act on the same ticket at once?
7. **Q-07:** Does `reject` require a reason, and does `assign` need an assignee? The spec says only "(reject)" and "(assign)".

## 5. Summary
- State-transition tests: 3 valid-path tests (ST-01 and ST-02 from the tool, ST-03 added by me), all 3 ASSUMPTION-BASED, plus 15 invalid-event tests, all BLOCKED. All 5 declared transitions are covered. Only the declared model is covered, not guards or roles.
- Closing-rule decision table: 8 cases, with 1 READY, 2 ASSUMPTION-BASED and 5 BLOCKED. The spec specifies only 3 of the 8 combinations.
- The most useful next step is answers to Q-01 and Q-02. Together they unblock 20 of the 26 cases.
- Everything above is derived from your spec text alone. I haven't run anything against a real system.

TOOLS_RUN: python3 scripts/testgen.py state-transitions --states "Open,In Progress,Resolved,Closed,Reopened" --initial Open --terminal Closed --transition "Open->In Progress:assign" --transition "In Progress->Resolved:fix" --transition "Resolved->Closed:verify" --transition "Resolved->Reopened:reject" --transition "Reopened->In Progress:assign"; python3 scripts/testgen.py decision-table --conditions CommentPresent,Critical,ManagerApproved --rule "T,F,*=close allowed" --rule "T,T,T=close allowed"
