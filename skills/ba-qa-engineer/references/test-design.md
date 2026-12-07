# Test strategy and test design reference (capabilities C1-C18)

Sources of method: ISTQB Foundation/Advanced syllabi terminology, ISO/IEC/IEEE 29119 (test processes/documentation), ISO/IEC 25010 (quality characteristics), WCAG 2.2 (W3C), session-based exploratory testing (Bach), NIST combinatorial-testing research. Level of evidence: Boundary-value, equivalence, decision-table, state-transition and pairwise are established techniques; the choice among them for a given feature is your professional judgement, state the reason.

## 1. Test strategy vs test plan (C1)
- **Strategy** (stable, org/product level): test levels and types, techniques by risk, environments, data approach, automation approach, tools, defect process, entry/exit principles, metrics, roles.
- **Plan** (this release/project): scope (in/out/not tested + reason), items, features by risk, approach per feature, schedule and effort (only from supplied data, else UNKNOWN), environments and data, entry/suspension/exit criteria **supplied or approved by the owner**, deliverables, roles, risks and mitigations, assumptions, traceability to requirements.
Risk-based prioritisation: for each feature estimate impact (business, safety, legal, money, data loss, reputation) and likelihood (complexity, change size, new tech, defect history, team familiarity, integrations), both ordinal and labelled as judgement. Higher risk -> deeper techniques, more negative/boundary coverage, earlier testing, independent review; lower risk -> lighter checks. Record what is NOT tested and the accepted residual risk with an owner.

## 2. Levels and types (C2-C6)
| Kind | Purpose | Notes |
|---|---|---|
| Component/unit | logic in isolation | usually developers; ask what exists before duplicating |
| Integration (C3) | interfaces between components/systems | contract, data mapping, error propagation, retry/timeouts, ordering, idempotency; use stubs only with a stated limitation |
| System (C4) | whole product against requirements in a production-like environment | end-to-end flows, NFRs, configuration |
| Acceptance (UAT/OAT) | business fit/operability | business-owned scenarios; do not substitute QA's view |
| Functional (C2) | behaviour per requirement | design with the techniques below |
| Smoke (C6) | build is testable at all | minimal, fast, covers critical entry paths only (convention: sources differ on smoke vs sanity) |
| Sanity (C6) | a specific fix/change works, narrowly | scoped to the change (same caveat) |
| Regression (C5) | change did not break existing behaviour | select by impact (`rtm_check.py impact`), risk and history, not "everything"; keep an automation candidate list; re-run failed/changed areas first |
| Confirmation/retest | a fixed defect is fixed | exact original steps + variations |
| Exploratory (C7) | learn and find the unscripted | time-boxed charters |
| Non-functional | performance, security, reliability, compatibility, usability, accessibility | need measurable targets; if none exist, `UNKNOWN` |
Exploratory charter: `Explore <area/feature> with <resources/data/tools> to discover <risk/information>`; timebox (60-120 min typical, an adjustable convention), notes (coverage, bugs, questions, issues), heuristics (CRUD, boundaries, interruptions, roles, data variation, sequence, state, claims, "SFDIPOT"-style product elements). Output: debrief with new test ideas, defects, risks, questions.

## 3. Techniques and when to choose them (C8-C13, C18)
| Technique | Use when | Tool/how |
|---|---|---|
| Equivalence partitioning (C9) | inputs fall into classes treated alike | list valid + invalid classes (type, range, format, empty, length); one representative per class; covering each class at least once |
| Boundary value analysis (C8) | ordered ranges/lengths/counts/dates | `testgen.py bva --min --max [--step] [--three-point]`; confirm inclusive/exclusive bounds and the step (money 0.01, integers 1) |
| Decision table (C10) | combinations of conditions drive outcomes | `testgen.py decision-table`; UNCOVERED = gap, CONFLICT = contradiction, collapse with don't-care only when the requirement says so |
| State transition (C11) | objects with lifecycle (order, account, ticket) | `testgen.py state-transitions`: valid-path tests (all-transitions), invalid event-in-state tests (count = states x distinct events minus defined transitions), unreachable/dead-end checks; add guard conditions via decision tables |
| Lifecycle spec-gap check (with C11/C10) | any workflow/state spec | For each state/transition ask and list as gaps (`Q-nn`) what the spec does not say: event names for every transition, who/which role may trigger each, required inputs (e.g. reason on reject/reopen, comment on close), guards and which rule applies, automatic/timeout transitions, behaviour of terminal states (reopen allowed? read-only?), concurrent actions on the same object, edits to the object in non-draft states,  undefined condition combinations in decision tables, audit/notification side effects. Expected results for invalid event-in-state pairs and undefined combinations are `UNKNOWN`, not guessed |
| Pairwise (C12) | many parameters (config, browser/OS/locale/plan) and exhaustive is infeasible | `testgen.py pairwise --params ... --exclude ...`; verified coverage of all feasible pairs; only 2-way: raise strength or add risk-based combos where a high-impact triple is plausible; add boundary/negative cases separately |
| Use-case/scenario | end-to-end flows | main flow + each extension |
| Error guessing / checklist | experience, defect history | label as heuristic |
| Positive vs negative (C13) | always both | every rule: one case where it holds, one where it is violated; negatives check message, no side effects, no partial data |
Choosing (C18): rules with many conditions -> decision table; ranges -> BVA+EP; lifecycle -> state transition; many independent options -> pairwise; money/security/safety -> add negative, boundary, concurrency and audit checks; stable low-risk area -> smoke + sample. Write the one-line reason for each choice.

## 4. Error handling and recovery (C14, C15)
Error handling: every error path in the requirement: validation messages (clear, specific, no technical leakage, field-level + summary, preserve user input), system errors (no stack traces/secrets, correlation ID, safe retry), third-party failure (timeout, 5xx, malformed response), permission errors, concurrent-edit conflicts, partial failure and rollback, logging of the error with context but without sensitive data.
Recovery: interruption at each step of a critical flow (network loss, process kill, DB failover, queue backlog, disk full), then verify: no data loss or duplication, consistent state, user can resume or restart safely, retries are idempotent, jobs resume, backups restore to a verified point, RTO/RPO met **only if stated** (else UNKNOWN). Test the restore, not only the backup.

## 5. Usability (C16)
Heuristics (Nielsen's 10): visibility of status, match with the real world, user control/undo, consistency, error prevention, recognition over recall, flexibility, minimalist design, error recovery, help. Check task completion on realistic tasks, steps/time to complete, error rate, clarity of copy, empty/loading/error states, mobile/touch, destructive-action confirmation. Usability results need real users or a heuristic review; label an expert review as such, never as user evidence. No numeric target unless supplied (e.g. SUS scores need real participants).

## 6. Accessibility (C17)
Reference WCAG 2.2 (Level AA is the common conformance target; the legal target is the user's/jurisdiction's call: `UNKNOWN` unless stated). Checks to design (with typical success criteria): text alternatives for non-text content (1.1.1); captions/transcripts for media (1.2.x); info and relationships/semantic structure, headings, labels (1.3.1), meaningful sequence (1.3.2), orientation (1.3.4), input purpose (1.3.5); colour not the only cue (1.4.1); contrast text 4.5:1 and large text 3:1 (1.4.3), non-text contrast 3:1 (1.4.11); resize to 200% and reflow at 320 CSS px (1.4.4, 1.4.10); text spacing (1.4.12); keyboard operable, no trap (2.1.1, 2.1.2); sufficient time (2.2.1); no flashing (2.3.1); bypass blocks/skip link (2.4.1), page titles (2.4.2), focus order (2.4.3), link purpose (2.4.4), visible focus (2.4.7), focus not obscured (2.4.11); pointer gestures have alternatives (2.5.1), target size at least 24x24 CSS px (2.5.8, new in 2.2); language of page (3.1.1); consistent navigation/help (3.2.3/3.2.6); error identification and suggestions (3.3.1, 3.3.3), labels/instructions (3.3.2), redundant entry (3.3.7), accessible authentication (3.3.8); name/role/value and status messages (4.1.2, 4.1.3). Method: automated scan (finds only part of the issues; do not claim conformance from a scan) + keyboard-only pass + screen-reader pass (name the reader/browser) + zoom/reflow + contrast check. Verify success-criterion numbering against the official WCAG 2.2 text before citing it in a deliverable if precision matters.

## 7. Test case design standard
Test case: `ID | Title | Req link | Type (positive/negative/boundary/...) | Priority | Preconditions/data | Steps | Test data | Expected result | Postconditions | Automation candidate`. Rules: one objective per case; expected result observable and specific (value, message, state, record, log) and **derived from the requirement**, never invented; independent of other cases unless a documented dependency; data synthetic and reproducible (no real personal data); steps reproducible by a stranger; negative cases specify "no side effects". If the requirement does not define the expected result, write `Expected: UNKNOWN (Q-nn)` rather than guessing.
Compact format for many cases: table; for complex ones: Gherkin.

## 8. Entry/exit criteria
Entry (typical): build deployed, smoke passed, test data/environments ready, requirements baselined. Exit: the criteria the owner declares (e.g. all high-risk requirements verified, no open Critical defects, an agreed number of High with waivers). **Never supply thresholds as industry standards**; offer them as proposals labelled `PROPOSAL (needs owner approval)`.
