# API test scenarios: POST /orders and GET /orders (staging)

**Scope.** I generated these with `api_scenarios.py` from `orders_api.json` (OpenAPI 3.0.3, "Orders (synthetic)" v1.0). I then reviewed the output and added scenarios the script cannot derive. I have not run any request: I have no access to staging, so every scenario is an unexecuted plan.

**Evidence rule.** Expected results come only from the spec.
- `SPEC` means the spec states the expected result.
- `CONFIRM` means the spec is silent, so the expected result is `UNKNOWN` until the owner answers. Do not treat a `CONFIRM` row as a verified expectation.

**Status counts (from the script, 56 scenarios for these two operations).**

| Status | Count | Meaning |
|---|---|---|
| SPEC-based | 34 | Expected result is stated in the spec. Ready to run once Q-01 (staging URL and token) is answered. |
| CONFIRM | 22 | Expected result is not in the spec. Not READY until the linked Q-nn is answered. |
| Added by me (API-A01 to A12) | 12 | Reviewed additions, listed separately below. 1 is READY (API-A07) and 11 are not; each shows its dependency. |

So 34 of 56 script scenarios are ready to execute. The set is not "complete": 22 scenarios cannot be judged pass or fail yet.

**Left out on purpose.** The script also produced 11 scenarios for `DELETE /orders/{id}` (API-057 to API-067) because the path filter matches `/orders/...`. You asked only for POST and GET, so I dropped them. See Q-08 on cleanup, which depends on DELETE.

## 1. POST /orders

Request body schema `NewOrder`:
- Required: `email` (string, format email) and `quantity` (integer, 1 to 50).
- Optional: `note` (string, maxLength 200) and `priority` (enum `standard` or `express`).
- `additionalProperties` is `false`.
- Documented responses are 201, 400 (`application/problem+json`) and 401.

Test data: `user@example.test` and similar synthetic values only. Never use real customer data on staging.

Every row below needs a valid bearer token, except the two authn rows (API-024, API-025).

| ID | Category | Scenario | Input | Expected | Basis / Status | Depends on |
|---|---|---|---|---|---|---|
| API-022 | happy-path | Required fields only | `{"email":"user@example.test","quantity":1}` | 201, JSON body | SPEC / READY | Q-01 |
| API-023 | contract | Validate the 201 body and Content-Type against the schema | same as API-022 | conforms. The documented schema is only `type: object`, so only "is a JSON object" is checkable (see Q-04). | SPEC / READY (weak assertion) | Q-01, Q-04 |
| API-024 | authn | No Authorization header | valid body | 401 | SPEC / READY | Q-01 |
| API-025 | authn | Invalid, expired or malformed token | valid body | 401 | SPEC / READY | Q-01 |
| API-026 | authz | Valid token lacking the required role or scope | valid body | 403 or 404 by policy | CONFIRM / BLOCKED | Q-03 |
| API-027 | validation | Empty JSON object | `{}` | 400 | SPEC / READY | Q-01 |
| API-028 | validation | Malformed JSON | `{bad json` | 400 | CONFIRM / ASSUMPTION-BASED. The spec lists 400 but does not say malformed JSON triggers it. | Q-05 |
| API-029 | validation | Omit `email` | `{"quantity":1}` | 400 | SPEC / READY | Q-01 |
| API-030 | validation | `email` wrong type | `"email":12345` | 400 | SPEC / READY | Q-01 |
| API-031 | validation | `email` null | `"email":null` | 400 | SPEC / READY | Q-01 |
| API-032 | validation | `email` not an email | `"not-a-email"` | 400 | CONFIRM. What counts as a valid email depends on the validator. | Q-05 |
| API-033 | validation | `email` empty string | `""` | UNKNOWN | CONFIRM / BLOCKED | Q-05 |
| API-034 | validation | Omit `quantity` | `{"email":"user@example.test"}` | 400 | SPEC / READY | Q-01 |
| API-035 | validation | `quantity` wrong type | `"abc"` | 400 | SPEC / READY | Q-01 |
| API-036 | validation | `quantity` null | `null` | 400 | SPEC / READY | Q-01 |
| API-037 | boundary | `quantity` at min | `1` | 201 | SPEC / READY | Q-01 |
| API-038 | boundary | `quantity` below min | `0` | 400 | SPEC / READY | Q-01 |
| API-039 | boundary | `quantity` at max | `50` | 201 | SPEC / READY | Q-01 |
| API-040 | boundary | `quantity` above max | `51` | 400 | SPEC / READY | Q-01 |
| API-041 | validation | `note` wrong type | `12345` | 400 | SPEC / READY | Q-01 |
| API-042 | validation | `note` null | `null` | 400 | SPEC / READY | Q-01 |
| API-043 | boundary | `note` length 200 | 200 x "a" | 201 | SPEC / READY | Q-01 |
| API-044 | boundary | `note` length 201 | 201 x "a" | 400 | SPEC / READY | Q-01 |
| API-045 | validation | `note` empty string | `""` | UNKNOWN (schema has no minLength, so probably accepted) | CONFIRM / BLOCKED | Q-05 |
| API-046 | validation | `priority` wrong type | `12345` | 400 | SPEC / READY | Q-01 |
| API-047 | validation | `priority` null | `null` | 400 | SPEC / READY | Q-01 |
| API-048 | validation | `priority` empty string | `""` | The enum excludes `""`, so I would expect 400. The script marks it CONFIRM. | CONFIRM / ASSUMPTION-BASED | Q-05 |
| API-049 | validation | `priority` outside enum | `"__not_in_enum__"` | 400 | SPEC / READY | Q-01 |
| API-050 | equivalence | `priority` = `standard` | | 201. Per-value business behaviour is UNKNOWN (Q-06). | SPEC (status only) / READY | Q-01, Q-06 |
| API-051 | equivalence | `priority` = `express` | | 201. Per-value business behaviour is UNKNOWN (Q-06). | SPEC (status only) / READY | Q-01, Q-06 |
| API-052 | validation | Unknown extra property | `"__unknown__":1` | 400 (`additionalProperties:false`) | SPEC / READY | Q-01 |
| API-053 | headers | Unsupported Content-Type | `text/plain` | 415 is conventional but not documented | CONFIRM / BLOCKED | Q-05 |
| API-054 | idempotency | Duplicate POST (retry or double click): one order or two? | the same valid body, sent twice | UNKNOWN. The spec defines no idempotency mechanism. | CONFIRM / BLOCKED | Q-07 |
| API-055 | business-rule | Rules not in the schema (limits per account, pricing and so on) | n/a | UNKNOWN: needs requirements | BLOCKED | Q-09 |
| API-056 | method | Undocumented method on `/orders` (for example PUT) | any | 405 + `Allow`. Not stated in the spec. | CONFIRM / BLOCKED | Q-05 |

For every 400 response, also assert `Content-Type: application/problem+json`. The spec documents that media type, but the body schema is only `object`. Do not assert specific fields such as `type` or `title` until Q-04 is answered.

## 2. GET /orders

Query parameters, all optional:
- `limit`: integer, 1 to 100.
- `sort`: enum `created` or `total`.
- `status`: free string with no documented values.

Documented responses are 200 (body `type: object`) and 401. The spec documents no 400.

| ID | Category | Scenario | Input | Expected | Basis / Status | Depends on |
|---|---|---|---|---|---|---|
| API-001 | happy-path | No parameters | none | 200, JSON object | SPEC / READY | Q-01 |
| API-002 | contract | Validate the 200 body and Content-Type | none | conforms. Only "is an object" is checkable. | SPEC / READY (weak assertion) | Q-01, Q-04 |
| API-003 | authn | No credentials | no Authorization header | 401 | SPEC / READY | Q-01 |
| API-004 | authn | Invalid, expired or malformed token | bad token | 401 | SPEC / READY | Q-01 |
| API-005 | authz | Insufficient role, or another tenant's data | low-privilege or other-tenant token | 403 or 404 by policy, or an empty or filtered list | CONFIRM / BLOCKED | Q-03 |
| API-006 | validation | `limit` wrong type | `limit=abc` | 4xx expected, code not documented | CONFIRM / BLOCKED | Q-05 |
| API-007 | boundary | `limit` at min | `limit=1` | 200 | SPEC / READY | Q-01 |
| API-008 | boundary | `limit` below min | `limit=0` | 4xx expected, code not documented. The API might instead clamp the value. | CONFIRM / BLOCKED | Q-05 |
| API-009 | boundary | `limit` at max | `limit=100` | 200 | SPEC / READY | Q-01 |
| API-010 | boundary | `limit` above max | `limit=101` | Not documented (4xx or clamp). | CONFIRM / BLOCKED | Q-05 |
| API-011 | validation | `sort` empty | `sort=` | UNKNOWN | CONFIRM / BLOCKED | Q-05 |
| API-012 | validation | `sort` outside enum | `sort=__not_in_enum__` | Not documented (4xx or ignored). | CONFIRM / BLOCKED | Q-05 |
| API-013 | equivalence | `sort=created` | | 200. Check that the order is actually by created. Direction is UNKNOWN. | SPEC (status) / ASSUMPTION-BASED for order | Q-01, Q-10 |
| API-014 | equivalence | `sort=total` | | 200. Check that the order is actually by total. Direction is UNKNOWN. | SPEC (status) / ASSUMPTION-BASED for order | Q-01, Q-10 |
| API-015 | validation | `status` empty | `status=` | UNKNOWN | CONFIRM / BLOCKED | Q-05, Q-11 |
| API-016 | pagination | First, last and beyond-last page; limit boundaries; stable order | `limit` | The spec has only `limit`: no offset, cursor or page parameter and no total in the schema. | CONFIRM / BLOCKED | Q-02 |
| API-017 | pagination | Data inserted or deleted between page fetches | `limit` | UNKNOWN | CONFIRM / BLOCKED | Q-02 |
| API-018 | sorting | Each sort field, ties, determinism | `sort` | per spec | CONFIRM / BLOCKED | Q-10 |
| API-019 | filtering | `status` alone and combined with other parameters; no match should give an empty 200; special characters treated as data | `status` | UNKNOWN: valid status values are not defined | CONFIRM / BLOCKED | Q-11 |
| API-020 | safety | GET must not change server state (compare before and after, including repeated calls) | none | no state change | SPEC / READY | Q-01 |
| API-021 | business-rule | Rules not in the schema (what a caller is allowed to see, and so on) | n/a | UNKNOWN: needs requirements | BLOCKED | Q-09 |

## 3. Scenarios I added (not produced by the script)

All except API-A07 depend on a `CONFIRM` item or on requirements, so they are not READY.

| ID | Scenario | Expected | Status | Depends on |
|---|---|---|---|---|
| API-A01 | POST then GET read-back: the created order appears in `GET /orders`, with the same email, quantity and priority. | UNKNOWN. The list item schema is not defined and there is no GET-by-id in the spec. | BLOCKED | Q-04 |
| API-A02 | POST `quantity: 1.5` (a number that is not an integer) | 400 expected, since the schema says integer. The spec does not state how decimals are handled. | ASSUMPTION-BASED | Q-05 |
| API-A03 | POST `quantity: "5"` (a number sent as a string) | 400 expected from the type. Whether the server coerces it is UNKNOWN. | ASSUMPTION-BASED | Q-05 |
| API-A04 | POST `note` containing Unicode, emoji, HTML and SQL fragments | Accepted and stored or returned as plain data, with no execution. Any sign of execution is a security defect. | ASSUMPTION-BASED | Q-05 |
| API-A05 | POST with whitespace-padded `email` (` user@example.test `) | UNKNOWN: trim or reject | BLOCKED | Q-05 |
| API-A06 | POST body above some size limit (413) | The spec states no limit, so do not guess a size. | BLOCKED | Q-05 |
| API-A07 | POST sets server-owned fields (`id`, `status`, `total`) | 400 (`additionalProperties:false`, so this is covered by API-052). Add it as a data-driven variant. | READY | Q-01 |
| API-A08 | GET `limit=-1` and `limit=1.5` | 4xx or clamp (see API-008). | BLOCKED | Q-05 |
| API-A09 | GET with `limit` omitted: default page size | UNKNOWN (the spec states no default) | BLOCKED | Q-02 |
| API-A10 | GET combining `limit`, `sort` and `status` | 200. The combination semantics are UNKNOWN. | ASSUMPTION-BASED | Q-11 |
| API-A11 | GET returns only the caller's own orders (tenant isolation) | UNKNOWN. A BOLA test needs two test users. | BLOCKED | Q-03 |
| API-A12 | GET empty collection | 200 with an empty list, not an error. The "empty list" shape is UNKNOWN. | ASSUMPTION-BASED | Q-04 |

## 4. Spec gaps and what they block

These came from the script's gap list and my own reading of the spec.

- **Authentication scheme is undefined.** The spec references `bearer` in `security`, but `components` has no `securitySchemes`. How to obtain a token is UNKNOWN. Without it nothing can run except the unauthenticated 401 checks.
- **Response schemas are only `type: object`** for the 201 on POST and the 200 on GET. The list envelope, order fields, IDs and totals are all UNKNOWN. Schema and read-back checks are weak until they are defined.
- **No `Location` header or GET-by-id** is documented for created orders.
- **401 has no body schema.** The error format is untestable.
- **GET /orders documents no 400.** Every invalid-parameter row is `CONFIRM`.
- **403/404, 429, 5xx and timeout behaviour** are not documented. No rate limit or latency target is stated, so I did not add any load or rate-limit tests and assumed no numbers.
- **No idempotency mechanism** for POST. Duplicate creation is a risk that needs an owner decision.

## 5. Open questions (ordered by what they unblock)

1. **Q-01** Staging base URL, how to obtain a bearer token, and a test account? Without them, none of the READY rows can run. Default if unanswered: none. This is blocking.
2. **Q-02** How does the client get past the first page: is there an offset, cursor or page parameter, and what is the default `limit`? (ASSUMPTION if unanswered: only `limit` exists, so API-016 and API-017 stay BLOCKED.)
3. **Q-03** What are the roles and tenancy model, and what should happen when a user lacks access (403, 404, or a filtered list)? Can you provide two test users?
4. **Q-04** What do the 201 and 200 bodies look like (fields, list envelope, ID format, problem+json fields)? Can the spec be updated?
5. **Q-05** For invalid input the spec does not cover (malformed JSON, empty strings, wrong content type, non-integer or out-of-range query values, 405), what are the intended status codes?
6. **Q-06** Do `standard` and `express` change any visible behaviour (pricing, totals, status)?
7. **Q-07** What should a duplicate POST do (two orders, one order, or a conflict)?
8. **Q-08** Staging data cleanup: may QA use `DELETE /orders/{id}` (which is in the spec but not in this scope), or is there a DB reset? POST scenarios create orders.
9. **Q-09** Are there business-rule requirements for orders (per-account limits, pricing, status lifecycle)? If so, send them and I will add the rule cases.
10. **Q-10** What are the sort direction and tie-break order?
11. **Q-11** Which `status` values exist, and how do filters combine?

## 6. Execution notes

- Execute only against staging with authorisation. Use synthetic data and mask tokens in any recorded evidence.
- Record the actual status, headers and body for every run. Where a `CONFIRM` row gets an answer, update it from `CONFIRM` to `SPEC` or `REQUIREMENT`, and only then mark it as a pass or fail.
- Unexecuted sketch (placeholders in angle brackets):

```
curl -sS -X POST "<STAGING_BASE_URL>/orders" \
  -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" \
  -d '{"email":"user@example.test","quantity":1}' -i      # API-022: expect 201
curl -sS "<STAGING_BASE_URL>/orders?limit=101" \
  -H "Authorization: Bearer <TOKEN>" -i                    # API-010: expected result UNKNOWN, record the actual
```

I can turn these into a Postman or pytest+requests collection once Q-01 and Q-04 are answered. I can also add business-rule scenarios once you provide Q-09.

TOOLS_RUN: python3 scripts/api_scenarios.py ../work/B09/orders_api.json --path-filter /orders --format md; python3 scripts/api_scenarios.py ../work/B09/orders_api.json --path-filter /orders (JSON, for gaps/summary/counts)
