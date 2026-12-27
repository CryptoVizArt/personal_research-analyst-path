"""Numbers behind the A1 Returns and fat tails cards (lessons 1 and 2).

Data: Coin Metrics community data, Bitcoin daily prices (PriceUSD), CC BY-NC 4.0  https://github.com/coinmetrics/data
Run:  python A01-data.py        (needs numpy, pandas and scipy)
Downloaded files land next to this script and are not committed.
"""
import json
import pathlib
import urllib.request

import numpy as np
import pandas as pd
from scipy import stats

here = pathlib.Path(__file__).parent
f = here / "btc_coinmetrics.csv"
if not f.exists():
    with urllib.request.urlopen("https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv", timeout=90) as resp:
        assert resp.status == 200, resp.status
        f.write_bytes(resp.read())
px = pd.read_csv(f, usecols=["time", "PriceUSD"], parse_dates=["time"]).dropna().set_index("time")["PriceUSD"]
day = lambda d: d.strftime("%Y-%m-%d")
W = slice("2018-01-01", "2025-12-31")
out = {}


def resample(s, rule):
    try:
        return s.resample(rule).last()
    except ValueError:
        return s.resample({"ME": "M", "QE": "Q"}[rule]).last()


simple = px.pct_change()
logr = np.log(px).diff()
r, lr = simple[W], logr[W]
n = len(r)
out["n"] = n

# Lesson 1
chg = px.diff()
out["by_year"] = [[y, int((chg[str(y)].abs() > 1000).sum()), int((simple[str(y)].abs() > 0.05).sum())] for y in range(2017, 2026)]
big = chg[W].abs().idxmax()
out["biggest_dollar_day"] = [day(big), round(float(chg[big])), round(float(simple[big]), 6)]
d17 = simple["2017-01-01":"2017-12-31"].abs().idxmax()
out["biggest_pct_day_2017"] = [day(d17), round(float(chg[d17])), round(float(simple[d17]), 6)]
a, b = float(px["2021-04-13"]), float(px["2021-07-20"])
out["fall"] = [round(b / a - 1, 6), round(float(np.log(b / a)), 6)]
y24s, y24l = simple["2024-01-01":"2024-12-31"], logr["2024-01-01":"2024-12-31"]
p0, p1 = float(px["2023-12-31"]), float(px["2024-12-31"])
out["y2024"] = {"p0": round(p0), "p1": round(p1), "simple": round(p1 / p0 - 1, 6), "sum_simple": round(float(y24s.sum()), 6),
                "sum_log": round(float(y24l.sum()), 6), "log": round(float(np.log(p1 / p0)), 6)}
out["simple_vs_log"] = [[s, round(float(np.log(1 + s)), 6)] for s in (0.01, 0.10, 0.50, 1.00, -0.10, -0.50)]
pk = "2021-11-08"
after = px[pk:]
rec = after[after > float(px[pk])].index[0]
tr = px[pk:rec].idxmin()
fall = float(px[tr] / px[pk] - 1)
out["cycle"] = {"peak": [pk, round(float(px[pk]))], "trough": [day(tr), round(float(px[tr]))], "fall": round(fall, 6), "gain_needed": round(1 / (1 + fall) - 1, 6),
                "recovered": day(rec), "days_down": int((tr - pd.Timestamp(pk)).days), "days_back": int((rec - tr).days)}
out["loss_gain"] = [[x, round(1 / (1 - x) - 1, 6)] for x in (0.10, 0.20, 0.30, 0.50, 0.75, 0.90)]
years = n / 365
growth = float((1 + r).prod())
out["means"] = {"mean_daily": round(float(r.mean()), 6), "median_daily": round(float(r.median()), 6), "arith_annual": round(float(r.mean() * 365), 6),
                "cagr": round(growth ** (1 / years) - 1, 6), "multiple": round(growth, 2), "mean_log_annual": round(float(lr.mean() * 365), 6),
                "sd_daily": round(float(r.std()), 5), "drag": round(float(r.var() * 365 / 2), 6), "start": round(float(px["2017-12-31"])), "end": round(float(px["2025-12-31"]))}
wk = np.log(resample(px, "W")).diff()[W]
mo = np.log(resample(px, "ME")).diff()[W]
out["vol"] = {"daily": round(float(lr.std() * np.sqrt(365)), 6), "weekly": round(float(wk.std() * np.sqrt(365 / 7)), 6), "monthly": round(float(mo.std() * np.sqrt(12)), 6),
              "sd_daily": round(float(lr.std()), 5), "sd_weekly": round(float(wk.std()), 5), "sd_monthly": round(float(mo.std()), 5)}

# Lesson 2
mu, sd = float(lr.mean()), float(lr.std())
edges = np.round(np.arange(-0.15, 0.1501, 0.01), 2)
counts, _ = np.histogram(lr.values, bins=edges)
expected = n * np.diff(stats.norm.cdf(edges, mu, sd))
out["hist"] = {"edges": edges.tolist(), "counts": counts.tolist(), "normal": [round(float(x), 2) for x in expected],
               "below": int((lr < -0.15).sum()), "above": int((lr > 0.15).sum())}
out["stats"] = {"mean": round(mu, 5), "sd": round(sd, 5), "skew": round(float(stats.skew(lr)), 2), "excess_kurtosis": round(float(stats.kurtosis(lr)), 2),
                "min": [day(lr.idxmin()), round(float(lr.min()), 6), round(float(simple[lr.idxmin()]), 6)],
                "max": [day(lr.idxmax()), round(float(lr.max()), 6), round(float(simple[lr.idxmax()]), 6)],
                "within_1sd": round(float(((lr - mu).abs() < sd).mean()), 6)}
z = (lr - mu) / sd
out["sigma"] = [[k, int((z.abs() > k).sum()), round(float(n * 2 * stats.norm.sf(k)), 2)] for k in (2, 3, 4, 5)]
out["years_per_4sd_day"] = round(1 / (2 * stats.norm.sf(4)) / 365, 1)
far = z[z.abs() > 4].sort_values()
out["beyond_4sd"] = [[day(d), round(float(v), 1), round(float(simple[d]), 6)] for d, v in far.items()]
sq = (lr ** 2).sort_values(ascending=False)
top = int(round(n * 0.01))
zc = stats.norm.isf(0.005)
out["tail_share"] = {"days": top, "btc": round(float(sq.iloc[:top].sum() / sq.sum()), 6), "normal": round(float(2 * (zc * stats.norm.pdf(zc) + stats.norm.sf(zc))), 6)}
one, others = float(sq.iloc[0]), float(sq.iloc[1:].mean())
out["crash_share_90d"] = round(one / (one + 89 * others), 6)      # the worst day inside 90 otherwise average days
order = r.sort_values()
worst10, best10 = order.index[:10], order.index[-10:]
out["best_worst"] = {"hold": round(growth, 2), "no_best10": round(float((1 + r.drop(best10)).prod()), 2), "no_worst10": round(float((1 + r.drop(worst10)).prod()), 2),
                     "no_both": round(float((1 + r.drop(best10).drop(worst10)).prod()), 2),
                     "best": [[day(d), round(float(r[d]), 6)] for d in best10[::-1][:3]], "worst": [[day(d), round(float(r[d]), 6)] for d in worst10[:3]],
                     "best_near_worst_30d": int(sum(min(abs((d - w).days) for w in worst10) <= 30 for d in best10))}
for name, win in (("2018-2025", W), ("2013-2025", slice("2013-01-01", "2025-12-31"))):
    rows = []
    for label, s in (("daily", logr), ("weekly", np.log(resample(px, "W")).diff()), ("monthly", np.log(resample(px, "ME")).diff()), ("quarterly", np.log(resample(px, "QE")).diff())):
        s = s[win].dropna()
        rows.append([label, int(len(s)), round(float(stats.kurtosis(s)), 2), round(float(stats.skew(s)), 2)])
    out["kurt_" + name] = rows

gaps = np.array([min(abs((d - w).days) for w in worst10) for d in r.index])
out["near_worst_share"] = round(float((gaps <= 30).mean()), 6)       # share of all days within 30 days of a worst-10 day
mo13 = np.log(resample(px, "ME")).diff()["2013-01-01":"2025-12-31"]
topm = mo13.abs().idxmax()
out["kurt_monthly_2013_without_top"] = [day(topm)[:7], round(float(np.exp(mo13[topm]) - 1), 6), round(float(stats.kurtosis(mo13.drop(topm))), 2)]

for k, v in out.items():
    print(f"{k}: {v}")
(here / "A01-data.json").write_text(json.dumps(out))
