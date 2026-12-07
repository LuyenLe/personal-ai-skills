## Scope and interpretation

You want (1) a test approach for a race condition where two receptionists book the same slot, and (2) SQLite queries that find double bookings already in the data. This is DB mode with concurrency and defect-detection angles.

Dialect and schema: SQLite, with `appointments(appt_id PK, doctor_id, slot_start TEXT, patient_id, status, created_at TEXT)` as you gave it. I ran the detection queries below on a small synthetic SQLite 3.53 fixture that I built with deliberate duplicates. This was a computed check on made-up data, not on your database. I have not seen your data, your application code or your constraints.

## What I cannot state yet (UNKNOWN, with impact)

| ID | UNKNOWN | Impact |
|---|---|---|
| Q-01 | The rule that defines a "double booking". The table has no end time or duration. | The queries below use the narrowest rule: same doctor, same `slot_start`, both BOOKED. They cannot catch overlapping slots of different lengths. |
| Q-02 | Is the same patient allowed two BOOKED rows at one time with different doctors? | Query 4 lists these as candidates only. Whether it is a defect is the owner's call. |
| Q-03 | What should the second receptionist see when the slot is taken (error text, refresh, alternative slots)? | Expected result of the concurrency test for the losing request is `UNKNOWN (Q-03)`. |
| Q-04 | Is there an existing UNIQUE index or constraint, and does the app check availability before inserting? | Decides whether the race can occur at the database level. I have `UNKNOWN` evidence on this. |
| Q-05 | Format and time zone of `slot_start` and `created_at`. | Text comparison is only reliable if the format is uniform. Query 1 checks this. |
| Q-06 | Is a cancelled slot meant to be rebookable? | I assume yes (A-02 below). |

Assumptions (not facts):
- A-01: A doctor can hold at most one BOOKED appointment per `slot_start`. This is the usual meaning of "double booking", but you have not stated it as a rule. Depends on Q-01.
- A-02: A CANCELLED row does not occupy the slot, so a slot with one BOOKED row and any number of CANCELLED rows is valid. Depends on Q-06.
- A-03: `slot_start` is a uniform ISO-8601 text value such as `2026-01-05 09:00`, so equal text means the same instant. Depends on Q-05.

## Part 1: How to test the race

**Root-cause hypothesis (HYPOTHESIS, not verified).** The usual cause is a check-then-insert sequence: each request runs "is the slot free?", both see "yes", and both insert. A UNIQUE constraint or a lock would stop this. The app-side check alone does not. To verify it, check whether a unique index exists on the table (Q-04) and read the booking code path. I have not seen either.

**Technique choice and reason.** This is a money-and-data-integrity-style risk (a patient turns up and the slot is already taken), so use concurrency scenarios plus a final-state check, a negative case and a data-level constraint test. A pass count alone will not tell you much here.

**Test cases.** Each case depends on A-01 and A-02 unless noted.

| ID | Type | Scenario | Expected | Depends on |
|---|---|---|---|---|
| T-01 | Baseline | One receptionist books a free slot. | One BOOKED row for (doctor, slot). | A-01 |
| T-02 | Negative, sequential | Book a slot that is already BOOKED, with the second request after the first has committed. | The second is rejected. The message and behaviour are `UNKNOWN (Q-03)`. Exactly one BOOKED row remains and the second request left no partial row. | A-01, Q-03 |
| T-03 | Concurrency, core | Two sessions try to book the same (doctor, slot) at the same moment. Hold both after the "is it free?" step, then release together using a barrier or latch. Fix the interleaving: S1 check, S2 check, S1 insert and commit, S2 insert. | Final state: exactly one BOOKED row for that (doctor, slot). Losing request: `UNKNOWN (Q-03)`, but it must not report success. | A-01, Q-03, Q-04 |
| T-04 | Concurrency, repeated | Repeat T-03 many times (for example hundreds, with randomised small delays) using different patients each time. State the repetition count. One clean run proves little, and no failures in N runs is not proof of safety. | Zero (doctor, slot) pairs with more than one BOOKED row. | A-01 |
| T-05 | Concurrency, wider | N sessions (more than 2) book the same slot at once. | Exactly one BOOKED row. | A-01 |
| T-06 | Different slots | Two sessions book different slots for the same doctor, and the same slot for different doctors, at once. | Both succeed, which checks the control does not over-block. | A-01 |
| T-07 | Double submit | One receptionist double-clicks or retries the same request (same patient). | One row, or an idempotent response. The rule is `UNKNOWN`, so raise it as a question. | Q-03 |
| T-08 | Cancel and rebook | Book, cancel, then book the same slot (also concurrently with another booker). | Rebooking succeeds. Exactly one BOOKED row exists afterwards. Two CANCELLED rows, or a CANCELLED plus a BOOKED row, are valid. | A-02, Q-06 |
| T-09 | Cancel race | One session cancels the booking while another books the same slot. | Final state has at most one BOOKED row. The intended outcome is `UNKNOWN`. | A-01, Q-06 |
| T-10 | Failure and atomicity | Kill the session or force a failure mid-booking (after the check, before commit). | No partial or orphan rows, and the slot is not left stuck. | A-01 |
| T-11 | Data-level guard | On a disposable copy only, insert two BOOKED rows for the same (doctor, slot) directly in SQL, bypassing the app. | Rejected by the database if a constraint exists. If it is accepted, the only protection is application code, which is a reportable risk. | Q-04 |
| T-12 | Existing-data audit | Run the Part 2 queries on a test copy or replica of production-like data. | Zero violations, or a list of findings for triage. | A-01, A-02, A-03 |

Notes on running it:
- Run the concurrent tests against the real application path (UI or API), through two sessions or threads, in an authorised test environment. A single SQLite file serialises writes, so a plain two-connection script against the file is not a faithful reproduction of the app's race. Test through the app. Which isolation behaviour and locking mode apply is `UNKNOWN` until confirmed.
- Evidence to record per run: the number of repetitions, final-state query results and the application log lines.
- If a double booking appears, file it as a defect. Severity is my proposal (patient and clinic impact, likely High). Priority is the owner's decision. The cause stays a HYPOTHESIS until traced.

## Part 2: SQL to detect double bookings (SELECT-only)

Run these on a test copy or replica, not on a live database you must not touch. They are SQLite syntax (window functions need SQLite 3.25 or later; the partial index below needs 3.8.0 or later). Table and column names come from your message and are not otherwise verified.

**1. Data-quality precheck.** Run this first. These rows change how the other queries behave.
```sql
SELECT 'bad_status' AS chk, appt_id, status AS value FROM appointments
 WHERE status IS NULL OR status NOT IN ('BOOKED','CANCELLED')
UNION ALL
SELECT 'null_key', appt_id, NULL FROM appointments
 WHERE doctor_id IS NULL OR slot_start IS NULL
UNION ALL
SELECT 'odd_slot_format', appt_id, slot_start FROM appointments
 WHERE slot_start IS NOT NULL
   AND slot_start NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] [0-9][0-9]:[0-9][0-9]*'
ORDER BY 1, 2;
```
An empty result means no such rows, under the format assumption A-03. Rows with a NULL `doctor_id` or `slot_start` cannot be matched by the queries below, because `NULL = NULL` is not true. That is why they are listed here and not silently dropped. Lowercase `booked` or a `T` separator in the time are the kinds of values that make queries 2 and 3 miss duplicates, so a non-empty result here means the next queries may undercount. On my fixture this found `booked` in lowercase, two NULL slots and one `T` separator.

**2. Duplicate groups (summary).** One line per double-booked (doctor, slot).
```sql
SELECT doctor_id, slot_start, COUNT(*) AS n_booked,
       GROUP_CONCAT(appt_id) AS appt_ids,
       MIN(created_at) AS first_created, MAX(created_at) AS last_created
FROM appointments
WHERE status = 'BOOKED' AND doctor_id IS NOT NULL AND slot_start IS NOT NULL
GROUP BY doctor_id, slot_start
HAVING COUNT(*) > 1
ORDER BY doctor_id, slot_start;
```
Cancelled rows are excluded in `WHERE`, before grouping (A-02). A non-empty result is a finding, not a proof of cause. The gap between `first_created` and `last_created` is a clue only. A gap of seconds fits a simultaneous-booking race, while a large gap points more towards a logic or data-import problem. Both are HYPOTHESES.

**3. Offending rows (detail).** Every row that takes part in a duplicate.
```sql
SELECT a.appt_id, a.doctor_id, a.slot_start, a.patient_id, a.created_at
FROM appointments a
WHERE a.status = 'BOOKED'
  AND EXISTS (SELECT 1 FROM appointments b
              WHERE b.status = 'BOOKED'
                AND b.doctor_id = a.doctor_id
                AND b.slot_start = a.slot_start
                AND b.appt_id <> a.appt_id)
ORDER BY a.doctor_id, a.slot_start, a.created_at, a.appt_id;
```
I used `EXISTS` and not `IN` or `NOT IN`, which avoids the NULL trap. Joining the table to itself and then aggregating would inflate counts (join fan-out), so this query avoids that.

**4. Which booking is the "extra" one (candidates for a human decision).**
```sql
SELECT appt_id, doctor_id, slot_start, patient_id, created_at, rn FROM (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY doctor_id, slot_start
                               ORDER BY created_at, appt_id) AS rn
  FROM appointments
  WHERE status = 'BOOKED' AND doctor_id IS NOT NULL AND slot_start IS NOT NULL
) WHERE rn > 1
ORDER BY doctor_id, slot_start, rn;
```
This lists everything after the earliest row. It does not say which patient should keep the slot. That is a business decision, and `created_at` ties (as on my fixture's appt 1 and 2) are broken only by `appt_id`, which is arbitrary. Do not delete or update anything from this list without the owner's decision.

**5. Same patient, same time, different doctors (only if Q-02 makes it a rule).**
```sql
SELECT patient_id, slot_start, COUNT(*) AS n, GROUP_CONCAT(appt_id) AS appt_ids
FROM appointments
WHERE status = 'BOOKED' AND patient_id IS NOT NULL AND slot_start IS NOT NULL
GROUP BY patient_id, slot_start
HAVING COUNT(*) > 1;
```

**6. Normalised variant, if query 1 found format or case problems.** This is for diagnosis, because it finds duplicates that exact matching hides.
```sql
SELECT doctor_id, REPLACE(TRIM(slot_start), 'T', ' ') AS slot_norm,
       COUNT(*) AS n, GROUP_CONCAT(appt_id) AS appt_ids
FROM appointments
WHERE UPPER(TRIM(status)) = 'BOOKED' AND doctor_id IS NOT NULL AND slot_start IS NOT NULL
GROUP BY doctor_id, slot_norm
HAVING COUNT(*) > 1;
```

**What an empty result means.** An empty result from 2 or 3 means no exact duplicates under A-01 to A-03 and after the query 1 findings are dealt with. It does not prove no race can happen (the fault may simply not have occurred yet), and it cannot detect overlapping slots of different lengths (Q-01).

**Results on my synthetic fixture (computed, not your data).** Query 2 returned two groups (doctor 10 slot 09:00 with 2 rows, doctor 12 slot 10:00 with 3 rows). The cancelled duplicate and the same-slot-different-doctor rows were correctly not flagged. Query 6 additionally found two more groups hidden by the `T` separator and lowercase status. Query 5 found one same-patient pair.

## Part 3: Preventing it (a recommendation, not something I ran on your system)

A check in application code alone is not enough, because the race sits between the check and the insert. The database should enforce the rule:
```sql
-- DISPOSABLE COPY ONLY first. It FAILS if duplicates already exist, so resolve them first.
CREATE UNIQUE INDEX ux_appt_doctor_slot_booked
  ON appointments(doctor_id, slot_start) WHERE status = 'BOOKED';
```
- A partial unique index applies only to BOOKED rows, so cancelled rows and rebooking after a cancellation still work (A-02). I confirmed on the fixture that it rejects a second BOOKED row and that it cannot be created while duplicates exist.
- It depends on `slot_start` being stored in one uniform format (A-03). Otherwise `09:00` and `09:00:00` are different strings and slip past it.
- The application must then handle the constraint error and show a clear message (Q-03), or retry. Test that path with T-03 and T-04.
- Existing duplicates need a business decision (which booking stays, and how the other patients are told) before the index can be created. Do not run this on production without the owner's approval and a rollback plan.

## Open questions, in priority order
1. What is the exact definition of a double booking, and are slot lengths fixed (Q-01)? Default if unanswered: A-01.
2. Is there a UNIQUE constraint or lock today, and where does the availability check run (Q-04)? Default: assume none.
3. What should the losing receptionist see (Q-03)? Default: expected result stays `UNKNOWN`.
4. Is `slot_start` always one format and one time zone (Q-05)? Default: A-03.
5. Can the same patient hold two bookings at one time (Q-02), and should cancelled slots be rebookable (Q-06)?

Status of this deliverable: the 12 test cases are `ASSUMPTION-BASED` (depend on A-01 and A-02), not READY, and T-02, T-03 and T-09 are also partly blocked on Q-03. The queries are verified only on synthetic data. The decision on what counts as a defect, the severity and the fix priority stay with you.

TOOLS_RUN: none (skill scripts not needed; I ran an ad-hoc Python sqlite3 fixture script, fx.py, in the work folder, to verify the SQL on synthetic data)
