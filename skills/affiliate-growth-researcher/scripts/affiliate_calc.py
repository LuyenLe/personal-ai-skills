#!/usr/bin/env python3
"""affiliate_calc.py - arithmetic for affiliate economics and experiments.

Subcommands (JSON input unless noted):
  validate FILE
  funnel FILE
  breakeven FILE
  series FILE
  abtest --a-clicks N --a-orders N --b-clicks N --b-orders N
  samplesize --p1 R --p2 R [--alpha A] [--power P]   (R = 0.03 or a ratio like 14/380)
  interval --clicks N --orders N        (95% Wilson interval for one rate)
  compare FILE                          (JSON {"products":[{"id":..., funnel keys}]}: net contribution per product, UNKNOWN last)

JSON keys (all optional, null = unknown): currency, impressions, reach, clicks, orders, ctr, click_to_order,
cancel_refund_rate, commission_rate, avg_order_value, commission_per_order, content_cost, other_cost,
commission_approved, commission_received. series rows: period, clicks, orders, approved_orders,
commission_projected, commission_approved, commission_received, cost, impressions.

Rates are FRACTIONS (0.03 = 3%). A value above 1 is an error, never auto-corrected.
Missing values are null. Nothing here is a benchmark: no thresholds are invented.
"""
import argparse, json, math, sys
from statistics import NormalDist

Z95 = NormalDist().inv_cdf(0.975)


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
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


RATE_KEYS = ["ctr", "click_to_order", "cancel_refund_rate", "commission_rate"]
COUNT_KEYS = ["impressions", "reach", "clicks", "orders"]
MONEY_KEYS = ["commission_per_order", "avg_order_value", "content_cost", "other_cost",
              "commission_approved", "commission_received"]
KNOWN_KEYS = set(RATE_KEYS + COUNT_KEYS + MONEY_KEYS + ["currency", "id", "name", "note"])


def validate_obj(d):
    errs, warns = [], []
    try:
        vals = {k: num(d, k) for k in RATE_KEYS + COUNT_KEYS + MONEY_KEYS}
    except ValueError as e:
        return [f"E_TYPE {e}"], []
    for k in RATE_KEYS:
        v = vals[k]
        if v is None:
            continue
        if v < 0:
            errs.append(f"E_NEGATIVE {k}={v}")
        elif v > 1:
            errs.append(f"E_RATE_NOT_FRACTION {k}={v:g} is above 1; rates must be fractions (0.03 = 3%). Ask the owner whether {v:g}% was meant; not auto-corrected")
    for k in COUNT_KEYS + MONEY_KEYS:
        v = vals[k]
        if v is not None and v < 0:
            errs.append(f"E_NEGATIVE {k}={v}")
    if "products" in d:
        warns.append("W_PRODUCTS_LIST this file has a 'products' list: use the compare subcommand, or one product per file for funnel/breakeven (funnel ignores the list)")
    for k in d:
        if k not in KNOWN_KEYS and k != "products":
            warns.append(f"W_UNKNOWN_KEY {k} is not a recognised field and is ignored (typo?)")
    imp, reach, clk, od = (vals[k] for k in ("impressions", "reach", "clicks", "orders"))
    if imp is not None and clk is not None and vals["ctr"] is not None and abs(clk - imp * vals["ctr"]) > 0.005 * max(clk, 1) + 0.5:
        warns.append(f"W_INCONSISTENT clicks={clk:g} but impressions x ctr = {imp * vals['ctr']:g}; measured clicks are used, ctr is ignored by funnel")
    if clk is not None and od is not None and vals["click_to_order"] is not None and abs(od - clk * vals["click_to_order"]) > 0.005 * max(od, 1) + 0.5:
        warns.append(f"W_INCONSISTENT orders={od:g} but clicks x click_to_order = {clk * vals['click_to_order']:g}; measured orders are used, click_to_order is ignored by funnel")
    if imp is not None and reach is not None and reach > imp:
        warns.append(f"W_REACH_GT_IMPRESSIONS reach={reach:g} > impressions={imp:g}")
    if imp is not None and clk is not None and clk > imp:
        errs.append(f"E_CLICKS_GT_IMPRESSIONS clicks={clk:g} > impressions={imp:g}")
    if clk is not None and od is not None and od > clk:
        warns.append(f"W_ORDERS_GT_CLICKS orders={od:g} > clicks={clk:g} (possible multi-item orders, cookie/attribution window effects or a unit slip; ask)")
    if vals["commission_per_order"] is not None and (vals["avg_order_value"] is not None or vals["commission_rate"] is not None):
        warns.append("W_COMMISSION_TWO_WAYS commission_per_order is given together with avg_order_value/commission_rate; commission_per_order is used")
    if (vals["avg_order_value"] is None) != (vals["commission_rate"] is None) and vals["commission_per_order"] is None:
        warns.append("W_COMMISSION_INCOMPLETE avg_order_value and commission_rate must both be given to derive commission per order")
    if clk is not None and od is not None and clk == 0 and od > 0:
        errs.append("E_ORDERS_WITHOUT_CLICKS")
    return errs, warns


def derive(d):
    """Return dict of derived funnel numbers with None for unknown and a list of notes."""
    notes = []
    v = {k: num(d, k) for k in RATE_KEYS + COUNT_KEYS + MONEY_KEYS}
    clicks = v["clicks"]
    if clicks is None and v["impressions"] is not None and v["ctr"] is not None:
        clicks = v["impressions"] * v["ctr"]
        notes.append("CLICKS = impressions x ctr (projected, not measured)")
    orders = v["orders"]
    if orders is None and clicks is not None and v["click_to_order"] is not None:
        orders = clicks * v["click_to_order"]
        notes.append("ORDERS = clicks x click_to_order (projected, not measured)")
    cancel = v["cancel_refund_rate"]
    approved = None if (orders is None or cancel is None) else orders * (1 - cancel)
    cpo = v["commission_per_order"]
    if cpo is None and v["avg_order_value"] is not None and v["commission_rate"] is not None:
        cpo = v["avg_order_value"] * v["commission_rate"]
        notes.append("COMMISSION PER ORDER = avg_order_value x commission_rate (assumes the whole order value earns that rate; category caps, exclusions and fees UNKNOWN unless owner gives them)")
    return v, clicks, orders, approved, cpo, notes


def cmd_validate(a):
    d = load(a.file)
    errs, warns = validate_obj(d)
    for e in errs:
        print(e)
    for w in warns:
        print(w)
    print(f"VALIDATE: {len(errs)} error(s), {len(warns)} warning(s)")
    return 1 if errs else 0


def cmd_funnel(a):
    d = load(a.file)
    errs, warns = validate_obj(d)
    for w in warns:
        print(w)
    if errs:
        for e in errs:
            print(e)
        print("STOP: fix E_ lines with the owner before any analysis")
        return 1
    v, clicks, orders, approved, cpo, notes = derive(d)
    cur = d.get("currency") or "UNKNOWN-CURRENCY"
    print(f"CURRENCY {cur}")
    for n in notes:
        print("ASSUMPTION " + n)
    print(f"IMPRESSIONS {f(v['impressions'],0)}  REACH {f(v['reach'],0)}")
    print(f"CLICKS {f(clicks,1)}")
    if v["impressions"] and v["clicks"] is not None:
        print(f"CTR (measured, clicks / impressions) {pct(v['clicks']/v['impressions'])}")
    print(f"ORDERS (placed) {f(orders,2)}")
    if v["clicks"] and v["orders"] is not None:
        print(f"CLICK-TO-ORDER (measured, orders / clicks) {pct(v['orders']/v['clicks'])}")
    print(f"CANCEL/REFUND RATE {pct(v['cancel_refund_rate'])}")
    print(f"APPROVED ORDERS {f(approved,2)}")
    print(f"COMMISSION PER ORDER {f(cpo)}")
    gross = None if (orders is None or cpo is None) else orders * cpo
    after = None if (approved is None or cpo is None) else approved * cpo
    print(f"COMMISSION BEFORE CANCELLATION (projected) {f(gross)}")
    print(f"COMMISSION AFTER CANCELLATION (projected) {f(after)}")
    print(f"COMMISSION APPROVED (owner-reported) {f(v['commission_approved'])}")
    print(f"COMMISSION RECEIVED (owner-reported) {f(v['commission_received'])}")
    if v["commission_received"] is None:
        print("UNKNOWN commission_received: projected commission is NOT income; payout date, minimum payout and clawbacks UNKNOWN unless owner gives them")
    elif after is not None:
        print(f"RECEIVED minus PROJECTED-AFTER-CANCELLATION {f(v['commission_received']-after)}")
    rpc = None if (after is None or not clicks) else after / clicks
    print(f"PROJECTED COMMISSION PER CLICK (after cancellation) {f(rpc,4)}")
    costs = [x for x in (v["content_cost"], v["other_cost"]) if x is not None]
    unknown_cost = v["content_cost"] is None or v["other_cost"] is None
    total_cost = sum(costs) if costs else None
    print(f"TOTAL COST (content_cost + other_cost) {f(total_cost)}")
    if unknown_cost:
        print("UNKNOWN cost: content_cost and/or other_cost is null; net contribution below is not complete. Time of the owner is not priced unless the owner enters it")
    net = None if (after is None or total_cost is None or unknown_cost) else after - total_cost
    print(f"NET CONTRIBUTION (projected, after cancellation) {f(net)}")
    if net is None and after is not None and total_cost is not None:
        print(f"PARTIAL NET (known costs only) {f(after-total_cost)}")
    cancel = v["cancel_refund_rate"]
    if cpo and cancel is not None and total_cost is not None and not unknown_cost:
        need = total_cost / (cpo * (1 - cancel)) if cpo * (1 - cancel) > 0 else None
        print(f"BREAK-EVEN APPROVED ORDERS (cost / (commission per order x (1 - cancel/refund rate))) {f(need,2)}")
    print("NOTE all projected lines inherit the rates given; they are not forecasts of results")
    return 0


def cmd_breakeven(a):
    d = load(a.file)
    errs, warns = validate_obj(d)
    for w in warns:
        print(w)
    if errs:
        for e in errs:
            print(e)
        print("STOP: fix E_ lines with the owner first")
        return 1
    v, clicks, orders, approved, cpo, notes = derive(d)
    for n in notes:
        print("ASSUMPTION " + n)
    cost = None
    if v["content_cost"] is not None or v["other_cost"] is not None:
        cost = (v["content_cost"] or 0) + (v["other_cost"] or 0)
        if v["content_cost"] is None or v["other_cost"] is None:
            print("UNKNOWN one cost field is null; break-even covers the known cost only")
    cancel = v["cancel_refund_rate"]
    c2o = v["click_to_order"]
    ctr = v["ctr"]
    if c2o is None and v["clicks"] and v["orders"] is not None:
        c2o = v["orders"] / v["clicks"]
        print("ASSUMPTION click_to_order taken from measured orders / clicks")
    if ctr is None and v["impressions"] and v["clicks"] is not None:
        ctr = v["clicks"] / v["impressions"]
        print("ASSUMPTION ctr taken from measured clicks / impressions")
    print(f"COST {f(cost)}  COMMISSION PER ORDER {f(cpo)}  CANCEL/REFUND {pct(cancel)}  CLICK-TO-ORDER {pct(c2o)}")
    if cost is None or cpo is None or cancel is None:
        print("UNKNOWN break-even needs cost, commission per order and cancel/refund rate")
        return 0
    per = cpo * (1 - cancel)
    if per <= 0:
        print("NO BREAK-EVEN: commission per approved order is zero or negative")
        return 0
    n_app = cost / per
    print(f"BREAK-EVEN APPROVED ORDERS {f(n_app,2)}  (cost / (commission per order x (1 - cancel/refund rate)))")
    n_orders = n_app / (1 - cancel)
    print(f"BREAK-EVEN PLACED ORDERS {f(n_orders,2)}")
    if c2o is None:
        print("UNKNOWN click_to_order: clicks needed cannot be computed")
    elif c2o == 0:
        print("NO BREAK-EVEN VOLUME: click_to_order is 0, no number of clicks produces orders")
    else:
        print(f"BREAK-EVEN CLICKS {f(n_orders/c2o,1)}  (placed orders / click-to-order)")
        if ctr is None:
            print("UNKNOWN ctr: impressions needed cannot be computed")
        elif ctr == 0:
            print("NO BREAK-EVEN VOLUME: ctr is 0, no number of impressions produces clicks")
        else:
            print(f"BREAK-EVEN IMPRESSIONS {f(n_orders/c2o/ctr,0)}  (clicks / ctr)")
    print("NOTE rates come from the owner (or a pilot); a small pilot gives wide uncertainty: run the interval subcommand for one rate, abtest for two")
    return 0


def cmd_series(a):
    d = load(a.file)
    rows = d.get("rows")
    if not isinstance(rows, list) or not rows:
        print("E_INPUT rows must be a non-empty list")
        return 2
    keys = ("impressions", "clicks", "orders", "approved_orders", "commission_projected", "commission_approved", "commission_received", "cost")
    for i, r in enumerate(rows):
        if not isinstance(r, dict):
            print(f"E_INPUT row {i+1} must be an object")
            return 2
    tot = {k: 0.0 for k in keys}
    cnt = {k: 0 for k in keys}
    pend = []
    for i, r in enumerate(rows):
        label = r.get("period", f"row{i+1}")
        for k in keys:
            try:
                x = num(r, k)
            except ValueError as e:
                print(f"E_TYPE {label}: {e}")
                return 2
            if x is None:
                continue
            if x < 0:
                print(f"E_NEGATIVE {label} {k}={x}")
                return 2
            tot[k] += x
            cnt[k] += 1
        if r.get("approved_orders") is None and r.get("orders"):
            pend.append(label)
        if (r.get("approved_orders") is not None and r.get("orders") is not None
                and r["approved_orders"] > r["orders"]):
            print(f"W_APPROVED_GT_ORDERS {label} (approval rate above 100% is not meaningful; ask which figure is wrong)")
        if (r.get("clicks") is not None and r.get("orders") is not None
                and r["orders"] > r["clicks"]):
            print(f"W_ORDERS_GT_CLICKS {label}")
    print(f"ROWS {len(rows)}  (counts of non-null values per field: " + ", ".join(f"{k}={cnt[k]}" for k in keys) + ")")
    for k in keys:
        print(f"TOTAL {k} {f(tot[k]) if cnt[k] else 'UNKNOWN'}")
    # rates only over rows where both numerator and denominator are known
    c = o = 0.0
    for r in rows:
        if r.get("clicks") is not None and r.get("orders") is not None:
            c += r["clicks"]; o += r["orders"]
    ic = cc = 0.0
    for r in rows:
        if r.get("impressions") is not None and r.get("clicks") is not None:
            ic += r["impressions"]; cc += r["clicks"]
    if ic:
        print(f"CTR (rows with both impressions and clicks) {pct(cc/ic)}  [{f(cc,0)} clicks / {f(ic,0)} impressions]")
    print(f"CLICK-TO-ORDER (rows with both clicks and orders) {pct(o/c) if c else 'UNKNOWN'}  [{f(o,0)} orders / {f(c,0)} clicks]")
    po = ao = 0.0
    for r in rows:
        if r.get("orders") is not None and r.get("approved_orders") is not None:
            po += r["orders"]; ao += r["approved_orders"]
    print(f"APPROVAL RATE (rows with both orders and approved_orders) {pct(ao/po) if po else 'UNKNOWN'}  [{f(ao,0)} approved / {f(po,0)} placed]")
    if pend:
        print("W_PENDING approved_orders is null for: " + ", ".join(str(p) for p in pend) + " (not yet approved or not reported; excluded from the approval rate; whether those periods can still change: confirm the platform's approval timing)")
    pr = rc = 0.0
    for r in rows:
        if r.get("commission_projected") is not None and r.get("commission_received") is not None:
            pr += r["commission_projected"]; rc += r["commission_received"]
    nboth = sum(1 for r in rows if r.get("commission_projected") is not None and r.get("commission_received") is not None)
    if pr:
        print(f"RECEIVED / PROJECTED (rows with both) {pct(rc/pr)}  [{f(rc)} received / {f(pr)} projected]")
    elif nboth:
        print(f"RECEIVED / PROJECTED UNDEFINED: projected total is 0 over the {nboth} row(s) with both fields [{f(rc)} received]")
    else:
        print("RECEIVED / PROJECTED UNKNOWN: no row has both")
    rr = [r for r in rows if r.get("commission_received") is not None and r.get("cost") is not None]
    if rr:
        nr = sum(r["commission_received"] - r["cost"] for r in rr)
        print(f"NET (received commission - cost, only the {len(rr)} row(s) with both fields) {f(nr)}")
    else:
        print("NET UNKNOWN: no row has both commission_received and cost")
    if cnt["cost"] and cnt["commission_received"] and rr and len(rr) < len(rows):
        print(f"NET ALL ROWS (total received to date - total cost of all rows) {f(tot['commission_received']-tot['cost'])}")
    if rr and len(rr) < len(rows):
        print(f"W_NET_PARTIAL net covers {len(rr)} of {len(rows)} rows; cost of the other rows is not deducted here and their commission is not yet received")
    print("NOTE net uses only commission_received; projected commission is not income")
    return 0


def wilson(x, n, z=Z95):
    if n == 0:
        return None
    p = x / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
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
    else:  # log-gamma form: same value, fast for large samples
        lg = math.lgamma
        base = lg(n1 + 1) + lg(n2 + 1) + lg(k + 1) + lg(n - k + 1) - lg(n + 1)

        def pr(x):
            return math.exp(base - lg(x + 1) - lg(n1 - x + 1) - lg(k - x + 1) - lg(n2 - k + x + 1))
        tol = 1e-7
    p0 = pr(a)
    return min(1.0, sum(q for q in (pr(x) for x in range(lo, hi + 1)) if q <= p0 * (1 + tol)))


def cmd_abtest(a):
    for nm, c, o in (("A", a.a_clicks, a.a_orders), ("B", a.b_clicks, a.b_orders)):
        if c < 0 or o < 0 or o > c:
            print(f"E_INPUT arm {nm}: need 0 <= orders <= clicks (got clicks={c}, orders={o}); for multi-item orders use a different success unit")
            return 2
        if c == 0:
            print(f"E_INPUT arm {nm} has 0 clicks")
            return 2
    pa, pb = a.a_orders / a.a_clicks, a.b_orders / a.b_clicks
    print(f"ARM A {a.a_orders}/{a.a_clicks} = {pct(pa)}   ARM B {a.b_orders}/{a.b_clicks} = {pct(pb)}")
    for nm, o, c in (("A", a.a_orders, a.a_clicks), ("B", a.b_orders, a.b_clicks)):
        lo, hi = wilson(o, c)
        print(f"ARM {nm} 95% WILSON INTERVAL {pct(lo)} to {pct(hi)}")
    print(f"DIFFERENCE B minus A {(pb-pa)*100:+.2f} percentage points")
    p = fisher_two_sided(a.a_orders, a.a_clicks - a.a_orders, a.b_orders, a.b_clicks - a.b_orders)
    print(f"FISHER EXACT TWO-SIDED P {p:.4f}")
    la, ha = wilson(a.a_orders, a.a_clicks)
    lb, hb = wilson(a.b_orders, a.b_clicks)
    if max(la, lb) <= min(ha, hb):
        print("INTERVALS OVERLAP (a conservative screen: overlapping intervals can still go with a small exact p). Decide with the owner's pre-set rule on the difference and p, not on this line alone")
    else:
        print("INTERVALS DO NOT OVERLAP (the owner's pre-set rule still decides)")
    print("NOTE one comparison only; with several comparisons or repeated peeking the p value is not valid as printed. Alpha and the scale/iterate/stop rule belong to the owner and must be fixed BEFORE the test. Traffic differences between arms (time, audience, placement) are not controlled by this arithmetic")
    return 0


def _frac(x):
    if isinstance(x, str) and "/" in x:
        n, d = x.split("/", 1)
        return float(n) / float(d)
    return float(x)


def cmd_samplesize(a):
    try:
        a.p1, a.p2 = _frac(a.p1), _frac(a.p2)
    except (ValueError, ZeroDivisionError):
        print("E_INPUT p1/p2 must be a fraction like 0.03 or a ratio like 14/380")
        return 2
    for nm, x in (("p1", a.p1), ("p2", a.p2)):
        if not 0 < x < 1:
            print(f"E_INPUT {nm} must be a fraction strictly between 0 and 1 (got {x})")
            return 2
    if a.p1 == a.p2:
        print("E_INPUT p1 equals p2: no difference to detect")
        return 2
    if not (0 < a.alpha < 1 and 0 < a.power < 1):
        print("E_INPUT alpha and power must be fractions between 0 and 1")
        return 2
    if a.alpha > 0.2 or a.alpha < 0.001 or a.power < 0.5 or a.power > 0.999:
        print(f"W_UNUSUAL_ALPHA_POWER alpha={a.alpha:g}, power={a.power:g} are far from common choices; confirm they are the owner's choice")
    za = NormalDist().inv_cdf(1 - a.alpha / 2)
    zb = NormalDist().inv_cdf(a.power)
    pbar = (a.p1 + a.p2) / 2
    n = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(a.p1 * (1 - a.p1) + a.p2 * (1 - a.p2))) ** 2 / (a.p1 - a.p2) ** 2
    print(f"ASSUMPTION two-sided test, alpha={a.alpha:g}, power={a.power:g} (owner/convention choices, not facts); normal approximation")
    print(f"CLICKS NEEDED PER ARM {math.ceil(n)}  to detect {a.p1*100:.4g}% vs {a.p2*100:.4g}%")
    if min(a.p1, a.p2) * n < 10:
        print("W_SMALL_EXPECTED_COUNTS expected orders in the smaller-rate arm are below 10; the normal approximation is weak, treat the figure as rough")
    print(f"CLICKS NEEDED IN TOTAL {2*math.ceil(n)}")
    print("NOTE the two rates are the owner's guesses; if the true difference is smaller the test is under-powered. Convert clicks to days only with the owner's traffic figure")
    return 0


def cmd_interval(a):
    if a.clicks <= 0 or a.orders < 0 or a.orders > a.clicks:
        print(f"E_INPUT need clicks > 0 and 0 <= orders <= clicks (got clicks={a.clicks}, orders={a.orders})")
        return 2
    lo, hi = wilson(a.orders, a.clicks)
    print(f"RATE {a.orders}/{a.clicks} = {pct(a.orders/a.clicks)}")
    print(f"95% WILSON INTERVAL {pct(lo)} to {pct(hi)}")
    print("NOTE the interval describes sampling noise only; it does not cover bias (one video, one week, one audience) or changes over time")
    return 0


def econ(d):
    """Net contribution (projected, after cancellation) or None, with the reason."""
    v, clicks, orders, approved, cpo, notes = derive(d)
    after = None if (approved is None or cpo is None) else approved * cpo
    unknown_cost = v["content_cost"] is None or v["other_cost"] is None
    costs = [x for x in (v["content_cost"], v["other_cost"]) if x is not None]
    total_cost = sum(costs) if costs else None
    net = None if (after is None or total_cost is None or unknown_cost) else after - total_cost
    why = []
    if v["cancel_refund_rate"] is None:
        why.append("cancel_refund_rate")
    if cpo is None:
        why.append("commission per order")
    if orders is None:
        why.append("orders/clicks/rates")
    if unknown_cost:
        why.append("cost")
    return net, after, total_cost, why


def cmd_compare(a):
    d = load(a.file)
    prods = d.get("products")
    if not isinstance(prods, list) or not prods or not all(isinstance(p, dict) for p in prods):
        print("E_INPUT products must be a non-empty list of objects")
        return 2
    rows, bad = [], False
    for i, p in enumerate(prods):
        pid = str(p.get("id", f"product{i+1}"))
        errs, warns = validate_obj(p)
        for w in warns:
            print(f"{pid}: {w}")
        if errs:
            bad = True
            for e in errs:
                print(f"{pid}: {e}")
            continue
        net, after, cost, why = econ(p)
        rows.append((pid, net, after, cost, why))
    if bad:
        print("STOP: fix E_ lines with the owner before comparing")
        return 1
    curs = sorted({str(p.get("currency") or d.get("currency") or "UNKNOWN-CURRENCY") for p in prods})
    print("CURRENCY " + ", ".join(curs))
    if len(curs) > 1:
        print("W_MIXED_CURRENCY products use different currencies; the ranking below compares unlike amounts")
    known = sorted([r for r in rows if r[1] is not None], key=lambda r: -r[1])
    unknown = [r for r in rows if r[1] is None]
    for rank, (pid, net, after, cost, why) in enumerate(known, 1):
        print(f"{rank}. {pid}  NET CONTRIBUTION (projected, after cancellation) {f(net)}  [commission after cancellation {f(after)} - cost {f(cost)}]")
    for pid, net, after, cost, why in unknown:
        print(f"UNRANKED {pid}  NET CONTRIBUTION UNKNOWN: missing " + ", ".join(why))
    print("NOTE ranking is by projected net contribution at the rates supplied; it is not a forecast, and fit, quality evidence, merchant reliability, restrictions and attribution rules are outside this arithmetic. UNRANKED products are not worse or better: they are unknown")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("validate", cmd_validate), ("funnel", cmd_funnel), ("breakeven", cmd_breakeven), ("series", cmd_series), ("compare", cmd_compare)):
        p = sp.add_parser(name); p.add_argument("file"); p.set_defaults(fn=fn)
    p = sp.add_parser("abtest")
    for k in ("a-clicks", "a-orders", "b-clicks", "b-orders"):
        p.add_argument("--" + k, type=int, required=True)
    p.set_defaults(fn=cmd_abtest)
    p = sp.add_parser("interval")
    p.add_argument("--clicks", type=int, required=True); p.add_argument("--orders", type=int, required=True)
    p.set_defaults(fn=cmd_interval)
    p = sp.add_parser("samplesize")
    p.add_argument("--p1", required=True); p.add_argument("--p2", required=True)
    p.add_argument("--alpha", type=float, default=0.05); p.add_argument("--power", type=float, default=0.8)
    p.set_defaults(fn=cmd_samplesize)
    a = ap.parse_args()
    sys.exit(a.fn(a) or 0)


if __name__ == "__main__":
    main()
