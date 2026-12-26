# A2 · Probability by simulation

Class A · Statistics and time series · 8 hours · [master plan](../../../README.md#what-each-module-holds)

| | |
| --- | --- |
| **You own** | Conditional probability and base rates. |
| **Lab** | Simulate a leveraged long and estimate liquidation odds at 2x, 5x and 10x. |
| **Artifact** | Liquidation odds simulator. |

## Lessons

Each lesson is five cards. The lesson link opens it as a page on GitHub. The card deck is the same lesson as an HTML page to swipe through: open it from your clone, or see [how to open the pages](../../../README.md#step-3--open-the-pages).

| Day | Lesson | Cards |
| --- | --- | --- |
| 8 | [1. Probability as counting](lessons/01-probability-as-counting.md)<br>[card deck](lessons/01-probability-as-counting.html) | `A2-01` A probability is a count divided by a count<br>`A2-02` A condition changes which days you count<br>`A2-03` Compare every signal with the base rate<br>`A2-04` The chance of A given B is not the chance of B given A<br>`A2-05` When the count is hard, simulate |

## Numbers and charts

Every number on these cards comes from [`lessons/figures/A02-data.py`](lessons/figures/A02-data.py). It downloads its own data and prints the values.

```bash
python lessons/figures/A02-data.py
```

## Not built yet

- The lab: `lab/spec.md`, `lab/agent-brief.md` and `lab/tests/`
- The artifact: `artifact/index.html`
- `checks.md` and `resources.md`
