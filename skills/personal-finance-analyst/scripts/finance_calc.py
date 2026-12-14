#!/usr/bin/env python3
"""finance_calc.py - deterministic arithmetic for the personal-finance-analyst skill (stdlib only).

Subcommands (all read a synthetic/own JSON intake file; see references/intake.md):
  validate  FILE                      data-quality checks (E_* = must fix, W_* = review, I_* = info)
  cashflow  FILE [--horizon N]        monthly cashflow, ratios, coverage, concentration, liquidity gap
  budget    FILE                      zero-based/envelope check of FILE["budget"]
  reserve   FILE --target-months M [--contribution C] [--basis essential|essential+debt]
  debt      FILE [--extra X] [--lump L --lump-target ID] [--assume-prepay-allowed] [--max-months N]
  loan      --principal P --rate R --term N [--fee-pct F] [--fee-fixed F] [--flat]
  refi      --balance B --rate R (--payment P | --term N) --new-rate R --new-term N [--new-fee-pct F] [--new-fee-fixed F] [--prepay-penalty-pct F]
  scenario  FILE [--horizon N] [--income-drop-pct X] [--income-drop-months N] [--expense-increase-pct X]
                 [--rate-shock-pp X] [--one-off A --one-off-month M] [--job-loss-months N --residual-income A]
                 [--essential-only] [--sell ID --haircut-pct X --sell-delay-months D]

Conventions (printed in output): rates are NOMINAL annual percent, monthly rate = rate/12/100, monthly compounding.
The script never invents rates, thresholds, haircuts or targets: every judgement parameter is supplied by the user.
Exit code 0 = ok, 1 = data errors (E_*) or bad arguments, 2 = usage error (argparse).
"""
import argparse
import json
import math
import statistics
import sys

PERIOD = {  # multiplier to convert an amount per period into a monthly amount
    "day": 365 / 12, "week": 52 / 12, "biweekly": 26 / 12, "month": 1.0,
    "quarter": 1 / 3, "semiannual": 1 / 6, "year": 1 / 12,
}
EXP_CATS = ("essential", "discretionary", "irregular", "debt")
LIQ = ("liquid", "semi", "illiquid")
ANNUAL_WORDS = ("annual", "yearly", "per year", "/year", "a year", "hang nam", "hằng năm", "hàng năm", "mỗi năm", "/năm")
MONTHLY_WORDS = ("monthly", "per month", "/month", "a month", "hang thang", "hằng tháng", "hàng tháng", "mỗi tháng", "/tháng")


def fmt(x):
    return f"{x:,.2f}"


def pct(x):
    return f"{x:.2f}%"


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:  # ValueError covers JSONDecodeError and UnicodeDecodeError
        print(f"E_FILE cannot read {path}: {e}")
        sys.exit(1)


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def mult(item):
    return PERIOD.get(item.get("period"))


def mval(item):
    m = mult(item)
    return item["amount"] * m if m is not None and num(item.get("amount")) else 0.0


def annuity(p, r_month, n):
    if n <= 0:
        return p
    if r_month == 0:
        return p / n
    return p * r_month / (1 - (1 + r_month) ** -n)


def debt_rate_month(d, shock_pp=0.0):
    rate = d.get("annual_rate_pct")
    if rate is None:
        return 0.0  # callers must check rate_known(); cashflow prints interest as UNKNOWN
    rate = rate
    if d.get("rate_period") == "month":
        rate = rate * 12
    if d.get("rate_type") == "floating":
        rate += shock_pp
    return rate / 12 / 100


def rate_known(d):
    return num(d.get("annual_rate_pct"))


def debt_payment(d):
    """Monthly payment: stated, else computed annuity (labelled COMPUTED by callers), else None."""
    if num(d.get("monthly_payment")) and d["monthly_payment"] > 0:
        return d["monthly_payment"], "stated"
    if rate_known(d) and num(d.get("term_months_remaining")) and d["term_months_remaining"] > 0:
        return annuity(d["principal"], debt_rate_month(d), d["term_months_remaining"]), "COMPUTED annuity from term and rate (assumption)"
    return None, "UNKNOWN"


# ----------------------------------------------------------------- validate
def validate(data):
    out = []

    def add(level, code, msg):
        out.append((level, code, msg))

    if not isinstance(data, dict):
        return [("E", "E_FORMAT", "top level must be a JSON object")]
    cur = data.get("currency")
    if not cur:
        add("W", "W_CURRENCY", "no top-level 'currency': units of every amount are UNKNOWN")
    if not data.get("as_of"):
        add("W", "W_AS_OF", "no 'as_of' date: freshness of balances unknown")
    income, exp = data.get("income", []), data.get("expenses", [])
    debts, assets = data.get("debts", []), data.get("assets", [])
    for name, lst in (("income", income), ("expenses", exp), ("debts", debts), ("assets", assets)):
        if not isinstance(lst, list):
            add("E", "E_FORMAT", f"'{name}' must be a list")
    if any(l_ for l_ in [x for x in (income, exp, debts, assets) if not isinstance(x, list)]) or any(not isinstance(x, list) for x in (income, exp, debts, assets)):
        return out
    for name, lst in (("income", income), ("expenses", exp), ("debts", debts), ("assets", assets)):
        if any(not isinstance(x, dict) for x in lst):
            add("E", "E_FORMAT", f"every item in '{name}' must be a JSON object")
    if any(not isinstance(x, dict) for x in income + exp + debts + assets):
        return out
    if "income" not in data:
        add("E", "E_NO_INCOME", "no 'income' list: add it (use an empty list [] if income is currently zero)")
    elif not income:
        add("W", "W_ZERO_INCOME", "income list is empty: income is taken as 0 (savings rate and debt service ratio cannot be computed)")
    if not exp:
        add("W", "W_NO_EXPENSES", "no expense items: essential spending is UNKNOWN, so emergency coverage and net cashflow are not reliable")

    seen_ids = {}
    seen_sig = {}

    def check_id(kind, it):
        i = it.get("id")
        if i is None:
            add("E", "E_FIELD", f"{kind} item without 'id': {it.get('name', '?')}")
            return
        if i in seen_ids:
            add("E", "E_DUP_ID", f"id {i} used twice ({seen_ids[i]} and {kind})")
        seen_ids[i] = kind

    item_cur = {}

    def check_cur(kind, it):
        c = it.get("currency")
        if c:
            item_cur.setdefault(c, f"{kind} {it.get('id')}")
        if c and cur and c != cur:
            add("E", "E_CURRENCY_MIX", f"{kind} {it.get('id')} is in {c} but file currency is {cur}: convert first (no exchange rate is assumed)")

    def check_flow(kind, it):
        check_id(kind, it)
        check_cur(kind, it)
        i = it.get("id", "?")
        if not it.get("name"):
            add("E", "E_FIELD", f"{kind} {i}: missing name")
        if not num(it.get("amount")):
            add("E", "E_FIELD", f"{kind} {i}: amount missing or not a number")
        elif it["amount"] < 0:
            add("E", "E_NEG", f"{kind} {i}: negative amount {it['amount']} (record refunds/offsets as separate items)")
        if it.get("period") not in PERIOD:
            add("E", "E_PERIOD", f"{kind} {i}: period {it.get('period')!r} not one of {sorted(PERIOD)}")
        else:
            nm = str(it.get("name", "")).lower()
            if it["period"] == "month" and any(w in nm for w in ANNUAL_WORDS):
                add("W", "W_PERIOD_SUSPECT", f"{kind} {i} '{it['name']}': name says annual but period=month; if the amount is per year the monthly figure is overstated 12x")
            if it["period"] == "year" and any(w in nm for w in MONTHLY_WORDS):
                add("W", "W_PERIOD_SUSPECT", f"{kind} {i} '{it['name']}': name says monthly but period=year; monthly figure would be understated 12x")
        sig = (kind, str(it.get("name", "")).strip().lower(), it.get("amount"), it.get("period"))
        if sig in seen_sig:
            add("W", "W_DUP", f"{kind} {i} '{it.get('name')}' repeats {seen_sig[sig]} (same name, amount, period): duplicate entry?")
        else:
            seen_sig[sig] = i

    for it in income:
        check_flow("income", it)
        if it.get("type") not in ("fixed", "variable"):
            add("E", "E_FIELD", f"income {it.get('id')}: type must be fixed|variable")
        h = it.get("history")
        if h is not None and (not isinstance(h, list) or not all(num(x) and x >= 0 for x in h)):
            add("E", "E_FIELD", f"income {it.get('id')}: history must be a list of non-negative monthly amounts")
        if it.get("type") == "variable" and not h:
            add("W", "W_NO_HISTORY", f"income {it.get('id')} is variable with no 'history': stability UNKNOWN; conservative income cannot be computed")
    for it in exp:
        check_flow("expense", it)
        if it.get("category") not in EXP_CATS:
            add("E", "E_FIELD", f"expense {it.get('id')}: category must be one of {EXP_CATS}")
    if any(e.get("category") == "debt" for e in exp) and debts:
        add("W", "W_DEBT_DOUBLE", "expenses with category 'debt' AND a debts[] list: cashflow counts debt service from debts[] only and excludes category 'debt' expenses to avoid double counting; confirm")

    inc_total = sum(mval(i) for i in income if i.get("period") in PERIOD)
    if inc_total > 0:
        for it in exp:
            if it.get("period") in PERIOD and mval(it) > inc_total and it.get("category") != "debt":
                add("W", "W_UNIT", f"expense {it.get('id')} '{it.get('name')}' = {fmt(mval(it))}/month exceeds total monthly income {fmt(inc_total)}: unit, period or typo error?")
        exp_total = sum(mval(e) for e in exp if e.get("period") in PERIOD and e.get("category") != "debt")
        if exp_total > inc_total:
            _big = max((e for e in exp if e.get("period") in PERIOD and e.get("category") != "debt"), key=mval)
            add("W", "W_EXPENSES_EXCEED_INCOME", f"listed expenses {fmt(exp_total)}/month exceed income {fmt(inc_total)}/month before debt service (largest line {_big.get('id')} '{_big.get('name')}' = {fmt(mval(_big))}/month): check periods/units or the deficit is real")

    for d in debts:
        check_id("debt", d)
        check_cur("debt", d)
        i = d.get("id", "?")
        if not d.get("name"):
            add("E", "E_FIELD", f"debt {i}: missing name")
        if not num(d.get("principal")):
            add("E", "E_FIELD", f"debt {i}: principal missing or not a number")
            continue
        dsig = (str(d.get("name", "")).strip().lower(), d.get("principal"), d.get("annual_rate_pct"), d.get("monthly_payment"))
        if dsig in seen_sig:
            add("W", "W_DUP", f"debt {i} '{d.get('name')}' repeats {seen_sig[dsig]} (same name, principal, rate, payment): duplicate entry?")
        else:
            seen_sig[dsig] = i
        for fld in ("due_amount", "due_in_months"):
            if fld in d and d[fld] is not None and (not num(d[fld]) or d[fld] <= 0):
                add("E", "E_FIELD", f"debt {i}: {fld} must be a positive number or null")
        if ("due_amount" in d and d["due_amount"] is not None) != ("due_in_months" in d and d["due_in_months"] is not None):
            add("W", "W_LUMP_INCOMPLETE", f"debt {i}: due_amount and due_in_months must both be given for the lump to be modelled")
        if d["principal"] < 0:
            add("E", "E_NEG_BALANCE", f"debt {i}: negative principal {d['principal']} (overpayment/credit balance? record as asset)")
        r = d.get("annual_rate_pct")
        if r is None:
            add("W", "W_RATE_UNKNOWN", f"debt {i}: annual_rate_pct is null/missing: interest and payoff time are UNKNOWN; `debt` and `refi` need the rate (do not use a placeholder)")
            continue
        if not num(r):
            add("E", "E_FIELD", f"debt {i}: annual_rate_pct must be a number or null")
            continue
        if r < 0:
            add("E", "E_FIELD", f"debt {i}: negative rate")
        if d.get("rate_period") not in (None, "year", "month"):
            add("E", "E_FIELD", f"debt {i}: rate_period must be year|month")
        ann = r * 12 if d.get("rate_period") == "month" else r
        if 0 < r < 1 and d.get("rate_period") != "month":
            add("W", "W_RATE_FRACTION", f"debt {i}: annual_rate_pct={r} is below 1 percent; if you typed a fraction (0.12 meaning 12%) correct it to {r * 100:g}")
        if ann > 60:
            add("W", "W_RATE_HIGH", f"debt {i}: effective nominal annual rate {ann:g}% is very high: confirm period (per month vs per year), fees and whether it is a flat rate")
        if d.get("rate_type") not in ("fixed", "floating"):
            add("W", "W_RATE_TYPE", f"debt {i}: rate_type missing (fixed|floating): rate-shock exposure UNKNOWN")
        if d.get("early_repayment_allowed") is not None and not isinstance(d.get("early_repayment_allowed"), bool):
            add("E", "E_FIELD", f"debt {i}: early_repayment_allowed must be true, false or null (got {d.get('early_repayment_allowed')!r})")
        if "early_repayment_allowed" not in d or d.get("early_repayment_allowed") is None:
            add("I", "I_PREPAY_UNKNOWN", f"debt {i}: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed")
        pay, how = debt_payment(d)
        if pay is None:
            add("W", "W_NO_PAYMENT", f"debt {i}: no monthly_payment and no term_months_remaining: service burden UNKNOWN")
        elif (how == "stated" and d["principal"] > 0 and num(d.get("term_months_remaining")) and d["term_months_remaining"] > 0
              and pay > d["principal"] * debt_rate_month(d) + 1e-9
              and abs(annuity(d["principal"], debt_rate_month(d), d["term_months_remaining"]) - pay) / pay > 0.05):
            add("W", "W_TERM_MISMATCH", f"debt {i}: stated payment {fmt(pay)} differs by more than 5% from the annuity payment {fmt(annuity(d['principal'], debt_rate_month(d), d['term_months_remaining']))} implied by principal, rate and remaining term {d['term_months_remaining']}: one of the four figures is wrong, or the loan has a balloon/grace period")
        elif how == "stated" and d["principal"] > 0 and pay <= d["principal"] * debt_rate_month(d) + 1e-9:
            add("W", "W_NEG_AMORT", f"debt {i}: payment {fmt(pay)} <= monthly interest {fmt(d['principal'] * debt_rate_month(d))}: balance never falls (interest-only or negative amortisation); check payment, rate or period")
        if not has_collateral(d):
            add("I", "I_COLLATERAL", f"debt {i}: collateral not stated (assumed unsecured; confirm)")

    for a in assets:
        check_id("asset", a)
        check_cur("asset", a)
        i = a.get("id", "?")
        if not num(a.get("value")) or a["value"] < 0:
            add("E", "E_FIELD", f"asset {i}: value missing or negative")
        asig = ("asset", str(a.get("name", "")).strip().lower(), a.get("value"), a.get("liquidity"))
        if asig in seen_sig:
            add("W", "W_DUP", f"asset {i} '{a.get('name')}' repeats {seen_sig[asig]} (same name, value, liquidity): duplicate entry?")
        else:
            seen_sig[asig] = i
        if a.get("liquidity") not in LIQ:
            add("E", "E_FIELD", f"asset {i}: liquidity must be one of {LIQ}")
    if not cur and len(item_cur) > 1:
        add("E", "E_CURRENCY_MIX", "items use different currencies (" + ", ".join(f"{k} in {v}" for k, v in item_cur.items()) + ") and the file has no top-level currency: convert first (no exchange rate is assumed)")
    if not any(a.get("liquidity") == "liquid" for a in assets):
        add("W", "W_NO_LIQUID", "no liquid asset listed: available cash is taken as 0 (confirm; cash on hand and bank balances belong here)")
    return out


def report_validation(data, quiet_ok=True):
    res = validate(data)
    for lvl, code, msg in res:
        print(f"{code} {msg}")
    errs = sum(1 for r in res if r[0] == "E")
    warns = sum(1 for r in res if r[0] == "W")
    infos = sum(1 for r in res if r[0] == "I")
    print(f"VALIDATE errors={errs} warnings={warns} info={infos}")
    return errs


# ----------------------------------------------------------------- cashflow
def _debt_rows(data):
    rows = []
    for d in data.get("debts", []):
        pay, how = debt_payment(d)
        interest = d["principal"] * debt_rate_month(d) if rate_known(d) else None
        rows.append({"d": d, "pay": pay or 0.0, "how": how, "interest": interest})
    return rows


def core(data):
    inc = [i for i in data.get("income", []) if i.get("period") in PERIOD]
    exp = [e for e in data.get("expenses", []) if e.get("period") in PERIOD]
    debts = data.get("debts", [])
    if debts:
        exp_nd = [e for e in exp if e.get("category") != "debt"]
        excluded = sum(mval(e) for e in exp if e.get("category") == "debt")
    else:
        exp_nd, excluded = exp, 0.0
    income_total = sum(mval(i) for i in inc)
    fixed = sum(mval(i) for i in inc if i.get("type") == "fixed")
    variable = income_total - fixed
    cat = {c: sum(mval(e) for e in exp_nd if e.get("category") == c) for c in EXP_CATS}
    drows = _debt_rows(data)
    service = sum(r["pay"] for r in drows) if debts else cat["debt"]
    exp_total = sum(cat[c] for c in ("essential", "discretionary", "irregular"))
    if not debts:
        pass
    assets = data.get("assets", [])
    liq = {k: sum(a["value"] for a in assets if a.get("liquidity") == k) for k in LIQ}
    return dict(inc=inc, exp=exp_nd, excluded=excluded, income=income_total, fixed=fixed, variable=variable,
                cat=cat, exp_total=exp_total, service=service, drows=drows, liq=liq,
                debts_total=sum(d["principal"] for d in debts))


NO_COLLATERAL_WORDS = {"", "none", "no", "n/a", "na", "null", "unsecured", "none stated", "khong", "không"}


def has_collateral(d):
    v = d.get("collateral")
    return bool(v) and str(v).strip().lower() not in NO_COLLATERAL_WORDS


def cmd_cashflow(data, horizon):
    if report_validation(data):
        return 1
    c = core(data)
    cur = data.get("currency", "UNITS-UNKNOWN")
    print(f"CONVENTIONS currency={cur}; amounts normalised to per month (day x365/12, week x52/12, quarter /3, year /12); rates nominal annual, monthly rate = rate/12/100")
    print("ASSUMPTIONS no inflation, no taxes, no price changes; amounts are the owner's stated figures; variable income uses the stated history only; no illiquid asset is treated as cash")
    if c["excluded"]:
        print(f"NOTE excluded {fmt(c['excluded'])}/month of expenses with category 'debt' because debts[] is present (double-count guard)")
    print(f"INCOME monthly total={fmt(c['income'])} fixed={fmt(c['fixed'])} variable={fmt(c['variable'])}")
    for cat in ("essential", "discretionary", "irregular"):
        print(f"EXPENSES {cat} monthly={fmt(c['cat'][cat])}")
    print(f"EXPENSES total (excl. debt service)={fmt(c['exp_total'])}")
    print(f"DEBT SERVICE monthly={fmt(c['service'])}")
    net = c["income"] - c["exp_total"] - c["service"]
    print(f"NET CASHFLOW monthly = income - expenses - debt service = {fmt(net)}")
    if c["income"] > 0:
        print(f"SAVINGS RATE = net cashflow / income = {pct(net / c['income'] * 100)} (negative = deficit)")
        print(f"DEBT SERVICE RATIO = debt service / monthly income as entered (take-home unless the owner says gross) = {pct(c['service'] / c['income'] * 100)}")
        print(f"DEBT-TO-ANNUAL-INCOME = total debt principal / (monthly income x 12) = {c['debts_total'] / (c['income'] * 12):.2f}x")
    # volatility
    hist_items = [i for i in c["inc"] if isinstance(i.get("history"), list) and len(i["history"]) >= 2]
    for i in hist_items:
        h = i["history"]
        mean, sd = statistics.mean(h), statistics.stdev(h)
        cv = sd / mean if mean else float("nan")
        print(f"INCOME VOLATILITY {i['id']} '{i['name']}': n={len(h)} mean={fmt(mean)} sample-stdev={fmt(sd)} CV={cv:.2f} min={fmt(min(h))} max={fmt(max(h))}")
    var_items = [i for i in c["inc"] if i.get("type") == "variable"]
    if var_items and all(isinstance(i.get("history"), list) and i["history"] for i in var_items):
        cons = c["fixed"] + sum(min(i["history"]) * 1.0 for i in var_items)
        print(f"CONSERVATIVE INCOME = fixed + lowest observed month of each variable source = {fmt(cons)}")
        print(f"NET CASHFLOW AT CONSERVATIVE INCOME = {fmt(cons - c['exp_total'] - c['service'])}")
    elif var_items:
        print("UNKNOWN conservative income: variable income has no history (impact: net cashflow may be overstated)")
    # concentration
    if c["income"] > 0 and c["inc"]:
        top = max(c["inc"], key=mval)
        print(f"INCOME CONCENTRATION largest source {top['id']} '{top['name']}' = {pct(mval(top) / c['income'] * 100)} of income ({len(c['inc'])} sources)")
    if c["debts_total"] > 0:
        dl = c["drows"]
        big = max(dl, key=lambda r: r["d"]["principal"])["d"]
        fl = sum(r["d"]["principal"] for r in dl if r["d"].get("rate_type") == "floating")
        sec = sum(r["d"]["principal"] for r in dl if has_collateral(r["d"]))
        unk = sum(r["d"]["principal"] for r in dl if r["d"].get("rate_type") not in ("fixed", "floating"))
        print(f"DEBT CONCENTRATION largest {big['id']} '{big['name']}' = {pct(big['principal'] / c['debts_total'] * 100)} of principal; floating-rate {pct(fl / c['debts_total'] * 100)}; rate type unknown {pct(unk / c['debts_total'] * 100)}; secured by collateral {pct(sec / c['debts_total'] * 100)}")
    if c["debts_total"] > 0:
        print(f"TOTAL DEBT PRINCIPAL = {fmt(c['debts_total'])} (sum of all debts[] principal)")
    # debt register
    for r in c["drows"]:
        d = r["d"]
        pay_txt = f"{fmt(r['pay'])} ({r['how']})" if r["pay"] else "UNKNOWN"
        if rate_known(d):
            rate_txt = f"{d['annual_rate_pct']:g}% {d.get('rate_period', 'year')}"
            if d.get("rate_period") == "month":
                rate_txt += f" (= {d['annual_rate_pct'] * 12:g}% nominal annual)"
            int_txt = fmt(r["interest"])
        else:
            rate_txt = int_txt = "UNKNOWN"
        print(f"DEBT {d['id']} '{d['name']}': principal={fmt(d['principal'])} rate={rate_txt} type={d.get('rate_type', 'UNKNOWN')} monthly-interest={int_txt} payment={pay_txt} remaining-term={d.get('term_months_remaining', 'UNKNOWN')} collateral={d.get('collateral') if has_collateral(d) else 'none stated'}")
    # liquidity
    liq = c["liq"]
    assets_total = sum(liq.values())
    print(f"ASSETS liquid={fmt(liq['liquid'])} semi-liquid={fmt(liq['semi'])} illiquid={fmt(liq['illiquid'])}")
    print(f"NET WORTH = assets - debt principal = {fmt(assets_total - c['debts_total'])}")
    print(f"AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = {fmt(liq['liquid'])}")
    must = c["cat"]["essential"] + c["service"]
    if must > 0:
        print(f"MUST-PAY OUTFLOW monthly = essential expenses + debt service = {fmt(must)}")
        print(f"EMERGENCY COVERAGE = available cash / must-pay outflow = {liq['liquid'] / must:.2f} months")
    else:
        print("UNKNOWN emergency coverage: must-pay outflow is 0 (no essential expenses or debt service listed)")
    # lump obligations
    lumps = [(d["id"], d["due_amount"], d["due_in_months"]) for d in data.get("debts", []) if num(d.get("due_amount")) and num(d.get("due_in_months"))]
    earlier = 0.0
    for did, amt, m in sorted(lumps, key=lambda x: x[2]):
        if m <= horizon:
            fund = liq["liquid"] + max(net, 0) * m - earlier
            gap = max(0.0, amt - fund)
            after = f" after {fmt(earlier)} already due on earlier lumps" if earlier > 0 else ""
            print(f"LIQUIDITY GAP debt {did}: lump {fmt(amt)} due in {m} months; funding from available cash + positive net cashflow x months{after} = {fmt(fund)}; gap = {fmt(gap)}")
            earlier += amt
            print("NOTE lump treated as a fixed amount due on that date; payments made on that debt before the due date are not netted against it")
            if gap > 0 and liq["illiquid"] + liq["semi"] > 0:
                print(f"NOTE gap exists while semi-liquid {fmt(liq['semi'])} and illiquid {fmt(liq['illiquid'])} assets are held: converting them takes time and costs UNKNOWN (haircut, delay not assumed)")
    # irregular sinking fund
    irr = [e for e in c["exp"] if e.get("category") == "irregular"]
    if irr:
        print(f"SINKING FUND irregular expenses monthly equivalent = {fmt(c['cat']['irregular'])} (set aside monthly so the lump sums are funded when due)")
    return 0


# ----------------------------------------------------------------- budget
def cmd_budget(data):
    if report_validation(data):
        return 1
    c = core(data)
    b = data.get("budget")
    if not isinstance(b, list) or not b:
        print("E_NO_BUDGET file has no 'budget' list [{name, amount (monthly), bucket}]")
        return 1
    buckets = {}
    for x in b:
        if not num(x.get("amount")) or x["amount"] < 0 or not x.get("bucket"):
            print(f"E_BUDGET_ITEM invalid budget item {x}")
            return 1
        buckets[x["bucket"]] = buckets.get(x["bucket"], 0.0) + x["amount"]
    total = sum(buckets.values())
    for k in sorted(buckets):
        print(f"ENVELOPE {k} = {fmt(buckets[k])}")
    print(f"ALLOCATED total = {fmt(total)} vs monthly income {fmt(c['income'])}")
    unalloc = c["income"] - total
    print(f"ZERO-BASED REMAINDER = income - allocated = {fmt(unalloc)} ({'every unit has a job' if abs(unalloc) < 0.005 else 'UNALLOCATED surplus: assign it' if unalloc > 0 else 'OVER-ALLOCATED: spending plan exceeds income'})")
    ess = buckets.get("essential", 0.0)
    if ess + 1e-9 < c["cat"]["essential"]:
        print(f"E_ESSENTIAL_UNDERFUNDED essential envelope {fmt(ess)} < listed essential expenses {fmt(c['cat']['essential'])} (shortfall {fmt(c['cat']['essential'] - ess)}): essentials must be funded first")
    debt_env = buckets.get("debt", 0.0)
    if debt_env + 1e-9 < c["service"]:
        print(f"E_DEBT_UNDERFUNDED debt envelope {fmt(debt_env)} < required debt service {fmt(c['service'])} (shortfall {fmt(c['service'] - debt_env)})")
    irr_env = buckets.get("irregular", 0.0)
    if irr_env + 1e-9 < c["cat"]["irregular"]:
        print(f"W_SINKING_SHORT irregular envelope {fmt(irr_env)} < monthly equivalent of irregular expenses {fmt(c['cat']['irregular'])}")
    return 0


# ----------------------------------------------------------------- reserve
def cmd_reserve(data, months, contribution, basis):
    if report_validation(data):
        return 1
    c = core(data)
    burn = c["cat"]["essential"] + (c["service"] if basis == "essential+debt" else 0.0)
    if burn <= 0:
        print("UNKNOWN reserve target: monthly burn is 0 under this basis")
        return 1
    target = burn * months
    have = c["liq"]["liquid"]
    gap = max(0.0, target - have)
    print(f"RESERVE basis={basis} monthly burn={fmt(burn)}; target={months:g} months (value passed via --target-months, taken from the owner; not a recommendation; if the owner gave none this is an illustration only) -> target amount={fmt(target)}")
    print(f"RESERVE available cash={fmt(have)} coverage={have / burn:.2f} months; gap={fmt(gap)}")
    if gap == 0:
        print("RESERVE target already met")
    elif contribution is None:
        print("UNKNOWN time to target: no --contribution given")
    elif contribution <= 0:
        print("E_CONTRIB contribution must be > 0")
        return 1
    else:
        print(f"RESERVE months to target at contribution {fmt(contribution)}/month = gap / contribution = {math.ceil(gap / contribution)} (ignores interest earned, contributions assumed constant)")
    return 0


# ----------------------------------------------------------------- debt simulation
def build_sim_debts(data, assume_prepay):
    out, notes = [], []
    for d in data.get("debts", []):
        if d["principal"] <= 0:
            continue
        pay, how = debt_payment(d)
        allowed = d.get("early_repayment_allowed")
        if allowed is None and assume_prepay:
            allowed = True
            notes.append(f"ASSUMPTION debt {d['id']}: early repayment treated as allowed because --assume-prepay-allowed was passed (contract not verified)")
        out.append(dict(id=d["id"], name=d.get("name", d["id"]), bal=float(d["principal"]), r=debt_rate_month(d),
                        ann=d["annual_rate_pct"] * (12 if d.get("rate_period") == "month" else 1),
                        pay=pay or 0.0, pay_how=how, allowed=allowed is True, allowed_raw=allowed,
                        fee=float(d.get("prepay_fee_pct", 0) or 0) / 100))
    return out, notes


notes_lump = []


def simulate(debts_in, extra, strategy, lump, lump_target, rollover, max_months):
    debts = [dict(x) for x in debts_in]
    total_budget = sum(x["pay"] for x in debts) + extra
    interest_total = fee_total = paid_total = 0.0
    idle = {}
    payoff = {}
    if lump and lump_target:
        t = next(x for x in debts if x["id"] == lump_target)
        red = min(t["bal"], lump / (1 + t["fee"]))
        excess = lump - red * (1 + t["fee"])
        if excess > 0.005:
            notes_lump.append(excess)
        t["bal"] -= red
        fee_total += red * t["fee"]
        paid_total += red * (1 + t["fee"])
        if t["bal"] <= 0.005:
            payoff[t["id"]] = 0
    m = 0
    while m < max_months and any(x["bal"] > 0.005 for x in debts):
        m += 1
        for x in debts:
            if x["bal"] > 0.005:
                i = x["bal"] * x["r"]
                x["bal"] += i
                interest_total += i
        spent = 0.0
        for x in debts:
            if x["bal"] > 0.005:
                p = min(x["pay"], x["bal"])
                x["bal"] -= p
                spent += p
                paid_total += p
        if rollover:
            surplus = total_budget - spent if strategy != "none" else 0.0
            elig = [x for x in debts if x["bal"] > 0.005 and x["allowed"]]
            if strategy == "avalanche":
                elig.sort(key=lambda x: (-x["ann"], x["bal"]))
            elif strategy == "snowball":
                elig.sort(key=lambda x: (x["bal"], -x["ann"]))
            for x in elig:
                if surplus <= 0.005:
                    break
                red = min(x["bal"], surplus / (1 + x["fee"]))
                x["bal"] -= red
                fee_total += red * x["fee"]
                paid_total += red * (1 + x["fee"])
                surplus -= red * (1 + x["fee"])
            if rollover and surplus > 0.005:
                idle[m] = surplus
        for x in debts:
            if x["bal"] <= 0.005 and x["id"] not in payoff:
                payoff[x["id"]] = m
    remaining = sum(max(0.0, x["bal"]) for x in debts)
    return dict(months=m, done=remaining <= 0.01, interest=interest_total, fees=fee_total, paid=paid_total,
                payoff=payoff, remaining=remaining, idle=idle)


def cmd_debt(data, extra, lump, lump_target, assume_prepay, max_months):
    if report_validation(data):
        return 1
    unk = [d["id"] for d in data.get("debts", []) if d.get("principal", 0) > 0 and not rate_known(d)]
    if unk:
        print("E_RATE_UNKNOWN debt schedules need every interest rate; missing for: " + ", ".join(unk) + " (ask the lender; no placeholder is used)")
        return 1
    debts, notes = build_sim_debts(data, assume_prepay)
    if not debts:
        print("UNKNOWN no debts with positive principal")
        return 1
    print(f"CONVENTIONS monthly rate = nominal annual/12/100; interest accrues before payment each month; payment = stated minimum; extra and freed minimums roll to the target debt; max-months={max_months}")
    for n in notes:
        print(n)
    cc = core(data)
    net = cc["income"] - cc["exp_total"] - cc["service"]
    lump_debts = [d["id"] for d in data.get("debts", []) if num(d.get("due_amount")) and num(d.get("due_in_months"))]
    if lump_debts:
        print("NOTE lump/balloon obligations (due_amount) on " + ", ".join(lump_debts) + " are NOT in these schedules; `cashflow` shows their liquidity gap and `scenario` deducts them in the month due")
    if extra < 0:
        print("E_ARGS --extra must be 0 or greater")
        return 1
    if extra > max(net, 0):
        print(f"W_EXTRA_UNAFFORDABLE extra {fmt(extra)}/month exceeds current positive net cashflow {fmt(max(net, 0))} (net cashflow = {fmt(net)}): the extra payment must come from cutting expenses or raising income, or it is not feasible as modelled")
    no_pay = [x for x in debts if x["pay"] <= 0]
    for x in no_pay:
        print(f"E_NO_PAYMENT debt {x['id']} has no payment or term: schedule cannot be computed")
    if no_pay:
        return 1
    for x in debts:
        if x["pay"] <= x["bal"] * x["r"] + 1e-9:
            print(f"W_NEG_AMORT debt {x['id']}: payment {fmt(x['pay'])} <= monthly interest {fmt(x['bal'] * x['r'])}: it only falls if extra is applied to it")
        if x["pay_how"] != "stated":
            print(f"ASSUMPTION debt {x['id']}: payment {fmt(x['pay'])} is {x['pay_how']}")
    excl = [x for x in debts if not x["allowed"]]
    for x in excl:
        why = "early_repayment_allowed is false" if x["allowed_raw"] is False else "early_repayment_allowed is unknown (not assumed allowed)"
        print(f"NOTE debt {x['id']} excluded from extra payments: {why}; it follows its own schedule")
    if lump:
        if not lump_target:
            print("E_LUMP --lump needs --lump-target ID")
            return 1
        t = next((x for x in debts if x["id"] == lump_target), None)
        if t is None:
            print(f"E_LUMP unknown debt id {lump_target}")
            return 1
        if lump <= 0:
            print("E_ARGS --lump must be greater than 0")
            return 1
        liq_cash = cc["liq"]["liquid"]
        if lump > liq_cash:
            print(f"W_LUMP_EXCEEDS_CASH lump {fmt(lump)} exceeds available cash (liquid assets only) {fmt(liq_cash)}: the source of the lump is UNKNOWN or must be an asset sale/loan not modelled here")
        else:
            must_ = cc["cat"]["essential"] + cc["service"]
            cov_ = f"; emergency coverage after lump = {(liq_cash - lump) / must_:.2f} months" if must_ > 0 else ""
            print(f"LUMP funding check: available cash after paying the lump from cash = {fmt(liq_cash - lump)}{cov_}")
        if not t["allowed"]:
            print(f"E_PREPAY_NOT_ALLOWED lump sum refused: debt {lump_target} early repayment is not confirmed allowed; confirm the contract (or pass --assume-prepay-allowed to model it as an assumption)")
            return 1
    base = simulate(debts, 0.0, "none", 0.0, None, False, max_months)
    print(f"BASELINE minimums only, no rollover: months={base['months']}{'' if base['done'] else '+ (NOT paid off; remaining ' + fmt(base['remaining']) + ')'} total-interest={fmt(base['interest'])} payoff-months={base['payoff']}")
    res = {}
    del notes_lump[:]
    for strat in ("avalanche", "snowball"):
        r = simulate(debts, extra, strat, lump or 0.0, lump_target, True, max_months)
        res[strat] = r
        order = ", ".join(f"{k}@{v}" for k, v in sorted(r["payoff"].items(), key=lambda kv: kv[1]))
        status = "" if r["done"] else f" NOT PAID OFF (remaining {fmt(r['remaining'])})"
        if r["idle"]:
            first = min(r["idle"])
            big = r["idle"][first]
            print(f"{strat.upper()} NOTE from month {first}, {fmt(big)}/month of budgeted payment capacity had no debt eligible for extra payments ({len(r['idle'])} months with idle capacity); it is not applied and not counted as saved")
        print(f"{strat.upper()} extra={fmt(extra)}/month lump={fmt(lump or 0)}: months={r['months']}{status} total-interest={fmt(r['interest'])} prepay-fees={fmt(r['fees'])} payoff-order(debt@month)={order}")
        if base["done"] and r["done"]:
            print(f"{strat.upper()} interest saved vs baseline = {fmt(base['interest'] - r['interest'])}; months saved = {base['months'] - r['months']}")
    if notes_lump:
        print(f"NOTE the lump {fmt(lump)} is larger than the balance of {lump_target} (plus any prepay fee): {fmt(notes_lump[0])} of it is not applied to any debt and is not counted as saved")
    a, s = res["avalanche"], res["snowball"]
    if a["done"] and s["done"]:
        diff = s["interest"] + s["fees"] - a["interest"] - a["fees"]
        if abs(diff) < 0.005:
            print("COMPARE avalanche and snowball cost the same total here (interest + fees)")
        else:
            cheaper = "avalanche" if diff > 0 else "snowball"
            print(f"COMPARE {cheaper} costs {fmt(abs(diff))} less in interest + fees; months: avalanche={a['months']} snowball={s['months']}. First debt cleared: avalanche month {min(a['payoff'].values())}, snowball month {min(s['payoff'].values())}. Choice also depends on motivation (owner's call)")
    return 0


# ----------------------------------------------------------------- loan / irr
def irr_month(cfs):
    """Monthly IRR of cashflows cfs[0..n] by bisection; returns None if no sign change."""
    def npv(r):
        try:
            return sum(cf / (1 + r) ** t for t, cf in enumerate(cfs))
        except (OverflowError, ZeroDivisionError):
            return float("inf")
    lo, hi = -0.5, 5.0
    flo, fhi = npv(lo), npv(hi)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = npv(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2


def cmd_loan(a):
    if a.principal <= 0 or a.term <= 0 or a.rate < 0:
        print("E_ARGS principal>0, term>0, rate>=0 required")
        return 1
    if (a.fee_pct or 0) < 0 or (a.fee_fixed or 0) < 0:
        print("E_ARGS fees must be >= 0")
        return 1
    if 0 < a.rate < 1:
        print(f"W_RATE_FRACTION --rate {a.rate:g} is below 1 percent: if you meant a fraction (0.12 for 12%) pass {a.rate * 100:g}")
    r = a.rate / 12 / 100
    fee = a.principal * (a.fee_pct or 0) / 100 + (a.fee_fixed or 0)
    if a.flat:
        pay = a.principal / a.term + a.principal * a.rate / 12 / 100
        interest = pay * a.term - a.principal
        print(f"LOAN flat-rate: interest charged on the ORIGINAL principal every month; payment = P/n + P x rate/12 = {fmt(pay)}")
    else:
        pay = annuity(a.principal, r, a.term)
        interest = pay * a.term - a.principal
        print(f"LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = {fmt(pay)}")
    ear = ((1 + r) ** 12 - 1) * 100
    print(f"LOAN total interest={fmt(interest)} total paid={fmt(pay * a.term)} fees={fmt(fee)} total cost (interest + fees)={fmt(interest + fee)}")
    if a.flat:
        print(f"RATE stated flat rate {pct(a.rate)} (not comparable with declining-balance rates; use the EFFECTIVE COST line)")
    else:
        print(f"RATE stated nominal={pct(a.rate)}; effective annual from monthly compounding of the stated rate = {pct(ear)}")
    m = irr_month([-(a.principal - fee)] + [pay] * a.term)
    if m is None:
        print("UNKNOWN effective cost: IRR not found")
    else:
        print(f"EFFECTIVE COST all-in (IRR on net proceeds {fmt(a.principal - fee)} and {a.term} payments): nominal annual = {pct(m * 12 * 100)}, effective annual = {pct(((1 + m) ** 12 - 1) * 100)}")
        if a.flat:
            print(f"NOTE a flat rate of {pct(a.rate)} charges interest on the original principal for the whole term; the EFFECTIVE COST line above is the comparable declining-balance rate: compare lenders on that line, not on the stated rate")
    return 0


def balance_after(p, r, pay, n):
    b = p
    for _ in range(n):
        b = b * (1 + r) - pay
    return b


def cmd_refi(a):
    r0, r1 = a.rate / 12 / 100, a.new_rate / 12 / 100
    if a.balance <= 0 or a.new_term <= 0 or a.rate < 0 or a.new_rate < 0 or (a.term is not None and a.term <= 0) or (a.payment is not None and a.payment <= 0) \
            or (a.new_fee_pct or 0) < 0 or (a.new_fee_fixed or 0) < 0 or (a.prepay_penalty_pct or 0) < 0:
        print("E_ARGS balance>0, new-term>0, term>0, payment>0, rates>=0 and fees/penalty>=0 required")
        return 1
    for lab_, v_ in (("rate", a.rate), ("new-rate", a.new_rate)):
        if 0 < v_ < 1:
            print(f"W_RATE_FRACTION --{lab_} {v_:g} is below 1 percent: if you meant a fraction (0.12 for 12%) pass {v_ * 100:g}")
    if a.payment is not None:
        pay0 = a.payment
        if pay0 <= a.balance * r0 + 1e-9:
            print("E_NEG_AMORT current payment does not cover interest: current payoff time is infinite")
            return 1
        n0 = math.ceil(math.log(pay0 / (pay0 - a.balance * r0)) / math.log(1 + r0)) if r0 > 0 else math.ceil(a.balance / pay0)
    elif a.term:
        n0, pay0 = a.term, annuity(a.balance, r0, a.term)
    else:
        print("E_ARGS need --payment or --term for the current loan")
        return 1
    fee = a.balance * (a.new_fee_pct or 0) / 100 + (a.new_fee_fixed or 0)
    pen = a.balance * (a.prepay_penalty_pct or 0) / 100
    pay1 = annuity(a.balance, r1, a.new_term)
    cost0, b_ = 0.0, a.balance
    for _ in range(n0):
        b_ *= 1 + r0
        p_ = min(pay0, b_)
        cost0 += p_
        b_ -= p_
    print(f"CURRENT balance={fmt(a.balance)} rate={pct(a.rate)} payment={fmt(pay0)} remaining months={n0} remaining payments total={fmt(cost0)} (interest {fmt(cost0 - a.balance)})")
    print(f"NEW rate={pct(a.new_rate)} term={a.new_term} payment={fmt(pay1)} one-off fee={fmt(fee)} + current-loan prepayment penalty={fmt(pen) if a.prepay_penalty_pct is not None else 'UNKNOWN (not given; 0.00 used in this arithmetic)'}")
    print(f"PAYMENT CHANGE monthly = {fmt(pay1 - pay0)} ({'lower' if pay1 < pay0 else 'higher or equal'})")
    T = n0
    cum1 = pay1 * min(T, a.new_term)
    rem1 = max(0.0, balance_after(a.balance, r1, pay1, min(T, a.new_term)))
    net_new = cum1 + rem1 + fee + pen
    print(f"COST AT MONTH {T} (when the current loan would end): current = {fmt(cost0)}; new = payments so far {fmt(cum1)} + balance still owed {fmt(rem1)} + fees/penalty {fmt(fee + pen)} = {fmt(net_new)}; difference (new - current) = {fmt(net_new - cost0)}. This line EXCLUDES interest still to be paid after month {T} on the balance still owed; use COST TO FINAL PAYOFF for the full comparison")
    total_new = pay1 * a.new_term + fee + pen
    print(f"COST TO FINAL PAYOFF: current = {fmt(cost0)}; new = {fmt(total_new)} (payments {fmt(pay1 * a.new_term)} + fees/penalty {fmt(fee + pen)}); difference = {fmt(total_new - cost0)}")
    sav = pay0 - pay1
    if sav > 0 and (fee + pen) > 0:
        print(f"BREAK-EVEN on fees = fees / monthly payment saving = {(fee + pen) / sav:.1f} months (cash-flow view only; lower payment with a longer term can still cost more in total)")
    elif sav <= 0:
        print("BREAK-EVEN none: new payment is not lower")
    if a.new_term > n0:
        print(f"NOTE new term {a.new_term} is longer than the current remaining {n0} months: part of any payment saving is paid for with more months of interest")
    print("UNKNOWN eligibility, approval, the new lender's real terms and the current contract's early-repayment conditions are NOT assumed; confirm in writing before relying on any figure above")
    return 0


# ----------------------------------------------------------------- scenario
def run_scenario(data, c, args, sell=None):
    horizon = args.horizon
    debts = []
    for d in data.get("debts", []):
        if d["principal"] <= 0:
            continue
        pay, _ = debt_payment(d)
        pay = pay or 0.0
        r = debt_rate_month(d, args.rate_shock_pp or 0.0)
        if d.get("rate_type") == "floating" and args.rate_shock_pp:
            if num(d.get("term_months_remaining")) and d["term_months_remaining"] > 0:
                n_ = d["term_months_remaining"]
                pay = pay + (annuity(d["principal"], r, n_) - annuity(d["principal"], debt_rate_month(d), n_))
            else:
                pay = pay + d["principal"] * (args.rate_shock_pp / 1200)
        lump_m = d["due_in_months"] if num(d.get("due_amount")) and num(d.get("due_in_months")) else None
        debts.append(dict(bal=float(d["principal"]), r=r, pay=pay, due=d["due_amount"] if lump_m else 0.0, due_m=lump_m))
    cash = c["liq"]["liquid"]
    path, first_short, min_cash, short_total = [], None, cash, 0.0
    base_income = c["income"]
    ess, disc, irr = c["cat"]["essential"], c["cat"]["discretionary"], c["cat"]["irregular"]
    exp_mult = 1 + (args.expense_increase_pct or 0) / 100
    sold_income = 0.0
    for m in range(1, horizon + 1):
        inc = base_income
        if args.income_drop_pct:
            if args.income_drop_months is None or m <= args.income_drop_months:
                inc = base_income * (1 - args.income_drop_pct / 100)
        if args.job_loss_months and m <= args.job_loss_months:
            inc = args.residual_income or 0.0
        if sell:
            if m >= max(1, sell["delay"]):
                if m == max(1, sell["delay"]):
                    cash += sell["proceeds"]
                inc -= sell["lost_income"]
        expense = (ess + (0.0 if args.essential_only else disc + irr)) * exp_mult
        if args.essential_only:
            expense = ess * exp_mult
        service = 0.0
        for x in debts:
            if x["due_m"] is not None and m == math.ceil(x["due_m"]):
                service += x["due"]
                x["bal"] = 0.0
                continue
            if x["bal"] > 0.005:
                x["bal"] *= 1 + x["r"]
                p = min(x["pay"], x["bal"])
                x["bal"] -= p
                service += p
        oneoff = args.one_off if (args.one_off and m == (args.one_off_month or 1)) else 0.0
        cash += inc - expense - service - oneoff
        if cash < 0:
            if first_short is None:
                first_short = m
        min_cash = min(min_cash, cash)
        path.append(cash)
    short_total = max(0.0, -min_cash)
    return dict(first_short=first_short, min_cash=min_cash, end_cash=path[-1], short_total=short_total)


def cmd_scenario(data, args):
    if report_validation(data):
        return 1
    c = core(data)
    bad = []
    if args.horizon < 1:
        bad.append("--horizon must be >= 1")
    for nm_, v_, lo_, hi_ in (("--income-drop-pct", args.income_drop_pct, 0, 100), ("--haircut-pct", args.haircut_pct, 0, 100)):
        if v_ is not None and not lo_ <= v_ <= hi_:
            bad.append(f"{nm_} must be between {lo_} and {hi_}")
    for nm_, v_ in (("--one-off", args.one_off), ("--residual-income", args.residual_income), ("--income-drop-months", args.income_drop_months),
                    ("--job-loss-months", args.job_loss_months), ("--sell-delay-months", args.sell_delay_months)):
        if v_ is not None and v_ < 0:
            bad.append(f"{nm_} must be >= 0")
    if args.expense_increase_pct is not None and args.expense_increase_pct < -100:
        bad.append("--expense-increase-pct must be >= -100")
    if args.one_off_month is not None and args.one_off_month < 1:
        bad.append("--one-off-month must be >= 1")
    if bad:
        for b_ in bad:
            print("E_ARGS " + b_)
        return 1
    if args.income_drop_months is not None and not args.income_drop_pct:
        print("NOTE --income-drop-months has no effect without --income-drop-pct")
    if args.residual_income is not None and not args.job_loss_months:
        print("NOTE --residual-income has no effect without --job-loss-months")
    if args.one_off and (args.one_off_month or 1) > args.horizon:
        print(f"NOTE the one-off {fmt(args.one_off)} is placed in month {args.one_off_month}, after the horizon of {args.horizon} months: it is NOT in the SCENARIO run")
    if args.one_off and c["cat"]["irregular"] > 0:
        print(f"NOTE expenses[] already contain irregular items (monthly equivalent {fmt(c['cat']['irregular'])} deducted every month): a one-off for the same cost is counted twice; use --one-off only for a cost that is not in expenses[]")
    sell = None
    if args.sell:
        if args.haircut_pct is None:
            print("UNKNOWN asset sale needs --haircut-pct (owner-supplied discount to value; not assumed) and ideally --sell-delay-months")
            return 1
        a = next((x for x in data.get("assets", []) if x["id"] == args.sell), None)
        if a is None:
            print(f"E_ARGS unknown asset id {args.sell}")
            return 1
        if a.get("liquidity") == "liquid":
            print(f"E_ARGS asset {a['id']} is liquid: its value is already in AVAILABLE CASH, so selling it adds no cash; --sell is for semi-liquid or illiquid assets")
            return 1
        sell = dict(proceeds=a["value"] * (1 - args.haircut_pct / 100), lost_income=float(a.get("monthly_income", 0) or 0), delay=args.sell_delay_months or 0)
        print(f"ASSUMPTION sale of {a['id']} '{a.get('name')}' value {fmt(a['value'])} at haircut {args.haircut_pct:g}% (owner-supplied) -> proceeds {fmt(sell['proceeds'])} after {sell['delay']} months; income lost from asset {fmt(sell['lost_income'])}/month; debts secured on it are NOT automatically repaid (state if they must be)")
        if a.get("liquidity") == "illiquid" and not args.sell_delay_months:
            print("NOTE illiquid asset with delay 0 months assumed: pass --sell-delay-months for a realistic time to cash")
    lumps_ = [(d["id"], d["due_amount"], d["due_in_months"]) for d in data.get("debts", []) if num(d.get("due_amount")) and num(d.get("due_in_months"))]
    for did_, amt_, m_ in lumps_:
        if m_ <= args.horizon:
            print(f"ASSUMPTION debt {did_} lump {fmt(amt_)} is paid in month {math.ceil(m_)} (owner's due_amount/due_in_months) and settles the debt: its regular payments stop after that month in every run below")
        else:
            print(f"NOTE debt {did_} lump {fmt(amt_)} falls due in month {math.ceil(m_)}, after the horizon of {args.horizon} months: not in these runs")
    zero = argparse.Namespace(**{**vars(args), "income_drop_pct": None, "income_drop_months": None, "expense_increase_pct": None,
                                 "rate_shock_pp": None, "one_off": None, "job_loss_months": None, "residual_income": None, "essential_only": False})
    base = run_scenario(data, c, zero)
    shock = run_scenario(data, c, args)
    print(f"CONVENTIONS horizon={args.horizon} months; month-by-month cash = previous + income - expenses - debt service - one-off; income returns to normal after any job-loss months (re-employment at same income assumed); debts amortise at stated payments; floating debts re-priced from month 1 only when --rate-shock-pp given (stated payment + the annuity increase caused by the rate rise over the remaining term, or + balance x shock/12 if the term is unknown)")
    print(f"STARTING available cash (liquid only) = {fmt(c['liq']['liquid'])}")
    if args.essential_only:
        print("ASSUMPTION discretionary and irregular spending suspended (essential-only); irregular items still fall due in reality: check")
    def line(tag, r):
        fs = "none within horizon" if r["first_short"] is None else f"month {r['first_short']}"
        print(f"{tag}: first month cash < 0 = {fs}; lowest cash = {fmt(r['min_cash'])}; cash at month {args.horizon} = {fmt(r['end_cash'])}; peak shortfall = {fmt(r['short_total'])}")
    line("BASELINE (no shock)", base)
    line("SCENARIO", shock)
    if sell:
        no_sell_args = argparse.Namespace(**vars(args))
        r_keep = run_scenario(data, c, no_sell_args, None)
        r_sell = run_scenario(data, c, no_sell_args, sell)
        line("SCENARIO keep asset", r_keep)
        line("SCENARIO sell asset", r_sell)
        print(f"SELL vs KEEP cash at month {args.horizon}: difference = {fmt(r_sell['end_cash'] - r_keep['end_cash'])} (sell - keep); excludes taxes, fees and any price change of the asset, which are UNKNOWN unless the owner supplies them")
    unkr = [d["id"] for d in data.get("debts", []) if d.get("principal", 0) > 0 and not rate_known(d)]
    if unkr:
        print("NOTE interest rate UNKNOWN for " + ", ".join(unkr) + ": balances of these debts are not amortised correctly; only their stated payments are used")
    if args.rate_shock_pp:
        unk = [d["id"] for d in data.get("debts", []) if d.get("rate_type") not in ("fixed", "floating")]
        if unk:
            print("NOTE debts with unknown rate type were NOT shocked: " + ", ".join(unk) + " (confirm whether they are floating)")
    if shock["first_short"] is not None:
        sec = [d for d in data.get("debts", []) if has_collateral(d)]
        if sec:
            print("NOTE shortfall while secured debts exist (" + ", ".join(f"{d['id']}:{d['collateral']}" for d in sec) + "): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)")
    return 0


# ----------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("validate", "cashflow", "budget", "reserve", "debt", "scenario"):
        p = sp.add_parser(name)
        p.add_argument("file")
        if name == "cashflow":
            p.add_argument("--horizon", type=int, default=12)
        if name == "reserve":
            p.add_argument("--target-months", type=float, required=True)
            p.add_argument("--contribution", type=float)
            p.add_argument("--basis", choices=["essential", "essential+debt"], default="essential+debt")
        if name == "debt":
            p.add_argument("--extra", type=float, default=0.0)
            p.add_argument("--lump", type=float)
            p.add_argument("--lump-target")
            p.add_argument("--assume-prepay-allowed", action="store_true")
            p.add_argument("--max-months", type=int, default=600)
        if name == "scenario":
            p.add_argument("--horizon", type=int, default=24)
            p.add_argument("--income-drop-pct", type=float)
            p.add_argument("--income-drop-months", type=int)
            p.add_argument("--expense-increase-pct", type=float)
            p.add_argument("--rate-shock-pp", type=float)
            p.add_argument("--one-off", type=float)
            p.add_argument("--one-off-month", type=int)
            p.add_argument("--job-loss-months", type=int)
            p.add_argument("--residual-income", type=float)
            p.add_argument("--essential-only", action="store_true")
            p.add_argument("--sell")
            p.add_argument("--haircut-pct", type=float)
            p.add_argument("--sell-delay-months", type=int)
    p = sp.add_parser("loan")
    p.add_argument("--principal", type=float, required=True)
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--term", type=int, required=True)
    p.add_argument("--fee-pct", type=float)
    p.add_argument("--fee-fixed", type=float)
    p.add_argument("--flat", action="store_true")
    p = sp.add_parser("refi")
    p.add_argument("--balance", type=float, required=True)
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--payment", type=float)
    p.add_argument("--term", type=int)
    p.add_argument("--new-rate", type=float, required=True)
    p.add_argument("--new-term", type=int, required=True)
    p.add_argument("--new-fee-pct", type=float)
    p.add_argument("--new-fee-fixed", type=float)
    p.add_argument("--prepay-penalty-pct", type=float)
    a = ap.parse_args(argv)
    if a.cmd == "loan":
        return cmd_loan(a)
    if a.cmd == "refi":
        return cmd_refi(a)
    data = load(a.file)
    if a.cmd == "validate":
        return 1 if report_validation(data) else 0
    if a.cmd == "cashflow":
        return cmd_cashflow(data, a.horizon)
    if a.cmd == "budget":
        return cmd_budget(data)
    if a.cmd == "reserve":
        return cmd_reserve(data, a.target_months, a.contribution, a.basis)
    if a.cmd == "debt":
        return cmd_debt(data, a.extra, a.lump, a.lump_target, a.assume_prepay_allowed, a.max_months)
    if a.cmd == "scenario":
        return cmd_scenario(data, a)


if __name__ == "__main__":
    sys.exit(main())
