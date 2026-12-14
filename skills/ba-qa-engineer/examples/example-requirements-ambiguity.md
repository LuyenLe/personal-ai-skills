# Example: messy requirement text -> structured, testable statements

**Input (stakeholder, verbatim):** "Patients can cancel but not too late. It should be fast and secure. Use a calendar widget with green and red days."

| ID | Level | Statement | Source | Status |
|---|---|---|---|---|
| FR-07 | Functional | The system shall allow a patient to cancel their own appointment until the cancellation cut-off. | "Patients can cancel" | Draft |
| BRU-02 | Business rule | A cancellation cut-off applies. Value: **UNKNOWN (Q-03)**. | "not too late" | Blocked by Q-03 |
| NFR-01 | Non-functional (performance) | Response time target: **UNKNOWN (Q-04)**; "fast" is not verifiable. | "fast" | Blocked by Q-04 |
| NFR-02 | Non-functional (security) | Security requirements: **UNKNOWN (Q-05)** (authentication, data protection scope). | "secure" | Blocked by Q-05 |
| SOL-01 | Proposed solution | Calendar widget with green/red days. Challenge: which need does it serve (see free slots)? | "calendar widget" | Needs user need first |

**Ambiguity flags.** "not too late" (no measure; ask: how many hours before the visit, who may override?), "fast" (measure + condition + threshold + who decides), "secure" (which assets, which threats, which standard if any).

**Questions (blocking order).** Q-03 cut-off value and override rule; Q-04 response-time target and load condition; Q-05 security scope.

**Acceptance criteria (Depends-on column makes the status mechanical).**
```
Scenario: Cancel before the cut-off            [FR-07, BRU-02]  Depends on: Q-03   Status: BLOCKED (cut-off value unknown)
  Given an appointment that starts later than the cancellation cut-off
  When the patient cancels it
  Then the appointment status is "Cancelled" and the slot is bookable again and a confirmation is shown

Scenario: Cancel for an appointment of another patient   [FR-07]  Depends on: A-02 (patients may only cancel their own appointments; not stated in the source)   Status: ASSUMPTION-BASED
  Given patient A is signed in and appointment X belongs to patient B
  When patient A requests to cancel X
  Then the request is refused and X is unchanged
```
The first scenario cannot be marked READY while Q-03 is open; the second rests on assumption A-02, which the source text never states, so it is not READY either. A summary of this set must say "0 of 2 READY (1 BLOCKED, 1 ASSUMPTION-BASED)".
