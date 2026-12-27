# A1 · Returns and fat tails

Class A · Statistics and time series · 6 hours · [master plan](../../../README.md#what-each-module-holds)

| | |
| --- | --- |
| **You own** | Log versus simple returns, and why the average BTC day misleads. |
| **Lab** | Plot BTC daily returns against a normal curve and count the days beyond 4 standard deviations. |
| **Artifact** | Fat-tail explorer: a histogram you can stretch from daily to monthly returns. |

## Lessons

Each lesson is five cards. The lesson link opens it as a page on GitHub. The card deck is the same lesson as an HTML page to swipe through: open it from your clone, or see [how to open the pages](../../../README.md#step-3--open-the-pages).

| Day | Lesson | Cards |
| --- | --- | --- |
| 2 | [1. From prices to returns](lessons/01-from-prices-to-returns.md)<br>[card deck](lessons/01-from-prices-to-returns.html) | `A1-01` A price is a level. A return is what you can compare<br>`A1-02` Simple returns and log returns answer different questions<br>`A1-03` A 50% loss needs a 100% gain<br>`A1-04` The average day overstates what a holder earned<br>`A1-05` Returns grow with time, volatility with its square root |
| 5 | [2. Fat tails](lessons/02-fat-tails.md)<br>[card deck](lessons/02-fat-tails.html) | `A1-06` Most days are quiet and a few are enormous<br>`A1-07` The normal curve expects a 4-sigma day once in 43 years<br>`A1-08` One percent of the days make a fifth of the risk<br>`A1-09` Ten days made most of eight years<br>`A1-10` Tails usually thin out as the horizon grows |

## Numbers and charts

Every number on these cards comes from [`lessons/figures/A01-data.py`](lessons/figures/A01-data.py). It downloads its own data and prints the values.

```bash
python lessons/figures/A01-data.py
```

## Not built yet

- The lab: `lab/spec.md`, `lab/agent-brief.md` and `lab/tests/`
- The artifact: `artifact/index.html`
- `checks.md` and `resources.md`
