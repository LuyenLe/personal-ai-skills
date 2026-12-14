#!/usr/bin/env python3
"""opp_calc.py - arithmetic for product-opportunity validation. No benchmarks, no default thresholds.

Subcommands (JSON input unless noted):
  validate FILE      detects the kind (unit / scenarios / sizing / evidence) and checks it
  unit FILE          per-customer contribution, margin, lifetime, LTV, CAC payback, break-even customers
  scenarios FILE     owner-defined scenarios over a horizon: revenue, contribution, acquisition, net
  sizing FILE        bottom-up TAM/SAM/SOM chain from supplied counts (never invents a count)
  evidence FILE      classifies demand evidence on the ladder L0-L4; says whether any willingness-to-pay evidence exists
  interval --n N --k K                      95% Wilson interval for one rate
  gate --n N --k K --success T [--kill L]   compares an observed rate with PRE-SET thresholds (T, L = fractions or ratios)
  needed --p P --threshold T                visitors needed for the Wilson lower bound to reach T if the observed rate is P
  samplesize --p1 R --p2 R [--alpha A] [--power W]   visitors per arm to tell two rates apart
  abtest --a-n N --a-k K --b-n N --b-k K    two-arm comparison (Wilson intervals, Fisher exact p)

Rates are FRACTIONS (0.03 = 3%); a value above 1 is an error, never auto-corrected. null = unknown.
Unit file keys: currency, billing ("period" or "one_time"), price, refund_rate, payment_fee_rate, variable_cost,
  churn_rate, cac, fixed_cost, build_cost, customers.
Scenarios file: currency, fixed_cost, build_cost, periods, shared unit keys, scenarios:[{name, customers, + unit overrides}].
Sizing file: currency, revenue_per_customer_per_year, levels:[{name, count, method, basis, evidence}] ordered large to small.
Evidence file: rows:[{id, kind, n, reached}] kinds are listed by `evidence` when one is unknown.
"""
import argparse, json, math, sys
from statistics import NormalDist

Z95 = NormalDist().inv_cdf(0.975)

LADDER = {
    "like": 0, "comment": 0, "opinion": 0, "share": 0,
    "interview_interest": 1, "survey_intent": 1,
    "waitlist": 2, "email_signup": 2, "booked_call": 2, "prototype_use": 2, "free_trial_use": 2,
    "paid_preorder": 3, "deposit": 3, "loi_with_price": 3, "paid_pilot": 3,
    "repeat_payment": 4, "renewal": 4,
}
LEVEL_NAME = {0: "L0 opinion (costs the person nothing)", 1: "L1 stated intent (hypothetical, costs nothing)",
              2: "L2 behaviour that costs time or contact details (not money)",
              3: "L3 commitment of money or a priced written commitment", 4: "L4 repeated payment"}
EVID_LABELS = {"FACT", "INFERENCE", "ASSUMPTION", "HYPOTHESIS", "UNKNOWN", "owner-supplied"}


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as fh:
            d = json.load(fh)
    except Exception as e:  # noqa
        print(f"E_INPUT cannot read {path}: {e}")
        sys.exit(2)
    if not isinstance(d, dict):
        print("E_INPUT top level must be an object")
        sys.exit(2)
    return d


def num(d, k):
    v = d.get(k)
    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(f"{k} must be a number or null, got {v!r}")
    if not math.isfinite(float(v)):
        raise ValueError(f"{k} must be a finite number, got {v!r}")
    return float(v)


def f(x, nd=2):
    return "UNKNOWN" if x is None else f"{x:,.{nd}f}"


def pct(x):
    return "UNKNOWN" if x is None else f"{x*100:.2f}%"


def frac(x):
    if isinstance(x, str) and "/" in x:
        n, d = x.split("/", 1)
        return float(n) / float(d)
    return float(x)


RATE_KEYS = ["refund_rate", "payment_fee_rate", "churn_rate"]
MONEY_KEYS = ["price", "variable_cost", "cac", "fixed_cost", "build_cost"]
UNIT_KEYS = set(RATE_KEYS + MONEY_KEYS + ["customers", "currency", "billing", "id", "name", "note"])


def check_unit(d, label=""):
    errs, warns = [], []
    p = label + ": " if label else ""
    try:
        v = {k: num(d, k) for k in RATE_KEYS + MONEY_KEYS + ["customers"]}
    except ValueError as e:
        return [f"E_TYPE {p}{e}"], [], {}
    for k in RATE_KEYS:
        x = v[k]
        if x is None:
            continue
        if x < 0:
            errs.append(f"E_NEGATIVE {p}{k}={x:g}")
        elif x > 1:
            errs.append(f"E_RATE_NOT_FRACTION {p}{k}={x:g} is above 1; rates are fractions (0.05 = 5%). Ask the owner whether {x:g}% was meant; not auto-corrected")
    for k in MONEY_KEYS + ["customers"]:
        x = v[k]
        if x is not None and x < 0:
            errs.append(f"E_NEGATIVE {p}{k}={x:g}")
    if v["price"] == 0:
        warns.append(f"W_ZERO_PRICE {p}price is 0: contribution cannot be positive")
    b = d.get("billing", "period")
    if b not in ("period", "one_time"):
        errs.append(f"E_BILLING {p}billing must be 'period' or 'one_time', got {b!r}")
    if b == "one_time" and v["churn_rate"] is not None:
        warns.append(f"W_CHURN_IGNORED {p}churn_rate is ignored for one_time billing")
    for k in d:
        if k not in UNIT_KEYS and k not in ("scenarios", "periods"):
            warns.append(f"W_UNKNOWN_KEY {p}{k} is not a recognised field and is ignored (typo?)")
    return errs, warns, v


def contribution(v):
    """(contribution per customer-period or None, list of missing keys)."""
    miss = [k for k in ("price", "refund_rate", "payment_fee_rate", "variable_cost") if v.get(k) is None]
    if miss:
        return None, miss
    net_rev = v["price"] * (1 - v["refund_rate"])
    return net_rev * (1 - v["payment_fee_rate"]) - v["variable_cost"], []


def cmd_unit(a):
    d = load(a.file)
    errs, warns, v = check_unit(d)
    for w in warns:
        print(w)
    if errs:
        for e in errs:
            print(e)
        print("STOP: fix E_ lines with the owner before any analysis")
        return 1
    cur = d.get("currency") or "UNKNOWN-CURRENCY"
    one = d.get("billing", "period") == "one_time"
    unit = "sale" if one else "customer-period"
    print(f"CURRENCY {cur}  BILLING {'one_time' if one else 'period'}")
    c, miss = contribution(v)
    if c is None:
        print("UNKNOWN contribution: missing " + ", ".join(miss) + " (0 is a valid value when the owner confirms there is none; null means not known)")
    else:
        net_rev = v["price"] * (1 - v["refund_rate"])
        print(f"ASSUMPTION contribution = price x (1 - refund_rate) x (1 - payment_fee_rate) - variable_cost; founder time and shared fixed cost are not in it")
        print(f"NET REVENUE PER {unit.upper()} (after refunds) {f(net_rev)}")
        print(f"CONTRIBUTION PER {unit.upper()} {f(c)}")
        if v["price"]:
            print(f"CONTRIBUTION MARGIN (contribution / price) {pct(c/v['price'])}")
    if c is not None and c <= 0:
        print(f"NEGATIVE OR ZERO CONTRIBUTION: every additional {unit} loses {f(-c)} or breaks even at best; volume does not repair it. Lifetime value, payback and break-even customers are not meaningful until price or variable cost changes")
        return 0
    life = None
    if not one:
        ch = v["churn_rate"]
        if ch is None:
            print("UNKNOWN churn_rate: lifetime and LTV cannot be computed. Early cohorts are small: measure churn from real paying customers before quoting LTV")
        elif ch == 0:
            print("NO FINITE LIFETIME: churn_rate is 0, which a few observed periods cannot show; LTV is not computed")
        else:
            life = 1 / ch
            print(f"ASSUMPTION constant churn each period; lifetime = 1 / churn_rate; undiscounted; an observed churn from few customers is noisy (use interval)")
            print(f"IMPLIED LIFETIME (periods) {f(life)}")
    ltv = c if one else (None if (c is None or life is None) else c * life)
    if c is not None and (one or life is not None):
        print(f"LTV (contribution, undiscounted) {f(ltv)}")
    cac = v["cac"]
    if cac is None:
        print("UNKNOWN cac: payback and LTV/CAC cannot be computed. Founder time spent selling is a cost: price it or say it is excluded")
    elif c is not None:
        print(f"CAC {f(cac)}")
        if cac == 0:
            print("W_ZERO_CAC cac is 0: confirm whether founder time or paid effort is excluded, or whether the value is missing (use null)")
        print(f"{'SALES' if one else 'PERIODS'} TO PAY BACK CAC (cac / contribution) {f(cac/c)}")
        if ltv is not None and cac > 0:
            print(f"LTV / CAC {f(ltv/cac)}  (arithmetic only; no benchmark is applied)")
            if ltv < cac:
                print("W_LTV_BELOW_CAC LTV is below CAC: each acquired customer returns less contribution than it cost to acquire, so BREAK-EVEN and NET PER PERIOD lines (before CAC) overstate; run scenarios for net after acquisition cost")
    if v["fixed_cost"] is not None and c is not None:
        print(f"BREAK-EVEN PAYING CUSTOMERS PER PERIOD (fixed_cost / contribution; before CAC and build cost) {f(v['fixed_cost']/c,1)}")
    elif v["fixed_cost"] is None:
        print("UNKNOWN fixed_cost: break-even customers cannot be computed")
    n, b = v["customers"], v["build_cost"]
    if c is not None and n is not None and v["fixed_cost"] is not None and b is not None:
        net = n * c - v["fixed_cost"]
        print(f"NET PER PERIOD AT {f(n,0)} PAYING CUSTOMERS (before CAC) {f(net)}")
        if b == 0:
            print("BUILD COST 0: nothing to recover")
        elif net > 0:
            print(f"PERIODS TO RECOVER BUILD COST (build_cost / net per period) {f(b/net,1)}")
        else:
            print("BUILD COST NOT RECOVERED: net per period is zero or negative at that customer count")
    if one:
        print("NOTE one_time billing: customers here are sales per period, while scenarios counts sales over the whole horizon; the two commands are not comparable")
    print("NOTE inputs are the owner's (or pilot data); the output is arithmetic on them, not a forecast")
    return 0


def cmd_scenarios(a):
    d = load(a.file)
    scs = d.get("scenarios")
    if not isinstance(scs, list) or not scs or not all(isinstance(s, dict) for s in scs):
        print("E_INPUT scenarios must be a non-empty list of objects")
        return 2
    try:
        per = num(d, "periods")
        fixed = num(d, "fixed_cost")
        build = num(d, "build_cost")
    except ValueError as e:
        print(f"E_TYPE {e}")
        return 2
    if per is None or per <= 0 or per != int(per):
        print("E_INPUT periods must be a positive whole number (the owner's horizon)")
        return 2
    bad = False
    base = {k: d.get(k) for k in UNIT_KEYS if k in d}
    cur = d.get("currency") or "UNKNOWN-CURRENCY"
    print(f"CURRENCY {cur}  HORIZON {per:.0f} periods")
    print("ASSUMPTION customers are constant from period 1 (no ramp); churn is replaced by new customers, each costing CAC; contribution = price x (1 - refund) x (1 - fee) - variable_cost; build_cost and fixed_cost are the owner's")
    parsed = []
    for i, s in enumerate(scs):
        name = str(s.get("name", f"scenario{i+1}"))
        merged = dict(base)
        merged.update({k: s[k] for k in s if k not in ("name",)})
        errs, warns, v = check_unit(merged, name)
        try:
            n = num(s, "customers")
        except ValueError as e:
            errs.append(f"E_TYPE {name}: {e}")
            n = None
        if n is not None and n < 0:
            errs.append(f"E_NEGATIVE {name}: customers={n:g}")
        for w in warns:
            print(w)
        for e in errs:
            print(e)
            bad = True
        parsed.append((name, v, n, merged.get("billing", "period")))
    if bad:
        print("STOP: fix E_ lines with the owner before comparing scenarios")
        return 1
    for name, v, n, billing in parsed:
        c, miss = contribution(v)
        print(f"--- {name}")
        if n is None:
            print("UNKNOWN customers: scenario cannot be computed")
            continue
        if c is None:
            print("UNKNOWN contribution: missing " + ", ".join(miss))
            continue
        P = per
        one = billing == "one_time"
        mult = 1 if one else P
        if c <= 0:
            print(f"NEGATIVE OR ZERO CONTRIBUTION {f(c)} per {'sale' if one else 'customer-period'}: more customers do not repair it; scenario not computed. Ask which input is wrong")
            continue
        print(f"CUSTOMERS {f(n,0)}  CONTRIBUTION PER {'SALE' if one else 'CUSTOMER-PERIOD'} {f(c)}")
        net_rev = n * v["price"] * (1 - v["refund_rate"]) * mult
        contr = n * c * mult
        print(f"NET REVENUE OVER HORIZON {f(net_rev)}")
        print(f"CONTRIBUTION OVER HORIZON {f(contr)}")
        fixed_s, build_s = v["fixed_cost"], v["build_cost"]
        if one:
            print("NOTE one_time billing: CUSTOMERS means total sales over the whole horizon; fixed cost is still per period")
        fx = None if fixed_s is None else fixed_s * P
        print(f"FIXED COST OVER HORIZON {f(fx)}")
        print(f"BUILD COST {f(build_s)}")
        ch = 0.0 if one else v["churn_rate"]
        cac = v["cac"]
        if cac is None:
            acq = None
            print("UNKNOWN cac: acquisition cost excluded")
        elif ch is None:
            acq = n * cac
            print("UNKNOWN churn_rate: replacement customers are NOT counted, so acquisition cost is understated and net is overstated")
        else:
            acq_n = n + n * ch * P
            acq = acq_n * cac
            print(f"CUSTOMERS ACQUIRED OVER HORIZON (initial + replacement of churn) {f(acq_n,1)}")
        print(f"ACQUISITION COST OVER HORIZON {f(acq)}")
        if None in (fx, build_s, acq):
            part = contr - (fx or 0) - (build_s or 0) - (acq or 0)
            print(f"UNKNOWN net: at least one of fixed_cost, build_cost, acquisition is unknown. PARTIAL NET (known items only, overstated if costs are missing) {f(part)}")
        else:
            net = contr - fx - build_s - acq
            print(f"NET OVER HORIZON (contribution - fixed - build - acquisition) {f(net)}")
            print(f"COVERS ALL COSTS WITHIN HORIZON {'YES' if net >= 0 else 'NO'}")
            if not one and fixed_s is not None and n * c < fixed_s:
                print(f"BELOW BREAK-EVEN PER PERIOD: contribution per period {f(n*c)} is below fixed cost per period {f(fixed_s)}; no horizon length covers fixed cost at this customer count")
    print("NOTE scenarios are the owner's what-ifs (or labelled ILLUSTRATION); none is a forecast and none carries a probability")
    return 0


def cmd_sizing(a):
    d = load(a.file)
    levels = d.get("levels")
    if not isinstance(levels, list) or not levels or not all(isinstance(x, dict) for x in levels):
        print("E_INPUT levels must be a non-empty list of objects")
        return 2
    try:
        rev = num(d, "revenue_per_customer_per_year")
    except ValueError as e:
        print(f"E_TYPE {e}")
        return 2
    if rev is not None and rev < 0:
        print("E_NEGATIVE revenue_per_customer_per_year")
        return 1
    cur = d.get("currency") or "UNKNOWN-CURRENCY"
    print(f"CURRENCY {cur}  REVENUE PER CUSTOMER PER YEAR {f(rev)}")
    prev = None
    bad = False
    rows = []
    for i, lv in enumerate(levels):
        name = str(lv.get("name", f"level{i+1}"))
        try:
            c = num(lv, "count")
        except ValueError as e:
            print(f"E_TYPE {name}: {e}")
            return 2
        if c is not None and (c < 0 or c != int(c)):
            print(f"E_COUNT {name}: count must be a non-negative whole number, got {c:g}")
            bad = True
        ev = lv.get("evidence")
        if ev is not None and ev not in EVID_LABELS:
            print(f"E_EVIDENCE {name}: evidence must be one of {sorted(EVID_LABELS)}, got {ev!r}")
            bad = True
        m = lv.get("method")
        if m is not None and m not in ("bottom_up", "top_down"):
            print(f"E_METHOD {name}: method must be bottom_up or top_down, got {m!r}")
            bad = True
        if prev is not None and c is not None and prev[1] is not None and c > prev[1]:
            print(f"E_ORDER {name} count {c:g} is above {prev[0]} count {prev[1]:g}; levels must run from larger to smaller")
            bad = True
        rows.append((name, c, ev, m, lv.get("basis")))
        if c is not None:
            prev = (name, c)
    if bad:
        print("STOP: fix E_ lines with the owner first")
        return 1
    last = None
    for name, c, ev, m, basis in rows:
        r = None if (c is None or rev is None) else c * rev
        print(f"{name}: COUNT {f(c,0)}  ANNUAL REVENUE AT THAT COUNT {f(r,0)}  EVIDENCE {ev or 'UNKNOWN'}")
        if c is None:
            print(f"UNKNOWN {name}: no count supplied; do not estimate it. Fill it by counting from a named source")
        if not basis:
            print(f"W_NO_BASIS {name}: no basis stated (who counted, what, when)")
        if ev not in ("FACT",) and c is not None:
            print(f"W_EVIDENCE {name}: evidence is {ev or 'UNKNOWN'}, not FACT; treat the figure as owner-supplied UNVERIFIED")
        if m == "top_down" and last is None:
            print(f"W_TOPDOWN {name}: a recalled or top-down total is not a count of buyers; give a sourced count and the basis (who counted what, when)")
        elif m == "top_down":
            print(f"W_TOPDOWN {name}: a share of a larger market is not a sales plan; a bottom-up basis (reachable people x conversion x price, with sources) is needed")
        if last is not None and last[1] and c is not None:
            print(f"  IMPLIED SHARE OF {last[0]} (arithmetic only) {pct(c/last[1])}")
        elif last is not None and last[1] is None and c is not None:
            print(f"W_GAP {name}: the level above ({last[0]}) is UNKNOWN; this count is not bounded by it and no share is printed")
        last = (name, c)
    if rev is None:
        print("UNKNOWN revenue_per_customer_per_year: revenue columns cannot be computed")
    print("NOTE the chain multiplies supplied counts; it adds no data. A larger market is not evidence of demand")
    return 0


def cmd_evidence(a):
    d = load(a.file)
    rows = d.get("rows")
    if not isinstance(rows, list) or not rows or not all(isinstance(x, dict) for x in rows):
        print("E_INPUT rows must be a non-empty list of objects")
        return 2
    bad = False
    tot = {i: 0 for i in range(5)}
    parsed = []
    for i, r in enumerate(rows):
        rid = str(r.get("id", f"row{i+1}"))
        kind = r.get("kind")
        if kind not in LADDER:
            print(f"E_KIND {rid}: unknown kind {kind!r}. Valid kinds: {', '.join(sorted(LADDER))}")
            bad = True
            continue
        try:
            n = num(r, "n")
            reached = num(r, "reached")
        except ValueError as e:
            print(f"E_TYPE {rid}: {e}")
            bad = True
            continue
        if n is None or n < 0 or n != int(n):
            print(f"E_COUNT {rid}: n must be a non-negative whole number")
            bad = True
            continue
        if reached is not None and (reached < n or reached != int(reached) or reached <= 0):
            print(f"E_REACHED {rid}: reached must be a whole number at least n (got n={n:g}, reached={reached:g})")
            bad = True
            continue
        parsed.append((rid, kind, int(n), None if reached is None else int(reached)))
    if bad:
        print("STOP: fix E_ lines with the owner first")
        return 1
    for rid, kind, n, reached in parsed:
        lvl = LADDER[kind]
        tot[lvl] += n
        line = f"{rid}: {kind} n={n} -> {LEVEL_NAME[lvl]}"
        if reached is not None:
            lo, hi = wilson(n, reached)
            line += f"  RATE {n}/{reached} = {pct(n/reached)}  95% WILSON INTERVAL {pct(lo)} to {pct(hi)}"
        print(line)
    for i in range(5):
        print(f"TOTAL {LEVEL_NAME[i]}: {tot[i]}")
    print("NOTE TOTAL lines add rows; the same people can appear in several rows (a waitlist member who also booked a call), so a total counts events, not distinct people")
    wtp = tot[3] + tot[4]
    if wtp == 0:
        print("NO WILLINGNESS-TO-PAY EVIDENCE: nobody has paid, deposited or signed a priced commitment (L3-L4 total 0). Likes, comments, stated intent, waitlists and sign-ups show interest, not willingness to pay")
    else:
        print(f"WILLINGNESS-TO-PAY EVIDENCE PRESENT: {wtp} L3-L4 event(s). Read them with the number reached, the price shown and who the people are (friends and family count as weak)")
    print("NOTE the ladder is professional practice for ordering evidence strength, not a statistical test; counts from one channel can be non-independent")
    return 0


def wilson(k, n, z=Z95):
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(max(0.0, p * (1 - p) / n + z * z / (4 * n * n))) / den
    return max(0.0, c - h), min(1.0, c + h)


def fisher_two_sided(a, b, c, d):
    n1, n2, k = a + b, c + d, a + c
    n = n1 + n2
    lo, hi = max(0, k - n2), min(n1, k)
    if n <= 4000:
        den = math.comb(n, k)

        def pr(x):
            return math.comb(n1, x) * math.comb(n2, k - x) / den
        tol = 1e-9
    else:
        lg = math.lgamma
        base = lg(n1 + 1) + lg(n2 + 1) + lg(k + 1) + lg(n - k + 1) - lg(n + 1)

        def pr(x):
            return math.exp(base - lg(x + 1) - lg(n1 - x + 1) - lg(k - x + 1) - lg(n2 - k + x + 1))
        tol = 1e-7
    p0 = pr(a)
    return min(1.0, sum(q for q in (pr(x) for x in range(lo, hi + 1)) if q <= p0 * (1 + tol)))


def check_nk(n, k, nm=""):
    if n <= 0 or k < 0 or k > n:
        print(f"E_INPUT {nm}need n > 0 and 0 <= k <= n (got n={n}, k={k})")
        return False
    return True


def cmd_interval(a):
    if not check_nk(a.n, a.k):
        return 2
    lo, hi = wilson(a.k, a.n)
    print(f"RATE {a.k}/{a.n} = {pct(a.k/a.n)}")
    print(f"95% WILSON INTERVAL {pct(lo)} to {pct(hi)}")
    print("NOTE the interval describes sampling noise only; it does not cover a biased sample (friends, one channel, one week) or change over time")
    return 0


def cmd_gate(a):
    if not check_nk(a.n, a.k):
        return 2
    try:
        T = frac(a.success)
        L = None if a.kill is None else frac(a.kill)
    except (ValueError, ZeroDivisionError):
        print("E_INPUT thresholds must be fractions like 0.03 or ratios like 3/100")
        return 2
    if not 0 < T < 1 or (L is not None and not 0 < L < 1):
        print("E_INPUT thresholds must be strictly between 0 and 1")
        return 2
    if L is not None and L > T:
        print(f"E_INPUT kill threshold {L:g} is above success threshold {T:g}")
        return 2
    lo, hi = wilson(a.k, a.n)
    print(f"OBSERVED {a.k}/{a.n} = {pct(a.k/a.n)}  95% WILSON INTERVAL {pct(lo)} to {pct(hi)}")
    print(f"PRE-SET SUCCESS THRESHOLD {pct(T)}" + (f"  PRE-SET KILL THRESHOLD {pct(L)}" if L is not None else "  (no kill threshold given)"))
    if lo >= T:
        print("SUCCESS CRITERION MET: the whole 95% interval is at or above the success threshold")
    elif L is not None and hi < L:
        print("KILL CRITERION MET: the whole 95% interval is below the kill threshold")
    elif hi < T and L is None:
        print("SUCCESS CRITERION NOT MET: the whole 95% interval is below the success threshold (no kill threshold was set, so no kill verdict)")
    elif hi < T and lo >= L:
        print("IN-BETWEEN ZONE: the whole 95% interval is below the success threshold and at or above the kill threshold; apply the rule the owner fixed in advance for this case")
    elif hi < T:
        print("SUCCESS CRITERION NOT MET and KILL NOT SHOWN: the whole 95% interval is below the success threshold but includes values below the kill threshold; more data is needed to kill")
    else:
        print("INCONCLUSIVE: the interval includes values on both sides of at least one threshold; a decision needs more data or a rule fixed in advance for this case")
    print("NOTE thresholds and sample size must be fixed BEFORE the test; looking repeatedly and stopping when the number looks good invalidates the interval. The unit measured (visit to sign-up, visit to payment) decides what kind of evidence this is (see evidence)")
    return 0


def cmd_needed(a):
    try:
        P, T = frac(a.p), frac(a.threshold)
    except (ValueError, ZeroDivisionError):
        print("E_INPUT p and threshold must be fractions like 0.04 or ratios like 4/100")
        return 2
    if not (0 < P < 1 and 0 < T < 1):
        print("E_INPUT p and threshold must be strictly between 0 and 1")
        return 2
    if getattr(a, "kill", False):
        if P >= T:
            print(f"E_INPUT with --kill, p ({P:g}) must be below the kill threshold ({T:g})")
            return 2

        def upper(n):
            z = Z95
            den = 1 + z * z / n
            c = (P + z * z / (2 * n)) / den
            h = z * math.sqrt(P * (1 - P) / n + z * z / (4 * n * n)) / den
            return c + h
        hi = 1
        while upper(hi) >= T:
            hi *= 2
            if hi > 10**9:
                print("E_INPUT no feasible n below 1e9")
                return 2
        lo = hi // 2 or 1
        while lo < hi:
            mid = (lo + hi) // 2
            if upper(mid) < T:
                hi = mid
            else:
                lo = mid + 1
        print("ASSUMPTION the observed rate equals p exactly; 95% Wilson upper bound; one look at a pre-set n")
        print(f"VISITORS NEEDED {lo}  so that the upper bound falls below the kill threshold {pct(T)} if the observed rate is {pct(P)}")
        print("NOTE n is for the guessed rate p: if the observed rate is lower than p, fewer visitors can already show a kill; if it is higher, more are needed")
        return 0
    if P <= T:
        print(f"E_INPUT p ({P:g}) must be above the threshold ({T:g}); an interval cannot clear a threshold that the observed rate does not exceed. For a kill threshold use --kill with p below it")
        return 2

    def lower(n):
        z = Z95
        den = 1 + z * z / n
        c = (P + z * z / (2 * n)) / den
        h = z * math.sqrt(P * (1 - P) / n + z * z / (4 * n * n)) / den
        return c - h
    lo, hi = 1, 1
    while lower(hi) < T:
        hi *= 2
        if hi > 10**9:
            print("E_INPUT no feasible n below 1e9")
            return 2
    lo = hi // 2 or 1
    while lo < hi:
        mid = (lo + hi) // 2
        if lower(mid) >= T:
            hi = mid
        else:
            lo = mid + 1
    print("ASSUMPTION the observed rate equals p exactly; 95% Wilson lower bound; one look at a pre-set n")
    print(f"VISITORS NEEDED {lo}  so that the lower bound reaches {pct(T)} if the observed rate is {pct(P)}")
    print("NOTE p is the owner's guess of the true rate; n is a minimum: even if the true rate equals p, the observed rate falls below p in many repeated tests and the bound then misses the threshold. If the true rate is lower, more visitors are needed. Convert visitors to days only with the owner's traffic figure")
    return 0


def cmd_samplesize(a):
    try:
        p1, p2 = frac(a.p1), frac(a.p2)
    except (ValueError, ZeroDivisionError):
        print("E_INPUT p1/p2 must be a fraction like 0.03 or a ratio like 14/380")
        return 2
    for nm, x in (("p1", p1), ("p2", p2)):
        if not 0 < x < 1:
            print(f"E_INPUT {nm} must be strictly between 0 and 1 (got {x})")
            return 2
    if p1 == p2:
        print("E_INPUT p1 equals p2: no difference to detect")
        return 2
    if not (0 < a.alpha < 1 and 0 < a.power < 1):
        print("E_INPUT alpha and power must be fractions between 0 and 1")
        return 2
    za = NormalDist().inv_cdf(1 - a.alpha / 2)
    zb = NormalDist().inv_cdf(a.power)
    pbar = (p1 + p2) / 2
    n = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p1 - p2) ** 2
    print(f"ASSUMPTION two-sided test, alpha={a.alpha:g}, power={a.power:g} (conventions, not facts); normal approximation")
    print(f"VISITORS NEEDED PER ARM {math.ceil(n)}  to detect {p1*100:.4g}% vs {p2*100:.4g}%")
    if min(p1, p2) * n < 10:
        print("W_SMALL_EXPECTED_COUNTS expected conversions in the smaller-rate arm are below 10; treat the figure as rough")
    print(f"VISITORS NEEDED IN TOTAL {2*math.ceil(n)}")
    return 0


def cmd_abtest(a):
    for nm, n, k in (("A", a.a_n, a.a_k), ("B", a.b_n, a.b_k)):
        if not check_nk(n, k, f"arm {nm}: "):
            return 2
    pa, pb = a.a_k / a.a_n, a.b_k / a.b_n
    print(f"ARM A {a.a_k}/{a.a_n} = {pct(pa)}   ARM B {a.b_k}/{a.b_n} = {pct(pb)}")
    for nm, k, n in (("A", a.a_k, a.a_n), ("B", a.b_k, a.b_n)):
        lo, hi = wilson(k, n)
        print(f"ARM {nm} 95% WILSON INTERVAL {pct(lo)} to {pct(hi)}")
    print(f"DIFFERENCE B minus A {(pb-pa)*100:+.2f} percentage points")
    print(f"FISHER EXACT TWO-SIDED P {fisher_two_sided(a.a_k, a.a_n - a.a_k, a.b_k, a.b_n - a.b_k):.4f}")
    print("NOTE one comparison only; several comparisons or repeated looks invalidate the printed p. Traffic differences between arms are not controlled by this arithmetic")
    return 0


def _validated(kind, fn, a):
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fn(a)
    out = buf.getvalue()
    print(out, end="")
    lines = out.splitlines()
    ne = sum(1 for x in lines if x.lstrip().startswith("E_") or ": E_" in x)
    nw = sum(1 for x in lines if x.lstrip().startswith("W_"))
    print(f"VALIDATE ({kind}): {ne} error(s), {nw} warning(s)  (the analysis above was printed by the {kind} command)")
    return rc


def cmd_validate(a):
    d = load(a.file)
    errs, warns = [], []
    if "levels" in d:
        return _validated("sizing", cmd_sizing, a)
    if "rows" in d:
        return _validated("evidence", cmd_evidence, a)
    if "scenarios" in d:
        return _validated("scenarios", cmd_scenarios, a)
    kind = "unit"
    errs, warns, _ = check_unit(d)
    for e in errs:
        print(e)
    for w in warns:
        print(w)
    print(f"VALIDATE ({kind}): {len(errs)} error(s), {len(warns)} warning(s)")
    return 1 if errs else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("validate", cmd_validate), ("unit", cmd_unit), ("scenarios", cmd_scenarios),
                     ("sizing", cmd_sizing), ("evidence", cmd_evidence)):
        p = sp.add_parser(name)
        p.add_argument("file")
        p.set_defaults(fn=fn)
    p = sp.add_parser("interval")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--k", type=int, required=True)
    p.set_defaults(fn=cmd_interval)
    p = sp.add_parser("gate")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--k", type=int, required=True)
    p.add_argument("--success", required=True)
    p.add_argument("--kill")
    p.set_defaults(fn=cmd_gate)
    p = sp.add_parser("needed")
    p.add_argument("--p", required=True)
    p.add_argument("--threshold", required=True)
    p.add_argument("--kill", action="store_true", help="treat --threshold as a kill threshold: n so the Wilson upper bound falls below it, p must be below it")
    p.set_defaults(fn=cmd_needed)
    p = sp.add_parser("samplesize")
    p.add_argument("--p1", required=True)
    p.add_argument("--p2", required=True)
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)
    p.set_defaults(fn=cmd_samplesize)
    p = sp.add_parser("abtest")
    for k in ("a-n", "a-k", "b-n", "b-k"):
        p.add_argument("--" + k, type=int, required=True)
    p.set_defaults(fn=cmd_abtest)
    a = ap.parse_args()
    sys.exit(a.fn(a) or 0)


if __name__ == "__main__":
    main()
