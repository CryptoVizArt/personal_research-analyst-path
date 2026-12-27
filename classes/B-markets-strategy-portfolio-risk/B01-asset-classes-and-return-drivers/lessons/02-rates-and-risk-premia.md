# Day 6 · B1 · Rates and risk premia

Class B · Markets, strategy, portfolio and risk · B1 · Asset classes and return drivers · Lesson 2 · Rates and risk premia · 5 cards

[Open as a card deck](02-rates-and-risk-premia.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## B1-06 · The safe rate is the bar every asset has to clear

Concept: risk-free rate and real yield · Card 6 · 9 min

> **Predict first.** In December 2021 the 10-year Treasury yielded 1.5% and prices had risen 7.0% over the year. What was the yield after inflation?

![US 10-year Treasury yield and yearly inflation each December from 1960 to 2025](figures/B1-06.svg)

*US 10-year Treasury yield (solid) and inflation over the previous 12 months (dashed), each December from 1960 to 2025.*

### The point

Lending to the US government is treated as free of default risk, so its yield is the return you can lock in by holding to maturity. Every risky asset is judged by what it pays above that. Subtract inflation and you have the real yield, which is what safe lending adds to purchasing power.

### How it works

```text
real yield ≈ yield − inflation
```

The strict risk-free rate is the Treasury bill, which matures in months. These cards use the 10-year yield because a long free history exists for it. Sold before maturity, a 10-year bond can still lose money, as the next lesson shows.

| December | Yield | Inflation | Real yield |
| --- | ---: | ---: | ---: |
| 1974 | 7.4% | 12.3% | −4.9% |
| 1981 | 13.7% | 8.9% | +4.8% |
| 2021 | 1.5% | 7.0% | −5.6% |
| 2025 | 4.1% | 2.7% | +1.5% |

### Worked example

The yield peaked at 15.3% in September 1981 and bottomed at 0.6% in July 2020. In 10 of the 66 Decembers since 1960 the real yield was negative, so safe lending lost purchasing power.

The real yield is also the cost of holding something that pays nothing. At −5.6% in 2021, Treasuries were losing purchasing power, so holding gold or Bitcoin cost little in forgone income. At +1.5% at the end of 2025, holding them means passing up a positive real return.

> **Common mistake.** Judging a return without the safe rate of its time. An 8% year was a poor result in 1981, when Treasuries paid 14%, and an excellent one in 2020.

**Keep this:** Measure every return against what safe lending paid at the time.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages), long interest rate and consumer prices.</sub>

---

## B1-07 · A risk premium is the pay for holding what falls at bad times

Concept: equity risk premium · Card 7 · 10 min

> **Predict first.** From 1926 to 2025, by how much per year did US stocks beat 10-year Treasuries?

![US stocks minus 10-year Treasuries, yearly return by decade from the 1930s to 2020 to 2025](figures/B1-07.svg)

*US stocks minus 10-year Treasuries, in percentage points a year, by decade. The last bar is 2020 to 2025.*

### The point

Stocks returned 10.4% a year over the century and Treasuries 4.8%. The gap of 5.7 points is the equity risk premium. The usual explanation is that stocks lose the most in recessions, when investors can least afford it, so they demand to be paid for holding them.

### How it works

```text
risk premium = return of the risky asset − return of the safe one
```

| \$1 at the end of 1925 | Per year | By the end of 2025 |
| --- | ---: | ---: |
| US stocks | 10.4% | \$20,638 |
| 10-year Treasuries | 4.8% | \$106 |

A gap of under 6 points a year compounds to a factor of almost 200 in a century.

### Worked example

The premium is an average. Decade by decade it looks like this.

| Decade | Stocks | Treasuries | Gap |
| --- | ---: | ---: | ---: |
| 1930s | 0.0% | 4.0% | −3.9 |
| 1950s | 19.3% | 1.0% | +18.2 |
| 2000s | −0.7% | 6.7% | −7.4 |
| 2020 to 2025 | 15.4% | −0.4% | +15.8 |

Two full decades paid a negative premium, and a third, the 1970s, paid almost nothing. An investor who needed the money at the end of the 2000s was not compensated for the risk taken.

> **Common mistake.** Treating a premium as a salary that arrives every year. It is a long-run average with whole decades missing.

**Keep this:** A premium is earned on average and withheld for years at a time.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages). Bond returns are approximated from the 10-year yield.</sub>

---

## B1-08 · A premium shows up over decades and vanishes for years

Concept: horizon · Card 8 · 10 min

> **Predict first.** Pick any 10-year stretch that started between 1926 and 2015. How often did Treasuries beat stocks?

![US stocks minus 10-year Treasuries over rolling 10-year windows, by starting year from 1925 to 2015](figures/B1-08.svg)

*Stocks minus Treasuries over the next 10 years, in points a year, by the year the window starts. Below zero, bonds won.*

### The point

Treasuries beat stocks in 14.5% of all 10-year windows. Over 20 years the figure falls to 2.0%. A premium becomes dependable only at horizons much longer than most investment committees wait.

### How it works

A rolling window slides the start date forward one month at a time and measures the same thing again. From the end of 1925 that gives 1,081 ten-year windows.

| Window | Windows | Bonds won |
| --- | ---: | ---: |
| 10 years | 1,081 | 14.5% |
| 20 years | 961 | 2.0% |

These windows overlap, so they are not 1,081 separate experiments. A century holds only ten decades that do not share data.

### Worked example

The worst window started in March 1999: stocks trailed Treasuries by 10.2 points a year for ten years. At one stretch every window that started in 57 consecutive months ended with bonds ahead. The most recent complete window, from December 2015, paid +13.7 points.

Apply the same standard to Bitcoin. It has about 15 years of price history, which is one and a half windows that do not overlap. Whether it carries a premium cannot be read from data that short.

> **Common mistake.** Deciding from three or five years of returns that an asset does or does not pay a premium.

**Keep this:** Ten years can be too short to see a premium, and Bitcoin has had fewer than two.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages). Bond returns are approximated from the 10-year yield.</sub>

---

## B1-09 · The price you pay sets the return you get

Concept: valuation · Card 9 · 10 min

> **Predict first.** When US stocks were in their most expensive fifth, what return after inflation followed over the next 10 years, on average?

![Average real return of US stocks over the next 10 years, by starting valuation in five groups from cheapest to most expensive](figures/B1-09.svg)

*Average yearly return after inflation over the next 10 years, grouped by the CAPE ratio at the start. Starting months from 1926 to 2015.*

### The point

Buy stocks when they are cheap against earnings and the next decade averaged 10.8% a year after inflation. Buy in the most expensive fifth and it averaged 3.5%. A higher price for the same cash flow leaves less return for the buyer.

### How it works

CAPE is the price divided by the average of the last 10 years of earnings, adjusted for inflation. It smooths out a single good or bad year.

| CAPE at the start | Next 10 years, average | Range |
| --- | ---: | ---: |
| 6 to 11 | 10.8% | 3.8% to 18.8% |
| 11 to 15 | 9.8% | 0.0% to 15.8% |
| 15 to 19 | 6.3% | −4.0% to 16.1% |
| 19 to 23 | 4.7% | −4.0% to 14.3% |
| 23 to 44 | 3.5% | −5.9% to 12.3% |

Across 1,080 starting months the correlation between CAPE and the return that followed was −0.57.

### Worked example

Look at the range column before using this. The most expensive group produced anything from −5.9% to 12.3% a year. In December 2015 CAPE stood at 26, inside that group, and the next ten years returned 11.2% a year after inflation.

At the end of 2025 CAPE was 40, higher than in 98% of months since 1926. The table says the odds for the coming decade are below average. It does not say when.

> **Common mistake.** Using valuation to time the market. From December 2015 to December 2025 CAPE never fell below 24, so the market sat in the most expensive group for ten years while it returned 11.2% a year after inflation.

**Keep this:** Valuation shifts the odds for the next decade. It does not call the next year.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages), CAPE series.</sub>

---

## B1-10 · Inflation is the part of the return you never keep

Concept: real returns · Card 10 · 9 min

> **Predict first.** Prices rose 8.1× from the end of 1970 to the end of 2025. Which added more purchasing power over those 55 years: Treasuries or gold?

![Yearly return before and after inflation for US stocks, gold and 10-year Treasuries from the end of 1970 to the end of 2025](figures/B1-10.svg)

*Return per year from the end of 1970 to the end of 2025, in dollars (grey) and after inflation (colour).*

### The point

A return in dollars counts money. A real return counts what the money buys. Over 55 years inflation ran at 3.9% a year, which took more than half of what Treasuries paid.

### How it works

```text
real return = (1 + return) ÷ (1 + inflation) − 1
```

| 1970 to 2025 | In dollars | After inflation |
| --- | ---: | ---: |
| Stocks | 11.2% | 7.0% |
| Gold | 9.0% | 5.0% |
| Bonds | 6.3% | 2.4% |

What \$1 bought at the end of 1970 cost \$8.14 at the end of 2025.

### Worked example

Take Treasuries. They paid 6.3% a year in dollars.

1. Divide 1 plus the return by 1 plus inflation: 1.0634 ÷ 1.0389 = 1.0236.
2. Subtract 1: a real return of 2.4% a year.
3. Inflation absorbed 63% of the dollar return.

Gold, which pays nothing, added more purchasing power than Treasuries over this span, at 5.0% a year. Card 4 of the previous lesson showed the path it took to get there.

> **Common mistake.** Comparing dollar returns across decades. A 6% bond return in the 1970s, with prices rising faster than that, was a loss. The same 6% in the 2010s was a real gain.

**Keep this:** Compare returns after inflation.

<sub>Sources: [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages) for stocks, yields and consumer prices. Gold from [monthly gold prices](https://github.com/datasets/gold-prices).</sub>

---

Next: [Day 7 · C1 · Functions, loops and branches](../../../C-ai-engineering/C01-reading-python/lessons/03-functions-loops-and-branches.md)
