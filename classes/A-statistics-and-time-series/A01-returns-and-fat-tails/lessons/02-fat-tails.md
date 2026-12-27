# Day 5 · A1 · Fat tails

Class A · Statistics and time series · A1 · Returns and fat tails · Lesson 2 · Fat tails · 5 cards

[Open as a card deck](02-fat-tails.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## A1-06 · Most days are quiet and a few are enormous

Concept: the shape of returns · Card 6 · 10 min

> **Predict first.** A normal curve puts 68% of days within one standard deviation of the average. What share of Bitcoin's days fall there?

![Histogram of Bitcoin daily log returns from 2018 to 2025 in one percent bins, with a normal curve of the same mean and volatility](figures/A1-06.svg)

*Bitcoin daily log returns, 2018 to 2025, in 1% bins. The dashed line is a normal curve with the same mean and volatility.*

### The point

Set Bitcoin's daily returns against a normal curve with the same volatility. Bitcoin has more quiet days in the middle, fewer medium days on the shoulders and far more extreme days at the edges. That shape is what "fat tails" means.

### How it works

One standard deviation is 3.46% a day. Count the days in each zone and compare with what the normal curve expects.

| Zone | Bitcoin | Normal curve |
| --- | ---: | ---: |
| Within 1% of zero | 1,124 days | 665 days |
| Within 1 standard deviation | 78.5% | 68.3% |
| Beyond 3 standard deviations | 57 days | 8 days |

### Worked example

The chart stops at 15% either side. Outside it sit 5 days below −15% and 2 days above +15%.

|   | Date | Return |
| --- | --- | ---: |
| Worst day | 12 March 2020 | −37.5% |
| Best day | 2 April 2019 | +18.5% |

The worst day is twice the size of the best. Skewness measures that lean, and here it is −0.96. A symmetric curve scores 0, and a negative score means the left tail is the longer one.

> **Common mistake.** Describing Bitcoin by its volatility alone. Two return series can share one volatility and have very different tails.

**Keep this:** One volatility number can hide very different shapes. Look at the histogram.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Seeing Theory](https://seeing-theory.brown.edu/), chapter 3, for the normal curve.</sub>

---

## A1-07 · The normal curve expects a 4-sigma day once in 43 years

Concept: sigma events · Card 7 · 10 min

> **Predict first.** Under a normal curve a daily move beyond 4 standard deviations comes about once in 43 years. How many did Bitcoin have in the 8 years from 2018 to 2025?

![Days beyond 2, 3 and 4 standard deviations: the normal curve against Bitcoin](figures/A1-07.svg)

*Number of days beyond 2, 3 and 4 standard deviations (sd) in 2,922 days. Grey is the normal curve's forecast, colour is what happened.*

### The point

Bitcoin had 13 days beyond 4 standard deviations where a normal curve expects 0.19. Any risk number built on the normal curve, such as a "99.9% worst case", understates what Bitcoin does more than once a year.

### How it works

```text
sigmas = (return − average return) ÷ standard deviation
```

With a standard deviation of 3.46%, a 4-sigma day is a move of about 13.8%. The normal curve gives such a day a chance of 0.0063%. Multiply by 2,922 days and you expect 0.19 of them.

### Worked example

The five largest, of which four were falls.

| Date | Return | Sigmas |
| --- | ---: | ---: |
| 12 March 2020 | −37.5% | −13.6 |
| 5 February 2018 | −17.0% | −5.4 |
| 13 June 2022 | −16.8% | −5.3 |
| 16 January 2018 | −15.9% | −5.0 |
| 2 April 2019 | +18.5% | 4.9 |

Of the 13 days, 8 were down and 5 were up. Four of them went beyond 5 sigmas, which the normal curve expects once in about 4,779 years.

> **Common mistake.** Calling 12 March 2020 a "13.6-sigma event" as if that measured how rare it was. The number measures how badly the normal curve fits.

**Keep this:** When a model calls a day impossible and the day happens, the model is wrong.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-08 · One percent of the days make a fifth of the risk

Concept: kurtosis · Card 8 · 9 min

> **Predict first.** The 29 largest days are 1% of all days from 2018 to 2025. What share of Bitcoin's total variance did they produce?

![Share of total variance produced by the largest one percent of days: normal curve against Bitcoin](figures/A1-08.svg)

*Share of total variance that came from the largest 1% of days (29 of 2,922).*

### The point

Variance is built from squared returns, so large days count for much more than their number. In Bitcoin the largest 1% of days produced 22% of all the variance. Under a normal curve they would produce 8.4%.

### How it works

Square every daily return, add them up, and ask how much of the total each day contributed. Kurtosis is the summary statistic for this: it averages the fourth power of returns, which weights the extremes even more heavily.

|   | Excess kurtosis |
| --- | ---: |
| Normal curve | 0 |
| Bitcoin daily returns | 14.7 |

"Excess" means the normal curve's own value of 3 has been subtracted, so anything above 0 has fatter tails than normal.

### Worked example

Take the single worst day, 12 March 2020, with a log return of −47.1%.

| Step | Value |
| --- | ---: |
| Its squared return | 0.2214 |
| Sum of all 2,922 squared returns | 3.490 |
| Share from that one day | 6.3% |

One day in 2,922 carried 6.3% of eight years of variance. In a shorter window it takes over: among 90 otherwise average days, that one day would be 69% of the variance.

> **Common mistake.** Reading a volatility figure as a steady property of the asset. Ask which few days are inside the window that produced it.

**Keep this:** A few large days carry an outsized share of volatility.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-09 · Ten days made most of eight years

Concept: concentration of returns · Card 9 · 9 min

> **Predict first.** Bitcoin grew 6.3× from 2018 to 2025. Take out its 10 best days. What is left?

![Growth of one dollar in Bitcoin from 2018 to 2025: held throughout, without the 10 best days, without the 10 worst days, and without both](figures/A1-09.svg)

*Growth of \$1 in Bitcoin, 2018 to 2025, with and without its 10 best and 10 worst days out of 2,922.*

### The point

Remove 10 days out of 2,922 and the eight-year result changes from 6.3× to 1.5×. Remove the 10 worst instead and it becomes 41×. The outcome of the whole period hangs on a third of one percent of the days.

### How it works

Returns multiply. Taking out a +18.5% day divides the final value by 1.185, and the 10 best days together are worth a factor of 4.1.

| Best days | Return | Worst days | Return |
| --- | ---: | --- | ---: |
| 2 April 2019 | +18.5% | 12 March 2020 | −37.5% |
| 8 February 2021 | +18.3% | 5 February 2018 | −17.0% |
| 25 October 2019 | +16.1% | 13 June 2022 | −16.8% |

Some of the best days come right beside the worst: 4 of the 10 best fell within 30 days of one of the 10 worst, where chance alone would put about 2. A rule that steps aside in turmoil risks missing some of the best days too.

### Worked example

Missing both sets leaves 10.1×, more than holding. The 10 worst days were larger than the 10 best, so skipping all 20 would have paid in this sample.

That is a statement about 20 days. A timing rule tested on this window is really being tested on whether it was in or out on those 20 days, which is far too few to tell skill from luck.

> **Common mistake.** Quoting "miss the 10 best days and you lose most of the gain" on its own. The same arithmetic on the 10 worst days points the other way, and nobody can pick either set in advance.

**Keep this:** A handful of days decides the outcome. Check how much a result depends on them.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-10 · Tails usually thin out as the horizon grows

Concept: time aggregation · Card 10 · 9 min

> **Predict first.** Daily Bitcoin returns have an excess kurtosis of 14.7, and a normal curve has 0. What is it for monthly returns?

![Excess kurtosis of Bitcoin returns at daily, weekly and monthly horizons, 2018 to 2025](figures/A1-10.svg)

*Excess kurtosis of Bitcoin log returns by horizon, 2018 to 2025. Zero is the normal curve.*

### The point

Add up enough separate days and their extremes partly cancel. Weekly returns have thinner tails than daily ones, and monthly returns come close to a normal curve on this window. Module A3 explains why, under the name central limit theorem.

### How it works

A monthly return is the sum of about 30 daily log returns. One wild day is the whole of a daily return and a small part of a monthly one.

| Horizon | Returns | Excess kurtosis | Skewness |
| --- | ---: | ---: | ---: |
| Daily | 2,922 | 14.73 | −0.96 |
| Weekly | 417 | 2.19 | −0.57 |
| Monthly | 96 | 0.13 | −0.15 |

### Worked example

Now look at the sample sizes. The monthly figure rests on 96 months. Start the window in 2013 instead of 2018 and the same statistic changes sharply.

| Window | Months | Monthly excess kurtosis |
| --- | ---: | ---: |
| 2018 to 2025 | 96 | 0.13 |
| 2013 to 2025 | 156 | 10.09 |

One month does most of that. Bitcoin rose 451% in November 2013, and without that month the figure for 2013 to 2025 drops to 1.72. Tail statistics need far more data than averages, and a longer horizon leaves you with fewer data points.

> **Common mistake.** Declaring monthly Bitcoin returns "normal" on the strength of 96 months, or setting a monthly risk limit from daily tail statistics.

**Keep this:** Longer horizons usually have thinner tails, and fewer data points to prove it.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

Next: [Day 6 · B1 · Rates and risk premia](../../../B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/lessons/02-rates-and-risk-premia.md)
