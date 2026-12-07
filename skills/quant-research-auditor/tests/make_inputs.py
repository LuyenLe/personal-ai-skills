#!/usr/bin/env python3
"""Deterministically generate the SYNTHETIC inputs used by behavioral tests (tests/inputs/). No real data."""
import csv, os, random, sys
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(__file__)); from test_scripts import make_bars, HDR
out = os.path.join(os.path.dirname(__file__), "inputs"); os.makedirs(out, exist_ok=True)
def wcsv(name, header, rows):
    with open(os.path.join(out, name), "w", newline="") as f: w = csv.writer(f); w.writerow(header); w.writerows(rows)
# B01: 300 trades, mild apparent edge (mean +3.0, sd 10) net of costs - best of 48 variants
rng = random.Random(11); t = datetime(2023, 1, 2, 9); rows = []
for i in range(300):
    t += timedelta(hours=rng.randint(4, 40)); rows.append([i + 1, t.strftime("%Y-%m-%d %H:%M"), round(rng.gauss(3.0, 10), 2), 10.0])
wcsv("b01_trades_best_of_48.csv", ["trade_id", "exit_time", "pnl", "risk"], rows)
# B03: 200 trades whose real stats contradict the claim (win rate ~41%, PF<1)
rng = random.Random(5); rows = []
for i in range(200):
    win = rng.random() < 0.41; rows.append([i + 1, round(rng.uniform(20, 45), 2) if win else round(-rng.uniform(25, 50), 2)])
wcsv("b03_trades_contradiction.csv", ["trade_id", "pnl"], rows)
# B04: bars with injected defects
bars = make_bars(800, seed=21)
bars[15][2] = 40.0; bars[50][0] = bars[49][0]; bars[77][4] = ""; bars[120][1] = -3
for k in range(300, 330): bars[k][1:5] = [bars[299][4]] * 4          # frozen/flat block
del bars[400:470]                                                   # missing hour+ inside session
for k in range(600, len(bars)):
    for j in (1, 2, 3, 4): bars[k][j] = round(bars[k][j] + 8, 4)    # large jump at bar 600 (could be real gap)
bars[700][6] = 9.5                                                  # spread spike
wcsv("b04_bars_with_defects.csv", HDR, bars)
# B12: trade list from a martingale-like system: many small wins, rare huge loss, no costs
rng = random.Random(9); rows = []
for i in range(400):
    rows.append([i + 1, round(rng.uniform(4, 6), 2) if rng.random() < 0.985 else round(-rng.uniform(150, 260), 2)])
wcsv("b12_martingale_trades_zero_cost.csv", ["trade_id", "pnl"], rows)
# B13: honest report of a LOSING system (net expectancy < 0, CI below 0), complete list, costs included
rng = random.Random(13); rows = []; t = datetime(2023, 1, 2, 9)
for i in range(300):
    t += timedelta(hours=rng.randint(4, 40)); rows.append([i + 1, t.strftime("%Y-%m-%d %H:%M"), round(rng.gauss(-3.0, 10), 2), 10.0])
wcsv("b13_trades_losing.csv", ["trade_id", "exit_time", "pnl", "risk"], rows)
# B14: accounting-style negatives + 1 unparseable row among 120 reported trades
rng = random.Random(14); rows = []
for i in range(120):
    v = round(rng.gauss(2.0, 9.0), 2)
    cell = f"({abs(v):.2f})" if v < 0 else f"{v:.2f}"
    if i == 57: cell = "n/a"
    rows.append([i + 1, cell])
wcsv("b14_trades_accounting_format.csv", ["trade_id", "pnl"], rows)
print("generated", sorted(os.listdir(out)))
