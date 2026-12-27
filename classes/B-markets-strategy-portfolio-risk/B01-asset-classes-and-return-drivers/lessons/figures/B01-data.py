"""Numbers behind the B1 Asset classes and return drivers cards (lessons 1 to 3).

Data: Shiller's S&P 500 monthly data (price, dividends, earnings, CPI, long rate, CAPE)  https://github.com/datasets/s-and-p-500
      Monthly gold prices                                                                 https://github.com/datasets/gold-prices
      Coin Metrics community data, Bitcoin daily metrics, CC BY-NC 4.0                    https://github.com/coinmetrics/data
Run:  python B01-data.py        (needs numpy and pandas)
Notes: Shiller's stock prices and the gold prices are monthly averages, so Bitcoin is averaged by month too.
       Bond returns are approximated from the 10-year yield with Shiller's formula.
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


sh = pd.read_csv(fetch("shiller_sp500.csv", "https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv"))
sh.index = pd.PeriodIndex(pd.to_datetime(sh["Date"]), freq="M")
sh = sh[:"2025-12"]
P, DIV, E, CPI, Y, CAPE = sh["SP500"], sh["Dividend"], sh["Earnings"], sh["Consumer Price Index"], sh["Long Interest Rate"], sh["PE10"]
gd = pd.read_csv(fetch("gold_monthly.csv", "https://raw.githubusercontent.com/datasets/gold-prices/main/data/monthly.csv"))
GOLD = pd.Series(gd["Price"].values, index=pd.PeriodIndex(gd["Date"], freq="M"))[:"2025-12"]
bt = pd.read_csv(fetch("btc_coinmetrics.csv", "https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv"), usecols=["time", "PriceUSD", "CapMrktCurUSD", "SplyCur"], parse_dates=["time"]).dropna(subset=["PriceUSD"]).set_index("time")
BTC = bt["PriceUSD"].groupby(bt.index.to_period("M")).mean()[:"2025-12"]

STOCK = ((P + DIV / 12) / P.shift(1)).fillna(1).cumprod()                      # total return index
bond_r = Y.shift(1) / Y + Y.shift(1) / 1200 + (1 + Y / 1200) ** -119 * (1 - Y.shift(1) / Y)
BOND = bond_r.fillna(1).cumprod()
cagr = lambda s, a, b: float((s[b] / s[a]) ** (12 / (pd.Period(b, "M") - pd.Period(a, "M")).n) - 1)
pct = lambda x: round(float(x), 6)
out = {}

# Lesson 1 ------------------------------------------------------------
a, b = "1925-12", "2025-12"
price, eps, pe = cagr(P, a, b), cagr(E, a, b), cagr(P / E, a, b)
total, infl = cagr(STOCK, a, b), cagr(CPI, a, b)
out["decomp"] = {"total": pct(total), "price": pct(price), "dividends": pct((1 + total) / (1 + price) - 1), "earnings_growth": pct(eps), "valuation_change": pct(pe),
                 "inflation": pct(infl), "real_total": pct((1 + total) / (1 + infl) - 1), "pe_start": round(float(P[a] / E[a]), 1), "pe_end": round(float(P[b] / E[b]), 1),
                 "check_price": pct((1 + eps) * (1 + pe) - 1)}
real_stock, real_price = STOCK / CPI, P / CPI
out["equity"] = {"real_total_multiple": round(float(real_stock[b] / real_stock[a]), 1), "real_price_multiple": round(float(real_price[b] / real_price[a]), 1),
                 "nominal_total_multiple": round(float(STOCK[b] / STOCK[a])), "div_yield_start": pct(DIV[a] / P[a]), "div_yield_end": pct(DIV[b] / P[b]),
                 "avg_div_yield": pct((DIV / P)[a:b].mean()), "worst_real_drawdown": pct((real_stock[a:b] / real_stock[a:b].cummax() - 1).min()),
                 "worst_real_drawdown_month": str((real_stock[a:b] / real_stock[a:b].cummax() - 1).idxmin())}
fwd_bond = (BOND.shift(-120) / BOND) ** 0.1 - 1
starts = fwd_bond["1926-01":"2015-12"].dropna()
y0 = Y[starts.index] / 100
out["bond"] = {"n": int(len(starts)), "corr": round(float(np.corrcoef(y0, starts)[0, 1]), 2), "mean_abs_gap": pct((starts - y0).abs().mean()),
               "scatter": [[int(p.year), pct(y0[p]), pct(starts[p])] for p in starts.index if p.month == 1],
               "y_1981_09": pct(Y["1981-09"] / 100), "fwd_1981_09": pct(fwd_bond["1981-09"]), "y_2015_12": pct(Y["2015-12"] / 100), "fwd_2015_12": pct(fwd_bond["2015-12"]),
               "y_2020_07": pct(Y["2020-07"] / 100), "since_2020_07": pct(cagr(BOND, "2020-07", "2025-12")), "y_end": pct(Y["2025-12"] / 100)}
real_gold = GOLD / CPI * CPI["2025-12"]
g0 = "1971-08"
pk80 = real_gold["1979-01":"1981-12"].idxmax()
later = real_gold[pk80:][1:]
back = later[later > real_gold[pk80]].index
low = GOLD[pk80:"2005-12"].idxmin()
out["gold"] = {"nominal_cagr": pct(cagr(GOLD, g0, "2025-12")), "real_cagr": pct(cagr(real_gold, g0, "2025-12")), "price_start": round(float(GOLD[g0]), 2), "price_end": round(float(GOLD["2025-12"])),
               "peak_1980": [str(pk80), round(float(GOLD[pk80])), round(float(real_gold[pk80]))], "real_back_above": str(back[0]) if len(back) else None,
               "nominal_low": [str(low), round(float(GOLD[low])), pct(GOLD[low] / GOLD[pk80] - 1)], "real_low_fall": pct(real_gold[pk80:"2005-12"].min() / real_gold[pk80] - 1),
               "series": [[str(p), round(float(v))] for p, v in real_gold[g0:"2025-12"].items() if p.month in (6, 12)]}
d0, d1 = "2017-12-31", "2025-12-31"
out["btc_split"] = {"price": round(float(bt["PriceUSD"][d1] / bt["PriceUSD"][d0]), 2), "market_cap": round(float(bt["CapMrktCurUSD"][d1] / bt["CapMrktCurUSD"][d0]), 2),
                    "supply": round(float(bt["SplyCur"][d1] / bt["SplyCur"][d0]), 3), "supply_start": round(float(bt["SplyCur"][d0]) / 1e6, 2), "supply_end": round(float(bt["SplyCur"][d1]) / 1e6, 2),
                    "price_start": round(float(bt["PriceUSD"][d0])), "price_end": round(float(bt["PriceUSD"][d1])),
                    "sp_price": round(float(P["2025-12"] / P["2017-12"]), 2), "sp_earnings": round(float(E["2025-12"] / E["2017-12"]), 2),
                    "sp_pe": round(float((P / E)["2025-12"] / (P / E)["2017-12"]), 2), "sp_pe_start": round(float((P / E)["2017-12"]), 1), "sp_pe_end": round(float((P / E)["2025-12"]), 1)}

# Lesson 2 ------------------------------------------------------------
infl12 = CPI / CPI.shift(12) - 1
dec = [p for p in Y["1960-12":"2025-12"].index if p.month == 12]
out["rates"] = {"series": [[int(p.year), pct(Y[p] / 100), pct(infl12[p])] for p in dec], "yield_max": [str(Y["1960-01":].idxmax()), pct(Y["1960-01":].max() / 100)],
                "yield_min": [str(Y["1960-01":].idxmin()), pct(Y["1960-01":].min() / 100)], "negative_real_decembers": int(sum(Y[p] / 100 < infl12[p] for p in dec)), "decembers": len(dec),
                "end": [pct(Y["2025-12"] / 100), pct(infl12["2025-12"])]}
decades = []
for y in range(1930, 2021, 10):
    s, e = f"{y - 1}-12", f"{min(y + 9, 2025)}-12"
    decades.append([f"{y}s" if y < 2020 else "2020 to 2025", pct(cagr(STOCK, s, e)), pct(cagr(BOND, s, e)), pct(cagr(STOCK, s, e) - cagr(BOND, s, e))])
out["premium"] = {"decades": decades, "stocks": pct(cagr(STOCK, a, b)), "bonds": pct(cagr(BOND, a, b)), "stocks_multiple": round(float(STOCK[b] / STOCK[a])), "bonds_multiple": round(float(BOND[b] / BOND[a]))}
for yrs in (10, 20):
    m = yrs * 12
    diff = ((STOCK.shift(-m) / STOCK) ** (1 / yrs) - (BOND.shift(-m) / BOND) ** (1 / yrs))["1925-12":].dropna()
    neg = diff < 0
    run = (neg != neg.shift()).cumsum()[neg]
    out[f"roll{yrs}"] = {"windows": int(len(diff)), "bonds_won": pct(neg.mean()), "worst": [str(diff.idxmin()), pct(diff.min())], "best": [str(diff.idxmax()), pct(diff.max())],
                        "last": [str(diff.index[-1]), pct(diff.iloc[-1])], "longest_losing_run_months": int(run.value_counts().max()) if neg.any() else 0,
                        "series": [[int(p.year), pct(v)] for p, v in diff.items() if p.month == 12]}
fwd_real = (real_stock.shift(-120) / real_stock) ** 0.1 - 1
cs = pd.DataFrame({"cape": CAPE, "fwd": fwd_real})["1926-01":"2015-12"].dropna()
cs["bucket"] = pd.qcut(cs["cape"], 5, labels=False)
out["cape"] = {"n": int(len(cs)), "corr": round(float(cs["cape"].corr(cs["fwd"])), 2),
               "buckets": [[round(float(g["cape"].min()), 1), round(float(g["cape"].max()), 1), pct(g["fwd"].mean()), pct(g["fwd"].min()), pct(g["fwd"].max())] for _, g in cs.groupby("bucket")],
               "now": round(float(CAPE["2025-12"]), 1), "share_of_history_below_now": pct((CAPE["1926-01":"2025-12"] < CAPE["2025-12"]).mean()),
               "cape_2015_12": round(float(CAPE["2015-12"]), 1), "fwd_2015_12": pct(fwd_real["2015-12"])}
out["cape"]["min_2015_2025"] = round(float(CAPE["2015-12":"2025-12"].min()), 1)
out["bond"]["lowest_yield_month"] = str(Y.idxmin())
s0 = "1970-12"
out["real"] = {"cpi_multiple": round(float(CPI[b] / CPI[s0]), 2), "inflation": pct(cagr(CPI, s0, b)),
               "rows": [[name, pct(cagr(s, s0, b)), pct((1 + cagr(s, s0, b)) / (1 + cagr(CPI, s0, b)) - 1)] for name, s in (("Stocks", STOCK), ("Bonds", BOND), ("Gold", GOLD))]}

# Lesson 3 ------------------------------------------------------------
t0, t1 = "2013-12", "2025-12"
assets = {"Stocks": STOCK, "Bonds": BOND, "Gold": GOLD, "Bitcoin": BTC}
lr = pd.DataFrame({k: np.log(v).diff() for k, v in assets.items()})["2014-01":t1]
board = []
for k, v in assets.items():
    w = v[t0:t1]
    board.append([k, pct(cagr(v, t0, t1)), pct(lr[k].std() * np.sqrt(12)), pct((w / w.cummax() - 1).min()), str((w / w.cummax() - 1).idxmin()), round(float(w[t1] / w[t0]), 2)])
out["board"] = board
out["board_months"] = int(len(lr))
daily = bt["PriceUSD"]["2013-12-31":"2025-12-31"]
me = daily.groupby(daily.index.to_period("M")).last()
out["btc_daily"] = {"vol": pct(np.log(daily).diff().std() * np.sqrt(365)), "max_drawdown": pct((daily / daily.cummax() - 1).min()), "month_end_vol": pct(np.log(me).diff().std() * np.sqrt(12)),
                    "month_end_drawdown": pct((me / me.cummax() - 1).min())}
out["ratio"] = [[k, round(c / v, 2)] for k, c, v, *_ in board]
out["corr"] = {"names": list(lr.columns), "matrix": [[round(float(x), 2) for x in row] for row in lr.corr().values]}
rc = lr["Bitcoin"].rolling(36).corr(lr["Stocks"]).dropna()
out["rolling_corr"] = {"series": [[str(p), round(float(v), 2)] for p, v in rc.items()], "first": [str(rc.index[0]), round(float(rc.iloc[0]), 2)], "last": [str(rc.index[-1]), round(float(rc.iloc[-1]), 2)],
                       "min": [str(rc.idxmin()), round(float(rc.min()), 2)], "max": [str(rc.idxmax()), round(float(rc.max()), 2)],
                       "corr_2014_2019": round(float(lr[:"2019-12"]["Bitcoin"].corr(lr[:"2019-12"]["Stocks"])), 2), "corr_2020_2025": round(float(lr["2020-01":]["Bitcoin"].corr(lr["2020-01":]["Stocks"])), 2)}
out["start_dates"] = [[s, pct(cagr(BTC, s, t1)), pct(cagr(STOCK, s, t1)), round(float(BTC[s]))] for s in ("2013-12", "2015-12", "2017-12", "2018-12", "2021-11", "2022-12")]

for k, v in out.items():
    print(f"{k}: {v}")
(here / "B01-data.json").write_text(json.dumps(out))
