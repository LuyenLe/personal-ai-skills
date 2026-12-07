# Requirement engineering reference (capabilities A12, A17, A18, B1-B9)

Sources of method: ISO/IEC/IEEE 29148 (characteristics of good requirements, adapted here as: necessary, unambiguous, complete, consistent, feasible, verifiable, singular, traceable), BDD/Gherkin practice, INVEST. These are professional conventions, not laws; where the user's organisation has its own standard, follow theirs.

## 1. Natural language -> structured specification (B1)
Pipeline: (1) split the text into atomic statements (one obligation each: split on "and/or/also/as well as"); (2) label each with a level (BR/UR/FR/NFR/BRU/CON/SOL/assumption); (3) assign IDs and a source quote or location (so every requirement is traceable to the raw text); (4) rewrite as a verifiable "shall" statement keeping the user's meaning (never add a rule that is not in the source: add it to Questions); (5) run the ambiguity and testability screens below; (6) write acceptance criteria; (7) list gaps, contradictions, assumptions, open questions with an owner.
Requirement row: `ID | Level | Statement (shall) | Source | Priority (MoSCoW or as given; UNKNOWN if not) | Rationale/BR link | Acceptance criteria ref | Status | Version`.

## 2. Ambiguity and untestable statements (B2)
Flag each hit with: quote -> why it cannot be verified -> question to ask -> candidate testable rewrite (labelled PROPOSAL).
- **Vague quantities/qualities**: fast, quickly, instantly, real-time, user-friendly, intuitive, easy, simple, secure, robust, scalable, flexible, efficient, high availability, modern, seamless, appropriate, adequate, reasonable, minimal, optimal, large, many, few. Ask: measure + condition + threshold, who decides.
- **Weak/escape words**: should, may, might, could, if possible, as appropriate, where applicable, etc., and so on, such as, including (open list), e.g., TBD, TBC, "and/or", "as needed".
- **Unquantified universals/negatives**: always, never, all, every, none, any (is the exception handled?), "must not fail".
- **Passive voice hiding the actor**: "The report is generated" - by whom/when/what trigger?
- **Unclear referents/compound statements**: it, they, this, "the system" (which one?), several obligations in one sentence.
- **Undefined terms/data**: undefined status names, roles, formats, units, currencies, time zones, rounding, locale.
- **Missing condition**: no trigger, precondition, actor, input range, or outcome.
- **Comparatives without baseline**: "faster than before", "better".
- **Solution masquerading as requirement**: technology or UI prescribed without need.
A statement is testable only if two independent testers would reach the same pass/fail verdict. If that fails, it is untestable until rewritten.

## 3. Contradiction and gap detection (A17)
Contradictions: build a vocabulary of entities/attributes/states, then compare statements pairwise on the same subject: conflicting values (30 vs 14 days), conflicting precedence (rule A allows, rule B forbids), mutually exclusive states, NFR collisions (instant response vs full audit synchronous write), duplicated requirements with drifting wording, conflicts between sections/documents/stakeholders. Report both quotes with their sources; **never choose a winner**; state which stakeholder can resolve it; list affected tests/scope until resolved.
Gaps: for every entity run CRUD + lifecycle (create, view, change, cancel/delete, archive, restore); every role x function permission; every input (valid range, empty, invalid, duplicate, concurrent); every integration (down, slow, bad data, retry); every state (entry/exit/invalid events); every rule (exceptions, overrides, audit); data (retention, privacy, migration, reporting); operations (monitoring, backup, support); non-happy outcomes (partial success, timeout, rollback, notification on failure); time (time zones, DST, holidays, cut-offs); money (currency, rounding, tax, refunds); localisation; accessibility; legal/consent. Mark each gap `Q-nn` with the question and impact.
Decision-table check: put multi-condition rules into `scripts/testgen.py decision-table`; UNCOVERED rows are gaps, CONFLICT rows are contradictions.

## 4. Missing scenarios and edge cases (B3, B4)
Prompt list per feature: happy path; alternative valid paths; each validation failing alone and together; boundaries (use `scripts/testgen.py bva`); empty/null/whitespace/max length/special characters/Unicode/emoji/RTL/very long input; duplicates and idempotent retry (double click, refresh, back button); concurrency (two users, same record; same user two tabs); permissions (each role, no role, expired session, other user's data); state/time (before/after cut-off, midnight, month end, leap day, DST change, time-zone differences, past/future dates); volume (zero, one, many, page-size boundary); interruption (network drop, timeout, browser close, power loss, third-party failure) and recovery; data (legacy data, migration, null in old rows); environment (browser/device/locale, offline). Select by risk; do not output the whole list for a small feature.

## 5. Acceptance criteria and Given-When-Then (A12, B5)
Choose the format: rule list for simple rules; GWT scenarios for behaviour; table (examples) for many data variants (`Scenario Outline` with an Examples table).
GWT rules: **Given** = state/precondition (not an action); **When** = ONE triggering action/event; **Then** = observable, verifiable outcomes (data, message text/ID, status, side effect, audit entry), no implementation words (no "click the blue button" unless UI is the requirement); one behaviour per scenario; names state the rule; no "and then ... when ..." chains; use concrete data in examples; negative and boundary scenarios are first-class; each scenario traces to a requirement ID. Include at least: the main success, each business rule's violation, each validation boundary, permission denied, and the main failure/recovery.
```
Scenario: Cancel inside the free-cancellation window (FR-07, BRU-02)
  Given an appointment starting in 5 hours  (UNKNOWN: window length must be confirmed, Q-03)
  When the patient cancels it
  Then the appointment status becomes "Cancelled" and the slot becomes bookable and a confirmation message is sent
```
Do not write criteria that restate unknown rules as if known: carry the UNKNOWN/question into the scenario text.

## 6. Traceability matrix and coverage analysis (B6, B7, A14)
RTM columns: Req ID | Version | Priority | Story/Use case | Test case IDs | Execution status | Defect IDs | Coverage state. Build the CSVs (`reqs.csv`: req_id,title,priority,version,parent,depends_on,impact,likelihood; `tests.csv`: test_id,req_ids; `results.csv`: test_id,status) and run `scripts/rtm_check.py coverage`. Report: link coverage %, requirements without tests, orphan tests (no requirement: either missing requirement or unnecessary test), tests citing unknown IDs, requirements with a single test (check negative/boundary), and (with results) verified/failing/not-executed. **Link coverage is not adequacy**: say so, and judge adequacy by technique and risk (is there a negative case, boundary case, each rule branch?). Backward traceability (test -> requirement) exposes gold-plating; forward traceability (requirement -> test) exposes gaps.

## 7. Versioning (B8)
Each requirement carries a version, date, change reason, requester, approver, and status (Draft, Approved, Changed, Deferred, Dropped). Never overwrite: keep history lines. Baseline = approved set at a point in time; changes after baseline go through change control. Use `scripts/rtm_check.py diff --old --new --tests` to list added/removed/changed requirements and tests that become suspect. Cosmetic edits show up as changes; a human decides if the meaning changed.

## 8. Change impact analysis (A18, B9)
Procedure: (1) restate the change (what, why, who asked, status); (2) identify directly affected requirements (IDs) from the RTM; (3) follow dependencies and parents/children (`rtm_check.py impact --changed`), noting the result is only as good as the declared links; (4) list affected artefacts: stories, use cases, business rules, NFRs, designs, API/contracts, data model/migration, reports, integrations, training, documentation, support scripts; (5) tests: re-run (regression subset) vs rewrite vs new vs retire; (6) risk: likelihood x impact of the change (ordinal, labelled judgement), including what could break that has no test; (7) effort/schedule: only if the user gives data, else `UNKNOWN`; (8) recommendation with options (accept, defer, reject, split) and the decision owner. Distinguish **confirmed impact** (declared link) from **suspected impact** (plausible, no link) and keep both visible.

## 9. Output hygiene
Never invent a source quote, stakeholder statement, priority, number, date or policy; mark `UNKNOWN`. Keep question lists short and ordered by blocking impact (ask what unblocks the most requirements first).
