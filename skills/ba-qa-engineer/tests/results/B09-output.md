# API test scenarios: POST /orders and GET /orders (staging, next sprint)

**Source:** `orders_api.json` (OpenAPI 3.0.3, "Orders (synthetic)", v1.0). Scenarios were generated from the spec with `api_scenarios.py`, then reviewed by me. The script produced 65 rows. I dropped the 10 `DELETE /orders/{id}` rows because you asked only for POST and GET `/orders`. I reviewed the remaining 55 and added scenarios the spec implies but the script does not generate. These are marked `+`.

**Evidence status:** every expected result is tagged `SPEC` (stated in the file you gave me) or `CONFIRM` (not stated in the spec, so I will not guess it; the owner must confirm before the test can pass or fail). Nothing here has been executed. I cannot reach your staging environment.

## 1. Questions to settle before execution

Questions come first because several scenarios cannot be judged without them. Rows that depend on a question say which one.

| Q | Question | Blocks | Who can answer |
|---|---|---|---|
| Q-01 | Staging base URL, how a test bearer token is obtained, and which test users/roles exist. The spec has no `servers` block. It also applies `security: bearer` but defines no `components.securitySchemes`, so the auth mechanism is not formally declared (CONFIRMED by reading the file). | All execution; auth and authz rows | Dev/platform owner |
| Q-02 | What do `GET /orders` and `POST /orders` return on a bad query parameter or a failed authorisation? The spec documents no 400/403/404 for GET and no 403/404 for POST. For POST, is it 400 or 422? Only 400 is documented. | API-007, 051-053, 056 and others marked `CONFIRM` | Product/API owner |
| Q-03 | What are the response bodies? 201 and 200 are bare `type: object`, with no fields, no order `id`, no items array, no total. The 400 `application/problem+json` body is also a bare object. | API-003, 004, 040, 045, 049-050, 072 | API owner |
| Q-04 | How does a client get page 2? The spec has only `limit`, with no offset, cursor or page parameter. What is the default `limit`, the default sort, and the sort direction? | API-054, 057-060, 066-067 | API owner |
| Q-05 | Intended behaviour for a duplicate POST (double-click, retry after timeout). The spec defines no idempotency mechanism. | API-041 | Product owner |
| Q-06 | Is `GET /orders` scoped to the calling user or tenant, or global? Is cross-user access answered with 403 or 404? | API-007, 048 | Product/security owner |
| Q-07 | Valid values for the `status` filter. The spec types it as a free string. | API-062-064 | Product owner |
| Q-08 | Staging hygiene: can test orders be deleted or reset? The 201 body documents no `id`, so the documented `DELETE /orders/{id}` cannot be used for cleanup without a DB or admin route. Does creating an order trigger emails or downstream calls to the `email` address? | Data setup/cleanup, safe test emails | Env owner |
| Q-09 | Rate limits and timeout targets for staging. Not in the spec, so `UNKNOWN`; I have not assumed a number. | Any volume or concurrency test | Platform owner |
| Q-10 | Requirement IDs. None were supplied, so "Req" below is `UNKNOWN` and these scenarios trace to the spec only. Do you have a BRD or stories to link? | Traceability, business-rule rows | BA/product owner |

## 2. Execution notes

- **Test data:** synthetic only. Use reserved addresses such as `qa.NNN@example.com`, never real customer emails (see Q-08 on possible notifications).
- **Side-effect check for every rejected POST (4xx):** confirm no order was created. Compare `GET /orders` before and after, or query the DB if you have access. Every 201 must be recorded for cleanup.
- **Valid base body** (used where a row says "base body"): `{"email":"qa.001@example.com","quantity":1}`.
- **Priority** is my proposal (risk-based); the owner decides.
- **Seed data needed:** at least 101 orders for the `limit=100` and `limit=101` rows to be meaningful, plus one account or tenant with zero orders.

## 3. POST /orders

| ID | Category | Pri | Request / data | Expected | Basis |
|---|---|---|---|---|---|
| API-001 | happy-path | High | Base body, valid token | 201; Content-Type `application/json`; body is a JSON object | SPEC |
| API-002 + | happy-path | High | All fields: `email`, `quantity`=5, `note`="test", `priority`="express" | 201 | SPEC |
| API-003 | contract | Med | Validate the 201 body against the documented schema | Only "is a JSON object" is assertable; the field list is `UNKNOWN` (Q-03) | CONFIRM |
| API-004 + | persistence | High | After API-001/002, find the created order via `GET /orders?sort=created` (or the DB) | Order exists with the submitted `email`/`quantity`. Response shape `UNKNOWN` (Q-03) | CONFIRM |
| API-005 | authn | High | No Authorization header | 401; no order created | SPEC |
| API-006 | authn | High | Expired, malformed and tampered bearer tokens (one run each) | 401; no order created | SPEC |
| API-007 | authz | High | Valid token for a user/role without permission to create orders | 403 or 404 per policy; none documented (Q-02, Q-06) | CONFIRM |
| API-008 | validation | High | (a) empty body, no content; (b) `{}` | 400; Content-Type `application/problem+json`; no order created | SPEC |
| API-009 | validation | Med | Malformed JSON (e.g. `{"email":`) | 400 | CONFIRM |
| API-010 | required | High | Base body without `email` | 400 | SPEC |
| API-011 | type | Med | `email`: 123 | 400 | SPEC |
| API-012 | null | Med | `email`: null | 400 | SPEC |
| API-013 | format | Med | `email`: "not-an-email", "a@", "@b.com". The spec says only `format: email`, so what counts as valid is validator-dependent | 400 | SPEC |
| API-014 | empty | Med | `email`: "" | 400 (fails `format: email`); confirm | CONFIRM |
| API-015 | required | High | Base body without `quantity` | 400 | SPEC |
| API-016 | type | Med | `quantity`: "5" (string) | 400 | SPEC |
| API-017 | null | Med | `quantity`: null | 400 | SPEC |
| API-018 + | type | Med | `quantity`: 1.5 | 400 (schema type integer) | SPEC |
| API-019 | boundary | High | `quantity`: 1 | 201 | SPEC |
| API-020 | boundary | High | `quantity`: 0 | 400 | SPEC |
| API-021 | boundary | High | `quantity`: 50 | 201 | SPEC |
| API-022 | boundary | High | `quantity`: 51 | 400 | SPEC |
| API-023 + | boundary | Med | `quantity`: -1 | 400 | SPEC |
| API-024 | type | Low | `note`: 123 | 400 | SPEC |
| API-025 | null | Low | `note`: null | 400 | SPEC |
| API-026 | boundary | Med | `note`: exactly 200 characters | 201 | SPEC |
| API-027 | boundary | Med | `note`: 201 characters | 400 | SPEC |
| API-028 | empty | Low | `note`: "" | `UNKNOWN`: no `minLength` in spec; accepted or rejected? | CONFIRM |
| API-029 + | unicode | Low | `note`: 200 emoji (200 characters, many bytes) and 201 emoji. Does `maxLength` count characters or bytes? | 200 emoji: 201. 201 emoji: 400. Confirm character-count semantics | CONFIRM |
| API-030 + | security | Med | `note`: `'; DROP TABLE orders;--`, `<script>alert(1)</script>`, `../../etc/passwd` (test data only) | Treated as data: no 5xx, no execution or reflection unescaped. Exact stored form `UNKNOWN`. Any sign of execution is a security defect | CONFIRM |
| API-031 | type | Low | `priority`: 1 | 400 | SPEC |
| API-032 | null | Low | `priority`: null | 400 | SPEC |
| API-033 | enum | Med | `priority`: "" | 400 (not in enum) | SPEC |
| API-034 | enum | Med | `priority`: "rush" and "EXPRESS" (case variant) | 400 | SPEC |
| API-035 | equivalence | Med | `priority`: "standard" | 201; per-value business behaviour `UNKNOWN` (Q-10) | SPEC |
| API-036 | equivalence | Med | `priority`: "express" | 201; per-value business behaviour `UNKNOWN` (Q-10) | SPEC |
| API-037 | mass-assignment | High | Base body plus each unknown field in turn: `id`, `status`, `total`, `createdAt`, `isAdmin` | 400 (`additionalProperties: false`); no order created | SPEC |
| API-038 | headers | Med | Content-Type `text/plain` and `application/xml` with a valid JSON body | 415 expected; not documented | CONFIRM |
| API-039 + | headers | Low | Valid JSON body with no Content-Type header | `UNKNOWN` (accept, 400 or 415) | CONFIRM |
| API-040 + | error-format | Med | For each 400 above: Content-Type is `application/problem+json`; body has no stack trace, SQL or file paths; shape is the same across causes | Content-Type is SPEC. Body fields are `UNKNOWN` (Q-03) | CONFIRM |
| API-041 | idempotency | High | (a) send the identical base body twice in sequence; (b) twice concurrently | `UNKNOWN`: one or two orders? Record the observed behaviour as a finding and ask Q-05 | CONFIRM |
| API-042 | business-rule | High | Rules outside the schema (limits per customer, duplicate-order rules, express-priority rules, totals) | `UNKNOWN`: needs requirements (Q-10) | CONFIRM |
| API-043 + | robustness | Low | Body well over the expected size (size limit `UNKNOWN`; agree a size first) | Clean 4xx (413 likely but undocumented); never 5xx | CONFIRM |

## 4. GET /orders

| ID | Category | Pri | Request / data | Expected | Basis |
|---|---|---|---|---|---|
| API-044 | happy-path | High | `GET /orders`, valid token, no parameters | 200; Content-Type `application/json`; JSON object | SPEC |
| API-045 | contract | Med | Validate the 200 body against the schema | Only "is a JSON object" is assertable. Item list, `total`, order fields are `UNKNOWN` (Q-03) | CONFIRM |
| API-046 | authn | High | No Authorization header | 401 | SPEC |
| API-047 | authn | High | Expired, malformed and tampered tokens | 401 | SPEC |
| API-048 | authz | High | User A calls `GET /orders` and must not see user B's orders (tenant isolation); also a token lacking the required role | 403/404 or filtered list per policy (Q-02, Q-06) | CONFIRM |
| API-049 | boundary | High | `limit=1` (with at least 2 orders present) | 200; at most 1 item (where items sit in the body: Q-03) | SPEC |
| API-050 | boundary | High | `limit=100` (with at least 101 orders present) | 200; at most 100 items | SPEC |
| API-051 | boundary | High | `limit=0` | 4xx; code not documented (Q-02) | CONFIRM |
| API-052 | boundary | High | `limit=101` | 4xx; code not documented (Q-02) | CONFIRM |
| API-053 | type | Med | `limit=abc`, `limit=1.5`, `limit=-1` | 4xx; code not documented (Q-02) | CONFIRM |
| API-054 + | default | Med | `limit` omitted; count items returned | `UNKNOWN` default page size (Q-04) | CONFIRM |
| API-055 | empty | Low | `sort=` (empty string) | `UNKNOWN`: reject or ignore? | CONFIRM |
| API-056 | enum | Med | `sort=price` (not in enum `created`, `total`) | 4xx; code not documented (Q-02) | CONFIRM |
| API-057 | equivalence | Med | `sort=created`; check the ordering of results | 200; direction (asc/desc) not specified, so order is verifiable only for consistency and determinism until Q-04 is answered | CONFIRM |
| API-058 | equivalence | Med | `sort=total`; check the ordering of results, ties and `total` values | 200; as above | CONFIRM |
| API-059 + | enum | Low | `sort=Created` (case variant) | `UNKNOWN`: case-sensitive? | CONFIRM |
| API-060 + | default-order | Med | No `sort`; repeat the call 3 times | Order `UNKNOWN`; at least confirm it is stable across calls | CONFIRM |
| API-061 | empty | Low | `status=` (empty string) | `UNKNOWN` | CONFIRM |
| API-062 | filter | Med | `status=<each valid value>` | 200; only matching orders. Blocked until valid values are known (Q-07) | CONFIRM |
| API-063 | filter | Med | `status=<value matching no order>` | 200 with an empty list, not an error | CONFIRM |
| API-064 | security | Med | `status=' OR '1'='1` and regex characters like `.*` (test data only) | Treated as data: no 5xx, no extra rows, no error leakage | CONFIRM |
| API-065 + | combination | Med | `limit=2&sort=total&status=<valid>` | 200; all filters applied together (AND?) | CONFIRM |
| API-066 | pagination | High | First, middle, last and beyond-last page; no duplicates or gaps between pages | Blocked: the spec has no way to request page 2 (Q-04) | CONFIRM |
| API-067 | pagination | Low | Insert or delete an order between two page fetches | Behaviour `UNKNOWN` (depends on Q-04); record what happens | CONFIRM |
| API-068 + | empty-state | Med | Account or tenant with zero orders | 200 with an empty list, not an error or 404 | CONFIRM |
| API-069 | safety | Med | Repeat `GET /orders` several times; compare data before and after | No state change (GET is a safe method, RFC 9110) | SPEC |
| API-070 + | validation | Low | Unknown query parameter `?foo=1` | `UNKNOWN`: ignored or 400? | CONFIRM |
| API-071 | business-rule | High | Rules outside the schema (visibility rules, archived or cancelled orders, per-role filtering) | `UNKNOWN`: needs requirements (Q-10) | CONFIRM |

## 5. Cross-cutting

| ID | Category | Pri | Request / data | Expected | Basis |
|---|---|---|---|---|---|
| API-072 + | end-to-end | High | POST a uniquely identifiable order (e.g. `note`="e2e-<timestamp>"), then `GET /orders?sort=created` | Order appears; fields match what was submitted. Where it appears depends on sort direction (Q-04) | CONFIRM |
| API-073 + | methods | Low | `PUT`, `PATCH`, `DELETE` on `/orders` (collection) | 405 with an `Allow` header expected (RFC 9110); not documented | CONFIRM |

## 6. Spec gaps found (CONFIRMED by reading the file)

- Missing `servers` and `components.securitySchemes` (Q-01).
- 201, 200 and 400 bodies are bare `object` schemas, so response contract tests cannot check fields (Q-03).
- 401 has no body schema, so the error format is untestable. A problem+json body (RFC 9457) is documented for 400 only.
- No 403/404 for POST or GET, and no 400 for GET (Q-02).
- No pagination parameters beyond `limit` (Q-04). No idempotency mechanism (Q-05).
- No rate-limit or timeout targets (Q-09). No 5xx documented; if staging allows it, test a dependency failure for a clean, non-leaking error.
- `status` is an unconstrained string (Q-07).

## 7. Runnable sketch (UNEXECUTED, for API-001 and API-044)

```bash
# BASE_URL and TOKEN are placeholders: the staging URL and token are UNKNOWN (Q-01)
curl -i -X POST "$BASE_URL/orders" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"email":"qa.001@example.com","quantity":1}'      # expect 201

curl -i "$BASE_URL/orders?limit=1&sort=created" \
  -H "Authorization: Bearer $TOKEN"                    # expect 200
```

## 8. Totals and caveats

- **73 scenarios:** 43 POST, 28 GET, 2 cross-cutting. 35 are traced directly to the spec (`SPEC`) and 38 depend on a confirmation (`CONFIRM`). I counted these from the tables above. Of the 73, 17 are my additions (marked `+`) and the rest come from the script output, merged or split where noted.
- Expected results stated as `SPEC` follow the schema and documented status codes; they are only as accurate as the spec. If the API is built differently, a "failure" may be a spec defect, so raise it to the owner rather than assuming either side is right.
- Pass counts alone will not show readiness: after execution, report also which `CONFIRM`/blocked rows are unresolved (API-003, 045, 066, 067 and 071 cannot be fully judged until Q-02 to Q-04 and Q-10 are answered).
- Scope, priority and acceptance of any `CONFIRM` outcome stay with your team. I can turn this into a test-case spreadsheet or a pytest/Postman skeleton once Q-01 is answered.
