**Decision summary**
- Decision, as you stated it: move customer support from email to live chat, starting in February. `FACT (stated by owner, unverified)`. You own the decision. I treat it as made and do not reopen it; I give no recommendation on whether to go ahead.
- Evidence status: that sentence is all I have. I have no data on your ticket volumes, team, tooling, customers or the reason for the move. Every failure story below is a `HYPOTHESIS`. The ranking is an `INFERENCE` from how a real-time channel works. It is not a measured likelihood, and I have no base rate.
- Failure here means (`ASSUMPTION`, please confirm or correct): some months after go-live, the outcome you wanted from the move is missed badly enough that you reverse or substantially rework it. I do not know what outcome you wanted, so I cannot be more exact.
- What you must decide: which mitigations to adopt and who owns them, whether email stays open, and whether the February date can move (see "Levers").

**The question:** it is some months after go-live and the move is judged a failure. What happened?

**Failure stories, ranked (plausibility and impact are my qualitative judgement; re-rank them with what you know of your team)**

| ID | What happened (`HYPOTHESIS`) | Plausibility | Impact | Early-warning signal |
|---|---|---|---|---|
| PM-1 | Chat is live, so agents cannot batch work as they could with email. Staffing was sized to email habits, not to when customers arrive. Waits grow, customers abandon chats, and service feels worse than email did. | High | High | Time to first reply, abandoned chats, concurrent chats per agent, in the first days |
| PM-5 | Nobody fixed a success measure or captured an email baseline. After go-live, "is it working?" is settled by anecdote. Any bad stretch becomes a fight, or the plan is kept going because it was already announced. | High | High | No agreed measure by go-live; reviews quoting stories instead of numbers |
| PM-2 | The team is skilled at written, asynchronous replies. Chat needs different habits (several chats at once, short messages, tone in real time). Quality drops and agents burn out. | Medium-high | High | Quality-review scores, agent-reported load, absence or turnover |
| PM-3 | Some customers or cases do not fit chat: long investigations, attachments, written records, customers in other time zones or with accessibility needs. If email is closed, they have no good route and complain or go elsewhere. | Medium | Medium-high | Complaints about access, repeat contacts on the same issue, contacts arriving through other channels |
| PM-4 | Readiness slips. The tool is not integrated with your ticketing, transcripts are stored or shared without a clear rule, or testing and training are squeezed into the year-end period. The team goes live half-ready. | Medium | Medium-high | Readiness items slipping, integration tests failing, training not completed by go-live |
| PM-6 | Customers keep emailing while chat also opens. The team runs both channels, or chat's ease raises contact volume. Cost and workload rise instead of falling. | Medium | Medium | Share of contacts still arriving by email, contacts per customer, total workload |

Reasoning for the order: PM-1 and PM-5 are first because the first depends on staffing fitting a synchronous channel and the second on something you have not told me exists. Whether either is already handled is `UNKNOWN`. If you already have a measure and a staffing plan, move them down. PM-3 and PM-6 are in tension, and I name that below.

**A tension the plan has to resolve (not resolved silently)**
Keeping email open protects against PM-3 (customers with no route). It also feeds PM-6 (two channels running, no saving). Closing email does the reverse. Whether "from email to live chat" means email is switched off is `UNKNOWN`. Two coherent alternatives, both `PROPOSAL (owner to confirm)`:
- (a) Email stays as a secondary route with a review date, closed only if the review shows it is no longer needed.
- (b) Email closes, but an escalation route (a form, a callback, or a hand-off from chat to email) exists for cases chat cannot handle.
Which one gives way is yours to decide.

**Mitigations, all `PROPOSAL (owner to confirm)`.** Go-live is G. Today is 2026-12-08, so February is about 8 to 12 weeks away depending on the day. I do not know the exact start date, so I use offsets from G rather than calendar dates.
- PM-5, now: capture baselines from email using whatever you already measure (for example first reply time, time to resolution, satisfaction, contact volume, cost per contact). Choose the success measure and its thresholds yourself; I do not suggest figures. Without a baseline before G you cannot show that anything changed.
- PM-1: build the staffing plan from your own email arrival data (when contacts arrive by hour and day). Decide chat opening hours, what happens outside them, and what a customer sees when all agents are busy.
- PM-2: rehearse with simulated chats before G and set a chat-quality standard, so training is done before customers are on the line.
- PM-3 and PM-6: choose (a) or (b) above and write down who handles what chat cannot.
- PM-4: a readiness checklist with a named owner per item, a test of the full flow from chat to your ticketing, and a decision on how transcripts are stored and who can see them. Transcript handling can raise data-protection and records-retention questions, which belong to a qualified adviser, not to me. Ask: what must customers be told, how long may transcripts be kept, who may access them.

**Early-warning and review points, `PROPOSAL (owner to confirm)`; every threshold is "owner to set" (set it from your baseline, not from a generic figure)**
- First evidence, about G+1 week: PM-1 indicators (first reply time, abandoned chats, agent load). Continue if they are within your thresholds. Change (adjust staffing or hours) if they are not.
- Mid-point, about G+4 weeks: quality scores and complaints (PM-2, PM-3), and the share of contacts still arriving by email (PM-6). Change the email route or training if they drift from your thresholds.
- Decision point, about G+8 weeks: compare against the baseline from PM-5. Continue, change, or stop (return to email as the primary channel).
- Stop rule: a stop only works if reversal is possible. Whether you can return to email quickly is `UNKNOWN`. Until the first-evidence point has passed, keep the means to reopen email, so stopping stays cheap. The owner calls any stop.

**Levers that change the plan, not the decision**
A full cut-over in February is not the only way to start. A staged go-live (some hours or one customer segment first) or a later start are alternatives, and each lowers the cost of PM-1, PM-2 and PM-4. The cost of delay is `UNKNOWN`, because I do not know what is tied to February. Staying on email is the baseline, and I have not assessed it here.

**Questions that would change the ranking**
1. What outcome was the move meant to deliver (speed, cost, satisfaction, something else), and how do you measure it today?
2. Does email close, or stay open in some form?
3. Team size, support hours, and how contacts arrive across the day and week (your own data)?
4. Is the February date fixed, and has the chat tool been chosen and integrated?
5. Which customers or case types, if any, would struggle with chat?

**Not included, as you asked for the pre-mortem only:** problem statement and objectives; evidence register with source reliability; challenge of the decision itself (including the best rejected alternative and counter-evidence); options comparison with do-nothing and defer; scenario analysis; a full action plan with owners and dates; and formal review triggers. I can produce any of these. Answers to the five questions would let me tighten the ranking above.
