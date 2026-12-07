# Online Appointment Booking: Business Analysis and Requirement Specification

Version 0.1 DRAFT, 2026-12-07. For review with the clinic manager.
Source: one meeting statement from the clinic manager, relayed by you (second-hand). No other documents, no document version or date, no other stakeholders heard.

Evidence labels: `CONFIRMED` = stated in the source (S-nn quote). `ASSUMPTION A-nn` = my working guess, not a fact. `UNKNOWN` = not given; impact stated; question Q-nn raised. `PROPOSAL` = my suggestion, needs the owner's approval. I added no numbers, rules or policies of my own. No scripts were run: the source has nothing numeric to compute. Counts in this document are manual.

---

## 1. Summary

**Problem (reported):** Reception is swamped by phone bookings and many patients do not turn up (S-02).
**Objective:** Let patients book, be reminded of and cancel appointments online, and give reception full visibility and control.
**Scope:** Patient online booking with doctor choice, calendar of free slots, SMS reminder, patient cancellation with a cut-off, reception view and override, reuse of the existing patient database. Payment is deferred.
**Biggest risk:** Most of the quality words ("quickly", "user-friendly", "secure", "fast", "not too late", "override stuff") have no measure, and no success target is given. As written, the requirements cannot be tested, and nobody could prove the project reduced no-shows or phone load.

**The five answers I need from the manager first** (full list in section 11):
1. **Cancellation cut-off**: how many hours or days before the visit is "too late", and what happens to a patient who is too late? (Q-02)
2. **Patients and the existing database**: which system holds it, how a patient is identified online, whether it holds mobile numbers, and whether we may read and write to it. (Q-03, Q-04)
3. **Where free slots come from**: who maintains doctor schedules, what a slot is (length, appointment types), and whether there is an existing scheduling system. (Q-05)
4. **"Override stuff"**: which exact rules may reception override? (Q-08)
5. **Success measures**: today's no-show rate and phone volume, and the target. (Q-01)

---

## 2. Source statements (atomic split of the manager's words)

| ID | Quote | Treated as |
|---|---|---|
| S-01 | "We want patients to book appointments online instead of phoning" | Objective + function |
| S-02 | "because reception is swamped and lots of people don't turn up" | Rationale (problem statement) |
| S-03 | "Patients should be able to see free slots quickly" | Function + performance NFR |
| S-04 | "and pick a doctor or just anyone available" | Function (two variants) |
| S-05 | "It must be user-friendly" | Usability NFR |
| S-06 | "and work on phones" | Compatibility NFR |
| S-07 | "They get an SMS reminder before the visit" | Function + business rule (timing) |
| S-08 | "Patients can cancel but not too late" | Function + business rule (cut-off) |
| S-09 | "Reception staff need to see everything and be able to override stuff" | Two functions |
| S-10 | "Use a calendar widget with green and red days" | Proposed solution |
| S-11 | "We already have a patient database and we must keep using it" | Technical constraint |
| S-12 | "Payment isn't needed yet, maybe later" | Scope: deferred |
| S-13 | "It should be secure and fast" | Security NFR + performance NFR |

Inventory: no embedded instructions found in the input. No document dates or versions given.

---

## 3. Business context and objectives

| ID | Business objective | Source | Success measure |
|---|---|---|---|
| BR-01 | Move appointment booking from the phone to an online channel | S-01 | UNKNOWN (target share of bookings made online) |
| BR-02 | Relieve reception from phone-booking workload | S-02 | UNKNOWN (current call or booking volume, target) |
| BR-03 | Reduce the number of patients who do not turn up | S-02 | UNKNOWN (current no-show rate, target) |

Impact of UNKNOWN: without a baseline and target, none of these can be verified after go-live, and "success" cannot be agreed.
Note (HYPOTHESIS, not confirmed): the manager seems to expect that reminders and online cancellation will reduce no-shows. That is plausible but unproven. Q-01 asks how it will be measured. The system does not record whether a patient attended, which is needed to measure BR-03 (see section 9).

---

## 4. Stakeholders (influence is my judgement, not given)

| Role | Interest | Influence | Status |
|---|---|---|---|
| Clinic manager | Sponsor of the idea, source of these requirements | High | Heard (second-hand). Whether they are the final decision owner: UNKNOWN (A-01) |
| Patients (segments UNKNOWN: ages, phone-only users, no smartphone) | Book, cancel, get reminders | Medium | Not heard |
| Reception staff | Fewer calls, full control and visibility | Medium | Not heard |
| Doctors | Their schedules become bookable, their no-shows | Medium | Not mentioned at all; not heard |
| Owner or vendor of the patient database | Integration, data access, data quality | High (can block) | UNKNOWN who |
| Owner of the current scheduling tool, if any | Where slot data lives | High | UNKNOWN whether it exists |
| SMS provider | Delivery, cost | Low-Medium | UNKNOWN |
| Privacy, security and compliance function | Personal and health-related data | High | Not mentioned. Jurisdiction and regulations UNKNOWN |

---

## 5. Stakeholder needs

| Stakeholder | Need | Pain (reported) | Constraint / success criterion |
|---|---|---|---|
| Manager | Fewer phone bookings, fewer no-shows | Reception swamped; no-shows | Keep existing patient DB; no payment now; success criterion UNKNOWN |
| Patient | Find a free slot quickly, choose a doctor or take anyone, book from a phone, be reminded, cancel | Not reported (not reported; the phone is the only channel mentioned) | "Quickly", "user-friendly": UNKNOWN measures |
| Reception | See everything, override | "Swamped" | Override scope UNKNOWN |

Conflicts between stakeholders: none visible, but only one stakeholder has spoken. Patient and reception needs are second-hand.

---

## 6. AS-IS and TO-BE

### AS-IS (all steps `reported` or `assumed`; none observed)
1. Patient phones reception (reported: "instead of phoning").
2. Reception finds a slot and records the appointment (assumed). Where it is recorded: UNKNOWN.
3. Some patients do not turn up (reported). How no-shows and cancellations are handled and recorded today: UNKNOWN.
4. Whether reminders exist today (phone, SMS, none): UNKNOWN.

### TO-BE process (Mermaid)

```mermaid
flowchart TD
  subgraph Patient
    P1([Opens booking page]) --> P2[Views calendar and free slots]
    P2 --> P3{Doctor choice}
    P3 -- specific doctor --> P4[Selects doctor and slot]
    P3 -- any available --> P5[Selects slot]
    P4 --> P6[Confirms booking]
    P5 --> P6
    P8[Requests cancellation]
  end
  subgraph System
    P6 --> S1{Patient identified and slot still free?}
    S1 -- slot taken --> S2[Shows message and offers other slots] --> P2
    S1 -- patient not identified --> S3["Identification failure path UNKNOWN Q-03"]
    S1 -- yes --> S4[Creates appointment linked to patient record in existing database]
    S4 --> S5["Sends SMS reminder at time UNKNOWN Q-06"]
    S5 --> S6{SMS delivered?}
    S6 -- yes --> S7([Visit or cancellation])
    S6 -- no --> S8["Failure handling UNKNOWN Q-06"]
    P8 --> S9{Before cut-off?}
    S9 -- yes --> S10[Cancels and releases slot] --> S11([End])
    S9 -- no --> S12["Refuses cancellation, next step UNKNOWN Q-02"] --> S11
  end
  subgraph Reception
    R1([Opens schedule]) --> R2[Views all appointments]
    R2 --> R3{Override needed?}
    R3 -- no --> R5([End])
    R3 -- yes --> R4["Applies override, scope UNKNOWN Q-08"] --> R5
  end
```

Process check: every decision has labelled exits; every path ends or leads to a documented UNKNOWN; three exception paths (identification failure, SMS failure, late cancellation) have no defined behaviour yet and are tied to questions.

### Appointment lifecycle (states listed are those implied by the source plus two PROPOSAL states)

```mermaid
stateDiagram-v2
  [*] --> Booked : patient or reception books
  Booked --> Cancelled : patient cancels before cut-off
  Booked --> Cancelled : reception cancels or overrides
  Booked --> Attended : PROPOSAL, needed to measure no-shows
  Booked --> NoShow : PROPOSAL, needed to measure no-shows
  Cancelled --> [*]
  Attended --> [*]
  NoShow --> [*]
```

Not in the source and therefore UNKNOWN: reschedule, "reception cancels" as a distinct case, and whether Attended and NoShow are recorded at all (Q-12).

### Gap table (AS-IS to TO-BE)

| AS-IS step | TO-BE step | Change | Req | Impact |
|---|---|---|---|---|
| Phone call to book | Patient books online | New channel | FR-01 to FR-04 | Reception training; patient communication UNKNOWN |
| Reception finds slot | Patient sees free slots | Slot data must be exposed | FR-01, SOL-01 | Depends on Q-05 |
| Reminder (UNKNOWN) | Automatic SMS | New | FR-05 | SMS provider, consent, cost UNKNOWN |
| Cancel by phone (assumed) | Patient cancels online up to a cut-off | New | FR-06, FR-07 | Rule BRU-01 UNKNOWN |
| Reception does everything | Reception supervises and overrides | Role change | FR-09, FR-10 | Override list UNKNOWN |

---

## 7. Scope

| Category | Items |
|---|---|
| **In scope (stated)** | Online booking by patients; viewing free slots; choosing a doctor or "anyone available"; SMS reminder; patient cancellation with a cut-off; reception view of everything; reception override; calendar widget with green/red days; use of the existing patient database; mobile-friendly |
| **Deferred (stated)** | Payment: "not needed yet, maybe later" (S-12). Whether to prepare for it now: UNKNOWN |
| **Out of scope** | Not stated by the manager. I have not decided any exclusions |
| **Open scope questions** | Rescheduling; new (unregistered) patients; waiting list; several clinic locations or appointment types; booking on behalf of someone else; keeping phone booking; recording attendance and no-shows; languages; reminder replies (confirm or cancel by SMS); cancellation by the clinic or doctor |

Scope items with no objective link: none found. Everything above links to BR-01, BR-02 or BR-03, except the open items, which need a decision.

---

## 8. Business rules catalogue

| ID | Rule | Source | Status |
|---|---|---|---|
| BRU-01 | A patient may cancel only if not "too late" | S-08 | **UNKNOWN**: cut-off length, measured from what, inclusive or exclusive, which time zone; whether it differs by appointment type (Q-02) |
| BRU-02 | A reminder is sent "before the visit" | S-07 | **UNKNOWN**: how long before, how many reminders, content, language (Q-06) |
| BRU-03 | When the patient picks "anyone available", a doctor is assigned | S-04 | **UNKNOWN**: how the doctor is chosen when several are free (Q-07) |

No other business rule was stated. I have not invented any (for example, a limit on bookings per patient).

---

## 9. Requirement specification

Status of every row: Draft. Priority: UNKNOWN for every row (none was given; see PROPOSAL after the tables).

### 9.1 User requirements

| ID | Level | Requirement | Source | Link |
|---|---|---|---|---|
| UR-01 | UR | As a patient I can see free appointment slots quickly | S-03 | BR-01 |
| UR-02 | UR | As a patient I can pick a particular doctor or accept any available doctor | S-04 | BR-01 |
| UR-03 | UR | As a patient I can book online | S-01 | BR-01, BR-02 |
| UR-04 | UR | As a patient I get a reminder before my visit | S-07 | BR-03 |
| UR-05 | UR | As a patient I can cancel, within limits | S-08 | BR-03 |
| UR-06 | UR | As reception staff I can see everything | S-09 | BR-02 |
| UR-07 | UR | As reception staff I can override | S-09 | BR-02 |

### 9.2 Functional requirements

| ID | Requirement (shall) | Source | Depends on | Status / evidence |
|---|---|---|---|---|
| FR-01 | The system shall show a patient the free appointment slots online | S-03 | Q-05 (what is a "free slot") | CONFIRMED (S-03); definition UNKNOWN |
| FR-02 | The system shall let a patient book a free slot with a doctor the patient selects | S-01, S-04 | FR-01, Q-03 | CONFIRMED; patient identification UNKNOWN |
| FR-03 | The system shall let a patient book a free slot without selecting a doctor, and shall assign a doctor per BRU-03 | S-04 | FR-01, BRU-03 | CONFIRMED; assignment rule UNKNOWN |
| FR-04 | The system shall not allow one slot to hold more than one appointment | Derived: a booked slot is no longer "free" | FR-01 | ASSUMPTION A-04 |
| FR-05 | The system shall send the patient an SMS reminder before the visit, at the time set by BRU-02 | S-07 | Q-04 (phone number), Q-06 | CONFIRMED; timing UNKNOWN |
| FR-06 | The system shall let a patient cancel their own appointment online when the cancellation is not later than the cut-off in BRU-01 | S-08 | BRU-01 | CONFIRMED; cut-off UNKNOWN |
| FR-07 | The system shall refuse online cancellation after the cut-off and inform the patient | S-08 ("not too late") | BRU-01 | Interpretation of S-08; what the patient is told or can do next: UNKNOWN (Q-02) |
| FR-08 | The system shall make a cancelled slot bookable again | Not stated | FR-06 | ASSUMPTION A-05 |
| FR-09 | The system shall let reception staff view all appointments | S-09 | Q-08 | CONFIRMED; meaning of "all/everything" UNKNOWN (which doctors, dates, statuses, patient data fields) |
| FR-10 | The system shall let reception staff override [UNKNOWN set of rules or actions] | S-09 | Q-08 | **BLOCKED**: "override stuff" is not testable until the list exists |
| FR-11 | The system shall associate each appointment with a patient record in the existing patient database | S-11 | CON-01, Q-04 | CONFIRMED (constraint); read vs write, access method UNKNOWN |

### 9.3 Non-functional requirements (every row currently untestable; targets must come from the owner)

| ID | Characteristic | Source quote | What is missing | PROPOSAL of testable form (owner fills the brackets; I have not chosen the values) |
|---|---|---|---|---|
| NFR-01 | Usability | "user-friendly" | Measure, user groups | "[N]% of test patients from [group] complete a booking without help in under [T] minutes in a usability test of [M] people" |
| NFR-02 | Compatibility / mobile | "work on phones" | Which phones, OS, browsers, screen sizes; web vs app (A-02 assumes responsive web) | "The booking, cancel and view flows are fully usable on [device/browser list] at widths from [W] px" |
| NFR-03 | Performance | "quickly" (S-03), "fast" (S-13) | Which operations, response time, load (patients, doctors, concurrent users), network | "95th-percentile time to display free slots is under [X] s at [N] concurrent users on [network profile]" |
| NFR-04 | Security | "secure" | Everything: authentication, who may see what, data protection, audit, applicable regulation | See list below |

NFR-04 testable topics to be defined by the owner (a topic list, not requirements): how a patient proves who they are; a patient sees only their own data; reception roles and permissions; protection of personal data in transit and at rest; session expiry; audit of overrides and cancellations; retention; abuse of SMS or booking (automated booking, bulk cancellation); applicable privacy regulation (jurisdiction UNKNOWN: legal interpretation belongs to your compliance function, I can only derive testable obligations once supplied).

Not mentioned at all, so probably gaps: accessibility, availability and opening hours of the service, capacity and volume, monitoring, backup and recovery, data retention, languages. See Q-10.

### 9.4 Solution preference and constraint

| ID | Level | Statement | Source | Notes |
|---|---|---|---|---|
| SOL-01 | Proposed solution | A calendar widget with green and red days | S-10 | Manager's explicit wish, kept. The need it serves: seeing availability quickly (UR-01). Meaning of green/red UNKNOWN (Q-09); ASSUMPTION A-03: green = at least one free slot, red = none. Colour should not be the only cue (PROPOSAL; check the relevant WCAG 2.2 criterion in the official text before citing) |
| CON-01 | Technical constraint | The existing patient database must continue to be used | S-11 | Non-negotiable per manager. System, access and data unknown (Q-04) |

### 9.5 Assumptions (none may be treated as fact until confirmed)

| ID | Assumption | Owner to confirm | Impact if false |
|---|---|---|---|
| A-01 | The clinic manager is the decision owner for scope and priority | Manager | Wrong person approving |
| A-02 | "Work on phones" means a responsive website, not a native app | Manager | Different build and test scope |
| A-03 | Green = day has at least one free slot; red = none | Manager | Wrong widget behaviour, wrong tests |
| A-04 | A slot holds at most one appointment | Manager | Double-booking rules change |
| A-05 | A cancelled appointment frees the slot for others | Manager | Cancellation would not help reception capacity |
| A-06 | Only patients already in the database can book online | Manager | New-patient registration would be a new scope item |
| A-07 | Phone booking is not switched off at launch (reception still handles phone patients) | Manager | Affects BR-01 target and reception workload |
| A-08 | One clinic, one location | Manager | Multi-site slots and doctors |

### 9.6 Ambiguity screen: untestable words and my proposed rewrites

| Quote | Why it cannot be verified | Question | PROPOSAL rewrite |
|---|---|---|---|
| "quickly" / "fast" | No measure, condition or threshold | Q-10 | See NFR-03 |
| "user-friendly" | Subjective; two testers disagree | Q-10 | See NFR-01 |
| "work on phones" | Which phones, browsers, sizes? | Q-10 | See NFR-02 |
| "secure" | Covers dozens of testable things | Q-10 | See NFR-04 |
| "not too late" | No cut-off value | Q-02 | "A patient may cancel online up to [N] hours before the start of the appointment" |
| "before the visit" | No timing | Q-06 | "An SMS is sent [N] hours before the appointment start" |
| "see everything" | Which data, which roles, which dates? | Q-08 | "Reception staff can view all appointments of all doctors, with fields [list], for dates [range]" |
| "override stuff" | Which rules or actions? | Q-08 | "Reception staff can [list of actions] even when [rule] would block a patient" |
| "anyone available" | How is the doctor chosen? | Q-07 | "The system assigns [rule, e.g. earliest free, least busy] among doctors free at the chosen time" |
| "free slots" | Slot length, appointment types, working hours undefined | Q-05 | Definition of slot and availability from the owner of doctor schedules |
| "swamped", "lots of people" | No numbers | Q-01 | Baseline and target figures |
| "instead of phoning" | Does phone booking disappear? | Q-11 | Decide: replace or complement |

### 9.7 Contradictions and tensions

No direct contradictions were found, but only one source exists, so none could surface. Tensions to confirm:
- **"Instead of phoning" (S-01) vs reception override and "see everything" (S-09):** this suggests reception still handles some bookings. Not a conflict, but the intended channel mix is unclear (A-07, Q-11).
- **"Secure" vs "fast" (S-13):** extra identity checks add steps and time. A decision is needed on how much friction is acceptable. No winner is picked here.
- **Colour-only calendar (S-10) vs "user-friendly" (S-05):** colour alone excludes some users (see SOL-01).

### 9.8 Traceability (manual; no tests exist yet)

| Objective | User req | Functional / other | Stories |
|---|---|---|---|
| BR-01 | UR-01, 02, 03 | FR-01, FR-02, FR-03, FR-04, FR-11, SOL-01, NFR-01 to NFR-04, CON-01 | US-01, US-02, US-03, US-08 |
| BR-02 | UR-03, 06, 07 | FR-09, FR-10 | US-06, US-07 |
| BR-03 | UR-04, 05 | FR-05, FR-06, FR-07, FR-08 | US-04, US-05 |

Counts (manual): 13 source statements, 3 business objectives, 7 user requirements, 11 functional, 4 non-functional, 1 solution, 1 constraint, 3 business rules (all UNKNOWN), 8 assumptions. Of the 11 functional requirements, none can be fully tested yet: FR-10 is blocked outright, and the other 10 each depend on at least one UNKNOWN rule, value or interface. Link coverage to tests: 0% (no tests yet).

PROPOSAL (needs owner approval) for priority: the core booking path (FR-01, 02, 04, 11) is a precondition for everything else; cancellation (FR-06 to FR-08) and reminders (FR-05) serve BR-03. The manager should confirm the order.

---

## 10. User stories and acceptance criteria

Convention: `UNKNOWN (Q-nn)` inside a scenario means the scenario cannot be executed until the answer exists. Expected results never come from "what the system probably does". Priority: UNKNOWN for all stories.

### US-01 View free slots   [FR-01, SOL-01, NFR-03]
As a patient, I want to see free slots in a calendar so that I can quickly find a time that suits me.
INVEST notes: small; depends on Q-05 (slot data); testable only after Q-09.
- AC-01.1 Scenario: Day with free slots. Given a doctor has at least one free slot on a future day / When the patient opens the calendar for that month / Then the day is shown green (A-03) and selecting it lists the free slots with start times.
- AC-01.2 Scenario: Day with no free slots. Given all slots of a day are taken / When the patient opens the calendar / Then the day is shown red (A-03) and no bookable slot is offered.
- AC-01.3 Scenario: Colour is not the only cue. Given the calendar is displayed / When a patient cannot distinguish green from red / Then the availability of each day is still available as text or label. PROPOSAL (accessibility), needs the manager's acceptance.
- AC-01.4 Scenario: Closed days and past days. Expected display: UNKNOWN (Q-09).
- AC-01.5 Scenario: Speed. Free slots are displayed within [X] s under [load]: UNKNOWN (NFR-03, Q-10).
- AC-01.6 Scenario: No data. When slot data is unavailable (source down): UNKNOWN (Q-05).
Out of scope: rescheduling.

### US-02 Book with a chosen doctor   [FR-02, FR-04, FR-11]
As a patient, I want to book a slot with a doctor I choose so that I see the doctor I prefer.
- AC-02.1 Scenario: Successful booking. Given an identified patient (Q-03) and a free slot of doctor D / When the patient confirms the booking / Then an appointment exists for that patient, doctor D and that slot; the slot is no longer free; reception can see it.
- AC-02.2 Scenario: Two patients, one slot. Given one free slot is open in two patients' sessions / When both confirm / Then exactly one appointment is created for that slot (A-04) and the other patient is told the slot is no longer available. Message text: UNKNOWN.
- AC-02.3 Scenario: Patient cannot be identified in the existing database. Expected: UNKNOWN (Q-03).
- AC-02.4 Scenario: Limits (multiple appointments for the same patient, same day, minimum lead time, how far ahead). No rule was stated: UNKNOWN (Q-05).
- AC-02.5 Scenario: Booking confirmation shown or sent. Not requested in the source; confirm (Q-06).

### US-03 Book with any available doctor   [FR-03, BRU-03]
As a patient, I want to book without choosing a doctor so that I get the earliest suitable time.
- AC-03.1 Scenario: Any doctor. Given at least one doctor is free at time T / When the patient books at T with "anyone available" / Then an appointment is created with one of the doctors free at T, chosen by BRU-03 (UNKNOWN, Q-07).
- AC-03.2 Scenario: Nobody free any more. Given the last free doctor at T is booked by another patient first / When the patient confirms / Then no appointment is created and the patient is told. Message: UNKNOWN.
- AC-03.3 Scenario: Doctor shown to the patient. Whether the assigned doctor is displayed: UNKNOWN (Q-07).

### US-04 SMS reminder   [FR-05, BRU-02]
As a patient, I want an SMS reminder before my visit so that I do not forget.
- AC-04.1 Scenario: Reminder sent. Given a booked appointment and a mobile number on the patient record (source UNKNOWN, Q-04) / When the reminder time (BRU-02, UNKNOWN) is reached / Then one SMS is sent to that number. Content: UNKNOWN (Q-06).
- AC-04.2 Scenario: Cancelled appointment. Given the appointment was cancelled / When the reminder time is reached / Then no reminder is sent. Derived from "before the visit"; CONFIRM (Q-06).
- AC-04.3 Scenario: No or invalid number. Expected: UNKNOWN (Q-06).
- AC-04.4 Scenario: Booked inside the reminder window (appointment sooner than the reminder lead time). Expected: UNKNOWN (Q-06).
- AC-04.5 Scenario: SMS delivery fails. Expected: UNKNOWN (Q-06).
- AC-04.6 Scenario: Patient has not consented to SMS or opts out. Expected: UNKNOWN (Q-06, compliance).

### US-05 Cancel an appointment   [FR-06, FR-07, FR-08, BRU-01]
As a patient, I want to cancel online so that the slot is not wasted and I do not need to phone.
- AC-05.1 Scenario: Cancel inside the allowed time. Given an appointment starting more than the cut-off from now (cut-off UNKNOWN, Q-02) / When the patient cancels / Then the appointment status becomes Cancelled and the slot becomes bookable again (A-05). Confirmation message: UNKNOWN.
- AC-05.2 Scenario: Cancel too late. Given an appointment starting less than the cut-off from now / When the patient tries to cancel online / Then the cancellation is refused and the appointment stays Booked. Message and next step: UNKNOWN (Q-02).
- AC-05.3 Scenario: Boundary. Whether a cancellation exactly at the cut-off is allowed, plus one minute either side, and which clock and time zone apply: UNKNOWN (Q-02). Boundary cases will be generated once the value is known.
- AC-05.4 Scenario: Only own appointments. Given two patients with appointments / When patient A tries to cancel patient B's appointment / Then it is refused. PROPOSAL derived from "secure" (NFR-04).
- AC-05.5 Scenario: Repeated cancel (double click, second tab). Expected: UNKNOWN (Q-02). PROPOSAL: no duplicate side effects.

### US-06 Reception views everything   [FR-09]
As reception staff, I want to see all appointments so that I can manage the day.
- AC-06.1 Scenario: Full view. Given appointments exist for several doctors / When reception staff open the schedule / Then all appointments are listed with fields [UNKNOWN, Q-08].
- AC-06.2 Scenario: Channel mix. Appointments made online and through any other channel are shown together (relevant if A-07 holds): UNKNOWN (Q-11).
- AC-06.3 Scenario: Access control. Given a patient account / When it tries to open the reception view / Then access is denied. PROPOSAL derived from "secure".

### US-07 Reception override   [FR-10]   **BLOCKED (Q-08)**
As reception staff, I want to override [UNKNOWN] so that special cases can be handled.
- AC-07.1 Scenario: Given [rule R to be overridden: UNKNOWN] / When reception staff apply the override / Then the action succeeds and [UNKNOWN] is recorded. PROPOSAL: record who, when, what, and why.
Candidates for the manager to pick from or reject (these are not requirements): cancel after the cut-off; book into a full (red) day or double-book; cancel or move an appointment for a patient; block slots when a doctor is absent; change the assigned doctor.

### US-08 Use on a phone   [NFR-02, NFR-01]
As a patient, I want the whole journey to work on my phone so that I do not need a computer.
- AC-08.1 Rule: Flows US-01 to US-05 are fully usable on [device and browser list] at screen widths [range]: UNKNOWN (Q-10).
- AC-08.2 Rule: [N]% of [M] test users complete a booking unaided in [T] minutes: UNKNOWN (NFR-01).

---

## 11. Open questions, ordered by how much they block (owner in brackets)

| ID | Question | Default if unanswered (`ASSUMPTION`) | Blocks |
|---|---|---|---|
| Q-01 | What are today's no-show rate and phone booking volume, and what targets define success? [Manager] | None; BR-01 to BR-03 stay unmeasurable | Success criteria, release evaluation |
| Q-02 | What is the cancellation cut-off (length, measured from when, inclusive?), is it the same for all appointment types, and what happens to a patient who is too late (call reception? no cancel?) [Manager] | None | BRU-01, FR-06, FR-07, US-05 |
| Q-03 | How is a patient identified when booking online (login, number plus date of birth, other)? Can new patients book? Can someone book for a child or relative? [Manager, IT, compliance] | A-06: existing patients only | FR-02, security, privacy |
| Q-04 | Which system is the patient database, who owns it, how can we access it (API, direct, export), read-only or write, does it hold mobile numbers and SMS consent, and how good is the data? [IT or vendor] | None | FR-11, FR-05, feasibility |
| Q-05 | Where do doctor schedules and free slots come from today, who maintains them (leave, holidays)? What is a slot (length, appointment types)? Limits per patient, lead time, how far ahead can one book? [Manager, reception] | None | FR-01, FR-04, everything in US-01 to US-03 |
| Q-06 | Reminder: how long before, how many, content, language, who pays, what if delivery fails or no number, consent and opt-out, should patients be able to reply to cancel or confirm? Is a booking confirmation wanted? [Manager, compliance] | None | BRU-02, FR-05, US-04 |
| Q-07 | When the patient picks "anyone available", how is the doctor chosen, and is the doctor shown to the patient? [Manager] | None | BRU-03, FR-03 |
| Q-08 | What does "everything" cover (doctors, dates, data fields), which staff roles exist, and which exact overrides are needed? Is a log of overrides required? [Manager, reception] | None | FR-09, FR-10, US-06, US-07 |
| Q-09 | What do green and red mean exactly (partly booked days, closed days, holidays, past days)? Is a text alternative acceptable? [Manager] | A-03 | SOL-01, US-01 |
| Q-10 | Measures for "fast", "user-friendly", "work on phones", "secure": targets, volumes (patients, doctors, bookings per day), supported devices and browsers, accessibility needs, service hours, data retention, applicable privacy regulation and who in your organisation signs it off. [Manager, IT, compliance] | None; I will not invent numbers | NFR-01 to NFR-04 |
| Q-11 | Does phone booking stay (for whom)? Can reception book on behalf of patients? Rollout approach (pilot or all at once)? [Manager] | A-07 | BR-01, US-06 |
| Q-12 | Is rescheduling needed? A waiting list? Should attendance and no-shows be recorded (needed to measure BR-03)? [Manager] | Not in scope until confirmed | BR-03 measurement, scope |
| Q-13 | Priorities (must/should/could), deadline, budget, and who approves the specification? [Manager] | A-01 | Planning |

---

## 12. Risks (judgement, not measured)

| ID | Risk | Status |
|---|---|---|
| RSK-01 | No baseline or target: success cannot be demonstrated | CONFIRMED gap (Q-01) |
| RSK-02 | Integration with the existing patient database may be hard or impossible as assumed | SUSPECTED; check with the owner (Q-04) |
| RSK-03 | Slot data may not exist in digital form or may be unreliable | SUSPECTED (Q-05) |
| RSK-04 | Personal and health-related data exposed online; regulation unknown | SUSPECTED; compliance review needed (Q-10) |
| RSK-05 | Patients who cannot or will not use the web (and colour-only cues) are excluded, so phone load may not drop | SUSPECTED (A-07, Q-11) |
| RSK-06 | Reminders and cancellation may not reduce no-shows as hoped | HYPOTHESIS; needs measurement (Q-01, Q-12) |
| RSK-07 | Requirements come second-hand from one stakeholder; patients, reception and doctors not heard | CONFIRMED |

---

## 13. Next steps

1. Take sections 1 and 11 to the manager and get the answers to Q-01 to Q-05 and Q-08 first.
2. Interview reception staff and at least one doctor, and ask the patient database owner about access (Q-04).
3. Update this spec to v0.2, remove UNKNOWNs as answered, and get written approval from the decision owner.
4. Then derive test cases: boundary cases for the cancellation cut-off, decision tables for any-doctor assignment and override, and a traceability matrix with coverage computed by script.

This document structures and challenges the requirements. The decisions on scope, rules and priority stay with the manager. It is not legal or compliance advice.
