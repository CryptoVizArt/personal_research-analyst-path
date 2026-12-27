# Day 2 · A1 · From prices to returns

Class A · Statistics and time series · A1 · Returns and fat tails · Lesson 1 · From prices to returns · 5 cards

[Open as a card deck](01-from-prices-to-returns.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## A1-01 · A price is a level. A return is what you can compare

Concept: returns · Card 1 · 9 min

> **Predict first.** In which year did Bitcoin have more days that moved over 5%: 2017 or 2025?

![Days per year from 2017 to 2025 when Bitcoin moved more than 1,000 dollars and more than 5 percent](figures/A1-01.svg)

*Days per year when Bitcoin moved more than \$1,000 (grey) and more than 5% (colour).*

### The point

A dollar move grows with the price, so it says little about risk. A return divides the move by the price it started from. That makes a day in 2017 comparable with a day in 2025, and Bitcoin comparable with a stock or a bond.

### How it works

```text
return = price today ÷ price yesterday − 1
```

| Day | Move in dollars | Return |
| --- | ---: | ---: |
| 20 July 2017 | +\$567 | +25.1% |
| 2 March 2025 | +\$8,484 | +9.9% |

The 2025 day moved fifteen times as many dollars and was the smaller event.

### Worked example

Count the large days in each year, once in dollars and once in returns.

| Year | Days over \$1,000 | Days over 5% |
| --- | ---: | ---: |
| 2017 | 12 | 90 |
| 2021 | 194 | 72 |
| 2025 | 205 | 12 |

Read in dollars, 2025 looks 17 times wilder than 2017. Read in returns, 2025 is the calmest year on the chart, with 12 days over 5% against 90 in 2017.

> **Common mistake.** Comparing dollar candles across years. A \$5,000 day at a \$100,000 price is a 5% move. At a \$20,000 price it is a 25% move.

**Keep this:** Compare returns, never dollar moves.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-02 · Simple returns and log returns answer different questions

Concept: log returns · Card 2 · 10 min

> **Predict first.** Bitcoin fell 53.1% from April to July 2021. Is its log return for that fall larger or smaller than −53.1%?

![Log return plotted against simple return from minus 90 percent to plus 150 percent](figures/A1-02.svg)

*Across: simple return. Up: log return. On the dashed line the two would be equal. They agree for small moves and part for large ones.*

### The point

A simple return says what the money did. A log return is the natural logarithm of the price ratio. Use simple returns to report a gain or loss and to combine assets in a portfolio. Use log returns to add up returns over time and to run statistics.

### How it works

```text
simple return = P1 ÷ P0 − 1
log return    = ln(P1 ÷ P0)
```

| Simple return | Log return |
| ---: | ---: |
| +1% | +1.0% |
| +10% | +9.5% |
| +50% | +40.5% |
| +100% | +69.3% |
| −10% | −10.5% |
| −50% | −69.3% |

Under about 5% the two are close enough to swap. Bitcoin regularly moves more than that.

### Worked example

Bitcoin closed 2023 at \$42,217 and 2024 at \$93,390, a simple return of +121.2%. Now rebuild that year from its 366 daily returns.

| Method | Result | Verdict |
| --- | --- | --- |
| Add the daily log returns | 0.794, and e<sup>0.794</sup> − 1 = +121.2% | exact |
| Add the daily simple returns | +93.3% | 28 points short |

The 2021 fall on the chart was −53.1% in money and −75.7% as a log return. A holder lost the first number.

> **Common mistake.** Adding simple returns across days. They compound, so their sum is not the return of the period. The opposite slip is quoting a log return as if it were the loss in money.

**Keep this:** Simple returns for money, log returns for adding over time.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-03 · A 50% loss needs a 100% gain

Concept: asymmetry of losses · Card 3 · 9 min

> **Predict first.** Bitcoin fell 76.7% from November 2021 to November 2022. What gain took it back to the old high?

![Gain needed to recover from a loss of 0 to 90 percent](figures/A1-03.svg)

*Across: size of the loss. Up: gain needed to recover. The curve bends upward, so each extra point of loss costs more than the one before.*

### The point

Losses and gains are not mirror images. After a loss the gain is earned on a smaller base, so it has to be larger than the loss to bring the money back.

### How it works

```text
gain needed = 1 ÷ (1 − loss) − 1
```

| Loss | Gain needed to recover |
| ---: | ---: |
| −10% | +11.1% |
| −20% | +25.0% |
| −30% | +42.9% |
| −50% | +100% |
| −75% | +300% |
| −90% | +900% |

### Worked example

The last cycle, in three dates.

| Date | Close | What happened |
| --- | --- | --- |
| 8 November 2021 | \$67,542 | the high |
| 9 November 2022 | \$15,758 | −76.7% in 366 days |
| 4 March 2024 | above the high | more than +328.6% in 481 days |

In log returns the fall and the recovery are the same size: ln(15,758 ÷ 67,542) = −1.455 on the way down and +1.455 on the way back. That symmetry is why long price charts are drawn on a log scale.

> **Common mistake.** Averaging −50% and +50% to zero. A fall of 50% followed by a gain of 50% leaves 75 cents of every dollar.

**Keep this:** The deeper the loss, the steeper the climb back.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-04 · The average day overstates what a holder earned

Concept: arithmetic and geometric mean · Card 4 · 10 min

> **Predict first.** Bitcoin's average daily return from 2018 to 2025 was 0.122%. Times 365 that is 44.6% a year. What did a holder earn per year?

![Bitcoin 2018 to 2025: the average day times 365 against the compound growth per year](figures/A1-04.svg)

*Bitcoin, 2018 to 2025. The average day scaled to a year, against the compound growth a holder received.*

### The point

The arithmetic mean describes the average day. The compound rate, also called the geometric mean, describes what the money did. Volatility pulls the second below the first, and for Bitcoin the gap is large.

### How it works

```text
growth in log terms ≈ average return − variance ÷ 2
```

A gain of 10% followed by a loss of 10% averages zero and leaves you 1% down. Every swing costs a little, and the cost grows with the square of the swing. Bitcoin's daily volatility of 3.46% works out to a drag of about 21.8% a year.

That leaves 44.6% − 21.8% = 22.8% in log terms, or e<sup>0.228</sup> − 1 = 25.6% a year. The true figure, below, is 25.8%.

### Worked example

Check it against the prices.

| Step | Value |
| --- | ---: |
| Close on 31 December 2017 | \$13,921 |
| Close on 31 December 2025 | \$87,517 |
| Growth over 8 years | 6.29× |
| Compound rate | 6.29<sup>1/8</sup> − 1 = 25.8% a year |
| Average day × 365 | 44.6% a year |

If 44.6% had compounded for 8 years the price would have grown 19× to about \$266,000. It grew 6.3×. The median day was only +0.08%, so the typical day was smaller than the average one.

> **Common mistake.** Annualising an average daily return and reading it as the yearly gain to expect. Backtest reports do this often.

**Keep this:** Report the compound rate. The average day is not what you earned.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A1-05 · Returns grow with time, volatility with its square root

Concept: annualising · Card 5 · 9 min

> **Predict first.** Bitcoin's daily volatility is 3.46%. Is its yearly volatility closer to 66% or to 1,261%?

![Bitcoin annualised volatility measured from daily, weekly and monthly returns](figures/A1-05.svg)

*Bitcoin, 2018 to 2025. Yearly volatility worked out from three different sampling intervals.*

### The point

An average log return adds up over time, so a year holds 365 daily averages. Volatility does not add. When returns on different days are independent, the variance adds, and volatility grows with the square root of time.

### How it works

```text
yearly volatility = daily volatility × √365
```

| Sampled | Volatility measured | Periods a year | Annualised |
| --- | ---: | ---: | ---: |
| Daily | 3.46% | 365 | 66.0% |
| Weekly | 9.05% | 52.1 | 65.4% |
| Monthly | 19.3% | 12 | 66.9% |

Bitcoin trades every day, so the year has 365 periods. Stocks use 252.

### Worked example

The three answers above come from different data and land within 1.5 points of each other. That agreement is evidence that, on this window, one day's return told you little about the next.

The rule also runs backwards. At 66% yearly volatility, a one-standard-deviation day is 66% ÷ √365 = 3.46%. At the end-2025 price of \$87,517 that is about \$3,020. Most days are smaller than that, as the next lesson shows.

> **Common mistake.** Multiplying volatility by time. 3.46% × 365 gives 1,261%, which is not a volatility of anything.

**Keep this:** Multiply the mean by time and the volatility by the square root of time.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

Next: [Day 3 · B1 · What each asset pays you for](../../../B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/lessons/01-what-each-asset-pays-you-for.md)
