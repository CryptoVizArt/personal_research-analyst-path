# B1 · Asset classes and return drivers

Class B · Markets, strategy, portfolio and risk · 12 hours · [master plan](../../../README.md#what-each-module-holds)

| | |
| --- | --- |
| **You own** | What equities, bonds, commodities, currencies and digital assets each pay for. Rates and risk premia. |
| **Lab** | Build one return-and-risk table across asset classes, with BTC as one row among them. |
| **Artifact** | Asset class scoreboard. |

## Lessons

Each lesson is five cards. The lesson link opens it as a page on GitHub. The card deck is the same lesson as an HTML page to swipe through: open it from your clone, or see [how to open the pages](../../../README.md#step-3--open-the-pages).

| Day | Lesson | Cards |
| --- | --- | --- |
| 3 | [1. What each asset pays you for](lessons/01-what-each-asset-pays-you-for.md)<br>[card deck](lessons/01-what-each-asset-pays-you-for.html) | `B1-01` A return has three sources: income, growth and repricing<br>`B1-02` Stocks pay you for owning profits<br>`B1-03` A bond's starting yield is most of its future return<br>`B1-04` Gold pays nothing, so its return is all price<br>`B1-05` Bitcoin's return is repricing, less new supply |
| 6 | [2. Rates and risk premia](lessons/02-rates-and-risk-premia.md)<br>[card deck](lessons/02-rates-and-risk-premia.html) | `B1-06` The safe rate is the bar every asset has to clear<br>`B1-07` A risk premium is the pay for holding what falls at bad times<br>`B1-08` A premium shows up over decades and vanishes for years<br>`B1-09` The price you pay sets the return you get<br>`B1-10` Inflation is the part of the return you never keep |
| 9 | [3. One table for all assets](lessons/03-one-table-for-all-assets.md)<br>[card deck](lessons/03-one-table-for-all-assets.html) | `B1-11` Put every asset on the same three numbers<br>`B1-12` Rank by return per unit of risk and the order changes<br>`B1-13` Correlation tells you whether assets fall together<br>`B1-14` Bitcoin's measured correlation with stocks has risen<br>`B1-15` The start date decides the answer |

## Numbers and charts

Every number on these cards comes from [`lessons/figures/B01-data.py`](lessons/figures/B01-data.py). It downloads its own data and prints the values.

```bash
python lessons/figures/B01-data.py
```

## Not built yet

- The lab: `lab/spec.md`, `lab/agent-brief.md` and `lab/tests/`
- The artifact: `artifact/index.html`
- `checks.md` and `resources.md`
