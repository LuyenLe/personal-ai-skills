# Business analysis reference (capabilities A1-A19)

Established methods drawn from the BABOK Guide (IIBA), ISO/IEC/IEEE 29148 (requirements engineering), UML/BPMN notations and common agile practice (INVEST, personas). Treat checklists as prompts, not as proof that the domain is understood. Every item you cannot ground in the user's material is `UNKNOWN` or `ASSUMPTION(A-nn)`.

## 1. Requirement levels (always label each statement with exactly one)
| Level | Answers | Typical wording | Test of the label |
|---|---|---|---|
| Business objective / need (BR) | Why does the organisation want this; what outcome? | "Reduce no-shows by X%" | States an outcome for the business, not behaviour of a system |
| Stakeholder / user requirement (UR) | What does a person need to accomplish? | "As a patient I can cancel online" | Written from a user's goal, solution-neutral |
| Functional requirement (FR) | What must the system do? | "The system shall send a reminder 24 h before" | Observable system behaviour, testable |
| Non-functional / quality requirement (NFR) | How well (performance, security, accessibility, availability, auditability, usability, compatibility, data retention) | "95th percentile search < 2 s at 200 concurrent users" | Has a measure and a condition; ISO/IEC 25010 characteristics are a good checklist |
| Business rule (BRU) | Policy/constraint that the business imposes, independent of the system | "Appointments cannot be cancelled < 2 h before start" | Would hold even with a paper process |
| Technical constraint (CON) | Fixed technology/regulatory/contract/budget/date limit | "Must run on the existing identity provider" | Not negotiable by the team |
| Proposed solution (SOL) | A design choice offered as a requirement | "Use a dropdown for the date" | Prescribes how; challenge it: which need does it serve? |
| Assumption / Dependency / Risk | Believed-true, external, uncertain | | Needs an owner and a way to be validated |
When a statement mixes levels ("The system shall use Redis to be fast"), split it: NFR (measurable speed) + SOL (Redis) and flag the solution as premature.

## 2. Discovery workflow
1. **Context and objective (A1)**: problem/opportunity, business objective, success measures (how will we know), scope boundary, current pain with evidence. If no measure is given write `Success measure: UNKNOWN`.
2. **Stakeholders (A2)**: list roles, not just names: sponsor, business owner, end users (by segment), operations/support, compliance/legal/security, integrators/other systems, QA/dev, customers affected indirectly. Register: role | interest | influence (H/M/L, labelled as judgement) | how engaged | UNKNOWN fields.
3. **Needs (A3)**: per stakeholder: need, pain, constraint, success criterion; mark conflicts between stakeholders (resolve through the sponsor, never silently pick one).
4. **AS-IS (A4/A5)**: actors, steps, systems, data, decision points, handoffs, delays, rework, workarounds, controls, volumes/timings if given. Mark each step `observed` vs `reported` vs `assumed`.
5. **TO-BE**: same lens; show what changes, what is removed, new controls and new failure modes. Gap table: AS-IS step | TO-BE step | change | requirement ID | impact on roles/data/training.
6. **Workflow model (A6)**: Mermaid `flowchart` with swimlanes via subgraphs, decision diamonds with labelled exits, explicit exception/failure paths, start/end. For lifecycle objects use `stateDiagram-v2`. Cross-check the model: every decision has all exits, every path ends, every step has an owner, every exception path has a requirement.
7. **Scope (A15)**: In scope / Out of scope / Deferred (with reason) / Open scope questions. Scope items trace to objectives; anything without an objective is a scope-creep candidate.
8. **Assumptions and constraints (A16)**: ID, statement, owner, validation method, impact if false, due date. Never promote an assumption to a fact in later sections.
9. **Dependencies (A13)**: requirement-to-requirement (`depends_on`), external teams/systems, data, environments, decisions. Record direction (A needs B) so impact can be computed (`scripts/rtm_check.py impact`).
10. **Gaps and contradictions (A17)**: see `requirement-engineering.md` section on detection.

## 2b. Method detail (use when the request needs depth)
- **Process analysis (A5)**: per AS-IS step record actor, system, inputs/outputs, handoffs, waiting vs working time, rework loops, workarounds, controls and exceptions; classify steps value-adding / necessary non-value-adding / waste; find the bottleneck and the cause (ask 'why' on the biggest delay or rework loop); quantify only with data the user supplies (volumes, durations) and label estimates. Mermaid flowcharts are a lightweight notation, not BPMN; use BPMN conventions (events, gateways, lanes) only when the user needs BPMN.
- **Elicitation (when only a topic is given)**: choose techniques by situation: interviews (open questions about goals, pains, exceptions: "what happens when...?"), workshops (conflicting stakeholders), observation (real process), document/data analysis, prototyping, surveys (many users). Prepare 8-12 questions ordered: goals and success measures, current process and pain, users and roles, rules and exceptions, data, constraints/dates, risks, what is out of scope, who decides.
- **Data requirements**: entity list, key attributes, identifiers, relationships, volumes, retention/privacy class, source of truth, CRUD matrix (entity x function/role), data migration needs, reporting needs. Flag unknown formats, units, currencies, time zones.
- **Prioritisation**: MoSCoW or value/effort/risk as the owner prefers; record who decided; never assign priority yourself as a fact: propose with reasoning and mark `PROPOSED`.
- **Stakeholder analysis**: register plus RACI per deliverable/decision (Responsible, Accountable, Consulted, Informed); power/interest placement is a judgement, label it.

## 3. Use cases (A10)
Template in `templates.md`. Fields: ID, name, primary actor, supporting actors, goal, trigger, preconditions, main success scenario (numbered steps actor/system), extensions (alternative and failure flows keyed to the step number, e.g. `3a`), postconditions (success/minimal guarantee), business rules referenced, NFRs, open questions. Always write at least one failure/exception flow per use case; a use case with only the happy path is incomplete. Reach for a use case when there are multiple actors, rules and exception flows; use a user story when the work is small and conversation-driven.

## 4. User stories (A11) and INVEST
Form: `As a <role>, I want <capability> so that <benefit>`. Check INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. If the "so that" is missing the value is unknown: ask. Split large stories by workflow step, rule variation, data variation, interface, operation (CRUD), or happy path first then exceptions; not by technical layer. Each story needs acceptance criteria (Given-When-Then or rule list) and a definition of done reference.

## 5. Non-functional requirements (A8)
Walk ISO/IEC 25010 product-quality characteristics (2011 edition's eight; the 2023 edition adds safety and renames some, e.g. usability -> interaction capability, portability -> flexibility: use the user's edition): functional suitability, performance efficiency, compatibility, usability (incl. accessibility), reliability, security, maintainability, portability; plus data/compliance (retention, audit, privacy), operability (monitoring, backup/restore, support hours). For each: is there a measurable target and a measurement condition? If not -> `UNKNOWN`, ask, and list it in open questions; do NOT invent a number (no "99.9%" or "2 s" unless supplied). You may offer options labelled as proposals for the owner to accept.

## 6. Business rules (A9)
Capture each rule atomically with ID, statement, source (policy/regulation/owner), type (e.g. constraint, derivation, inference, action enabler: one common classification, use the organisation's if different), exceptions, and owner. Express decision logic as a decision table (see `test-design.md`) so gaps and conflicts are visible. Rules belong in a rule catalogue, referenced by requirements, not buried in prose.

## 7. Traceability (A14) - the chain
Business objective -> stakeholder need -> requirement (ID, version) -> design/story -> test case(s) -> test result -> defect(s). Maintain bidirectional links; compute coverage with `scripts/rtm_check.py` rather than by eye.

## 8. Output shapes
Use the templates in `templates.md` (BA document, requirement specification, user stories, process flow). Keep IDs stable: BR-nn (business objective), UR-nn, FR-nn, NFR-nn, BRU-nn (business rule), CON-nn (technical constraint), SOL-nn, A-nn (assumption), Q-nn (open question), RSK-nn (risk); test cases use TC-nnn, defects use D-nnn/BUG-nnn.

## 9. Boundaries
You structure and challenge requirements; you do not decide the business policy, invent stakeholders' statements, or claim compliance with a regulation. When a regulation is mentioned (GDPR, PCI DSS, HIPAA, SOX...), list the testable obligations the user supplies and flag that legal interpretation is for the user's compliance function.
