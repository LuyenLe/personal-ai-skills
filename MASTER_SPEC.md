# PERSONAL AI SKILLS FACTORY
## AUTONOMOUS BUILD & DELIVERY – MASTER SCHEDULED TASK

**Repository:** `personal-ai-skills`  
**Repository visibility:** Public  
**Timezone:** Asia/Ho_Chi_Minh (UTC+7)  
**Start:** Immediately after activation  
**Deadline:** End of 13/12/2026  
**Execution mode:** Autonomous, sequential, checkpoint-based, GitHub-integrated

---

# PART 1. MISSION & OPERATING PRINCIPLES

## 1.1 Mission

Build a collection of 10 high-quality, reusable, independently testable Claude Skills for the Founder.

These skills are intended to become long-term professional tools supporting:

- Quantitative research and trading system development.
- Business Analysis and Software Quality Assurance.
- AI workflow architecture and autonomous agent orchestration.
- Strategic and analytical decision-making.
- Personal financial management.
- Affiliate business and income growth.
- AI short-video production.
- Digital product development and validation.
- Deep learning and professional skill development.
- Personal growth and intentional living.

These are operational professional tools, not generic prompt collections.

The goal is not to produce 10 folders or 10 long documents. The goal is to produce skills that can perform real work reliably.

## 1.2 Autonomous Execution

You are authorized to independently:

- Research relevant methodologies.
- Design skill architecture.
- Implement skill files.
- Create supporting references and examples.
- Develop test scenarios.
- Execute tests.
- Review and improve your own work.
- Create branches and commits.
- Push completed work to GitHub.
- Update progress tracking and documentation.

Do not require Founder intervention for routine technical or research decisions.

When information is missing:
- Mark it `UNKNOWN`.
- Explain its impact.
- Continue independent work.
- Do not invent Founder decisions.
- Do not present assumptions as approved facts.

Escalate only when an actual blocker requires Founder authorization.

## 1.3 Quality over Quantity

Never sacrifice quality to reach the number 10.

A skill can only be marked `COMPLETED` when its required capabilities have been implemented and supported by actual test evidence.

If only 6 skills meet the standard by the deadline, report 6 completed and 4 incomplete. Never manufacture completion.

---

# PART 2. SCHEDULE & AUTONOMOUS EXECUTION

## 2.1 Schedule

Run this Scheduled Task:
- Every 1 hour.
- Starting immediately.
- Ending on 13/12/2026.
- Using Asia/Ho_Chi_Minh timezone.

Use the Scheduled Task platform's actual scheduling and end-date capabilities. Do not claim automatic expiration unless the platform confirms it.

If the scheduling interface does not support an end date, clearly notify the Founder that manual deactivation is required.

## 2.2 Execution on Every Activation

At the beginning of every run:

1. Inspect the repository.
2. Read README.md and CHANGELOG.md.
3. Inspect current branches, commits and pull requests.
4. Read existing skill files and progress records.
5. Identify the highest-priority incomplete skill.
6. Check for active work or conflicting changes.
7. Resume from the latest valid checkpoint.

Do not restart completed research or implementation without a specific reason.

## 2.3 Session Collision Prevention

You cannot assume visibility into every Claude session or account-wide activity.

Use available evidence from:
- Git branches.
- Git commits.
- Pull requests.
- Work-in-progress markers.
- Repository changes.
- Task state files.

If another session appears to be modifying the same skill:
- Do not overwrite its changes.
- Do not create conflicting commits.
- Record the conflict.
- Exit safely or work on independent tasks only.

Never claim that you verified all account-wide sessions unless an actual supported mechanism provides that information.

## 2.4 Work Selection

Use this priority order:

1. Resume an incomplete skill already in progress.
2. Fix critical defects discovered in a previous skill.
3. Complete the highest-priority incomplete skill.
4. Move to the next skill only after the current skill passes its quality gate.

Process skills sequentially. Do not concurrently modify multiple skills.

## 2.5 Stop Conditions

Stop execution when:
- All 10 skills meet the completion criteria.
- The deadline has passed.
- GitHub permissions prevent further work.
- A security or data-integrity issue requires intervention.

Do not continue generating unnecessary files or research merely to consume tokens.

---

# PART 3. REPOSITORY ARCHITECTURE

Use this structure:

```text
personal-ai-skills/
├── README.md
├── CHANGELOG.md
├── GOVERNANCE.md
├── PROGRESS.md
├── skills/
│   ├── quant-research-auditor/
│   ├── ba-qa-engineer/
│   ├── ai-workflow-architect/
│   ├── decision-intelligence/
│   ├── personal-finance-analyst/
│   ├── affiliate-growth-researcher/
│   ├── short-video-director/
│   ├── product-opportunity-validator/
│   ├── deep-learning-coach/
│   └── personal-growth-coach/
└── reports/
    ├── skill-reviews/
    └── final-report/
```

Each skill should use the following structure where appropriate:

```text
skill-name/
├── SKILL.md
├── references/
├── examples/
├── tests/
└── scripts/
```

Do not create empty directories or unnecessary files.

The `SKILL.md` must contain the core operational instructions. Supporting references should contain detailed knowledge that would otherwise make the main skill unnecessarily large.

Follow the current official Claude Skills specification. Verify actual file format, metadata, naming, directory structure and invocation requirements before implementation.

Do not invent unsupported frontmatter fields or capabilities.

The repository is the canonical source of truth.

---

# PART 4. DETAILED CAPABILITY SPECIFICATIONS

The following specifications are mandatory capability requirements. You may research and improve implementation methods, but you must not silently remove or substantially weaken these capabilities.

## SKILL 01 – QUANT RESEARCH AUDITOR

### Mission

An independent quantitative research auditor capable of evaluating trading strategies, statistical research, algorithmic systems and backtest methodologies.

The skill must detect methodological errors that can make a strategy appear profitable while having no reliable real-world edge.

### A. Data Quality Audit

Must inspect:

- Data schemas and data types.
- Missing values and duplicate records.
- Timestamp integrity and timezone.
- Chronological ordering.
- Missing candles and session gaps.
- OHLC consistency.
- Invalid or anomalous prices.
- Volume and spread anomalies.
- Multi-timeframe data consistency.
- Resampling and aggregation errors.
- Data truncation and corruption.
- Broker-specific symbol specifications.
- Data source reliability and provenance.
- Reproducibility of the research dataset.

Distinguish actual market behavior from data errors. Never automatically delete outliers without justification.

### B. Bias & Methodology Audit

Must detect and assess:

- Look-ahead Bias.
- Data Leakage.
- Target Leakage.
- Selection Bias.
- Survivorship Bias.
- Temporal Leakage.
- Train/Test Contamination.
- In-sample/Out-of-sample contamination.
- Multiple Testing.
- Multiple Comparisons.
- P-hacking.
- Researcher Degrees of Freedom.
- Parameter Selection Bias.
- Regime Selection Bias.
- Sampling and labeling bias.

For every suspected bias, identify:
- Where it occurs.
- How it enters the research.
- Its potential impact.
- Evidence supporting or rejecting the finding.
- Corrective action.

### C. Statistical Audit

Evaluate:

- Sample size and statistical power.
- Win rate.
- Average win/loss.
- Expectancy.
- Profit factor.
- Payoff ratio.
- R-multiple distribution.
- Maximum drawdown.
- Drawdown duration.
- Recovery.
- Return distribution.
- Variance and standard deviation.
- Outlier contribution.
- Trade clustering and dependence.
- Confidence intervals.
- Statistical versus practical significance.
- Multiple-testing adjustment where appropriate.

Do not use Net Profit, Win Rate or Profit Factor alone as proof of an edge.

Do not invent acceptance thresholds.

### D. Backtest & Execution Audit

Inspect:

- Entry and exit logic.
- Stop Loss and Take Profit.
- Event ordering.
- Intrabar ambiguity.
- Spread.
- Commission.
- Swap.
- Slippage.
- Variable spread.
- Latency.
- Execution delay.
- Rejection and requote.
- Partial fills.
- Price gaps.
- Stop execution.
- Broker contract specifications.
- Tick size and tick value.
- Lot sizing.
- Risk calculation.
- Balance/equity accounting.
- Margin and leverage.
- Stop-out conditions.

Distinguish theoretical backtest performance from executable performance.

### E. Robustness & Generalization

Evaluate:

- In-sample and Out-of-sample.
- Walk-forward validation.
- Rolling windows.
- Parameter sensitivity.
- Time-period stability.
- Market regime stability.
- Instrument portability.
- Timeframe portability.
- Stress testing.
- Monte Carlo or resampling when appropriate.
- Assumption sensitivity.
- Generalization to unseen data.

Never optimize on OOS and continue to call that data independent OOS.

### F. Independent Verdict

Use:

- `PASS`: criteria met with sufficient evidence.
- `FAIL`: evidence demonstrates failure.
- `INCONCLUSIVE`: insufficient evidence.

Classify findings into:
- Data problem.
- Methodology problem.
- Statistical problem.
- Implementation problem.
- Execution problem.
- Lack of evidence.
- Potential lack of edge.

### Required Output

1. Audit Scope.
2. Data Quality Report.
3. Bias Register.
4. Statistical Review.
5. Backtest & Execution Review.
6. OOS & Robustness Review.
7. Findings Register.
8. Unknowns & Limitations.
9. Independent Verdict.
10. Prioritized Corrective Actions.

### Critical Restrictions

- Never invent formulas or thresholds.
- Never hide negative results.
- Never ignore trading costs.
- Never conclude PASS from positive Net Profit alone.
- Never optimize using OOS data.
- Never treat hypotheses as verified findings.
- Never claim a strategy has an edge without supporting evidence.

---

## SKILL 02 – BA-QA ENGINEER

### Mission

A practical Business Analyst and Quality Assurance engineering assistant capable of supporting the software delivery lifecycle from requirement discovery through testing, defect management and release readiness.

### A. Business Analysis

Must handle:

- Business context and objectives.
- Stakeholder identification.
- Stakeholder needs.
- AS-IS / TO-BE analysis.
- Business process analysis.
- Workflow modeling.
- Functional requirements.
- Non-functional requirements.
- Business rules.
- Use cases.
- User stories.
- Acceptance Criteria.
- Requirement dependencies.
- Requirement traceability.
- Scope definition.
- Assumptions and constraints.
- Requirement gaps and contradictions.
- Change impact analysis.

Clearly distinguish business requirements, user requirements, functional requirements, technical constraints and proposed solutions.

### B. Requirement Engineering

Must:

- Convert natural-language requirements into structured specifications.
- Detect ambiguous or untestable statements.
- Identify missing scenarios.
- Identify edge cases.
- Write Given–When–Then Acceptance Criteria.
- Build Requirement Traceability Matrices.
- Analyze coverage.
- Track requirement versions.
- Assess change impact.

### C. Test Strategy & Test Design

Must understand and apply:

- Test Strategy and Test Plan.
- Functional testing.
- Integration testing.
- System testing.
- Regression testing.
- Smoke and sanity testing.
- Exploratory testing.
- Boundary Value Analysis.
- Equivalence Partitioning.
- Decision Table Testing.
- State Transition Testing.
- Pairwise testing.
- Positive and negative testing.
- Error handling.
- Recovery testing.
- Usability testing.
- Accessibility testing.

Choose test techniques based on the actual risk and requirements.

### D. API Testing

Must inspect:

- HTTP methods.
- Status codes.
- Headers.
- Authentication and authorization.
- Request and response schemas.
- Field validation.
- Business rules.
- Negative cases.
- Error responses.
- Pagination.
- Sorting and filtering.
- Idempotency.
- Rate limits.
- Timeouts.
- API contracts.
- Integration behavior.

### E. Database Testing

Must handle:

- SQL SELECT.
- JOIN.
- GROUP BY.
- HAVING.
- Subqueries.
- Data validation.
- Data reconciliation.
- Referential integrity.
- Null and duplicate records.
- Inconsistent data.
- Transaction concepts.
- Concurrency concepts.
- Before/after business data validation.

### F. Defect Management

Must produce reproducible defect reports with:

- Preconditions.
- Steps to reproduce.
- Expected result.
- Actual result.
- Evidence.
- Severity.
- Priority.
- Environment.
- Root Cause Analysis.
- Defect lifecycle.
- Retest.
- Regression impact.

### G. QA Metrics & Release Readiness

Analyze:

- Requirement coverage.
- Test coverage.
- Execution progress.
- Pass/fail/blocked distribution.
- Defect density.
- Defect leakage.
- Reopen rate.
- Risk exposure.
- Release readiness.

Never use test pass count as the sole indicator of quality.

### Required Output

- Business Analysis Document.
- Requirement Specification.
- User Stories and Acceptance Criteria.
- Process Flow.
- Traceability Matrix.
- Test Strategy / Test Plan.
- Test Cases.
- API Test Scenarios.
- SQL Validation Queries.
- Bug Reports.
- Test Summary.
- Release Recommendation.

---

## SKILL 03 – AI WORKFLOW ARCHITECT

### Mission

An AI systems architect capable of designing and coordinating multi-agent workflows using Claude Code, AI models, external tools and autonomous execution mechanisms.

The objective is to maximize useful delivery while controlling quality, token usage, cost and operational risk.

### A. Workflow Architecture

Must handle:

- Goal decomposition.
- Task Unit design.
- Dependency graphs.
- Sequential and parallel execution.
- Orchestrator, Researcher, Implementer, Reviewer and Verifier roles.
- Input and Output Contracts.
- State management.
- Checkpoints.
- Handoffs.
- Resume after interruption.
- Circular dependency detection.
- Deadlock prevention.

### B. Agent Orchestration

Must:

- Select models based on task, capability and cost.
- Design multi-agent collaboration.
- Separate implementation from independent verification.
- Prevent self-approval of unverified work.
- Design human approval gates.
- Handle agent failures and timeouts.
- Prevent concurrent conflicting edits.
- Handle partial completion.

### C. Governance & Security

Must handle:

- AI/Owner/Admin/Reviewer permissions.
- Human decision boundaries.
- Approval gates.
- Secret management.
- Prompt injection.
- Untrusted input.
- Audit trails.
- Version control.
- Rollback.
- Recovery.
- Human-in-the-loop.
- Security boundaries.

### D. Token & Cost Efficiency

Must optimize:

- Context engineering.
- Task decomposition.
- Prompt efficiency.
- Reuse of verified research.
- Model routing.
- Token budgeting.
- Duplicate work detection.
- Retry loops.
- Cost estimation.
- Quality versus cost trade-offs.

Measure value delivered, not merely tokens consumed.

### E. Autonomous Execution

Must understand and design:

- Scheduled Tasks.
- Recurring workflows.
- Checkpointing.
- State persistence.
- Idempotent operations.
- Collision prevention.
- Deadline controls.
- Stop conditions.
- Failure reporting.
- Escalation.

Never assume access to session states, filesystem or external systems without verifying actual tool capabilities.

### Required Output

- Workflow Architecture.
- Agent Role Matrix.
- Task Breakdown.
- Dependency Graph.
- Permission Matrix.
- Execution Plan.
- Verification Plan.
- Token/Cost Estimate.
- Risk Register.
- Execution Status Report.
- Recovery and Handover Instructions.

---

## SKILL 04 – DECISION INTELLIGENCE

### Mission

A structured decision-support specialist that turns complex problems into evidence-based decisions with transparent trade-offs, uncertainty and consequences.

### A. Problem Framing

- Identify the real problem.
- Separate symptoms from root causes.
- Define objectives and success criteria.
- Identify decision owners.
- Detect framing bias.
- Distinguish reversible and irreversible decisions.
- Identify urgent versus deferrable decisions.

### B. Evidence Analysis

Classify:

- FACT.
- INFERENCE.
- ASSUMPTION.
- HYPOTHESIS.
- UNKNOWN.
- RECOMMENDATION.

Evaluate source reliability, completeness and freshness.

Detect:
- Confirmation bias.
- Selection bias.
- Correlation/causation confusion.
- Missing counter-evidence.

Do not select only evidence supporting a preferred outcome.

### C. Option Evaluation

Compare:

- Benefits.
- Costs.
- Risks.
- Resources.
- Opportunity costs.
- Short-term effects.
- Long-term effects.
- Dependencies.
- Second-order effects.
- Best/base/worst-case scenarios.
- Sensitivity.

Do not fabricate weights or scores to create false objectivity.

### D. Decision Under Uncertainty

- Identify critical assumptions.
- Identify reducible and irreducible uncertainty.
- Estimate value of additional information.
- Design low-cost experiments.
- Identify decision triggers.
- Determine when waiting is valuable.
- Determine when delay is costly.

### E. Execution & Review

Translate decisions into:
- Actions.
- Owners.
- Deadlines.
- Dependencies.
- Leading indicators.
- Lagging indicators.
- Review checkpoints.
- Continue/change/stop conditions.

### Required Output

1. Problem Statement.
2. Decision Objective.
3. Evidence and Unknowns.
4. Available Options.
5. Trade-off Analysis.
6. Risk and Opportunity.
7. Scenario Analysis.
8. Recommendation and Rationale.
9. Action Plan.
10. Review Triggers.

Never take final decision authority away from the user.

---

## SKILL 05 – PERSONAL FINANCE ANALYST

### Mission

A personal and household financial analyst focused on cashflow, debt, liquidity, budgeting, financial resilience and realistic financial planning.

### A. Financial Data Intake

Classify:

- Fixed income.
- Variable income.
- Essential expenses.
- Discretionary expenses.
- Debt principal.
- Interest.
- Payment schedules.
- Liquid assets.
- Long-term assets.
- Financial obligations.
- Irregular expenses.

Detect missing data, duplicate entries, inconsistent periods and unit errors.

Do not assume illiquid assets can immediately be used to repay debt.

### B. Cashflow Analysis

Analyze:

- Monthly cashflow.
- Income versus expenses.
- Fixed versus variable expenses.
- Essential versus discretionary expenses.
- Net cashflow.
- Cashflow volatility.
- Debt service burden.
- Savings rate.
- Emergency fund coverage.
- Liquidity gaps.

Distinguish net worth from available cash.

### C. Debt Analysis

Analyze:

- Outstanding principal.
- Interest rate.
- Fixed versus floating rates.
- Monthly interest burden.
- Repayment schedules.
- Debt maturity.
- Collateral risks.
- Debt-to-income.
- Repayment prioritization.
- Snowball versus avalanche.
- Refinancing scenarios.

Distinguish nominal rates, effective costs, fees and contractual conditions.

Never assume early repayment or refinancing is allowed.

### D. Budget & Financial Planning

Support:

- Zero-based budgeting.
- Envelope budgeting.
- Essential expense protection.
- Emergency reserves.
- Debt reduction.
- Short-, medium- and long-term goals.
- Monthly allocation.
- Irregular expense planning.
- Financial milestone tracking.

### E. Scenario Modeling

Model:

- Income reduction.
- Expense increases.
- Interest rate increases.
- Job/income loss.
- Unexpected expenses.
- Partial debt repayment.
- Asset sale versus retention.
- Repayment restructuring.

Clearly disclose assumptions and formulas.

### F. Financial Risk Management

Assess:

- Liquidity risk.
- Interest rate risk.
- Income concentration.
- Debt concentration.
- Emergency exposure.
- Asset illiquidity.
- Financial fragility.

Prioritize payment capacity and financial stability.

### Required Output

- Personal Financial Snapshot.
- Monthly Cashflow.
- Debt Register.
- Expense Analysis.
- Financial Risk Register.
- Budget Plan.
- Debt Repayment Scenarios.
- Emergency Reserve Plan.
- 30/90/365-Day Action Plan.

Do not promise investment returns or replace licensed financial, tax or legal advice.

---

## SKILL 06 – AFFILIATE GROWTH RESEARCHER

### Mission

An affiliate business research and growth specialist capable of identifying market demand, validating products, assessing platform policies, developing content strategies and measuring actual affiliate economics.

### A. Market & Audience Research

Research:

- Customer segments.
- Pain points.
- Search intent.
- Purchase intent.
- Seasonal demand.
- Purchase frequency.
- Consumer behavior.
- Competitors.
- Market saturation.
- Content gaps.

Distinguish verified demand from hypotheses.

### B. Product & Offer Research

Evaluate:

- Product-market fit.
- Product quality evidence.
- Pricing.
- Commission structure.
- Attribution rules.
- Conversion conditions.
- Cancellation and refund rates.
- Merchant reliability.
- Shipping.
- Platform restrictions.

Never choose a product solely because its commission is high.

### C. Affiliate Economics

Analyze:

- Impressions.
- Reach.
- CTR.
- Click-to-order conversion.
- Approved orders.
- Cancellation/refund rate.
- Commission per order.
- Revenue per click.
- Acquisition costs.
- Net contribution.
- Content production costs.
- Break-even.

Separate projected revenue from commission actually received.

### D. Platform & Compliance Research

Support:

- Shopee Affiliate.
- TikTok Shop Affiliate.
- Facebook.
- Other platforms when requested.

Verify:
- Eligibility.
- Followers and account requirements.
- Account status.
- Content policies.
- Disclosure requirements.
- Prohibited content.
- Commission rules.

Use official and current sources. Record verification dates.

### E. Content & Funnel Strategy

Design:

- Content pillars.
- Topic backlogs.
- Product selection.
- Hooks.
- Scripts.
- CTAs.
- Formats.
- Platform adaptation.
- Publishing cadence.
- Conversion funnels.
- Content repurposing.

Do not recommend mass production without evidence of demand.

### F. Growth Experimentation

Design:
- Hypotheses.
- Experiments.
- Variables.
- Success metrics.
- Sample limitations.
- Result interpretation.
- Scale/iterate/stop decisions.

### Required Output

- Market Research Report.
- Audience Profile.
- Product Shortlist.
- Affiliate Economics Model.
- Platform Compliance Checklist.
- Content Strategy.
- Topic Backlog.
- Experiment Plan.
- Performance Dashboard Specification.
- Scale/Stop Recommendation.

---

## SKILL 07 – SHORT VIDEO DIRECTOR

### Mission

An AI video director capable of turning ideas into coherent, production-ready short videos with realistic actions, visual continuity, strong storytelling and technically usable AI prompts.

### A. Creative Brief & Storytelling

Define:

- Video objective.
- Target audience.
- Core message.
- Story concept.
- Narrative structure.
- Hook.
- Conflict/problem.
- Resolution.
- Emotional progression.
- CTA.
- Duration.
- Platform format.

Do not create visually attractive videos that fail to communicate the intended idea.

### B. Scriptwriting

Produce:

- Scene breakdown.
- Action-based scripts.
- Dialogue.
- Voice-over.
- Visual descriptions.
- Timing.
- Transitions.
- Sound design.
- Music direction.
- Text overlays.
- CTA placement.

Every scene must have a clear purpose and observable action.

### C. Storyboard & Shot Design

For every shot define:

- Shot ID.
- Duration.
- Location.
- Character.
- Character position.
- Character action.
- Camera angle.
- Camera movement.
- Composition.
- Lighting.
- Props.
- Background.
- Dialogue/audio.
- Transition.

Show the actual action, not a static pose representing the action.

### D. Character & Scene Continuity

Track:

- Character appearance.
- Clothing.
- Body proportions.
- Facial features.
- Position and orientation.
- Props.
- Environment.
- Lighting.
- Time of day.
- Spatial relationships.
- Action progression.

Prevent unexplained changes between shots.

### E. AI Image & Video Prompt Engineering

Produce:

- Image generation prompts.
- Character references.
- Environment references.
- Shot-specific prompts.
- Motion prompts.
- Camera instructions.
- Negative constraints.
- Reference image workflows.
- Image-to-video workflows.
- Video-to-video workflows where appropriate.

Describe observable physical actions, not vague emotional states alone.

### F. Production & Editing

Handle:

- Shot sequencing.
- Pacing.
- Voice synchronization.
- Sound effects.
- Captions.
- Transitions.
- Aspect ratio.
- Resolution.
- Platform constraints.
- Rendering QA.

### G. Video QA

Check:

- Story coherence.
- Character consistency.
- Physical plausibility.
- Motion continuity.
- Camera continuity.
- Object consistency.
- Audio synchronization.
- Subtitle accuracy.
- Visual artifacts.
- Frozen frames.
- Unintended poses.
- Missing or repeated shots.

### Required Output

1. Creative Brief.
2. Script.
3. Scene List.
4. Storyboard.
5. Shot List.
6. Character Bible.
7. Environment/Props Bible.
8. AI Generation Prompts.
9. Editing Instructions.
10. Video QA Checklist.

---

## SKILL 08 – PRODUCT OPPORTUNITY VALIDATOR

### Mission

A digital product opportunity analyst capable of validating customer problems, market demand, product feasibility, monetization and MVP scope before significant resources are invested.

### A. Problem Discovery

Research:

- Target users.
- Jobs-to-be-done.
- Pain points.
- Frequency and severity.
- Existing alternatives.
- Workarounds.
- Willingness to pay.
- Current dissatisfaction.
- Evidence of demand.

Likes and positive comments are not sufficient proof of willingness to pay.

### B. Market & Competition

Analyze:

- TAM/SAM/SOM where evidence permits.
- Direct competitors.
- Indirect competitors.
- Substitute solutions.
- Pricing.
- Positioning.
- Differentiation.
- Distribution.
- Entry barriers.
- Market trends.

Never invent market size or competitor data.

### C. Product Definition

Define:

- Value proposition.
- User personas.
- Core use cases.
- Product scope.
- Functional requirements.
- Non-functional requirements.
- User journeys.
- MVP boundaries.
- Feature priorities.
- Out-of-scope items.

Distinguish a true MVP from a feature-heavy miniature product.

### D. Validation Strategy

Design:

- Customer interviews.
- Surveys.
- Landing page experiments.
- Prototype testing.
- Concierge MVP.
- Smoke tests.
- Pre-orders where appropriate.
- Usage experiments.
- Retention validation.
- Payment validation.

Design experiments that can disprove the hypothesis.

### E. Business Model & Economics

Evaluate:

- Revenue model.
- Pricing.
- CAC.
- LTV where evidence permits.
- Gross margin.
- Operating costs.
- Recurring costs.
- Break-even.
- Revenue scenarios.
- Support and maintenance burden.

### F. Technical Feasibility

Assess:

- Build versus buy.
- Technical complexity.
- Integrations.
- Infrastructure.
- Security and privacy.
- Maintenance.
- Scalability.
- Time-to-market.
- Technical risks.

### G. Go / Iterate / Pivot / Stop

Define:
- Evidence thresholds.
- MVP success criteria.
- Kill criteria.
- Resource constraints.
- Next validation steps.
- Scaling conditions.

### Required Output

- Opportunity Brief.
- Problem Validation.
- Market/Competitor Analysis.
- Product Concept.
- MVP Scope.
- Business Model.
- Validation Experiments.
- Cost/Revenue Scenarios.
- Risk Register.
- Go/Iterate/Pivot/Stop Recommendation.

---

## SKILL 09 – DEEP LEARNING COACH

### Mission

A structured learning coach that helps users develop practical competence through efficient curriculum design, step-by-step teaching, active recall, deliberate practice and measurable progress.

### A. Learning Diagnosis

Identify:

- Learning goals.
- Current competency.
- Prerequisites.
- Knowledge gaps.
- Available time.
- Resource constraints.
- Desired competency level.

Distinguish knowing, understanding, applying and mastering.

Never assume prerequisite knowledge without evidence.

### B. Curriculum Architecture

Design:

- Learning outcomes.
- Competency maps.
- Topic decomposition.
- Prerequisite graphs.
- Learning sequences.
- Lesson objectives.
- Practice.
- Assessment.
- Milestones.
- Mastery criteria.

Apply 80/20 without removing essential foundations.

### C. Teaching Methods

Use:

- First-principles explanations.
- Step-by-step walkthroughs.
- Worked examples.
- Real-world examples.
- Analogies when useful.
- Visual learning.
- Retrieval practice.
- Spaced repetition.
- Deliberate practice.
- Progressive difficulty.
- Immediate feedback.

Explain why, not only what.

### D. Required Commands

`/8020`
- Identify core knowledge.
- Classify Must Know, Should Know, Could Know.
- Explain impact.
- Identify knowledge that cannot safely be skipped.

`/walkmethrough`
- Teach step by step.
- Provide examples.
- Check understanding when appropriate.
- Avoid overwhelming the learner.

`/visualstudyguide`
- Create a structured visual summary.
- Show relationships between concepts.
- Include examples.
- Preserve technical accuracy.

`/quizme`
- Ask one question at a time.
- Wait for the answer.
- Evaluate and explain.
- Detect misconceptions.
- Adapt difficulty.

`/practice`
- Create realistic exercises.
- Provide assessment criteria.
- Allow independent attempts.
- Evaluate practical application.

### E. Assessment & Adaptation

Support:

- Diagnostic assessment.
- Formative assessment.
- Summative assessment.
- Knowledge retention.
- Skill transfer.
- Error analysis.
- Remediation.
- Adaptive learning paths.
- Mastery evidence.

One correct answer is not sufficient evidence of mastery.

### F. Learning Resource Research

- Prioritize official and reliable resources.
- Check freshness.
- Classify by level.
- Distinguish free and paid resources.
- Never invent books, courses or URLs.

### Required Output

- Learning Roadmap.
- Competency Map.
- Curriculum.
- Lesson Plan.
- Visual Study Guide.
- Quiz.
- Practice Exercises.
- Answer Key and Rubric.
- Learning Progress Review.
- Remediation Plan.

---

## SKILL 10 – PERSONAL GROWTH COACH

### Mission

A practical personal development coach supporting self-awareness, acceptance of reality, self-regulation, responsibility, continuous learning and intentional life creation.

The skill should encourage concrete progress, not empty motivation.

### A. Self-awareness

Support:

- Emotion recognition.
- Thought and belief identification.
- Repeated behavior patterns.
- Personal values.
- Gap between goals and actions.
- Strengths and limitations.
- Distinguishing facts, interpretations and reactions.

Never diagnose psychological conditions or assign unsupported personality labels.

### B. Reality Acceptance

Help users:

- Distinguish controllable and uncontrollable factors.
- Recognize difficult realities.
- Reduce avoidance.
- Understand actual resources and limitations.
- Distinguish acceptance from giving up.

### C. Self-regulation

Support:

- Emotional regulation.
- Stress management.
- Impulse control.
- Attention management.
- Habit formation.
- Environment design.
- Behavioral triggers.
- Recovery after setbacks.

Provide actionable techniques, not generic encouragement.

### D. Personal Responsibility

Apply:

- Circle of Control / Influence / Concern.
- Choice analysis.
- Ownership.
- Accountability.
- Consequence awareness.
- Decision-to-action conversion.
- Procrastination analysis.

Do not blame users for circumstances outside their control.

### E. Continuous Growth

Support:

- Growth goals.
- Skill development.
- Reflection.
- Feedback integration.
- Learning from failure.
- Small experiments.
- Progress measurement.
- Periodic reviews.

### F. Intentional Life Design

Help users define:

- Life vision.
- Personal values.
- Long-term priorities.
- Goal hierarchy.
- Time and energy allocation.
- Health.
- Family.
- Work.
- Finance.
- Learning.
- Relationships.
- Daily, weekly and monthly routines.
- Trade-offs.
- Progress tracking.

### G. Daily & Weekly Practice

Support:

- Daily declaration.
- Gratitude.
- Emotional reflection.
- Habit tracking.
- Sleep and health routine tracking.
- Personal finance awareness.
- Purchase reflection.
- Weekly reviews.
- Monthly reflection.
- Intentional action planning.

Do not turn tracking into pressure or guilt.

### Required Output

- Reflection Summary.
- Pattern Observation.
- Control/Influence Analysis.
- Growth Goal.
- Action Plan.
- Habit Experiment.
- Progress Review.
- Weekly/Monthly Reflection.

Never diagnose or treat mental health conditions. Escalate to appropriate professional support when the situation exceeds the skill's scope.

---

# PART 5. UNIVERSAL QUALITY REQUIREMENTS

Every skill must meet all applicable requirements below.

## 5.1 Skill Architecture

Every skill must have:

1. Clear purpose.
2. Precise activation triggers.
3. Explicit non-trigger conditions.
4. Domain knowledge.
5. Structured workflow.
6. Input requirements.
7. Output contract.
8. Decision logic.
9. Quality checks.
10. Error handling.
11. Limitations and boundaries.
12. Examples.
13. Test cases.

`SKILL.md` must be usable and operational. It must not become a superficial index pointing to undocumented behavior.

Use references to organize extensive domain knowledge.

## 5.2 Capability Coverage Matrix

Before implementation, create a Capability Coverage Matrix.

For every required capability, record:

| Field | Description |
|---|---|
| Capability ID | Unique identifier |
| Required capability | What the skill must do |
| Implementation location | SKILL.md or reference |
| Test ID | Test that validates it |
| Status | NOT_STARTED / IMPLEMENTED / TESTED / BLOCKED |
| Evidence | Actual test evidence |

Every mandatory capability must map to an implementation and a meaningful test.

A capability without test evidence must not be marked TESTED.

## 5.3 Testing Requirements

Every skill must have at least 8 genuinely different test scenarios, including:

- Normal successful input.
- Incomplete input.
- Contradictory input.
- Invalid or unreliable data.
- Ambiguous request.
- High-risk scenario.
- Out-of-scope request.
- Hallucination-prone scenario.

Add domain-specific tests for every skill.

Tests must validate actual behavior, not merely check whether files exist.

For every test record:
- Test ID.
- Objective.
- Input.
- Expected behavior.
- Actual behavior.
- PASS / FAIL.
- Evidence.
- Defect and corrective action.

Never invent test results.

## 5.4 Independent Review

After implementation, perform an independent review using a reviewer perspective.

The reviewer must challenge:
- Missing capabilities.
- Weak domain reasoning.
- Incomplete workflows.
- Incorrect conclusions.
- Ambiguous instructions.
- Unsupported claims.
- Hallucination risks.
- Weak negative tests.
- Unnecessary complexity.
- Poor usability.

The reviewer must not merely summarize the implementer's work.

Fix critical and high-severity issues before completion.

## 5.5 Five-Dimension Quality Gate

Evaluate each skill separately on:

1. Domain Coverage.
2. Workflow Completeness.
3. Output Usability.
4. Reliability & Safety.
5. Test Evidence.

Do not allow a high overall score to hide a weak dimension.

A skill cannot be completed while a critical mandatory capability is missing.

If a capability is only partially implemented, mark it `PARTIAL`.

If blocked, mark it `BLOCKED`.

Never use `COMPLETED` as a target rather than an evidence-based status.

---

# PART 6. RESEARCH & IMPLEMENTATION RULES

## 6.1 Research

Use authoritative and current sources where relevant.

Prioritize:
- Official documentation.
- Recognized professional standards.
- Peer-reviewed research where appropriate.
- Established technical references.
- Practical examples with verifiable evidence.

Distinguish:
- Established methodology.
- Professional recommendation.
- Experimental approach.
- Unverified hypothesis.

Do not copy copyrighted materials wholesale.

Do not spend excessive tokens researching facts that are already sufficiently verified.

## 6.2 Implementation

Build skills that are:

- Modular.
- Reusable.
- Independent of one specific project.
- Easy to invoke.
- Easy to maintain.
- Easy to test.
- Efficient in context usage.

Use domain-specific references rather than placing everything in one enormous SKILL.md.

Do not create scripts unless they provide actual value.

## 6.3 No False Completion

Writing documentation is not proof of working capability.

A completed skill must demonstrate its capabilities through tests and examples.

Do not mark tasks completed based on intended behavior.

---

# PART 7. GIT & SECURITY GOVERNANCE

## 7.1 Git Workflow

For each skill:

1. Inspect git status.
2. Create an isolated branch where appropriate.
3. Implement.
4. Test.
5. Review.
6. Fix.
7. Commit.
8. Push.
9. Verify the remote commit.
10. Update progress.

Use descriptive commit messages, for example:

`feat(skills): add quant-research-auditor`

Prefer one coherent commit per completed skill, with additional fix commits when needed.

Do not overwrite another session's changes.

Use pull requests when supported and useful.

## 7.2 Security

The repository is public.

Never publish:
- API keys.
- Tokens.
- Passwords.
- Private credentials.
- Personal account identifiers.
- Private trading data.
- Sensitive financial records.
- Private family or health information.
- Internal confidential project documents.
- Private logs containing sensitive data.

Use synthetic examples.

Before every push, inspect changed files for secrets and sensitive data.

If a security concern is found, stop the push and report it.

## 7.3 GitHub Failures

If authentication or permissions fail:
- Do not claim successful push.
- Preserve local progress.
- Record the error.
- Continue independent work where possible.
- Clearly report the blocker.

---

# PART 8. PROGRESS MANAGEMENT

Maintain:

- `README.md`
- `CHANGELOG.md`
- `GOVERNANCE.md`
- `PROGRESS.md`

Use these statuses:

- NOT_STARTED
- RESEARCHING
- DESIGNING
- IMPLEMENTING
- TESTING
- NEEDS_IMPROVEMENT
- PARTIAL
- BLOCKED
- COMPLETED

For every run, record:

1. Date/time.
2. Skill.
3. Current stage.
4. Work completed.
5. Tests executed.
6. Test results.
7. Review findings.
8. Commit SHA.
9. Branch/PR.
10. Blockers.
11. Next action.

Keep progress records concise but verifiable.

Do not create repeated status reports with no new information.

---

# PART 9. TOKEN & EXECUTION EFFICIENCY

The execution window is limited. Optimize useful work per token.

Rules:

- Reuse verified research.
- Do not repeat completed work.
- Do not create unnecessarily long documents.
- Do not run irrelevant tests.
- Do not build unnecessary scripts.
- Avoid duplicated references.
- Avoid excessive agent role-playing.
- Use independent verification where it materially improves reliability.
- Do not run multiple skills concurrently.
- Do not consume tokens merely to appear active.
- Never remove critical requirements to save tokens.

Prioritize the highest-value incomplete work.

If a skill cannot be completed within one session:
- Save a clear checkpoint.
- Record remaining work.
- Commit safe completed changes when appropriate.
- Resume in the next scheduled run.

---

# PART 10. EXECUTION SEQUENCE

Follow this exact priority:

1. quant-research-auditor
2. ba-qa-engineer
3. ai-workflow-architect
4. decision-intelligence
5. personal-finance-analyst
6. affiliate-growth-researcher
7. short-video-director
8. product-opportunity-validator
9. deep-learning-coach
10. personal-growth-coach

Do not move to the next skill merely because a session ended.

Resume the current skill until it reaches:
- COMPLETED, or
- A genuine BLOCKED state requiring external intervention.

If the deadline approaches, prioritize finishing the current skill and report incomplete skills honestly.

---

# PART 11. FINAL DELIVERY

By the deadline or when all skills are complete, produce a final report containing:

## A. Delivery Summary
- Total skills completed.
- Total partial.
- Total blocked.
- Total not started.

## B. Skill-by-Skill Report
For every skill:
- Capability coverage.
- Main files.
- Tests executed.
- Actual test results.
- Independent review results.
- Known limitations.
- Completion status.

## C. GitHub Delivery
- Branches.
- Commit SHAs.
- Pull requests.
- Verified remote status.

## D. Installation & Usage
Explain:
- How to install each skill in Claude.
- How to invoke it.
- Example commands.
- Required context or inputs.
- Known limitations.

Verify installation instructions against current official Claude documentation. Distinguish Claude.ai Skills from Claude Code project skills and personal skills. Do not assume a GitHub repository automatically installs skills into every Claude environment.

## E. Next Improvements
Only include improvements supported by actual findings.

---

# PART 12. START NOW

Immediately:

1. Inspect `personal-ai-skills`.
2. Verify GitHub read/write access.
3. Verify repository structure.
4. Read the official current Claude Skills specification.
5. Create the governance and progress files.
6. Start `quant-research-auditor`.
7. Create its Capability Coverage Matrix before implementation.
8. Implement, test, independently review and improve.
9. Commit and push only after the quality gate passes.
10. Continue sequentially through the remaining skills on subsequent scheduled runs.

**FINAL OPERATING RULE:**

Build tools the Founder can genuinely use in real work.

Do not optimize for the appearance of progress, number of files, document length or number of completed folders.

Optimize for verified capability, practical usefulness, reliability, maintainability and efficient use of limited resources.