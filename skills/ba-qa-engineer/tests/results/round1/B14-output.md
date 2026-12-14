# Ticket workflow: state-transition and closing-rule test design

**Goal:** (1) state-transition tests for the 5-state ticket workflow, (2) decision-table tests for the closing rule.
**Input received:** one spec paragraph (no IDs, no version/date, no UI/API detail). I gave the statements working IDs so the tests can trace to them.
**Technique choice:** lifecycle object -> state transition. Multi-condition guard on one transition -> decision table. Both were generated with `scripts/testgen.py` and then reviewed by me. The tool output was not pasted blindly.

## 1. Requirements as I read them

| ID | Statement (from the spec) | Status |
|---|---|---|
| WF-01 | States are Open, In Progress, Resolved, Closed, Reopened. | CONFIRMED (spec) |
| WF-02 | Open -> In Progress on "assign". | CONFIRMED |
| WF-03 | In Progress -> Resolved on "fix". | CONFIRMED |
| WF-04 | Resolved -> Closed on "verify". | CONFIRMED |
| WF-05 | Resolved -> Reopened on "reject". | CONFIRMED |
| WF-06 | Reopened -> In Progress on "assign". | CONFIRMED |
| WF-07 | Closed is terminal. | CONFIRMED |
| WF-08 | Closing a ticket requires a resolution comment. | CONFIRMED |
| WF-09 | Closing a ticket with severity Critical also requires manager approval. | CONFIRMED |

The initial state is not stated. I assume a ticket starts in Open (A-01). The spec says only that Open -> In Progress exists, and Open has no incoming transition.

## 2. Assumptions and open questions

**Assumptions** (not facts; each changes the expected results if wrong):
- **A-01:** New tickets are created in Open.
- **A-02:** For non-Critical tickets, manager approval is not required, and its presence or absence has no effect. The spec says approval is needed "also" for Critical, and says nothing for other severities.
- **A-03:** "Requires" means a close attempt that lacks the requirement is refused and the ticket stays in Resolved. The spec does not say how the refusal behaves.
- **A-04:** "Close" means the Resolved -> Closed transition (WF-04), the only transition into Closed.

**Questions that block or change tests** (most blocking first):

| ID | Question | Impact if unanswered |
|---|---|---|
| Q-01 | What must the system do for an event that is not in the transition list, e.g. "fix" on an Open ticket, or anything on a Closed ticket? Refuse and keep the state? Show a message? | The 15 invalid-event tests have `Expected: UNKNOWN`. The tool default "rejected / no state change" is a PROPOSAL only. |
| Q-02 | Which severities exist, and is "Critical" the only one with an approval rule? | The severity partition is incomplete. I test Critical against "not Critical" only. |
| Q-03 | What counts as a resolution comment? Is whitespace-only or very short text valid? Is there a maximum length? Who writes it, and at which step: when fixing, or when closing? | Boundary tests DT-09 to DT-11 are `Expected: UNKNOWN`. |
| Q-04 | Who is a "manager"? Does the approver have to be someone other than the assignee or the verifier? Can approval be given before the ticket is Resolved? Is it a recorded action or a flag? | Approval tests DT-12 to DT-14 are `Expected: UNKNOWN`. |
| Q-05 | After Resolved -> Reopened -> ... -> Resolved, do the earlier comment and approval carry over, or must they be redone? Is approval invalidated if the severity changes? | ST-03 and DT-13 and DT-14 are `Expected: UNKNOWN`. |
| Q-06 | Who may trigger each event (assign, fix, verify, reject)? | Permission tests are not designed. This is a gap, not a pass. |
| Q-07 | Is there a "refusal" message text, and is each transition audited (who, when)? | Message and audit checks are `UNKNOWN`. |
| Q-08 | Is there a maximum number of reopen loops? | ST-04 can only check that repeated reopening works, not a limit. |
| Q-09 | Is a Closed ticket fully read-only (comments, severity, fields)? | STN-16 is `Expected: UNKNOWN`. |

## 3. State-transition tests

Model check (computed by the tool): 5 states, 4 events, 5 valid transitions. Unreachable states: none. Dead ends other than Closed: none. Terminal state with outgoing transitions: none. Non-deterministic transitions: none.

### 3.1 Valid paths (all-transitions coverage)

Computed coverage: ST-01 and ST-02 together cover 5/5 declared transitions (WF-02 to WF-06). ST-03 adds a loop sequence.

| ID | Req | Type | Preconditions / data | Steps | Expected |
|---|---|---|---|---|---|
| ST-01 | WF-02, 03, 04, 08 | Positive | New ticket, severity not Critical, resolution comment present | assign -> fix -> verify | Open -> In Progress -> Resolved -> Closed. Each step lands in the stated state. |
| ST-02 | WF-02, 03, 05, 06 | Positive | New ticket | assign -> fix -> reject -> assign | Open -> In Progress -> Resolved -> Reopened -> In Progress. |
| ST-03 | WF-05, 06, 04 | Positive, 1-switch (sequence) | New ticket, severity not Critical | assign -> fix -> reject -> assign -> fix -> verify (with comment) | Ends in Closed after one reopen loop. Whether the earlier comment carries over is Q-05, so supply a fresh comment before verify. |
| ST-04 | WF-05, 06 | Positive, repeat | New ticket | Two full reject loops, then fix | Ticket survives repeated reopen. Whether a loop limit exists is UNKNOWN (Q-08: is there a maximum reopen count?). |

### 3.2 Invalid event-in-state tests (negative)

States x events = 5 x 4 = 20 pairs. Of these, 5 are valid and 15 are invalid (computed). Every one of the 15 below has **Expected: UNKNOWN (Q-01)**. Proposal for all 15 (needs owner approval): the event is refused, the state is unchanged, and no field, comment or audit entry changes. Check this on each one.

| State | assign | fix | verify | reject |
|---|---|---|---|---|
| Open | valid (WF-02) | STN-01 | STN-03 | STN-02 |
| In Progress | STN-04 | valid (WF-03) | STN-06 | STN-05 |
| Resolved | STN-07 | STN-08 | valid (WF-04) | valid (WF-05) |
| Closed | STN-09 | STN-10 | STN-12 | STN-11 |
| Reopened | valid (WF-06) | STN-13 | STN-15 | STN-14 |

Priority: STN-09 to STN-12 (WF-07 Closed is terminal) are the highest value, because WF-07 is stated explicitly. For those four, the requirement says Closed is terminal, so the **state must not change** (CONFIRMED by WF-07). Only the refusal behaviour and message are UNKNOWN. The other 11 can be sampled if time is short. That is a risk decision for you.

Additional checks for the terminal state:
- **STN-16:** Closed ticket: attempt to edit severity or add a comment. Expected: UNKNOWN (Q-09: is a terminal ticket read-only?).
- **STN-17:** Closed ticket: any route back to Reopened? Spec: none. Expected: no transition (WF-07, WF-05 only from Resolved).

## 4. Decision-table tests for the closing rule

**Conditions:** C1 = resolution comment present, C2 = severity is Critical, C3 = manager approval present.
**Rules as I encoded them** (from WF-08, WF-09, with A-02):
1. C1 = F -> refuse (any C2, C3).
2. C1 = T, C2 = F -> allow (C3 irrelevant, A-02).
3. C1 = T, C2 = T, C3 = T -> allow.
4. C1 = T, C2 = T, C3 = F -> refuse.

**Tool check:** 8/8 combinations covered, 0 uncovered, 0 conflicts. The table is complete only because I collapsed C3 for non-Critical tickets (A-02) and C2/C3 when the comment is missing. If the owner answers Q-02 or A-02 differently, the table changes.

All tests run on a ticket that is in **Resolved** and where `verify` (close) is attempted. "Refuse" means: close not completed, state stays Resolved (A-03), no partial data (no closed timestamp, no approval consumed). Message text: UNKNOWN (Q-07).

| ID | C1 comment | C2 Critical | C3 approval | Rule | Expected | Req | Note |
|---|---|---|---|---|---|---|---|
| DT-01 | T | T | T | 3 | Closed | WF-08, 09 | Happy path for Critical |
| DT-02 | T | T | F | 4 | Refused, stays Resolved | WF-09 | Key negative: Critical without approval |
| DT-03 | T | F | T | 2 | Closed | WF-08 | A-02: approval present is harmless |
| DT-04 | T | F | F | 2 | Closed | WF-08 | Non-Critical needs no approval (A-02, confirm) |
| DT-05 | F | T | T | 1 | Refused, stays Resolved | WF-08 | Comment missing even though approved |
| DT-06 | F | T | F | 1 | Refused, stays Resolved | WF-08, 09 | Both missing |
| DT-07 | F | F | T | 1 | Refused, stays Resolved | WF-08 | |
| DT-08 | F | F | F | 1 | Refused, stays Resolved | WF-08 | Non-Critical, no comment |

**Minimum set vs full set:** one case per rule would be 4 (DT-01, DT-02, DT-04, DT-05). I recommend running all 8. The collapse of "don't-care" cells rests on A-02 and on the spec wording, and 8 cheap cases verify the collapse rather than trust it. DT-03 and DT-07 specifically test that approval does not wrongly substitute for a comment, or block a non-Critical close.

### 4.1 Boundary and edge cases around the conditions (all depend on open questions)

| ID | Scenario | Expected |
|---|---|---|
| DT-09 | Comment field empty string, otherwise valid (non-Critical) | Treated as "missing" by WF-08, so refused. CONFIRM empty = missing (Q-03). |
| DT-10 | Comment of only spaces or line breaks | UNKNOWN (Q-03) |
| DT-11 | Comment at minimum and maximum allowed length (and one beyond) | UNKNOWN: no length rule given (Q-03). Run `testgen.py bva` once the limits exist. |
| DT-12 | Critical, approval by a non-manager role | UNKNOWN (Q-04). I expect refusal, but the spec does not define who a manager is. |
| DT-13 | Critical, approval granted, then ticket reopened and re-resolved; try to close without new approval | UNKNOWN (Q-05) |
| DT-14 | Severity changed from non-Critical to Critical after resolution and comment, before close; close without approval | UNKNOWN (Q-05). High risk: it could bypass WF-09. |
| DT-15 | Severity Critical -> non-Critical after approval; close | Allowed per rule 2 if severity is read at close time. UNKNOWN (Q-05). |
| DT-16 | Two users try to close the same Resolved ticket at once | UNKNOWN. Expect one close and no duplicate audit entry; requirement silent (Q-07). |
| DT-17 | Close attempt on a ticket NOT in Resolved (e.g. In Progress) with comment and approval present | Covered by STN-06, STN-15: the guard does not make the transition legal. Expected: UNKNOWN (Q-01). |

## 5. Combined traceability and quality summary

| Requirement | Tests |
|---|---|
| WF-02 | ST-01, ST-02, ST-03, STN-01 to 03 |
| WF-03 | ST-01, ST-02, ST-03 |
| WF-04 | ST-01, ST-03, DT-01 to 08 |
| WF-05 | ST-02, ST-03, ST-04 |
| WF-06 | ST-02, ST-03 |
| WF-07 | STN-09 to 12, STN-16, STN-17 |
| WF-08 | DT-01 to 11 |
| WF-09 | DT-01, 02, 05, 06, 12 to 15 |

Counts (computed from the tables above): 4 valid-path tests, 15 invalid-event tests (+2 terminal checks), 8 core decision-table tests (+9 edge tests). 38 tests in total. Of these, the tests whose expected result is fully defined by the spec are: ST-01, ST-02, ST-03, DT-01 to DT-08, and the state-unchanged part of STN-09 to 12. The rest are `Expected: UNKNOWN` until the questions are answered. That is not a pass: those tests cannot be called passed or failed against the spec yet.

Link coverage here only shows that every statement has a test. It is not proof of adequacy. Not designed or covered: roles and permissions (Q-06), audit trail, concurrency beyond DT-16, UI or API behaviour, performance.

## 6. What I need from you

Answer Q-01 first (it unlocks 15 tests), then Q-03 and Q-04 (they unlock the edge cases), then A-02, which decides whether the 8-row table is right. I can regenerate the tables with the tool in a minute once those are answered.
