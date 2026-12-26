"""Numbers behind the A2 Probability by simulation cards (lesson 1).

Data: Coin Metrics community data, Bitcoin daily prices (PriceUSD), CC BY-NC 4.0  https://github.com/coinmetrics/data
Run:  python A02-data.py        (needs numpy and pandas)
Downloaded files land next to this script and are not committed.
"""
import json
import pathlib
import urllib.request

import numpy as np
import pandas as pd

here = pathlib.Path(__file__).parent
f = here / "btc_coinmetrics.csv"
if not f.exists():
    with urllib.request.urlopen("https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv", timeout=90) as resp:
        assert resp.status == 200, resp.status
        f.write_bytes(resp.read())
px = pd.read_csv(f, usecols=["time", "PriceUSD"], parse_dates=["time"]).dropna().set_index("time")["PriceUSD"]
W = slice("2018-01-01", "2025-12-31")
ret = px.pct_change()
r = ret[W]
n = len(r)
out = {"n": n}

# Card 1: a probability is a count divided by a count
up = r > 0
out["up"] = [int(up.sum()), n, round(float(up.mean()), 6)]
by_year = up.groupby(up.index.year).mean()
out["up_by_year"] = [[int(y), round(float(v), 6)] for y, v in by_year.items()]

# Card 2: conditioning
prev_up = (ret > 0).shift(1)[W].astype(bool)
out["up_after_up"] = [int((up & prev_up).sum()), int(prev_up.sum()), round(float(up[prev_up].mean()), 6)]
out["up_after_down"] = [int((up & ~prev_up).sum()), int((~prev_up).sum()), round(float(up[~prev_up].mean()), 6)]
crash = r < -0.05
prev_crash = (ret < -0.05).shift(1)[W].astype(bool)
out["crash"] = [int(crash.sum()), n, round(float(crash.mean()), 6)]
out["crash_after_crash"] = [int((crash & prev_crash).sum()), int(prev_crash.sum()), round(float(crash[prev_crash].mean()), 6)]
bigmove = r.abs() > 0.05
prev_big = (ret.abs() > 0.05).shift(1)[W].astype(bool)
out["big"] = [int(bigmove.sum()), n, round(float(bigmove.mean()), 6)]
out["big_after_big"] = [int((bigmove & prev_big).sum()), int(prev_big.sum()), round(float(bigmove[prev_big].mean()), 6)]

# Cards 3 and 4: a two-by-two table. "Below" is known the evening before: yesterday's close under yesterday's 200-day average.
ma200 = px.rolling(200).mean()
below = (px < ma200).shift(1)[W].astype(bool)
a, b = int((crash & below).sum()), int((~crash & below).sum())
c, d = int((crash & ~below).sum()), int((~crash & ~below).sum())
out["table"] = {"crash_below": a, "calm_below": b, "crash_above": c, "calm_above": d}
out["p_below"] = round((a + b) / n, 6)
out["p_crash_given_below"] = round(a / (a + b), 6)
out["p_crash_given_above"] = round(c / (c + d), 6)
out["p_below_given_crash"] = round(a / (a + c), 6)

# Card 5: when counting is hard, simulate
full = px["2018-01-01":"2025-12-31"]
vals = full.values
H = 90
starts = len(vals) - H
low = np.array([vals[i + 1:i + H + 1].min() / vals[i] - 1 for i in range(starts)])
rng = np.random.default_rng(20261227)
paths = np.cumprod(1 + rng.choice(r.values, size=(20000, H), replace=True), axis=1).min(axis=1) - 1
out["sim"] = {"horizon": H, "windows": int(starts), "paths": 20000}
for level in (0.20, 0.30, 0.40):
    out["sim"][f"hist_{int(level * 100)}"] = round(float((low <= -level).mean()), 6)
    out["sim"][f"boot_{int(level * 100)}"] = round(float((paths <= -level).mean()), 6)
rep = [float((np.cumprod(1 + rng.choice(r.values, size=(2000, H), replace=True), axis=1).min(axis=1) - 1 <= -0.30).mean()) for _ in range(20)]
out["sim"]["boot_30_range_2000_paths"] = [round(min(rep), 6), round(max(rep), 6)]

for k, v in out.items():
    print(f"{k}: {v}")
(here / "A02-data.json").write_text(json.dumps(out))
