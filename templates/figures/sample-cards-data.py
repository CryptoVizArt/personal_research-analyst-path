"""Numbers and chart data behind the three sample cards in sample-lesson.html.

Data: Coin Metrics community data, Bitcoin daily prices (PriceUSD), CC BY-NC 4.0.
      https://github.com/coinmetrics/data
Run:  python sample-cards-data.py        (needs numpy, pandas, scipy)
The price file is downloaded next to this script and is not committed.
"""
import json
import pathlib
import urllib.request

import numpy as np
import pandas as pd
from scipy import stats

here = pathlib.Path(__file__).parent
csv = here / "btc_coinmetrics.csv"
if not csv.exists():
    url = "https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv"
    with urllib.request.urlopen(url, timeout=90) as resp:
        assert resp.status == 200, resp.status
        csv.write_bytes(resp.read())
px = pd.read_csv(csv, usecols=["time", "PriceUSD"], parse_dates=["time"]).dropna().set_index("time")["PriceUSD"]

# Card B9-02: Bitcoin's volatility, from daily log returns 2018 to 2025
r = np.log(px).diff().dropna()["2018-01-01":"2025-12-31"]
print("annualised volatility:", round(r.std() * np.sqrt(365), 4))

# Card B9-02: risk share of a Bitcoin sleeve, round-number inputs
vol_p, vol_b, rho = 0.10, 0.65, 0.40
for w in (0.01, 0.02, 0.04):
    var = (1 - w) ** 2 * vol_p ** 2 + w ** 2 * vol_b ** 2 + 2 * (1 - w) * w * rho * vol_p * vol_b
    cov = (1 - w) * rho * vol_p * vol_b + w * vol_b ** 2
    print(f"weight {w:.0%}: risk share {w * cov / var:.3f}")

# Card A4-03: 100 random signals against next-day returns
nxt = r.shift(-1).dropna().values
n = len(nxt)
y = (nxt - nxt.mean()) / nxt.std()


def test(signals):
    c = (signals - signals.mean(0)).T @ y / (n * signals.std(0))
    t = c * np.sqrt((n - 2) / (1 - c ** 2))
    return t, 2 * stats.t.sf(np.abs(t), n - 2)


rng = np.random.default_rng(20261226)
S = rng.standard_normal((n, 100))
t, p = test(S)
passed = np.where(p < 0.05)[0]
best = int(np.argmax(np.abs(t)))
strat = np.sign(S[:, best]) * np.sign(t[best]) * nxt
print("days:", n, "| passed:", passed.tolist(), "| best t:", round(float(t[best]), 2), "p:", round(float(p[best]), 4),
      "| Sharpe of best:", round(strat.mean() / strat.std() * np.sqrt(365), 2))
counts = np.array([(test(rng.standard_normal((n, 100)))[1] < 0.05).sum() for _ in range(1000)])
print("1000 repeats: mean passes", round(counts.mean(), 2), "| 5th, 50th, 95th percentile", np.percentile(counts, [5, 50, 95]).tolist())

# Card C2-04: maximum drawdown, 2020 to 2021
w = px["2020-01-01":"2021-12-31"]
dd = w / w.cummax() - 1
trough = dd.idxmin()
peak = w[:trough].idxmax()
print("max drawdown:", round(float(dd.min()), 4), "| peak", peak.date(), round(float(w[peak])), "| trough", trough.date(), round(float(w[trough])))
print("lowest / highest - 1:", round(float(w.min() / w.max() - 1), 4), "| low", w.idxmin().date(), round(float(w.min())),
      "| high", w.idxmax().date(), round(float(w.max())))

out = {"passed": passed.tolist(), "peak": [str(peak.date()), float(w[peak])], "trough": [str(trough.date()), float(w[trough])],
       "weekly": [[str(d.date()), round(float(v), 1)] for d, v in w.resample("W").last().items()]}
(here / "sample-cards-data.json").write_text(json.dumps(out))
