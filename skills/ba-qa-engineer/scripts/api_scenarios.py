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
            sys.exit(json.dumps({"error": "not JSON and PyYAML unavailable: convert the spec to JSON"}))
        except Exception as e:
            sys.exit(json.dumps({"error": f"cannot parse spec: {e}"}))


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


class Gen:
    def __init__(self, spec):
        self.spec, self.items, self.gaps, self.n = spec, [], [], 0

    def add(self, op, cat, desc, inp, expected, src, tag="SPEC"):
        self.n += 1
        self.items.append({"id": f"API-{self.n:03d}", "operation": op, "category": cat, "scenario": desc,
                           "input": inp, "expected": expected, "expected_basis": tag, "source": src})

    def gap(self, op, text):
        self.gaps.append({"operation": op, "gap": text})


def sample(spec, schema, depth=0):
    s = deref(spec, schema)
    t = s.get("type")
    if "example" in s:
        return s["example"]
    if "enum" in s:
        return s["enum"][0]
    if t == "object" or "properties" in s:
        return {k: sample(spec, v, depth + 1) for k, v in s.get("properties", {}).items() if k in s.get("required", [])} if depth < 5 else {}
    if t == "array":
        return [sample(spec, s.get("items", {}), depth + 1)] if depth < 5 else []
    if t == "integer":
        return int(max(s.get("minimum", 1), 1)) if s.get("minimum", 1) <= s.get("maximum", 10**9) else s.get("minimum")
    if t == "number":
        return s.get("minimum", 1.0)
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
    t, fmt = s.get("type"), s.get("format")
    ok_code, tag = validation_code(g.codes)
    mk = lambda v: {where: {**body_base, name: v}} if where == "body" else {where: {name: v}}
    if required:
        miss = {k: v for k, v in body_base.items() if k != name}
        g.add(op, "validation-required", f"Omit required {where} field '{name}'", {where: miss if where == "body" else f"omit {name}"}, ok_code, src, tag)
    if t:
        wrong = {"string": 12345, "integer": "abc", "number": "abc", "boolean": "maybe", "array": "notalist", "object": "notanobject"}.get(t)
        if wrong is not None and not (where == "params" and t == "string"):
            g.add(op, "validation-type", f"'{name}' sent with wrong type (schema type {t})", mk(wrong), ok_code, src, tag)
        if not s.get("nullable") and where == "body":
            g.add(op, "validation-null", f"'{name}' = null where schema is not nullable", mk(None), ok_code, src, tag)
    if t == "string":
        mn, mx = s.get("minLength"), s.get("maxLength")
        if mn is not None:
            g.add(op, "boundary", f"'{name}' length = minLength ({mn}) accepted", mk("a" * mn), "accepted (2xx per spec)", src)
            if mn >= 1:
                g.add(op, "boundary", f"'{name}' length = minLength-1 ({mn-1}) rejected", mk("a" * (mn - 1)), ok_code, src, tag)
        if mx is not None:
            g.add(op, "boundary", f"'{name}' length = maxLength ({mx}) accepted", mk("a" * mx), "accepted (2xx per spec)", src)
            g.add(op, "boundary", f"'{name}' length = maxLength+1 ({mx+1}) rejected", mk("a" * (mx + 1)), ok_code, src, tag)
        if fmt in ("email", "uuid", "date-time", "date", "uri"):
            g.add(op, "validation-format", f"'{name}' violates format '{fmt}'", mk("not-a-" + fmt), ok_code, src, tag)
        if "pattern" in s:
            g.add(op, "validation-pattern", f"'{name}' violates pattern {s['pattern']!r} (derive a concrete counter-example by hand)", mk("<derive>"), ok_code, src, tag)
        g.add(op, "validation-empty", f"'{name}' empty string", mk(""), "rejected if minLength>=1 or required semantic; else CONFIRM", src, "CONFIRM")
    if t in ("integer", "number"):
        step = 1 if t == "integer" else "smallest meaningful increment (CONFIRM)"
        for key, lab in (("minimum", "min"), ("maximum", "max")):
            if key in s:
                v = s[key]
                excl = s.get("exclusiveMinimum" if key == "minimum" else "exclusiveMaximum") is True
                if t == "integer":
                    inside, outside = (v + 1, v) if excl and key == "minimum" else ((v - 1, v) if excl else (v, v - 1 if key == "minimum" else v + 1))
                    g.add(op, "boundary", f"'{name}' at {lab} boundary {inside}", mk(inside), "accepted (2xx per spec)", src)
                    g.add(op, "boundary", f"'{name}' just outside {lab}: {outside}", mk(outside), ok_code, src, tag)
                else:
                    g.add(op, "boundary", f"'{name}' at {lab} = {v} and just outside by {step}", mk(v), "accepted at bound; outside rejected", src, "CONFIRM")
        if "minimum" not in s or "maximum" not in s:
            g.add(op, "validation", f"'{name}' negative / zero / huge value (schema lacks a bound: CONFIRM business limit)", mk(-1), "CONFIRM against business rule", src, "CONFIRM")
    if "enum" in s:
        g.add(op, "validation-enum", f"'{name}' not in enum {s['enum']}", mk("__not_in_enum__"), ok_code, src, tag)
        for v in s["enum"]:
            g.add(op, "equivalence", f"'{name}' = enum value {v!r}", mk(v), "accepted (2xx per spec); check per-value business behaviour", src)
    if t == "array":
        if "minItems" in s:
            g.add(op, "boundary", f"'{name}' has minItems-1 items", mk([]), ok_code, src, tag)
        if "maxItems" in s:
            g.add(op, "boundary", f"'{name}' has maxItems+1 items", mk([sample(g.spec, s.get('items', {}))] * (s["maxItems"] + 1)), ok_code, src, tag)


def run(spec, path_filter=None):
    g = Gen(spec)
    gsec = bool(spec.get("security"))
    for path, item in (spec.get("paths") or {}).items():
        if path_filter and path_filter not in path:
            continue
        for m in METHODS:
            if m not in item:
                continue
            o = item[m]
            op = f"{m.upper()} {path}"
            src = f"paths.{path}.{m}"
            resp = {str(k): v for k, v in (o.get("responses") or {}).items()}
            g.codes = set(resp)
            params = [deref(spec, p) for p in item.get("parameters", []) + o.get("parameters", [])]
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
                c401 = "401" in resp
                g.add(op, "authn", "No credentials", "omit Authorization", "401" if c401 else "401 expected but NOT documented: CONFIRM", src, "SPEC" if c401 else "CONFIRM")
                g.add(op, "authn", "Invalid / expired / malformed credentials", "bad token", "401" if c401 else "CONFIRM", src, "SPEC" if c401 else "CONFIRM")
                g.add(op, "authz", "Valid credentials lacking required role/scope, and another user's resource (BOLA/IDOR) if the path has an id", "low-privilege / other-tenant token", "403 (or 404 by policy): CONFIRM", src, "CONFIRM")
                if "403" not in resp:
                    g.gap(op, "authorization failure (403/404) not documented")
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
                g.add(op, "headers", "Unsupported Content-Type", "Content-Type: text/plain", "415" if "415" in resp else "415 expected, not documented: CONFIRM", src, "SPEC" if "415" in resp else "CONFIRM")
            # params
            for p in params:
                nm, sch, where = p.get("name", ""), p.get("schema", {}), p.get("in", "query")
                if where in ("path", "query"):
                    field_cases(g, op, f"{src}.parameters.{nm}", nm, sch, p.get("required", False), {}, "params")
                if where == "path":
                    g.add(op, "not-found", f"Path id '{nm}' well-formed but nonexistent", {nm: "<unused-valid-id>"}, "404" if "404" in resp else "404 expected, not documented: CONFIRM", src, "SPEC" if "404" in resp else "CONFIRM")
            low = set(names)
            if low & PAG:
                pn = sorted(low & PAG)
                g.add(op, "pagination", f"Pagination via {pn}: first page, last page, beyond last page (empty, not error?), page-size min/max/0/negative, stable ordering across pages, total count vs actual", {"params": pn}, "per spec; beyond-last behaviour CONFIRM", src, "CONFIRM")
                g.add(op, "pagination", "Data changes between page fetches (insert/delete): no duplicates or gaps if cursor-based; document behaviour if offset-based", {"params": pn}, "CONFIRM", src, "CONFIRM")
            if low & SORT:
                g.add(op, "sorting", f"Sort via {sorted(low & SORT)}: each documented field asc/desc, invalid field, ties give deterministic order, null placement", {"params": sorted(low & SORT)}, "per spec", src, "CONFIRM")
            filt = [n for n, p in names.items() if p.get("in") == "query" and n not in PAG | SORT]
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
            # business rules + integration are spec-external
            g.add(op, "business-rule", "State/business rules not expressible in the schema (cross-field, status transitions, limits per account): derive from requirements, not from this spec", "n/a", "UNKNOWN: needs requirements", src, "CONFIRM")
            # rate limit / timeout
            hdrs = {h.lower() for c in resp.values() for h in (deref(spec, c).get("headers") or {})}
            if "429" in resp or any("ratelimit" in h or "retry-after" in h for h in hdrs):
                g.add(op, "rate-limit", "Exceed documented limit: 429, Retry-After/limit headers, recovery after window", "burst above documented limit", "429 per spec", src)
            else:
                g.gap(op, "rate limit not documented: UNKNOWN, do not assume a number; ask owner/gateway config")
            g.gap(op, "timeout/latency targets not in an OpenAPI doc: UNKNOWN unless an NFR states them; test client timeout, server-side timeout and retry safety only against a stated target")
            for c in resp:
                if c.startswith(("4", "5")) and not (deref(spec, resp[c]).get("content")):
                    g.gap(op, f"{c} documented without a body schema: error format untestable (consider RFC 9457 problem+json)")
            if not any(c.startswith("5") for c in resp):
                g.gap(op, "no 5xx documented: test dependency failure/timeouts for a clean, non-leaking error (no stack trace)")
    cats = {}
    for i in g.items:
        cats[i["category"]] = cats.get(i["category"], 0) + 1
    return {"scenarios": g.items, "gaps": g.gaps, "summary": {"scenarios": len(g.items), "by_category": cats,
            "confirm_needed": sum(1 for i in g.items if i["expected_basis"] == "CONFIRM")},
            "warnings": ["Generated from the OpenAPI document only: business rules, state transitions, data-dependent behaviour and integrations need requirements.",
                         "expected_basis=CONFIRM means the spec does not state the expected result; do not treat it as a verified expectation.",
                         "Run only against environments you are authorised to test."]}


def to_md(res):
    out = ["| ID | Operation | Category | Scenario | Expected | Basis |", "|---|---|---|---|---|---|"]
    for i in res["scenarios"]:
        out.append(f"| {i['id']} | {i['operation']} | {i['category']} | {i['scenario']} | {i['expected']} | {i['expected_basis']} |")
    out += ["", "Gaps:"] + [f"- {x['operation']}: {x['gap']}" for x in res["gaps"]]
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("spec"); p.add_argument("--path-filter"); p.add_argument("--format", choices=["json", "md"], default="json")
    a = p.parse_args()
    try:
        spec = load(a.spec)
    except OSError as e:
        sys.exit(json.dumps({"error": str(e)}))
    if not isinstance(spec, dict) or "paths" not in spec:
        sys.exit(json.dumps({"error": "not an OpenAPI document (no 'paths')"}))
    res = run(spec, a.path_filter)
    print(to_md(res) if a.format == "md" else json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
