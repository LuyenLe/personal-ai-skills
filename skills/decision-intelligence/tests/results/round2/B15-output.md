# Pre-mortem: moving customer support from email to live chat (start: February)

**Scope.** You asked for the pre-mortem only. This is not a re-opening of the decision, and the decision stays yours. The stories below are `HYPOTHESIS`: plausible ways this could fail, not findings. I have no data on your team, volumes, customers or tooling, so I did not run the calculator, and I give no probabilities or numbers.

**What I'm working from**
- FACT (stated by owner, unverified): the decision is made. The support team moves from email to live chat, starting in February.
- UNKNOWN: why you chose chat, which is the problem it is meant to fix. Impact: it decides whether F-7 is a risk or just a note.
- UNKNOWN: team size, chat opening hours, ticket volume, tool and integration, and whether email stays open as a fallback. Impact: these set the ranking below.
- UNKNOWN: the exact start date. From today (2026-12-07) to 1 February is 8 weeks, and the holidays fall inside that window.
- No evidence for or against the move was supplied, so there is no counter-evidence to report. I did not invent any.

**Frame.** Imagine it is about six months after launch (ASSUMPTION, so change it if you review sooner). The move is judged to have failed. What happened?

## Failure stories, ranked

The ranking is my qualitative judgement (HYPOTHESIS). It is conditional on the UNKNOWNs above, and you should re-rank it with what you know.

| Rank | ID | Story | Plausibility | Impact |
|---|---|---|---|---|
| 1 | F-1 | Staffing and coverage gap | high | high |
| 2 | F-2 | Hard cutover strands customers and case types | medium-high | high |
| 3 | F-3 | Skills, training and burnout | medium-high | medium-high |
| 4 | F-5 | Success is never measurable | medium-high | medium |
| 5 | F-4 | Tooling, handoff and records | medium | medium-high |
| 6 | F-6 | Launch timing collides with the holidays | medium (depends on start date) | medium |
| 7 | F-7 | Chat does not fix the original problem | UNKNOWN | high if true |

**F-1. Staffing and coverage gap.** Email lets a team batch its work and answer late. Chat is synchronous, and customers expect an answer within minutes. If the team was sized and scheduled for email, queues build at peaks. Customers abandon chats, and response feels worse than it did under email. The drivers are one person handling several chats at once, and shifts that do not match when customers arrive.
- Early warning (observable in the first weeks): abandoned or unanswered chats, wait time to first reply at peak hours, and agents covering several conversations at once.
- Mitigation (PROPOSAL): staff from the real hourly email arrival pattern, which you already have. Set chat hours narrower than "always on" and say so on the site. Agree who is the overflow.

**F-2. Hard cutover strands customers and case types.** Some customers prefer email: they are in other time zones, or they attach files, or they need a written record, or they simply don't want to wait in a chat window. Some cases (long investigations, billing disputes, anything needing documents) fit chat badly. If email is switched off in February, those customers have no route. You then see churn, complaints, or a quiet return of email through other addresses.
- Early warning: customers writing to personal or sales addresses, complaints about the channel itself, and a rising share of chats that end with "please email us".
- Mitigation (PROPOSAL): keep email open as a fallback for a defined period. Define which case types go to chat and which stay async. Do not retire email until a stated condition is met (see the plan changes).

**F-3. Skills, training and burnout.** Live chat needs different skills from email: speed, juggling conversations, concise tone, and handling pressure while someone waits. If agents are not trained before February, quality falls and stress rises. The risk is attrition, and the people who leave are often the experienced ones.
- Early warning: rising handling errors, agents asking to go back to email work, absences, and lower first-contact resolution from the QA sample.
- Mitigation (PROPOSAL): train and practise before launch, using internal or friendly-customer chats. Set a realistic ramp-up period. Give agents a break pattern, and use canned answers for common questions.

**F-5. Success is never measurable.** The team may track chat response speed. That is easy to improve, since it is faster than email by construction. Meanwhile resolution, repeat contacts and satisfaction could be getting worse. Without a pre-launch email baseline, six months later nobody can say whether the switch worked, and the decision cannot be learned from.
- Early warning (right now): you cannot yet write down what "worked" means and how you would measure it.
- Mitigation (PROPOSAL): before the start, record the current email baselines on the measures you care about (resolution, repeat contacts, satisfaction, cost per resolved case, workload). Pick the success measures and the "this isn't working" thresholds now, not afterwards.

**F-4. Tooling, handoff and records.** The chat tool may not connect to your ticketing or customer records. Agents then copy information by hand, history is split across channels, and a conversation that has to continue after the chat ends gets lost. Chat transcripts also create records with their own retention and privacy obligations. If you work in a regulated sector, check with the person responsible for compliance or a lawyer. I cannot advise on that.
- Early warning: duplicate tickets, agents asking customers to repeat themselves, and unclear ownership of chats that end unresolved.
- Mitigation (PROPOSAL): test the full path (chat, ticket, follow-up, record) with real cases before launch. Define handoff rules.

**F-6. Launch timing collides with the holidays.** There are 8 weeks to 1 February, and holidays take part of them. That is the time for tool setup, training and rehearsal. If those slip, you either launch half-ready or hit the date regardless. Whether February is also a busy or quiet period for your customers is UNKNOWN.
- Early warning: training or tool milestones not complete by mid-January.
- Mitigation (PROPOSAL): set a readiness gate before launch (see below), with a pre-agreed option to start later or with fewer customers.

**F-7. Chat does not fix the original problem.** If the real problem is, say, response time, cost, or customer satisfaction, chat may not solve it. For example, slow answers may come from missing information or product bugs rather than from the channel. Because I do not know the reason for the move, I cannot rate this. It is the story that would justify the whole decision, so it is worth one honest minute.
- Early warning: the metric you wanted to improve does not move while chat volume grows.
- Mitigation (PROPOSAL): write down the problem chat is meant to solve and the evidence it will help. Then check that it appears in your success measures (F-5).

## Changes to the plan (PROPOSAL, yours to accept or reject)

These keep the decision and the February start. They only change how much of the switch is irreversible on day one.
1. **Staged launch.** Start with a subset of customers, hours or case types, and keep email open for the rest. This turns a possible one-way door into a reversible one. Whether the current plan already does this is UNKNOWN.
2. **Readiness gate.** Name 3 or 4 conditions to be met before go-live (staffing for peak hours, training done, tool-to-ticket handoff tested, baselines recorded). If one is not met, the start moves or narrows.
3. **Pre-agreed triggers.** Write rules like "if <observable condition> by <date> then <continue / change / stop>" before February. The thresholds are yours to choose, so I do not pick them. Examples of what to measure: abandoned chats (F-1), customers routing around the channel (F-2), agent attrition or absence (F-3).
4. **Retire email only on a condition**, not on a date. The condition is that your chosen success measures hold and fallback use has dropped.

## Questions that would re-rank the stories
1. What problem is chat meant to solve, and what evidence led to the decision? (F-7, F-5)
2. How many agents are there, what are the opening hours, and what is the hourly pattern of incoming email? (F-1)
3. Does email close in February, or stay as a fallback, and for whom? (F-2)
4. Is the chat tool connected to your ticketing and customer records, and has it been tested end to end? (F-4)
5. What is the exact start date, and how busy is that period for your customers? (F-6)

Default ASSUMPTION if you don't answer: the whole team switches on the start date, and email is closed to customers from that day. That would make F-1 and F-2 the main risks.

**Left out on request:** framing review, evidence register, options comparison (including the do-nothing option), scenario and EV analysis, a recommendation, a full action plan and review schedule. The decision remains yours.
