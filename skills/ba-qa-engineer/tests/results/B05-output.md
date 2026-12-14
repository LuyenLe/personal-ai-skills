"Check the API" can mean several things, and I can't do any of them reliably yet. I haven't received a spec, endpoint, requirement, request or response, so I can't tell you what the API does or whether it is correct. I also can't call it from here. Anything I say about its behaviour would be a guess.

**Interpretation I will use (ASSUMPTION A-01):** you want an API test review. I would turn the API's documented behaviour into risk-prioritised test scenarios with expected results, and I would review any responses you send me against the spec. If you meant something else, such as a health or availability check, a contract or breaking-change review, or triage of a failing call, tell me and I'll switch.

**Not possible without more input:**
- Expected results. They must come from your spec or requirements. Without them every expectation is `Expected: UNKNOWN`.
- Any statement about what the API "returns", its auth model, error format, rate limits or latency targets (all `UNKNOWN`).
- Pass/fail verdicts. I only judge responses you actually paste.

**Questions, most useful first (defaults used if you don't answer):**
1. What is the spec or documentation? An OpenAPI JSON file is best, because I can derive a scenario matrix from it with a script. Otherwise paste the endpoint list or the docs. *Default: none, so I work from what you paste.*
2. What is the goal? Options are new test design, review of existing tests, contract or version comparison, investigating a specific failure, or a release check. *Default: new test design (A-01).*
3. Which operations matter most? Money, personal data, authorisation and state-changing calls get tested first. *Default: all write operations first, then reads.*
4. What is the auth model, and which environment is authorised for testing? Test only, never someone else's production. *Default: unknown, so no executable calls.*
5. Which business rules apply (limits, state transitions, calculations)? The spec can't tell me these. *Default: I test only what the spec states and list the rest as gaps.*
6. Do you have real requests and responses or logs for me to check? *Default: none.*

**Minimal starter** (assumption-labelled, with no invented endpoints or rules). For any operation you give me, I would produce these first:

| # | Scenario | Expected |
|---|---|---|
| 1 | Valid request with all required fields | Success status and body per spec (`UNKNOWN` until supplied) |
| 2 | Missing a required field | Client-error status per spec (400 or 422 is `CONFIRM`) |
| 3 | Wrong type or format on a field | Client error, never a 5xx |
| 4 | Boundary values on length and numeric fields | Per documented limits (`UNKNOWN`) |
| 5 | No token, expired token, invalid token | 401 per spec (`CONFIRM`) |
| 6 | Valid user, wrong role or another user's resource | 403 or 404 per policy (`CONFIRM`) |
| 7 | Unsupported method or content type | 405 or 415 per spec (`CONFIRM`) |
| 8 | Repeat a state-changing call (duplicate POST, second DELETE) | Per spec; if undefined, a requirement gap |
| 9 | Error body inspection | No stack traces, SQL or secrets; same shape on every endpoint |

Send the spec or a sample (with secrets removed) and your answer to question 2. I will then return the full scenario matrix with a gaps list. Everything I produce stays unexecuted unless you give me recorded responses to review.
