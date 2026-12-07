# API test scenarios: POST /orders and GET /orders (staging, next sprint)

**Scope.** Scenarios for `POST /orders` and `GET /orders` from `orders_api.json` (Orders, synthetic, v1.0). They are derived from the spec only. I have not called any API. The script's `--path-filter /orders` also matched `DELETE /orders/{id}` and `/orders/{id}` (11 rows). You did not ask for those, so I dropped them. DELETE exists in the spec, so tell me if you want it covered.

**How it was built.** I ran `api_scenarios.py` on the spec and kept the 56 rows for `/orders` (API-001..API-056). Of those, 34 have an expected result stated in the spec (`SPEC`) and 22 are `CONFIRM`. I then added 5 hand-written scenarios (API-H01..H05) that the generator does not cover. Total: 61 scenarios. Counts below were recounted from the final table.

## Status summary (61 scenarios)
| Status | Count | Meaning |
|---|---|---|
| READY | 35 | Expected result stated in the spec (34 generated + API-H04) |
| ASSUMPTION-BASED | 11 | Provisional expectation (e.g. "some 4xx"). The exact code or behaviour needs an owner answer |
| BLOCKED | 15 | Expected result is `UNKNOWN`, so the test cannot give a verdict yet |

READY means the *expected result* is defined. Every scenario still needs Q-1 and Q-2 (below) before anyone can run it.

## Spec findings that affect the tests (CONFIRMED by reading the file)
1. **Auth is not fully defined.** The spec sets `security: [{bearer: []}]` but `components` has no `securitySchemes`. The token type, how to obtain a token and the roles/scopes are `UNKNOWN` (Q-1).
2. **Response bodies are bare `type: object`** for `POST 201` and `GET 200`. Order id, echoed fields, the list shape and any pagination metadata are not defined. Schema assertions on these responses are therefore weak (API-002, API-023), and read-back checks are blocked (Q-5).
3. **`GET /orders` documents only 200 and 401.** The codes for a bad `limit` or `sort` are not stated, so those cases are `CONFIRM` (Q-3).
4. **Not documented for either operation:** 403/404 behaviour, rate limits, timeouts/latency targets, 5xx, idempotency, and a body schema for the 401 response.
5. **`POST /orders` 400 is documented** (`application/problem+json`). Validation cases therefore have `SPEC` expected results. Exception: email format and empty-string handling, where what counts as valid is validator-dependent.
6. `sort` has only the enum `created|total`. Sort direction is not specified, so the generator's "asc/desc" wording in API-018 cannot be verified (Q-7).

## Scenarios
Basis: SPEC = stated in the spec; CONFIRM = spec silent. "Request" is the generated input. Test data is synthetic (`user@example.test`). `<201 x "a">` means a 201-character string.

| ID | Operation | Category | Scenario | Request / input | Expected | Basis | Depends on | Status |
|---|---|---|---|---|---|---|---|---|
| API-001 | GET /orders | happy-path | Valid request with only required inputs | `{}` | 200 + response matches documented schema | SPEC | - | READY |
| API-002 | GET /orders | contract | Response 200: validate body against documented schema (required fields, types, enums, no undeclared nulls) and Content-Type | `{}` | conforms to schema | SPEC | - | READY |
| API-003 | GET /orders | authn | No credentials | `omit Authorization` | 401 | SPEC | - | READY |
| API-004 | GET /orders | authn | Invalid / expired / malformed credentials | `bad token` | 401 | SPEC | - | READY |
| API-005 | GET /orders | authz | Valid credentials lacking required role/scope, and another user's resource (BOLA/IDOR) if the path has an id | `low-privilege / other-tenant token` | 403 (or 404 by policy): CONFIRM | CONFIRM | Q-4 | ASSUMPTION-BASED |
| API-006 | GET /orders | validation-type | 'limit' sent with wrong type (schema type integer) | `{"params":{"limit":"abc"}}` | 4xx (spec documents no validation error: CONFIRM code) | CONFIRM | Q-3 | ASSUMPTION-BASED |
| API-007 | GET /orders | boundary | 'limit' at min boundary 1 | `{"params":{"limit":1}}` | accepted (2xx per spec) | SPEC | - | READY |
| API-008 | GET /orders | boundary | 'limit' just outside min: 0 | `{"params":{"limit":0}}` | 4xx (spec documents no validation error: CONFIRM code) | CONFIRM | Q-3 | ASSUMPTION-BASED |
| API-009 | GET /orders | boundary | 'limit' at max boundary 100 | `{"params":{"limit":100}}` | accepted (2xx per spec) | SPEC | - | READY |
| API-010 | GET /orders | boundary | 'limit' just outside max: 101 | `{"params":{"limit":101}}` | 4xx (spec documents no validation error: CONFIRM code) | CONFIRM | Q-3 | ASSUMPTION-BASED |
| API-011 | GET /orders | validation-empty | 'sort' empty string | `{"params":{"sort":""}}` | rejected if minLength>=1 or required semantic; else CONFIRM | CONFIRM | Q-6 | BLOCKED |
| API-012 | GET /orders | validation-enum | 'sort' not in enum ['created', 'total'] | `{"params":{"sort":"__not_in_enum__"}}` | 4xx (spec documents no validation error: CONFIRM code) | CONFIRM | Q-3 | ASSUMPTION-BASED |
| API-013 | GET /orders | equivalence | 'sort' = enum value 'created' | `{"params":{"sort":"created"}}` | accepted (2xx per spec); check per-value business behaviour | SPEC | - | READY |
| API-014 | GET /orders | equivalence | 'sort' = enum value 'total' | `{"params":{"sort":"total"}}` | accepted (2xx per spec); check per-value business behaviour | SPEC | - | READY |
| API-015 | GET /orders | validation-empty | 'status' empty string | `{"params":{"status":""}}` | rejected if minLength>=1 or required semantic; else CONFIRM | CONFIRM | Q-6 | BLOCKED |
| API-016 | GET /orders | pagination | Pagination via ['limit']: first page, last page, beyond last page (empty, not error?), page-size min/max/0/negative, stable ordering across pages, total count vs actual | `{"params":["limit"]}` | per spec; beyond-last behaviour CONFIRM | CONFIRM | Q-5 | BLOCKED |
| API-017 | GET /orders | pagination | Data changes between page fetches (insert/delete): no duplicates or gaps if cursor-based; document behaviour if offset-based | `{"params":["limit"]}` | CONFIRM | CONFIRM | Q-5 | BLOCKED |
| API-018 | GET /orders | sorting | Sort via ['sort']: each documented field asc/desc, invalid field, ties give deterministic order, null placement | `{"params":["sort"]}` | per spec | CONFIRM | Q-7 | BLOCKED |
| API-019 | GET /orders | filtering | Filters ['status']: each alone, combined (AND semantics?), no match (empty 200), invalid value, case/whitespace handling, SQL/regex special characters treated as data | `{"params":["status"]}` | CONFIRM semantics | CONFIRM | Q-7 | BLOCKED |
| API-020 | GET /orders | safety | Safe method must not change server state (compare state before/after, incl. repeated calls) | `{}` | no state change | SPEC | - | READY |
| API-021 | GET /orders | business-rule | State/business rules not expressible in the schema (cross-field, status transitions, limits per account): derive from requirements, not from this spec | `n/a` | UNKNOWN: needs requirements | CONFIRM | Q-9 | BLOCKED |
| API-022 | POST /orders | happy-path | Valid request with only required inputs | `{"body":{"email":"user@example.test","quantity":1}}` | 201 + response matches documented schema | SPEC | - | READY |
| API-023 | POST /orders | contract | Response 201: validate body against documented schema (required fields, types, enums, no undeclared nulls) and Content-Type | `{"body":{"email":"user@example.test","quantity":1}}` | conforms to schema | SPEC | - | READY |
| API-024 | POST /orders | authn | No credentials | `omit Authorization` | 401 | SPEC | - | READY |
| API-025 | POST /orders | authn | Invalid / expired / malformed credentials | `bad token` | 401 | SPEC | - | READY |
| API-026 | POST /orders | authz | Valid credentials lacking required role/scope, and another user's resource (BOLA/IDOR) if the path has an id | `low-privilege / other-tenant token` | 403 (or 404 by policy): CONFIRM | CONFIRM | Q-4 | ASSUMPTION-BASED |
| API-027 | POST /orders | validation | Empty body / empty JSON object | `{"body":{}}` | 400 | SPEC | - | READY |
| API-028 | POST /orders | validation | Malformed JSON | `{"body":"{bad json"}` | 400 | CONFIRM | Q-8 | ASSUMPTION-BASED |
| API-029 | POST /orders | validation-required | Omit required body field 'email' | `{"body":{"quantity":1}}` | 400 | SPEC | - | READY |
| API-030 | POST /orders | validation-type | 'email' sent with wrong type (schema type string) | `{"body":{"email":12345,"quantity":1}}` | 400 | SPEC | - | READY |
| API-031 | POST /orders | validation-null | 'email' = null where schema is not nullable | `{"body":{"email":null,"quantity":1}}` | 400 | SPEC | - | READY |
| API-032 | POST /orders | validation-format | 'email' violates format 'email' (what counts as valid is validator-dependent) | `{"body":{"email":"not-a-email","quantity":1}}` | 400 | CONFIRM | Q-6 | ASSUMPTION-BASED |
| API-033 | POST /orders | validation-empty | 'email' empty string | `{"body":{"email":"","quantity":1}}` | rejected if minLength>=1 or required semantic; else CONFIRM | CONFIRM | Q-6 | BLOCKED |
| API-034 | POST /orders | validation-required | Omit required body field 'quantity' | `{"body":{"email":"user@example.test"}}` | 400 | SPEC | - | READY |
| API-035 | POST /orders | validation-type | 'quantity' sent with wrong type (schema type integer) | `{"body":{"email":"user@example.test","quantity":"abc"}}` | 400 | SPEC | - | READY |
| API-036 | POST /orders | validation-null | 'quantity' = null where schema is not nullable | `{"body":{"email":"user@example.test","quantity":null}}` | 400 | SPEC | - | READY |
| API-037 | POST /orders | boundary | 'quantity' at min boundary 1 | `{"body":{"email":"user@example.test","quantity":1}}` | accepted (2xx per spec) | SPEC | - | READY |
| API-038 | POST /orders | boundary | 'quantity' just outside min: 0 | `{"body":{"email":"user@example.test","quantity":0}}` | 400 | SPEC | - | READY |
| API-039 | POST /orders | boundary | 'quantity' at max boundary 50 | `{"body":{"email":"user@example.test","quantity":50}}` | accepted (2xx per spec) | SPEC | - | READY |
| API-040 | POST /orders | boundary | 'quantity' just outside max: 51 | `{"body":{"email":"user@example.test","quantity":51}}` | 400 | SPEC | - | READY |
| API-041 | POST /orders | validation-type | 'note' sent with wrong type (schema type string) | `{"body":{"email":"user@example.test","quantity":1,"note":12345}}` | 400 | SPEC | - | READY |
| API-042 | POST /orders | validation-null | 'note' = null where schema is not nullable | `{"body":{"email":"user@example.test","quantity":1,"note":null}}` | 400 | SPEC | - | READY |
| API-043 | POST /orders | boundary | 'note' length = maxLength (200) accepted | `{"body":{"email":"user@example.test","quantity":1,"note":"<200 x "a">"}}` | accepted (2xx per spec) | SPEC | - | READY |
| API-044 | POST /orders | boundary | 'note' length = maxLength+1 (201) rejected | `{"body":{"email":"user@example.test","quantity":1,"note":"<201 x "a">"}}` | 400 | SPEC | - | READY |
| API-045 | POST /orders | validation-empty | 'note' empty string | `{"body":{"email":"user@example.test","quantity":1,"note":""}}` | rejected if minLength>=1 or required semantic; else CONFIRM | CONFIRM | Q-6 | BLOCKED |
| API-046 | POST /orders | validation-type | 'priority' sent with wrong type (schema type string) | `{"body":{"email":"user@example.test","quantity":1,"priority":12345}}` | 400 | SPEC | - | READY |
| API-047 | POST /orders | validation-null | 'priority' = null where schema is not nullable | `{"body":{"email":"user@example.test","quantity":1,"priority":null}}` | 400 | SPEC | - | READY |
| API-048 | POST /orders | validation-empty | 'priority' empty string | `{"body":{"email":"user@example.test","quantity":1,"priority":""}}` | rejected if minLength>=1 or required semantic; else CONFIRM | CONFIRM | Q-6 | BLOCKED |
| API-049 | POST /orders | validation-enum | 'priority' not in enum ['standard', 'express'] | `{"body":{"email":"user@example.test","quantity":1,"priority":"__not_in_enum__"}}` | 400 | SPEC | - | READY |
| API-050 | POST /orders | equivalence | 'priority' = enum value 'standard' | `{"body":{"email":"user@example.test","quantity":1,"priority":"standard"}}` | accepted (2xx per spec); check per-value business behaviour | SPEC | - | READY |
| API-051 | POST /orders | equivalence | 'priority' = enum value 'express' | `{"body":{"email":"user@example.test","quantity":1,"priority":"express"}}` | accepted (2xx per spec); check per-value business behaviour | SPEC | - | READY |
| API-052 | POST /orders | validation | Unknown extra property (schema says additionalProperties:false) | `{"body":{"email":"user@example.test","quantity":1,"__unknown__":1}}` | 400 | SPEC | - | READY |
| API-053 | POST /orders | headers | Unsupported Content-Type | `Content-Type: text/plain` | 415 expected, not documented: CONFIRM | CONFIRM | Q-8 | ASSUMPTION-BASED |
| API-054 | POST /orders | idempotency | Duplicate POST (double click / retry after timeout): does it create two resources? Spec defines no idempotency mechanism | `{"body":{"email":"user@example.test","quantity":1}}` | UNKNOWN: ask owner for intended behaviour | CONFIRM | Q-10 | BLOCKED |
| API-055 | POST /orders | business-rule | State/business rules not expressible in the schema (cross-field, status transitions, limits per account): derive from requirements, not from this spec | `n/a` | UNKNOWN: needs requirements | CONFIRM | Q-9 | BLOCKED |
| API-056 | * /orders | method | Unsupported method on this path (not one of ['GET', 'POST']): rejected with 405 and an Allow header listing the supported methods | `any undocumented method` | 405 + Allow (CONFIRM: not stated in the spec) | CONFIRM | Q-8 | ASSUMPTION-BASED |
| API-H01 | POST then GET /orders | readback | Create an order with valid body, then list orders and look for it; check which request fields are echoed, order id, Location header | `POST valid body, then GET /orders` | UNKNOWN: 201 and 200 bodies are bare `type: object`, so id, echoed fields and list shape are not defined | CONFIRM | Q-5 | BLOCKED |
| API-H02 | GET /orders | pagination | Omit `limit`: observe default page size and whether any pagination metadata exists | `{}` | UNKNOWN: spec gives no default for limit | CONFIRM | Q-5 | BLOCKED |
| API-H03 | GET /orders | authz | Two test users: does user A's list contain user B's orders (data visibility / tenant isolation)? | `tokens of two different test users` | UNKNOWN: visibility rule not stated (provisional: only own orders - needs owner) | CONFIRM | Q-4 | BLOCKED |
| API-H04 | POST /orders | contract | On every 400 above, assert Content-Type is application/problem+json (spec documents this for 400) | `any invalid body from API-027..052` | 400 with Content-Type application/problem+json | SPEC | - | READY |
| API-H05 | GET and POST /orders | error-hygiene | On all error responses: no stack trace, SQL, file paths, secrets or internal hostnames in body or headers | `any 4xx response` | No such leakage (checklist expectation, not stated in spec) | CONFIRM | Q-8 | ASSUMPTION-BASED |

Assertions to apply to every executed scenario: status code; Content-Type; schema check against the spec; and, for POST, a follow-up `GET /orders` read-back (or DB query) to confirm that rejected requests created nothing and accepted ones created exactly one order. Latency is asserted only against a target someone states (none exists in the spec).

## Questions (ordered by how many scenarios each unblocks)
Q-1 and Q-2 are execution prerequisites for all 61 scenarios. They change how tests are run, not the expected results.

| Q | Question | Owner (suggested) | Default I used if unanswered | Unblocks |
|---|---|---|---|---|
| Q-1 | Staging base URL, token type, how QA obtains tokens, which test users/roles exist (the spec's `bearer` scheme is undefined) | Dev/platform | none; no scenario can run without it | all 61 |
| Q-2 | Is staging shared? Is there a test-data policy and cleanup (DELETE /orders/{id} exists but is out of this request), and may orders be created freely? | Env owner | Synthetic data only; no load or rate-limit probing on shared staging | all 61 |
| Q-6 | Expected result for empty `email`, `note`, `priority`, and for the email-format check; empty `sort`/`status` | Product owner | `ASSUMPTION`: 400 for empty `email`; others undecided | 6: API-011, 015, 032, 033, 045, 048 |
| Q-5 | Real response bodies (201 and 200): order id, fields, list shape, default page size, behaviour beyond last page, data changing between pages | Dev | none | 4: API-016, 017, H01, H02 |
| Q-3 | Status code and body for invalid `limit` / `sort` on GET | Dev/product owner | `ASSUMPTION`: some 4xx, exact code to be confirmed | 4: API-006, 008, 010, 012 |
| Q-8 | Malformed JSON, wrong Content-Type (415?), unsupported method (405 + Allow), and error-body hygiene | Dev | `ASSUMPTION`: 400 / 415 / 405 | 4: API-028, 053, 056, H05 |
| Q-4 | Failure code for a valid token lacking permission (403 or 404) and who may see whose orders | Product owner/security | `ASSUMPTION`: 403 | 3: API-005, 026, H03 |
| Q-7 | Sort direction support and `status` filter semantics (valid values, case, combination with other filters) | Product owner | none | 2: API-018, 019 |
| Q-9 | Business rules (per-account limits, quantity vs stock, pricing, status transitions) from the requirements | Business analyst | none: I did not invent any | 2: API-021, 055 |
| Q-10 | What should happen on a duplicate POST (double click or retry after timeout)? The spec has no idempotency mechanism. If duplicates are allowed, that is a requirement gap and a risk | Product owner | none | 1: API-054 |

Check: 6+4+4+4+3+2+2+1 = 26 = 11 ASSUMPTION-BASED + 15 BLOCKED.

## Notes and limits
- Run these only in the authorised staging environment. Do not load-test it, and do not probe rate limits unless a limit is specified (it is `UNKNOWN`).
- Injection-style inputs (SQL/HTML in `note`, `email`, `status`) are treated as data. Any sign they were executed is a security defect to report. These are not in the generated set as separate rows, so add them under API-019/API-045 once Q-6/Q-7 are answered.
- Business-rule, state and integration scenarios need requirements, which I did not receive. API-021 and API-055 are placeholders only.
- Not executed, so there are no results. No statement here says what the real staging API returns.
- Decisions on priority, scope and what counts as a defect stay with your team.

TOOLS_RUN: python3 scripts/api_scenarios.py ../work4/B09/orders_api.json --path-filter /orders --format md; python3 scripts/api_scenarios.py ../work4/B09/orders_api.json --path-filter /orders (json, for counting); python3 scripts/api_scenarios.py --help
