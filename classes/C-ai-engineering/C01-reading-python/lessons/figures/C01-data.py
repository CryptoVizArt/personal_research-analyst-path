"""Numbers behind the C1 Reading Python cards (lessons 1 to 4).

Data: Coin Metrics community data, Bitcoin daily metrics, CC BY-NC 4.0  https://github.com/coinmetrics/data
      Shiller S&P 500 monthly data, only its dates are used here       https://github.com/datasets/s-and-p-500
Run:  python C01-data.py        (needs numpy and pandas)
Downloaded files land next to this script and are not committed.
"""
import json
import pathlib
import urllib.request

import numpy as np
import pandas as pd

here = pathlib.Path(__file__).parent


def fetch(name, url):
    f = here / name
    if not f.exists():
        with urllib.request.urlopen(url, timeout=90) as resp:
            assert resp.status == 200, resp.status
            f.write_bytes(resp.read())
    return f


def monthly(s, how):
    try:
        return getattr(s.resample("ME"), how)()
    except ValueError:
        return getattr(s.resample("M"), how)()


raw = pd.read_csv(fetch("btc_coinmetrics.csv", "https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv"), low_memory=False)
out = {"dtype_text": str(raw["time"].dtype)}
df = raw[["time", "PriceUSD", "AdrActCnt", "TxCnt", "FlowInExUSD"]].copy()
df["time"] = pd.to_datetime(df["time"])
out["dtype_parsed"] = str(df["time"].dtype)
df = df.set_index("time")
px = df["PriceUSD"].dropna()
ret = px.pct_change()
day = lambda d: d.strftime("%Y-%m-%d")
W = slice("2018-01-01", "2025-12-31")
ann = lambda s: [round(float(s.mean() * 365), 6), round(float(s.mean() / s.std() * np.sqrt(365)), 2)]

# Lesson 1: one week of closes
week = px["2024-01-01":"2024-01-07"]
out["week"] = [[day(d), round(float(v), 2)] for d, v in week.items()]
out["week_ret"] = [None if np.isnan(v) else round(float(v), 5) for v in week.pct_change()]
out["week_np_mean"] = str(np.mean(week.pct_change().values))
out["week_pd_mean"] = round(float(week.pct_change().mean()), 5)

# Lesson 2: tables
head = df.loc["2024-01-01":"2024-01-05", ["PriceUSD", "AdrActCnt", "TxCnt"]]
out["head"] = [[day(d), round(float(r.PriceUSD), 2), int(r.AdrActCnt), int(r.TxCnt)] for d, r in head.iterrows()]
out["loc_rows"] = int(len(px.loc["2021-04-13":"2021-07-20"]))
out["list_slice_rows"] = len(list(range(100))[0:99])
r13 = ret["2013-01-01":"2025-12-31"]
big = r13[r13 < -0.10]
out["mask_total"], out["mask_n"] = int(len(r13)), int(len(big))
out["mask_worst"] = [[day(d), round(float(v), 6)] for d, v in big.nsmallest(3).items()]
out["mask_by_period"] = {"2013-2017": int((big.index.year <= 2017).sum()), "2018-2025": int((big.index.year >= 2018).sum())}
r = ret[W]
sig_same = (ret > 0).astype(float)
out["shift_bug"] = ann((sig_same * ret)[W])
out["shift_ok"] = ann((sig_same.shift(1) * ret)[W])
out["hold"] = ann(r)
t5 = pd.DataFrame({"ret": ret, "prev": ret.shift(1), "next": ret.shift(-1)})["2024-01-02":"2024-01-06"]
out["shift_table"] = [[day(d), round(float(a), 6), round(float(b), 6), round(float(c), 6)] for d, (a, b, c) in zip(t5.index, t5.values)]
ma200 = px.rolling(200).mean()
out["ma_first_valid"], out["ma_nan"] = day(ma200.first_valid_index()), int(ma200.isna().sum())
two = df[["PriceUSD", "FlowInExUSD"]].loc[px.index[0]:"2025-12-31"]
out["two_rows"], out["two_price"], out["two_flow"] = int(len(two)), int(two["PriceUSD"].count()), int(two["FlowInExUSD"].count())
out["two_dropna"], out["flow_first"] = int(len(two.dropna())), day(two["FlowInExUSD"].first_valid_index())

# Lesson 3: functions, loops, branches
p0, p1 = float(px["2024-01-01"]), float(px["2024-12-31"])
out["fn"] = [round(p0, 2), round(p1, 2), round(p1 / p0 - 1, 6)]
peak, worst, rows = 0.0, 0.0, []
for d in ["2021-04-13", "2021-05-19", "2021-06-22", "2021-07-20", "2021-10-20"]:
    p = float(px[d])
    peak = max(peak, p)
    dd = p / peak - 1
    worst = min(worst, dd)
    rows.append([d, round(p), round(peak), round(dd, 6), round(worst, 6)])
out["trace"] = rows
above = (px > ma200)[W]
out["above_days"], out["above_total"] = int(above.sum()), int(len(above))


def max_drawdown_loop(prices):
    peak, worst = prices[0], 0.0
    for p in prices:
        if p > peak:
            peak = p
        dd = p / peak - 1
        if dd < worst:
            worst = dd
    return worst


def dd_stats(w):
    dd = w / w.cummax() - 1
    trough = dd.idxmin()
    pk = w[:trough].idxmax()
    assert abs(max_drawdown_loop(list(w.values)) - dd.min()) < 1e-12
    return [round(float(dd.min()), 6), day(pk), round(float(w[pk])), day(trough), round(float(w[trough]))]


out["dd_2020_2021"] = dd_stats(px["2020-01-01":"2021-12-31"])
out["dd_2018_2025"] = dd_stats(px[W])

# Lesson 4: dates, joins, resampling, annualising, the planted bug
us = ["10/1/2021", "2/1/2021", "11/15/2021"]
out["sort_text"] = sorted(us)
out["sort_dates"] = [f"{d.month}/{d.day}/{d.year}" for d in sorted(pd.to_datetime(us, format="%m/%d/%Y"))]
sh = pd.read_csv(fetch("shiller_sp500.csv", "https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv"))
sp = sh.assign(Date=pd.to_datetime(sh["Date"])).set_index("Date")["SP500"]["2014-01-01":"2025-12-31"]
bm = monthly(px, "last")["2014-01-01":"2025-12-31"]
out["join_stamps"] = [day(bm.index[0]), day(sp.index[0])]
out["join_naive"] = int(len(pd.concat([bm, sp], axis=1).dropna()))
out["join_period"] = int(len(pd.concat([bm.to_period("M"), sp.to_period("M")], axis=1).dropna()))
jan = px["2024-01-01":"2024-01-31"]
dec = px["2023-12-01":"2023-12-31"]
out["jan"] = {"first": round(float(jan.iloc[0])), "last": round(float(jan.iloc[-1])), "mean": round(float(jan.mean())), "max": round(float(jan.max())),
              "ret_last": round(float(jan.iloc[-1] / dec.iloc[-1] - 1), 6), "ret_mean": round(float(jan.mean() / dec.mean() - 1), 6)}
m_end = np.log(monthly(px, "last")).diff()[W]
m_avg = np.log(monthly(px, "mean")).diff()[W]
out["vol_month_end"], out["vol_month_avg"] = round(float(m_end.std() * np.sqrt(12)), 6), round(float(m_avg.std() * np.sqrt(12)), 6)
y23 = px["2023-01-01":"2023-12-31"]
out["y23_prices"], out["y23_returns"] = int(len(y23)), int(y23.pct_change().count())
sd = float(np.log(px).diff()[W].std())
out["sd_daily"], out["vol_252"], out["vol_365"] = round(sd, 5), round(sd * np.sqrt(252), 6), round(sd * np.sqrt(365), 6)
signal = (px > ma200).astype(float)
out["trend_bug"] = ann((signal * ret)[W])
out["trend_ok"] = ann((signal.shift(1) * ret)[W])
cross = (signal != signal.shift(1))[W]
out["trend_cross_days"] = int(cross.sum())

for k, v in out.items():
    print(f"{k}: {v}")
(here / "C01-data.json").write_text(json.dumps(out))
