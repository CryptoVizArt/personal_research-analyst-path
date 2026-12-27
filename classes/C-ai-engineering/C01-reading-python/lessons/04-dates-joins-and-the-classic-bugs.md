# Day 10 · C1 · Dates, joins and the classic bugs

Class C · AI engineering · C1 · Reading Python · Lesson 4 · Dates, joins and the classic bugs · 5 cards

[Open as a card deck](04-dates-joins-and-the-classic-bugs.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## C1-16 · A date is text until you parse it

Concept: dates · Card 16 · 9 min

> **Predict first.** These are 1 October, 1 February and 15 November 2021, written the American way. Which one ends up last after sorting?

```text
 1  dates = ["10/1/2021", "2/1/2021",
 2           "11/15/2021"]
 3  print(sorted(dates))
```

*Three dates stored as text, then sorted.*

### The point

The script prints ['10/1/2021', '11/15/2021', '2/1/2021']. February comes last. The values are text, and text is sorted character by character, so "1" sorts before "2" whatever the month. Until a column is parsed into real dates, sorting can be wrong, and slicing by year and resampling fail.

### How it works

| Stored as | Sorted order | Correct |
| --- | --- | --- |
| Text, month/day/year | 10/1/2021, 11/15/2021, 2/1/2021 | no |
| Parsed dates | 2/1/2021, 10/1/2021, 11/15/2021 | yes |
| Text, year-month-day | 2021-02-01, 2021-10-01, 2021-11-15 | yes |

The year-month-day format sorts correctly even as text, which makes it the safest way to store a date. Parsing is one argument: `pd.read_csv(file, parse_dates=["time"])`.

### Worked example

The Coin Metrics file shows the difference in one line each.

| Read with | `time` is | Selecting 2021 |
| --- | --- | --- |
| `read_csv(file)` | text | fails |
| `parse_dates` added | dates | returns its 365 days |

Parsing settles the format and leaves one more question open: which clock. Coin Metrics days end at midnight UTC, which is 7 pm in New York in winter and 8 pm in summer. A "daily close" from a source that uses another clock is a different price on a volatile day.

> **Common mistake.** Reading 2/1/2021 without asking who wrote it. In the US it is 1 February. In most of Europe it is 2 January. Both parse without error.

**Keep this:** Parse dates on the way in, and ask which clock the day ends on.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [pandas guide, time series and date functionality](https://pandas.pydata.org/docs/user_guide/timeseries.html).</sub>

---

## C1-17 · A join matches labels exactly, or not at all

Concept: joins · Card 17 · 10 min

> **Predict first.** Both series cover the 144 months of 2014 to 2025. How many rows survive line 4?

```text
 1  btc = px.resample("ME").last()
 2  sp = shiller["SP500"]
 3  both = pd.concat([btc, sp], axis=1)
 4  print(len(both.dropna()))
```

*Monthly Bitcoin closes joined with Shiller's monthly S&amp;P 500 prices.*

### The point

The script prints 0. pandas joins two tables by matching their row labels exactly. Bitcoin's month is stamped 2014-01-31 and the S&amp;P 500's is stamped 2014-01-01. No label matches, every row has one empty side, and `dropna()` removes all of them.

### How it works

| Series | Label for January 2014 |
| --- | --- |
| `btc`, month-end | 2014-01-31 |
| `sp`, month-start | 2014-01-01 |

The fix is to give both the same kind of label before joining. `.to_period("M")` turns each date into its month.

| Joined on | Rows with both values |
| --- | ---: |
| exact dates | 0 |
| month periods | 144 |

### Worked example

Daily data has a quieter version of the same problem. Bitcoin trades 365 days a year and stocks about 252. Join them by date and every weekend has a Bitcoin price and an empty stock cell. The next line decides what the result means.

| Next line | Effect |
| --- | --- |
| `dropna()` on the prices | folds Bitcoin's weekend move into its Monday return |
| `ffill()` on the prices | copies Friday's stock price forward, creating zero returns |
| `dropna()` on the returns | deletes Bitcoin's weekend moves altogether |

All three run without error, and each can give a different correlation between the two assets.

> **Common mistake.** Not printing the row count after a join. A join that keeps 3 rows and a join that keeps 3,000 both return a table.

**Keep this:** After every join, print the row count and look at the first and last labels.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Robert Shiller's S&amp;P 500 data](https://github.com/datasets/s-and-p-500) (monthly averages). [pandas guide, merge, join and concatenate](https://pandas.pydata.org/docs/user_guide/merging.html).</sub>

---

## C1-18 · Resampling picks which price stands for the period

Concept: resampling · Card 18 · 9 min

> **Predict first.** Measure Bitcoin's volatility from monthly returns twice: once on month-end closes, once on monthly average prices. Which is lower?

![Bitcoin yearly volatility from monthly returns, measured on month-end prices and on monthly average prices, 2018 to 2025](figures/C1-18.svg)

*Bitcoin, 2018 to 2025. The same daily prices, collapsed to months in two ways.*

### The point

Turning daily data into monthly data means choosing one number to stand for each month. The word after `resample` makes that choice. Month-end closes give a volatility of 66.9%. Monthly averages give 55.8%, which is 17% lower, from the same prices.

### How it works

| You see | Each month becomes |
| --- | --- |
| `px.resample("ME").last()` | its final close |
| `px.resample("ME").mean()` | the average of its closes |
| `px.resample("ME").first()` | its first close |
| `px.resample("ME").max()` | its highest close |

An average smooths out the swings inside the month, so returns built from averages are calmer than the market was.

### Worked example

January 2024, four ways.

| Choice | January 2024 |
| --- | ---: |
| First close | \$44,049 |
| Average close | \$42,912 |
| Last close | \$42,589 |
| Highest close | \$46,981 |

The four differ by up to \$4,392. This matters beyond Bitcoin. Shiller's S&amp;P 500 series and many economic series are published as monthly averages. The asset table in module B1 averages Bitcoin the same way so that its rows can be compared.

> **Common mistake.** Comparing a month-end series with a monthly-average series. The first will look more volatile for no reason other than how it was sampled.

**Keep this:** Ask how each period was collapsed: last, mean, first or max.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [pandas guide, time series and date functionality](https://pandas.pydata.org/docs/user_guide/timeseries.html).</sub>

---

## C1-19 · Count the rows: 365 prices make 364 returns

Concept: counting rows and periods · Card 19 · 9 min

> **Predict first.** Bitcoin's daily volatility is 3.46%. A script annualises it with √252, the convention for stocks. What does it report?

![Bitcoin yearly volatility from the same daily figure, annualised with 365 days and with 252 days](figures/C1-19.svg)

*One daily volatility, two answers. Bitcoin trades 365 days a year.*

### The point

Two small counting errors travel with almost every returns script. The first return of any series is empty, so a window of n prices holds n − 1 returns. And the days-per-year constant belongs to the asset: 252 for stocks, 365 for Bitcoin. With 252 the script reports 54.9% where the answer is 66.0%.

### How it works

| Data | Periods a year |
| --- | ---: |
| Bitcoin, daily | 365 |
| Stocks, daily | 252 |
| Any asset, weekly | 52 |
| Any asset, monthly | 12 |

```text
yearly volatility = volatility per period × √(periods a year)
```

### Worked example

First the row count, for 2023.

| Order of steps | Returns in 2023 |
| --- | ---: |
| slice the year, then `pct_change()` | 364 |
| `pct_change()`, then slice the year | 365 |

Slicing first loses 1 January, because its return needs the close of 31 December 2022. One day in a year is small. The same slip in a seven-day window drops one return in seven.

Then the constant. 3.46% × √252 = 54.9% and 3.46% × √365 = 66.0%. A position sized to a volatility target from the lower figure would be 20% too large.

> **Common mistake.** Reusing a script written for stocks on an asset that trades every day. The constant 252 comes along and nothing flags it.

**Keep this:** Check the row count and the days-per-year constant against the asset.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## C1-20 · Five questions for any script you are handed

Concept: reviewing a script · Card 20 · 10 min

> **Predict first.** This trend rule holds Bitcoin when price is above its 200-day average. It reports 73% a year for 2018 to 2025, against 45% for buy and hold. Which line has the bug?

```text
 1  px = df["PriceUSD"]
 2  ret = px.pct_change()
 3  ma = px.rolling(200).mean()
 4  sig = px > ma
 5  strat = sig * ret
 6  strat = strat["2018":"2025"]
 7  print(strat.mean() * 365)
```

*An agent-written backtest of a 200-day trend rule. One line is wrong.*

### The point

You do not need to write this script to review it. Five questions, asked in order, find most of the errors that matter in market code. Each one comes from a card in this module.

### How it works

1. What goes in: which data, which dates, which units?
2. What is the index, and how many rows are there after each step?
3. Is anything shifted, and in which direction?
4. Where can empty cells appear, and what happens to them?
5. What comes out, and does it match a number you already know?

### Worked example

Question 3 finds it. Line 4 builds the signal from today's close. Line 5 multiplies it by today's return, which is made from the same close. The rule knows the day's outcome before it decides to hold. The fix is `sig.shift(1) * ret` on line 5.

| Version | Return a year | Sharpe ratio |
| --- | ---: | ---: |
| As written | 73.0% | 1.54 |
| With `shift(1)` | 31.6% | 0.67 |
| Buy and hold | 44.6% | 0.68 |

The corrected rule earned less than holding, with about the same Sharpe ratio. The bug acted on only 65 days of 2,922, the days on which price crossed its average, and that was enough to more than double the result. Question 4 finds a second issue: the first 199 rows of the price history have no average and are silently treated as "not held". They fall before 2018, so they do no harm here. On the full history they would.

> **Common mistake.** Reviewing a script only when its result looks wrong. This one looked good, and good results are the ones nobody checks.

**Keep this:** Ask the five questions hardest when you like the result.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

This is the last lesson built so far. [All lessons](../../../README.md)
