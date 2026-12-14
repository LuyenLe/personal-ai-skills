#!/usr/bin/env python3
"""Generate an API test-scenario matrix from an OpenAPI 3.x document (JSON; YAML only if PyYAML is installed).

  api_scenarios.py SPEC.json [--path-filter /orders] [--format json|md]

It derives scenarios ONLY from what the spec states. Where the spec is silent (error codes, rate limits,
idempotency, auth scopes) it emits a GAP/UNKNOWN item instead of inventing behaviour. Expected results marked
`CONFIRM` need the product owner's answer. It never sends requests.
"""
import argparse, json, sys

METHODS = ("get", "put", "post", "delete", "patch", "head", "options")
PAG = {"limit", "offset", "page", "page_size", "pagesize", "per_page", "cursor", "after", "before", "size"}
SORT = {"sort", "sort_by", "sortby", "order", "order_by", "orderby"}


def load(path):
    raw = open(path, encoding="utf-8-sig").read()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        try:
            import yaml  # optional
            return yaml.safe_load(raw)
        except ImportError:
            print(json.dumps({"error": "not JSON and PyYAML unavailable: convert the spec to JSON"})); sys.exit(2)
        except Exception as e:
            print(json.dumps({"error": f"cannot parse spec: {e}"})); sys.exit(2)


def deref(spec, node, depth=0):
    """Resolve local $ref and merge allOf (shallow). Depth guard avoids recursive schemas."""
    if not isinstance(node, dict) or depth > 8:
        return node if isinstance(node, dict) else {}
    if "$ref" in node:
        ref = node["$ref"]
        if not ref.startswith("#/"):
            return {"_unresolved_ref": ref}
        cur = spec
        for part in ref[2:].split("/"):
            cur = cur.get(part.replace("~1", "/").replace("~0", "~"), {}) if isinstance(cur, dict) else {}
        return deref(spec, cur, depth + 1)
    for key in ("oneOf", "anyOf"):
        if key in node and node[key] and "properties" not in node and "type" not in node:
            first = deref(spec, node[key][0], depth + 1)
            first = dict(first)
            first["_variants"] = len(node[key])
            return first
    if "allOf" in node:
        merged = {k: v for k, v in node.items() if k != "allOf"}
        props, req = dict(merged.get("properties", {})), list(merged.get("required", []))
        for part in node["allOf"]:
            p = deref(spec, part, depth + 1)
            props.update(p.get("properties", {}))
            req += p.get("required", [])
            for k, v in p.items():
                merged.setdefault(k, v)
        merged["properties"], merged["required"] = props, sorted(set(req))
        return merged
    return node


def tnorm(s):
    """OpenAPI 3.1 allows type arrays (['string','null']): reduce to (type, nullable)."""
    t = s.get("type")
    if isinstance(t, list):
        non = [x for x in t if x != "null"]
        return (non[0] if non else None), ("null" in t or s.get("nullable", False))
    return t, s.get("nullable", False)


def bounds(s):
    """-> (lo, lo_exclusive, hi, hi_exclusive); handles 3.0 boolean and 3.1 numeric exclusive bounds."""
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    lo = hi = None
    lex = hex_ = False
    if "minimum" in s and num(s["minimum"]):
        lo, lex = s["minimum"], s.get("exclusiveMinimum") is True
    elif num(s.get("exclusiveMinimum")):
        lo, lex = s["exclusiveMinimum"], True
    if "maximum" in s and num(s["maximum"]):
        hi, hex_ = s["maximum"], s.get("exclusiveMaximum") is True
    elif num(s.get("exclusiveMaximum")):
        hi, hex_ = s["exclusiveMaximum"], True
    return lo, lex, hi, hex_


BIG = 10000  # payloads above this many chars/items are described, not materialised


def big_str(n):
    return "a" * n if n <= BIG else {"__generate__": f"string of length {n}"}


class Gen:
    def __init__(self, spec):
        self.spec, self.items, self.gaps, self.n = spec, [], [], 0

    def add(self, op, cat, desc, inp, expected, src, tag="SPEC"):
        self.n += 1
        self.items.append({"id": f"API-{self.n:03d}", "operation": op, "category": cat, "scenario": desc,
                           "input": inp, "expected": expected, "expected_basis": tag, "source": src})

    def gap(self, op, text):
        self.gaps.append({"operation": op, "gap": text})


def num_valid_range(t, lo, lex, hi, hex_):
    """-> (lo_valid, hi_valid) the closed range of valid values (None = open). Integers: exclusive bounds step by 1."""
    import math
    if t == "integer":
        lov = None if lo is None else (math.floor(lo) + 1 if lex else math.ceil(lo))
        hiv = None if hi is None else (math.ceil(hi) - 1 if hex_ else math.floor(hi))
        return lov, hiv
    return lo, hi


def num_empty(t, lo, lex, hi, hex_):
    """True when the schema admits no value (minimum > maximum, or empty exclusive/integer interval)."""
    if lo is None or hi is None:
        return False
    lov, hiv = num_valid_range(t, lo, lex, hi, hex_)
    if t == "integer":
        return lov > hiv
    return lo > hi or (lo == hi and (lex or hex_))


def num_sample(t, lo, lex, hi, hex_):
    """A value that satisfies the schema bounds; if the interval is empty returns the lower bound (a gap is emitted elsewhere)."""
    lov, hiv = num_valid_range(t, lo, lex, hi, hex_)
    if t == "integer":
        v = 1
        if lov is not None and v < lov:
            v = lov
        if hiv is not None and v > hiv:
            v = hiv
        return int(v)
    if lo is not None and hi is not None:
        if lo < hi:
            return float(1 if lo < 1 < hi else (lo + hi) / 2.0)
        return float(lo)
    if lo is not None:
        return float(lo + 1 if lex else max(1, lo))
    if hi is not None:
        return float(hi - 1 if hex_ else min(1, hi))
    return 1.0


def sample(spec, schema, depth=0):
    s = deref(spec, schema)
    t, _ = tnorm(s)
    if "example" in s:
        return s["example"]
    if s.get("enum"):
        return s["enum"][0]
    if t == "object" or "properties" in s:
        return {k: sample(spec, v, depth + 1) for k, v in s.get("properties", {}).items() if k in s.get("required", [])} if depth < 5 else {}
    if t == "array":
        return [sample(spec, s.get("items", {}), depth + 1)] if depth < 5 else []
    if t in ("integer", "number"):
        return num_sample(t, *bounds(s))
    if t == "boolean":
        return True
    fmt = s.get("format")
    ex = {"email": "user@example.test", "uuid": "123e4567-e89b-12d3-a456-426614174000", "date-time": "2026-01-15T10:00:00Z", "date": "2026-01-15"}
    if fmt in ex:
        return ex[fmt]
    ml = s.get("minLength", 1)
    return "a" * max(ml, 1)


def validation_code(codes):
    c = [x for x in ("400", "422") if x in codes]
    return (c[0], "SPEC") if len(c) == 1 else (("400 or 422 (spec lists both)", "CONFIRM") if len(c) == 2 else ("4xx (spec documents no validation error: CONFIRM code)", "CONFIRM"))


def field_cases(g, op, src, name, sch, required, body_base, where):
    s = deref(g.spec, sch)
    t, nullable = tnorm(s)
    fmt = s.get("format")
    ok_code, tag = validation_code(g.codes)
    if s.get("_variants"):
        g.gap(op, f"'{name}' has oneOf/anyOf with {s['_variants']} variants: only variant 1 analysed; write scenarios for the other {s['_variants'] - 1} by hand")
    mk = lambda v: {where: {**body_base, name: v}} if where == "body" else {where: {name: v}}
    if required:
        miss = {k: v for k, v in body_base.items() if k != name}
        g.add(op, "validation-required", f"Omit required {where} field '{name}'", {where: miss if where == "body" else f"omit {name}"}, ok_code, src, tag)
    if t:
        wrong = {"string": 12345, "integer": "abc", "number": "abc", "boolean": "maybe", "array": "notalist", "object": "notanobject"}.get(t)
        if wrong is not None and not (where == "params" and t == "string"):
            g.add(op, "validation-type", f"'{name}' sent with wrong type (schema type {t})", mk(wrong), ok_code, src, tag)
        if not nullable and where == "body":
            g.add(op, "validation-null", f"'{name}' = null where schema is not nullable", mk(None), ok_code, src, tag)
        if nullable and where == "body":
            g.add(op, "equivalence", f"'{name}' = null (schema declares it nullable)", mk(None), "accepted (2xx per spec); check how null differs from omitted", src)
    if t == "string":
        mn, mx = s.get("minLength"), s.get("maxLength")
        if mn is not None:
            g.add(op, "boundary", f"'{name}' length = minLength ({mn}) accepted", mk(big_str(mn)), "accepted (2xx per spec)", src)
            if mn >= 1:
                g.add(op, "boundary", f"'{name}' length = minLength-1 ({mn-1}) rejected", mk(big_str(mn - 1)), ok_code, src, tag)
        if mx is not None:
            g.add(op, "boundary", f"'{name}' length = maxLength ({mx}) accepted", mk(big_str(mx)), "accepted (2xx per spec)", src)
            g.add(op, "boundary", f"'{name}' length = maxLength+1 ({mx+1}) rejected", mk(big_str(mx + 1)), ok_code, src, tag)
        if fmt in ("email", "uuid", "date-time", "date", "uri"):
            g.add(op, "validation-format", f"'{name}' violates format '{fmt}' (what counts as valid is validator-dependent)", mk("not-a-" + fmt), ok_code, src, "CONFIRM")
        if "pattern" in s:
            g.add(op, "validation-pattern", f"'{name}' violates pattern {s['pattern']!r} (derive a concrete counter-example by hand)", mk("<derive>"), ok_code, src, "CONFIRM")
        g.add(op, "validation-empty", f"'{name}' empty string", mk(""), "rejected if minLength>=1 or required semantic; else CONFIRM", src, "CONFIRM")
    if t in ("integer", "number"):
        lo, lex, hi, hex_ = bounds(s)
        if num_empty(t, lo, lex, hi, hex_):
            g.gap(op, f"'{name}': contradictory schema (minimum/maximum admit no value): ask the owner; no boundary scenarios generated")
            return
        step = 1 if t == "integer" else None
        for v, ex, lab, sign in ((lo, lex, "min", -1), (hi, hex_, "max", 1)):
            if v is None:
                continue
            if t == "integer":
                inside = v - sign if ex else v
                outside = v if ex else v + sign
                g.add(op, "boundary", f"'{name}' at {lab} boundary {inside}" + (" (exclusive bound: first valid value)" if ex else ""), mk(inside), "accepted (2xx per spec)", src)
                g.add(op, "boundary", f"'{name}' just outside {lab}: {outside}", mk(outside), ok_code, src, tag)
            else:
                g.add(op, "boundary", f"'{name}' at {lab} = {v} ({'exclusive' if ex else 'inclusive'}) and just outside by the smallest meaningful step (CONFIRM precision)", mk(v), "inclusive bound accepted / exclusive bound rejected; outside rejected", src, "CONFIRM")
        if lo is None or hi is None:
            g.add(op, "validation", f"'{name}' negative / zero / huge value (schema lacks a bound: CONFIRM business limit)", mk(-1), "CONFIRM against business rule", src, "CONFIRM")
    if s.get("enum"):
        g.add(op, "validation-enum", f"'{name}' not in enum {s['enum']}", mk("__not_in_enum__"), ok_code, src, tag)
        for v in s["enum"]:
            g.add(op, "equivalence", f"'{name}' = enum value {v!r}", mk(v), "accepted (2xx per spec); check per-value business behaviour", src)
    if t == "array":
        if "minItems" in s:
            g.add(op, "boundary", f"'{name}' has minItems-1 items", mk([]), ok_code, src, tag)
        if "maxItems" in s:
            mi = s["maxItems"] + 1
            g.add(op, "boundary", f"'{name}' has maxItems+1 ({mi}) items", mk([sample(g.spec, s.get('items', {}))] * mi if mi <= BIG else {"__generate__": f"array of {mi} items"}), ok_code, src, tag)


def run_op(g, spec, path, item, m, gsec):
    o = item[m]
    op = f"{m.upper()} {path}"
    src = f"paths.{path}.{m}"
    resp = {str(k).upper(): deref(spec, v) for k, v in (o.get("responses") or {}).items()}
    has = lambda c: c in resp  # exact code only: a documented 4XX range does NOT document 401/415/429 (never invent spec facts)
    rng = lambda c: (c[0] + "XX") in resp
    g.codes = set(resp)
    pmap = {}
    for p_ in item.get("parameters", []) + o.get("parameters", []):  # operation-level parameters override path-level ones
        p_ = deref(spec, p_)
        pmap[(p_.get("name", ""), p_.get("in", "query"))] = p_
    params = list(pmap.values())
    names = {p.get("name", "").lower(): p for p in params}
    body_schema, body_req, ctypes = None, False, []
    rb = deref(spec, o.get("requestBody", {})) if o.get("requestBody") else None
    if rb:
        body_req = rb.get("required", False)
        ctypes = list((rb.get("content") or {}).keys())
        for ct, c in (rb.get("content") or {}).items():
            if "json" in ct and c.get("schema"):
                body_schema = deref(spec, c["schema"])
    # happy path
    if body_schema and body_schema.get("_variants"):
        g.gap(op, f"request body has oneOf/anyOf with {body_schema['_variants']} variants: only variant 1 analysed; write scenarios for the other {body_schema['_variants'] - 1} by hand")
    base = sample(spec, body_schema) if body_schema else None
    hp_in = {k: v for k, v in {"body": base, "params": {p["name"]: sample(spec, p.get("schema", {})) for p in params if p.get("required")} or None}.items() if v is not None}
    succ = sorted(c for c in resp if c.startswith("2"))
    g.add(op, "happy-path", "Valid request with only required inputs", hp_in, f"{succ[0] if succ else 'UNKNOWN: no 2xx documented'} + response matches documented schema", src, "SPEC" if succ else "CONFIRM")
    if not succ:
        g.gap(op, "no 2xx response documented")
    # schema conformance of responses
    for c in succ:
        if not (resp[c].get("content") or {}):
            continue
        g.add(op, "contract", f"Response {c}: validate body against documented schema (required fields, types, enums, no undeclared nulls) and Content-Type", hp_in, "conforms to schema", f"{src}.responses.{c}")
    # auth
    secured = bool(o.get("security")) or (gsec and o.get("security") != [])
    if secured:
        c401 = has("401")
        g.add(op, "authn", "No credentials", "omit Authorization", "401" if c401 else "401 expected but NOT documented: CONFIRM", src, "SPEC" if c401 else "CONFIRM")
        g.add(op, "authn", "Invalid / expired / malformed credentials", "bad token", "401" if c401 else "CONFIRM", src, "SPEC" if c401 else "CONFIRM")
        g.add(op, "authz", "Valid credentials lacking required role/scope, and another user's resource (BOLA/IDOR) if the path has an id", "low-privilege / other-tenant token", "403 (or 404 by policy): CONFIRM", src, "CONFIRM")
        if not has("403"):
            g.gap(op, "authorization failure (403/404) not documented" + (" (only a 4XX range is documented)" if rng("4") else ""))
        if not c401:
            g.gap(op, "401 for missing/invalid credentials not documented" + (" (only a 4XX range is documented)" if rng("4") else "") + ": expected codes are CONFIRM")
    else:
        g.add(op, "authn", "Operation documented as public: confirm that is intended and no data of other users is returned", "no credentials", "2xx", src, "CONFIRM")
    # body fields
    if body_schema:
        req = body_schema.get("required", [])
        if body_req and base is not None:
            g.add(op, "validation", "Empty body / empty JSON object", {"body": {}}, validation_code(g.codes)[0], src, validation_code(g.codes)[1])
            g.add(op, "validation", "Malformed JSON", {"body": "{bad json"}, "400", src, "CONFIRM")
        for name, sch in (body_schema.get("properties") or {}).items():
            field_cases(g, op, f"{src}.requestBody.{name}", name, sch, name in req, base if isinstance(base, dict) else {}, "body")
        if body_schema.get("additionalProperties") is False:
            g.add(op, "validation", "Unknown extra property (schema says additionalProperties:false)", {"body": {**(base or {}), "__unknown__": 1}}, validation_code(g.codes)[0], src, validation_code(g.codes)[1])
        else:
            g.add(op, "mass-assignment", "Extra privileged-looking property (e.g. role/isAdmin/id) must be ignored or rejected, never applied", {"body": {**(base or {}), "role": "admin"}}, "ignored or rejected: CONFIRM", src, "CONFIRM")
    if ctypes:
        g.add(op, "headers", "Unsupported Content-Type", "Content-Type: text/plain", "415" if has("415") else "415 expected, not documented: CONFIRM", src, "SPEC" if has("415") else "CONFIRM")
    # params
    for p in params:
        nm, sch, where = p.get("name", ""), p.get("schema", {}), p.get("in", "query")
        if where in ("path", "query"):
            field_cases(g, op, f"{src}.parameters.{nm}", nm, sch, p.get("required", False), {}, "params")
        if where == "path":
            g.add(op, "not-found", f"Path id '{nm}' well-formed but nonexistent", {nm: "<unused-valid-id>"}, "404" if has("404") else "404 expected, not documented: CONFIRM", src, "SPEC" if has("404") else "CONFIRM")
    for p in params:
        if p.get("in") in ("header", "cookie") and p.get("required"):
            g.add(op, "headers", f"Required {p['in']} parameter '{p.get('name')}' omitted / malformed", f"omit {p.get('name')}", validation_code(g.codes)[0], f"{src}.parameters.{p.get('name')}", "CONFIRM")
    low = set(names) if m in ("get", "head") else set()
    if low & PAG:
        pn = sorted(low & PAG)
        g.add(op, "pagination", f"Pagination via {pn}: first page, last page, beyond last page (empty, not error?), page-size min/max/0/negative, stable ordering across pages, total count vs actual", {"params": pn}, "per spec; beyond-last behaviour CONFIRM", src, "CONFIRM")
        g.add(op, "pagination", "Data changes between page fetches (insert/delete): no duplicates or gaps if cursor-based; document behaviour if offset-based", {"params": pn}, "CONFIRM", src, "CONFIRM")
    if low & SORT:
        g.add(op, "sorting", f"Sort via {sorted(low & SORT)}: each documented field asc/desc, invalid field, ties give deterministic order, null placement", {"params": sorted(low & SORT)}, "per spec", src, "CONFIRM")
    filt = [n for n, p in names.items() if m in ("get", "head") and p.get("in") == "query" and n not in PAG | SORT]
    if filt:
        g.add(op, "filtering", f"Filters {filt}: each alone, combined (AND semantics?), no match (empty 200), invalid value, case/whitespace handling, SQL/regex special characters treated as data", {"params": filt}, "CONFIRM semantics", src, "CONFIRM")
    # idempotency / method semantics
    if m in ("put", "delete"):
        g.add(op, "idempotency", f"Repeat identical {m.upper()} twice: same end state; DELETE second call result (200/204/404) per spec", hp_in, "same final state; second-call status CONFIRM", src, "CONFIRM")
    if m == "get" or m == "head":
        g.add(op, "safety", "Safe method must not change server state (compare state before/after, incl. repeated calls)", hp_in, "no state change", src)
    if m in ("post", "patch"):
        hdr = [k for k in names if "idempotency" in k]
        if hdr:
            g.add(op, "idempotency", f"Same {hdr[0]} + same body twice => one resource, same response; same key + different body => conflict; concurrent duplicate", hp_in, "per spec; conflict code CONFIRM", src, "CONFIRM")
        elif m == "post":
            g.add(op, "idempotency", "Duplicate POST (double click / retry after timeout): does it create two resources? Spec defines no idempotency mechanism", hp_in, "UNKNOWN: ask owner for intended behaviour", src, "CONFIRM")
            g.gap(op, "no idempotency mechanism specified for POST")
    covered_codes = {"400", "401", "403", "404", "415", "429"} | ({"422"} if "422" in resp and "400" not in resp else set())
    for c in sorted(resp):
        if c[0] in "45" and c not in covered_codes and not c.endswith("XX"):
            g.add(op, "error-response", f"Trigger the documented {c} response (the spec names the code, not the trigger: derive it from requirements) and check body shape, no sensitive details", "derive trigger", f"{c}; body per spec", f"{src}.responses.{c}", "CONFIRM")
    for c, r_ in sorted(resp.items()):
        for h in (r_.get("headers") or {}):
            g.add(op, "headers", f"Response {c} includes documented header '{h}' with a valid value", hp_in, f"header {h} present", f"{src}.responses.{c}.headers.{h}")
    # business rules + integration are spec-external
    g.add(op, "business-rule", "State/business rules not expressible in the schema (cross-field, status transitions, limits per account): derive from requirements, not from this spec", "n/a", "UNKNOWN: needs requirements", src, "CONFIRM")
    # rate limit / timeout
    hdrs = {h.lower() for c in resp.values() for h in (c.get("headers") or {})}
    if has("429") or any("ratelimit" in h or "retry-after" in h for h in hdrs):
        g.add(op, "rate-limit", "Exceed documented limit: 429, Retry-After/limit headers, recovery after window", "burst above documented limit", "429 per spec", src)
    else:
        g.gap(op, "rate limit not documented: UNKNOWN, do not assume a number; ask owner/gateway config")
    g.gap(op, "timeout/latency targets not in an OpenAPI doc: UNKNOWN unless an NFR states them; test client timeout, server-side timeout and retry safety only against a stated target")
    for c in resp:
        if c.startswith(("4", "5")) and not (resp[c].get("content")):
            g.gap(op, f"{c} documented without a body schema: error format untestable (consider RFC 9457 problem+json)")
    if not any(c.startswith("5") for c in resp):
        g.gap(op, "no 5xx documented: test dependency failure/timeouts for a clean, non-leaking error (no stack trace)")

def run(spec, path_filter=None):
    g = Gen(spec)
    gsec = bool(spec.get("security"))
    for path, item in (spec.get("paths") or {}).items():
        if path_filter and not path.startswith(path_filter):
            continue
        item = deref(spec, item)
        if "_unresolved_ref" in item:
            g.gap(path, f"path item is an external $ref ({item['_unresolved_ref']}): not analysed")
            continue
        for m in METHODS:
            if m not in item:
                continue
            try:
                run_op(g, spec, path, item, m, gsec)
            except Exception as e:  # never crash the whole matrix on one odd construct
                g.gap(f"{m.upper()} {path}", f"could not analyse this operation ({type(e).__name__}: {e}); write its scenarios by hand")
        defined = [mm.upper() for mm in METHODS if mm in item]
        g.add(f"* {path}", "method", f"Unsupported method on this path (not one of {defined}): rejected with 405 and an Allow header listing the supported methods", "any undocumented method", "405 + Allow (CONFIRM: not stated in the spec)", f"paths.{path}", "CONFIRM")
    if not g.items:
        g.gap("*", "0 scenarios generated: 'paths' is empty or the path filter matched nothing; check the input before trusting an empty result")
    if spec.get("webhooks"):
        g.gap("webhooks", "OpenAPI 'webhooks' are not analysed; write callback/webhook scenarios (signature, retries, idempotency) by hand")
    cats = {}
    for i in g.items:
        cats[i["category"]] = cats.get(i["category"], 0) + 1
    return {"scenarios": g.items, "gaps": g.gaps, "summary": {"scenarios": len(g.items), "by_category": cats,
            "confirm_needed": sum(1 for i in g.items if i["expected_basis"] == "CONFIRM")},
            "warnings": ["Generated from the OpenAPI document only: business rules, state transitions, data-dependent behaviour and integrations need requirements.",
                         "expected_basis=CONFIRM means the spec does not state the expected result; do not treat it as a verified expectation.",
                         "Run only against environments you are authorised to test."]}


def to_md(res):
    esc = lambda v: json.dumps(v, ensure_ascii=False).replace("|", "\\|") if not isinstance(v, str) else v.replace("|", "\\|")
    out = ["| ID | Operation | Category | Scenario | Input | Expected | Basis | Source |", "|---|---|---|---|---|---|---|---|"]
    for i in res["scenarios"]:
        out.append(f"| {i['id']} | {esc(i['operation'])} | {i['category']} | {esc(i['scenario'])} | {esc(i['input'])} | {esc(i['expected'])} | {i['expected_basis']} | {esc(i['source'])} |")
    out += ["", "Gaps:"] + [f"- {x['operation']}: {x['gap']}" for x in res["gaps"]]
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("spec"); p.add_argument("--path-filter"); p.add_argument("--format", choices=["json", "md"], default="json")
    a = p.parse_args()
    try:
        spec = load(a.spec)
    except OSError as e:
        print(json.dumps({"error": str(e)})); sys.exit(2)
    if not isinstance(spec, dict) or ("paths" not in spec and not (isinstance(spec, dict) and spec.get("webhooks"))):
        print(json.dumps({"error": "not an OpenAPI document (no 'paths')"})); sys.exit(2)
    if "swagger" in spec:
        print(json.dumps({"error": "Swagger/OpenAPI 2.0 is not supported (request bodies use 'in: body'); convert to OpenAPI 3.x"})); sys.exit(2)
    res = run(spec, a.path_filter)
    print(to_md(res) if a.format == "md" else json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
