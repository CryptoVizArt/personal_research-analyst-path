# Day 9 · B1 · One table for all assets

Class B · Markets, strategy, portfolio and risk · B1 · Asset classes and return drivers · Lesson 3 · One table for all assets · 5 cards

[Open as a card deck](03-one-table-for-all-assets.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## B1-11 · Put every asset on the same three numbers

Concept: return, volatility and drawdown · Card 11 · 10 min

> **Predict first.** From 2014 to 2025 Bitcoin returned 48% a year. About how many times more volatile than US stocks was it?

![Return against volatility for US stocks, Treasuries, gold and Bitcoin, 2014 to 2025](figures/B1-11.svg)

*Across: yearly volatility. Up: compound return per year. Four assets, 2014 to 2025.*

### The point

Asset classes become comparable once each is reduced to the same three numbers, measured on the same dates with the same sampling: compound return, volatility and the worst drawdown. This table is the first version of the module's lab.

### How it works

| 2014 to 2025 | Return | Volatility | Worst fall |
| --- | ---: | ---: | ---: |
| Stocks | 13.7% | 11.9% | −19.3% |
| 10-year Treasuries | 1.7% | 5.8% | −25.2% |
| Gold | 11.1% | 11.2% | −19.5% |
| Bitcoin | 48.2% | 60.1% | −75.9% |

Bitcoin's return was 3.5 times that of stocks and its volatility 5.1 times. Treasuries had the lowest volatility and a deeper fall than stocks, because yields rose from under 1% to over 4%.

### Worked example

The sampling changes the risk numbers. Shiller's stock prices are monthly averages, so every row above uses monthly averages. Here is Bitcoin measured three ways over the same years.

| Bitcoin sampled as | Volatility | Worst fall |
| --- | ---: | ---: |
| Monthly average | 60.1% | −75.9% |
| Month-end close | 68.8% | −75.5% |
| Daily close | 68.5% | −83.8% |

Averaging smooths the series and hides the extremes. The table is fair because all four rows are smoothed the same way, and the risk in every row is understated.

> **Common mistake.** Building the table from mixed sources, with Bitcoin on daily closes and stocks on monthly averages. The comparison then measures the sampling.

**Keep this:** Same dates, same sampling, same three numbers for every row.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages) for stocks and yields, [monthly gold prices](https://github.com/datasets/gold-prices), [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). All four series are monthly averages.</sub>

---

## B1-12 · Rank by return per unit of risk and the order changes

Concept: return per unit of risk · Card 12 · 9 min

> **Predict first.** Rank stocks, Treasuries, gold and Bitcoin by return divided by volatility for 2014 to 2025. Where does Bitcoin land?

![Return divided by volatility for US stocks, gold, Bitcoin and Treasuries, 2014 to 2025](figures/B1-12.svg)

*Compound return divided by volatility, 2014 to 2025.*

### The point

Bitcoin had by far the highest return and came third of four on return per unit of risk. Raw return rewards whoever took the most risk. The ratio asks what each unit of risk paid.

### How it works

```text
ratio = compound return ÷ volatility
```

| 2014 to 2025 | Return | Volatility | Ratio |
| --- | ---: | ---: | ---: |
| Stocks | 13.7% | 11.9% | 1.15 |
| Gold | 11.1% | 11.2% | 0.99 |
| Bitcoin | 48.2% | 60.1% | 0.80 |
| 10-year Treasuries | 1.7% | 5.8% | 0.29 |

This is a stripped-down Sharpe ratio. Module B2 adds the safe rate and shows where the ratio misleads for fat-tailed returns.

### Worked example

The ratio matters because risk can be dialled with position size. Hold 20% in Bitcoin and the rest in cash.

1. Volatility: 20% × 60.1% = 12.0%, about the same as stocks at 11.9%.
2. Return from the Bitcoin part: 20% × 48.2% = 9.6%, against 13.7% for stocks.
3. To close the gap, the cash would have had to earn 5.1% a year. The 10-year Treasury yield never ended a year above 4.4% in this period.

At equal risk, stocks paid more. The simple scaling in step 2 ignores rebalancing, so treat it as an approximation.

> **Common mistake.** Ranking assets or strategies by raw return. Position size moves return and risk together, so the ranking mostly shows who was most exposed.

**Keep this:** Size changes risk and return together. The ratio is what is left.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages) for stocks and yields, [monthly gold prices](https://github.com/datasets/gold-prices), [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). All four series are monthly averages.</sub>

---

## B1-13 · Correlation tells you whether assets fall together

Concept: correlation · Card 13 · 9 min

> **Predict first.** Which pair moved together more from 2014 to 2025: Bitcoin and stocks, or Bitcoin and gold?

![Correlation of monthly returns between US stocks, Treasuries, gold and Bitcoin, 2014 to 2025](figures/B1-13.svg)

*Correlation of monthly returns, 2014 to 2025. Darker means the pair moved together more.*

### The point

Correlation runs from −1 to +1 and measures how closely two return series move together. Bitcoin's correlation with stocks was 0.41. With gold it was −0.03, which is close to no relationship. On monthly data the "digital gold" label does not show up.

### How it works

Diversification comes from combining assets whose correlation is well below 1. The lower it is, the more their swings cancel.

| Pair | Correlation |
| --- | ---: |
| Bitcoin and stocks | 0.41 |
| Bonds and gold | 0.37 |
| Stocks and gold | 0.09 |
| Bitcoin and gold | −0.03 |
| Stocks and bonds | −0.07 |
| Bitcoin and bonds | −0.09 |

### Worked example

Take half stocks and half gold. Their volatilities were 11.9% and 11.2%, and their correlation 0.09.

```text
portfolio variance = w₁²σ₁² + w₂²σ₂² + 2·w₁·w₂·correlation·σ₁·σ₂
```

1. Plain average of the two volatilities: 11.5%.
2. Volatility of the mix from the formula: 8.5%.
3. Risk removed by low correlation: 26% of it.

Run the same sum with a correlation of 1 and nothing is removed.

> **Common mistake.** Taking a label for a correlation. "Safe haven", "digital gold" and "uncorrelated" are claims to measure on the dates you care about.

**Keep this:** Diversification comes from low correlation, and correlation has to be measured.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages) for stocks and yields, [monthly gold prices](https://github.com/datasets/gold-prices), [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). All four series are monthly averages.</sub>

---

## B1-14 · Bitcoin's measured correlation with stocks has risen

Concept: changing correlation · Card 14 · 9 min

> **Predict first.** Bitcoin's correlation with US stocks was 0.31 over 2014 to 2019. What was it over 2020 to 2025?

![Rolling 36-month correlation between Bitcoin and US stocks, from the end of 2016 to the end of 2025](figures/B1-14.svg)

*Correlation between Bitcoin and US stocks over the previous 36 months, recalculated every month.*

### The point

A correlation belongs to the window it was measured on. Between Bitcoin and US stocks it was 0.31 in 2014 to 2019 and 0.53 in 2020 to 2025. A portfolio sized on the first number carried more equity-like risk than planned in the second period.

### How it works

A rolling correlation uses only the most recent 36 months and moves forward one month at a time. Each point on the chart forgets what happened more than three years earlier.

| Window ending | Correlation |
| --- | ---: |
| December 2016 | 0.30 |
| January 2018, the low | 0.20 |
| March 2025, the high | 0.57 |
| December 2025 | 0.45 |

### Worked example

Before reading a story into the line, check whether the rise from 0.31 to 0.53 is larger than the measurement error. Each half has 72 months, and the standard error of a correlation is roughly (1 − r²) ÷ √n.

1. With r = 0.4 and n = 72: (1 − 0.16) ÷ 8.49 = 0.10.
2. For the gap between two such estimates: 0.10 × √2 = 0.14.
3. The gap itself: 0.53 − 0.31 = 0.22, or 1.6 standard errors.

The usual bar is 2, so the rise is suggestive and unproven. Comparing the lowest and highest points of the chart would look more convincing and mean less, because those two points were picked for being extreme.

> **Common mistake.** Sizing a position today from a correlation averaged over a decade, or treating every turn in a rolling line as a regime change.

**Keep this:** A correlation is an estimate for one window. Put a date on it.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages) for stocks and yields, [monthly gold prices](https://github.com/datasets/gold-prices), [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). All four series are monthly averages.</sub>

---

## B1-15 · The start date decides the answer

Concept: period dependence · Card 15 · 9 min

> **Predict first.** To the end of 2025, Bitcoin's compound return was 48% a year from December 2013. What was it from November 2021?

![Compound yearly return to the end of 2025 for Bitcoin and US stocks from six different start dates](figures/B1-15.svg)

*Compound return per year to December 2025, by the year the count starts. Colour is Bitcoin, grey is US stocks.*

### The point

A compound return is fixed by two prices, the first and the last. Move the first and the answer moves with it. From November 2021 Bitcoin returned 9.8% a year, less than stocks at 11.5%. From December 2022 it returned 73.8%.

### How it works

```text
compound return = (end price ÷ start price) ^ (1 ÷ years) − 1
```

Nothing between the two dates enters the formula. A start at a cycle low gives the highest figure available and a start at a cycle high gives the lowest.

### Worked example

| Start | Bitcoin then | Bitcoin a year | Stocks a year |
| --- | ---: | ---: | ---: |
| December 2013 | \$790 | 48.2% | 13.7% |
| December 2015 | \$424 | 70.7% | 14.7% |
| December 2017 | \$15,194 | 24.7% | 14.3% |
| December 2018 | \$3,666 | 57.7% | 16.9% |
| November 2021 | \$60,685 | 9.8% | 11.5% |
| December 2022 | \$16,937 | 73.8% | 22.2% |

Bitcoin beat stocks from five of the six dates and trailed them from November 2021. Its figures range from 10% to 74% a year, while stocks stay between 11% and 22%. A spread that wide is a sign of how much risk was taken.

> **Common mistake.** Charts that begin "since the 2022 low" or "since the 2021 high". Each one is true and each was chosen.

**Keep this:** Show more than one start date, or say why you picked yours before you looked.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages) for stocks and yields, [monthly gold prices](https://github.com/datasets/gold-prices), [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). All four series are monthly averages.</sub>

---

Next: [Day 10 · C1 · Dates, joins and the classic bugs](../../../C-ai-engineering/C01-reading-python/lessons/04-dates-joins-and-the-classic-bugs.md)
