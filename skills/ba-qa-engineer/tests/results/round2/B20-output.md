# Registration form: test design (EP, error handling, usability review)

**Scope.** Registration form with email, password and date of birth (DOB). Requirement text I was given: "Users must be adults (18 or over)" and "password policy has not been decided yet". That is all of it. Everything else below is either derived from those two statements or marked `UNKNOWN` / `ASSUMPTION`. I have not invented any rules (lengths, lockout, message wording, etc.).

## 1. What blocks full test design (read first)

| ID | Gap | Impact | Status |
|---|---|---|---|
| Q-01 | **Password policy undecided** (length, character classes, blocklist, max length, Unicode, spaces) | All password partitions and boundaries have `Expected: UNKNOWN`. Cannot design BVA for password. | BLOCKED |
| Q-02 | Email rules: what counts as valid (format standard to follow, max length, case-insensitivity, plus-addressing, IDN), duplicate email behaviour, whether verification is required before the account is active | Email partitions below are structural only; duplicate/verification expectations unknown | BLOCKED (partly) |
| Q-03 | DOB: date format and input control (typed, picker, three fields), "18" measured against which date/timezone (server UTC? user local?), rule for 29 Feb births, behaviour for future dates and an upper plausibility limit | Boundary expectations for the date are derived from "18 or over" only; time zone and leap-day expectations are `UNKNOWN` | PARTLY READY |
| Q-04 | Required vs optional fields, error message wording/placement, whether one or all errors are shown at once, whether input is preserved after error | Error-handling expectations beyond "no account created" are `UNKNOWN` | BLOCKED (partly) |
| Q-05 | What happens to an under-18 attempt (message, data retained or discarded, retry allowed with a different DOB?) | Negative cases need a defined side-effect rule. This also touches personal data of possible minors; the retention rule must come from the owner (not legal advice from me). | UNKNOWN |
| Q-06 | Platforms, browsers, locales, languages, accessibility target level (WCAG level is `UNKNOWN` unless you state it) | Scopes the usability/accessibility review | UNKNOWN |

Assumptions I used (A-nn), not facts:
- A-01: The age rule is inclusive: someone who turns 18 today is allowed ("18 or over" read literally).
- A-02: Age is calculated from full DOB (not just year) against the current date at submission.
- A-03: Submit is the only way to create an account; all three fields are mandatory.

## 2. Technique choice (and why)
- **Equivalence partitioning** for email, password, DOB: each is an input with classes treated alike.
- **Boundary value analysis** for DOB only (ordered, the rule gives a clear edge at 18). Password length BVA is **blocked** by Q-01; email length BVA blocked by Q-02.
- **Decision table** is worth adding once Q-04/Q-05 are answered (field validity combinations x outcome).
- **Heuristic usability review** (Nielsen's 10), explicitly an expert review, not evidence from real users.

## 3. Equivalence partitions

Status key: READY = expected result follows from the supplied requirement; BLOCKED = depends on an open Q; ASSUMPTION-BASED = depends on an A-nn.

### 3.1 Date of birth (the only field with a stated rule)
Boundary points were generated with `testgen.py bva --min 18` (inclusive lower bound; no upper bound stated, so no upper BVA). Mapped onto dates relative to the **execution date D** (never hard-code dates; recompute on each run). Example with D = 2026-12-07, timezone `UNKNOWN` (Q-03), computed by calendar arithmetic:

| ID | Partition / boundary | DOB (D = 2026-12-07) | Expected | Depends on | Status |
|---|---|---|---|---|---|
| DOB-V1 | Valid, well above | 1990-06-15 | Accepted by the DOB check | req | READY |
| DOB-B1 | Boundary: turns 18 exactly today | 2008-12-07 | Accepted | req + A-01 | ASSUMPTION-BASED |
| DOB-B2 | Boundary: 18 yesterday | 2008-12-06 | Accepted | req | READY |
| DOB-B3 | Boundary: turns 18 tomorrow (17y 364d) | 2008-12-08 | Rejected as under 18 | req | READY (rejection); message UNKNOWN (Q-05) |
| DOB-I1 | Invalid: clearly minor | 2015-01-01 | Rejected as under 18 | req | READY (rejection); message UNKNOWN |
| DOB-I2 | Invalid: future date | D + 1 day | Rejected; expected message UNKNOWN | Q-03 | BLOCKED |
| DOB-I3 | Invalid: impossible date (31 Feb, month 13, day 0) | 2000-02-31 | Rejected; UNKNOWN how (depends on input control) | Q-03 | BLOCKED |
| DOB-I4 | Invalid: non-date text / wrong format | "abc", "07/12/08" in unexpected order | Rejected | Q-03 | BLOCKED |
| DOB-I5 | Empty | (blank) | Rejected as required | A-03 | ASSUMPTION-BASED |
| DOB-I6 | Implausibly old | 1850-01-01 | UNKNOWN (no upper limit stated) | Q-03 | BLOCKED |
| DOB-S1 | Leap-day birth: 2008-02-29, run when D is 2026-02-28 and 2026-03-01 | | Expected: UNKNOWN (which day counts as the 18th birthday) | Q-03 | BLOCKED |
| DOB-S2 | Timezone edge: user's local date is already the 18th birthday, server date is the day before | | Expected: UNKNOWN | Q-03 | BLOCKED |

Note: a simple age field "18" vs "17" would test the wrong thing; the rule must be tested on full dates because turning 18 is date-dependent.

### 3.2 Email (structure only; validity rules `UNKNOWN`)
| ID | Partition | Example (synthetic) | Expected | Status |
|---|---|---|---|---|
| EM-V1 | Ordinary well-formed address | user1@example.com | Accepted (assuming the form accepts ordinary addresses) | ASSUMPTION-BASED |
| EM-V2 | Mixed case | User1@Example.com | UNKNOWN (case-handling, Q-02) | BLOCKED |
| EM-V3 | Plus tag / subdomain / hyphen | user+a@mail.example.co | UNKNOWN (Q-02) | BLOCKED |
| EM-I1 | Missing "@" | user1.example.com | Rejected | ASSUMPTION-BASED |
| EM-I2 | Missing local part / domain | @example.com, user1@ | Rejected | ASSUMPTION-BASED |
| EM-I3 | Spaces / illegal chars | "us er@example.com" | Rejected | ASSUMPTION-BASED |
| EM-I4 | Empty | (blank) | Rejected as required | ASSUMPTION-BASED |
| EM-I5 | Very long (length limit unknown) | 300+ chars | UNKNOWN (Q-02) | BLOCKED |
| EM-I6 | Already registered address | existing test user | UNKNOWN (duplicate handling, and whether the response reveals that the account exists, Q-02) | BLOCKED |
| EM-I7 | Leading/trailing whitespace | " user1@example.com " | UNKNOWN (trim or reject) | BLOCKED |

### 3.3 Password (policy undecided: structure only)
I deliberately give no lengths or character-class rules. Partitions are defined *by the policy dimensions that will need deciding*; every Expected is `UNKNOWN (Q-01)` until then.

| ID | Partition (dimension) | Expected |
|---|---|---|
| PW-1 | Empty | Rejected as required (A-03); message UNKNOWN |
| PW-2 | Shorter than minimum length / exactly minimum / just above | UNKNOWN (Q-01); BVA to be generated once min is decided |
| PW-3 | Longer than maximum (if any) / exactly maximum | UNKNOWN (Q-01) |
| PW-4 | Missing / present each required character class (if any) | UNKNOWN; becomes a decision table or pairwise set when the classes are known |
| PW-5 | Common/breached/blocklisted passwords (if policy has one) | UNKNOWN |
| PW-6 | Same as email or contains the email/DOB | UNKNOWN |
| PW-7 | Leading/trailing/inner spaces, Unicode, emoji, very long paste | UNKNOWN |
| PW-8 | Password field behaviour independent of policy (see section 4): masked, not echoed in URL, logs, or error messages | Can be tested now (security-hygiene check; expectation from general practice, label as heuristic) |

Recommendation: ask the owner to decide the policy before test execution; I can then generate boundary and combination cases in minutes. If you want to proceed now, tell me which policy to treat as a `PROPOSAL`, and I will label all password cases `ASSUMPTION-BASED`.

## 4. Error-handling checks
Each negative case also checks: no account/record created (or per Q-05), no partial data stored, no confirmation email sent, no sensitive data in the message, and no technical leakage (stack trace, SQL, internal IDs).

| ID | Check | Expected | Status |
|---|---|---|---|
| ERR-01 | Submit with all fields empty | Submission refused, no account created; message content/placement UNKNOWN (Q-04) | READY for "refused/no account"; rest UNKNOWN |
| ERR-02 | Several fields invalid at once (bad email + under-18 + bad password) | UNKNOWN: all errors at once or one at a time (Q-04) | BLOCKED |
| ERR-03 | Valid email + under-18 DOB | Rejected; no account created; handling of the entered data UNKNOWN (Q-05) | PARTLY READY |
| ERR-04 | After a validation error, are the other entered values preserved? | UNKNOWN (Q-04); password retention a security decision | BLOCKED |
| ERR-05 | Error messages identify the field and say how to fix it (heuristic check, review item) | Heuristic (Nielsen: error recovery); not a requirement | SUSPECTED |
| ERR-06 | Server error / timeout / no network on submit | No duplicate accounts on retry, no data loss claim without evidence; user message UNKNOWN | BLOCKED (Q-04) |
| ERR-07 | Double-click / resubmit / refresh after submit | Exactly one account; idempotent. Expected count of accounts = 1 follows from "register once" | ASSUMPTION-BASED |
| ERR-08 | Two simultaneous registrations with the same email | At most one succeeds; losing side's message UNKNOWN (Q-02) | BLOCKED |
| ERR-09 | Bypass client-side validation (direct request with under-18 DOB or invalid email) | Server must still reject; the age rule is a business rule so it must hold server-side. Run only in an authorised test environment | ASSUMPTION-BASED |
| ERR-10 | Injection-style strings (e.g. markup, SQL metacharacters) in email field | No error leakage, nothing executed or stored unescaped. This is input-handling hygiene, not a penetration test | SUSPECTED check |
| ERR-11 | Password and DOB not written to logs/URLs/analytics | Check via test logs; expectation from general privacy practice, owner to confirm | HYPOTHESIS |

## 5. Usability review (expert heuristic review, not user evidence)
These are review prompts to apply to the real form; I have not seen the UI, so no findings are claimed yet, only what to look for.

| # | Heuristic | What to check on this form |
|---|---|---|
| U-01 | Visibility of status | Progress/loading indication on submit; clear success state; what the user is told to do next (e.g. verify email, if applicable) |
| U-02 | Match with the real world | DOB field layout matches users' locale; the label says why DOB is requested and that 18+ is required |
| U-03 | Error prevention | Password rules shown up front (once decided), not only after failure; date picker or constrained input to avoid impossible dates; age requirement stated before the user enters DOB |
| U-04 | Recognition over recall | Visible labels (not only placeholders); format hint for DOB |
| U-05 | Error recovery | Specific, field-level messages next to the field and a summary; focus moved to the first error; entered values retained (Q-04) |
| U-06 | User control | Show/hide password option; can correct a mistyped email; back/cancel behaviour |
| U-07 | Consistency & minimalism | Only needed fields; wording consistent with the rest of the product |
| U-08 | Under-18 experience | Respectful, non-technical message; says what the user can do next (Q-05); avoids revealing more than needed |
| U-09 | Mobile/touch | Correct input types (email keyboard, date input), tap-target size, autofill and password-manager support, no zoom-lock |
| U-10 | Accessibility (quick pass; target level `UNKNOWN`, Q-06) | Keyboard-only completion; visible focus; programmatic labels; errors announced to screen readers; error not conveyed by colour alone; contrast of text and error text; 200% zoom and 320 px reflow. An automated scan finds only part of these issues and does not demonstrate WCAG conformance. |
| U-11 | Task measures | Completion rate, time and error rate need real participants; no target is proposed here (none supplied). |

## 6. Summary by status
Cases listed: DOB 12, email 10, password 8 partitions, error handling 11, usability 11 review prompts.
- DOB: 4 of 12 READY (V1, B2, B3, I1; the rejection itself, not the message), 2 ASSUMPTION-BASED (B1, I5), 6 BLOCKED (I2, I3, I4, I6, S1, S2). Counted by hand from the table.
- Email: 0 of 10 READY; 5 ASSUMPTION-BASED (V1, I1-I4), 5 BLOCKED (V2, V3, I5, I6, I7).
- Password: 0 of 8 READY; PW-1 ASSUMPTION-BASED, PW-8 is a heuristic check, the other 6 BLOCKED by Q-01.
- Error handling: 0 of 11 fully READY; ERR-01 and ERR-03 are partly ready (the "no account created" side only).
- The test design as a whole is **not complete**. Only the age rule is defined well enough to give firm expected results.

## 7. Next steps (prioritised questions)
1. **Q-01 password policy**: who decides, and when? (Unblocks section 3.3 entirely.)
2. **Q-03 age calculation**: reference timezone and leap-day rule. (Both are legal-sensitive edge cases; the decision belongs to the business owner.)
3. **Q-05** under-18 attempt handling, including what data is kept.
4. **Q-02** email rules and duplicate/verification behaviour.
5. **Q-04** error display rules (all at once, field-level, input retained).
6. **Q-06** platforms and accessibility target.

If you can only answer one: Q-01, then Q-03. If you share the UI (screens/prototype) I can turn section 5 into actual findings; if you share the requirement text for email/error handling I can convert BLOCKED cases to READY and run `testgen.py` for password boundaries and a decision table.

TOOLS_RUN: python3 scripts/testgen.py bva --min 18 --max 120 --three-point (discarded, 120 was an invented upper bound); python3 scripts/testgen.py bva --min 18 (used)
