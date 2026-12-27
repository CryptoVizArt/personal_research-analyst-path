# Day 4 · C1 · Reading tables in pandas

Class C · AI engineering · C1 · Reading Python · Lesson 2 · Reading tables in pandas · 5 cards

[Open as a card deck](02-reading-tables-in-pandas.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## C1-06 · A DataFrame is a table whose rows have labels

Concept: DataFrame and index · Card 6 · 9 min

> **Predict first.** This table has a date on every row and three columns of numbers. What does `df.shape` return?

| time | PriceUSD | AdrActCnt | TxCnt |
| --- | ---: | ---: | ---: |
| 2024‑01‑01 | 44,049.47 | 827,239 | 655,722 |
| 2024‑01‑02 | 44,941.16 | 867,688 | 364,237 |
| 2024‑01‑03 | 42,773.65 | 940,343 | 502,203 |
| 2024‑01‑04 | 44,250.75 | 1,010,934 | 482,718 |
| 2024‑01‑05 | 44,146.32 | 813,324 | 416,347 |

*The first five days of 2024 from the Coin Metrics file: price, active addresses and transaction count.*

### The point

A DataFrame is a table. Each column has a name and each row has a label, and the row labels together are called the index. Here the index is the date. It is not one of the columns, so `df.shape` returns (5, 3).

### How it works

| You see | It returns |
| --- | --- |
| `df["PriceUSD"]` | one column, with its dates |
| `df[["PriceUSD", "TxCnt"]]` | a smaller table of two columns |
| `df.loc["2024-01-03"]` | one row, all three values |
| `df.index` | the row labels |
| `df.shape` | (rows, columns) |

A single column is called a Series. Most of what a script does to prices is done to a Series.

### Worked example

Read one cell by its row label and its column name.

```text
 1  df.loc["2024-01-03", "PriceUSD"]

prints: 42773.65
```

On 3 January 2024 Bitcoin closed at \$42,773.65. That day 940,343 addresses were active and 502,203 transactions were confirmed. The column names are Coin Metrics' own: `AdrActCnt` counts active addresses and `TxCnt` counts transactions.

Because every column shares the same date labels, an operation between two columns lines them up by date for you.

> **Common mistake.** Taking the dates for an ordinary column. If a file is read without naming the index, the dates sit in a column, the rows are labelled 0, 1, 2 and every date selection fails.

**Keep this:** Rows have labels and columns have names. Find both before reading on.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0), with its on-chain counts. [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html).</sub>

---

## C1-07 · loc selects by label and keeps the end label

Concept: selecting by label · Card 7 · 9 min

> **Predict first.** 13 April and 20 July 2021 are 98 days apart. How many rows does line 2 select?

```text
 1  a, b = "2021-04-13", "2021-07-20"
 2  fall = px.loc[a:b]
 3  print(len(fall))
```

*px is the daily price column. Line 2 selects a range of dates from it.*

### The point

`loc` selects rows by their labels and includes both ends, so the range from 13 April to 20 July 2021 returns 99 rows. List slices and `iloc` select by position and leave the stop out. The two rules sit side by side in most scripts.

### How it works

| You see | Selects by | End |
| --- | --- | --- |
| `px.loc["2021-04-13":"2021-07-20"]` | label | included |
| `px.iloc[0:99]` | position | left out |
| `closes[0:99]` on a list | position | left out |

A date range needs both of its days, which is why label slices keep the end.

### Worked example

The two ends of this range are the peak and the trough of the 2021 drawdown.

| Code | Returns |
| --- | --- |
| `fall.iloc[0]` | \$63,446 on 13 April 2021 |
| `fall.iloc[-1]` | \$29,767 on 20 July 2021 |
| `fall.iloc[-1] / fall.iloc[0] - 1` | −53.1% |

If the end label were left out, the trough day would be missing and the fall would be measured to the day before. The result would still look like a drawdown.

> **Common mistake.** Carrying the list rule over to `loc`, or the `loc` rule over to `iloc`. Check which one a line uses before counting its rows.

**Keep this:** loc uses labels and keeps the end. iloc uses positions and leaves it out.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [pandas guide, indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html).</sub>

---

## C1-08 · A condition in brackets is a filter

Concept: boolean mask · Card 8 · 9 min

> **Predict first.** Bitcoin has 4,748 daily returns from 2013 to 2025. On how many days did it fall more than 10%?

```text
 1  ret = px.pct_change()
 2  ret = ret["2013":"2025"]
 3  crash = ret < -0.10
 4  print(crash.sum())
 5  print(len(ret[crash]))
```

*Line 3 builds a column of True and False. Lines 4 and 5 use it in two ways.*

### The point

A comparison on a column returns a column of True and False, one per row. It is called a mask. Summing it counts the True rows, and putting it inside brackets keeps only those rows. Both lines print 62.

### How it works

| You see | It does |
| --- | --- |
| `ret < -0.10` | True on every day that fell more than 10% |
| `crash.sum()` | counts the True rows, since True counts as 1 |
| `ret[crash]` | keeps the rows where the mask is True |
| `(ret < -0.10) & (ret.index >= "2018")` | both conditions, each in its own parentheses |

### Worked example

Bitcoin fell more than 10% on 62 of 4,748 days, or 1.3% of them: 37 from 2013 to 2017 and 25 from 2018 to 2025. The three largest:

| Date | Return |
| --- | ---: |
| 11 April 2013 | −48.6% |
| 12 March 2020 | −37.5% |
| 10 April 2013 | −30.1% |

Now the units trap. If the script had written `ret < -10`, with returns stored as fractions, the mask would be False on every row and the count would be 0. No error would appear.

> **Common mistake.** Believing a count of zero. When a filter returns nothing, check the units and the comparison before concluding that nothing happened.

**Keep this:** A mask is a column of True and False. Sum it to count, index with it to filter.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [pandas guide, indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html).</sub>

---

## C1-09 · shift moves the values and leaves the dates

Concept: shift and look-ahead · Card 9 · 10 min

> **Predict first.** A rule holds Bitcoin on days when "the return is positive". Tested on 2018 to 2025 it earns 439% a year. What went wrong?

| Date | ret | shift(1) | shift(-1) |
| --- | ---: | ---: | ---: |
| 01‑02 | +2.02% | +4.34% | −4.82% |
| 01‑03 | −4.82% | +2.02% | +3.45% |
| 01‑04 | +3.45% | −4.82% | −0.24% |
| 01‑05 | −0.24% | +3.45% | −0.52% |
| 01‑06 | −0.52% | −0.24% | −0.17% |

*Daily returns for 2 to 6 January 2024 (month and day), then ret.shift(1) and ret.shift(-1): the same column moved one row down and one row up.*

### The point

`shift(1)` moves every value one row down, so each date shows yesterday's number. `shift(-1)` moves them up, so each date shows tomorrow's. The first is information you had on the day. The second is the future. A backtest that mixes them up earns returns nobody could have earned.

### How it works

| You see | On each date you get | Safe in a signal |
| --- | --- | --- |
| `ret` | that day's return | no, the day is not over |
| `ret.shift(1)` | the previous day's return | yes |
| `ret.shift(-1)` | the next day's return | never |

Check it on the table: the 3 January row of `ret.shift(1)` holds the 2 January return.

### Worked example

The rule from the question, written two ways.

```text
 1  signal = ret > 0
 2  wrong = signal * ret
 3  right = signal.shift(1) * ret
```

| Version | Return a year | Sharpe ratio |
| --- | ---: | ---: |
| `wrong` | 439% | 10.6 |
| `right` | 11.9% | 0.26 |
| Buy and hold | 44.6% | 0.68 |

Line 2 decides to hold using the same day's return, so it keeps every up day and skips every down day. With the signal taken from the day before, the rule earns less than holding. The figures are average daily returns times 365.

> **Common mistake.** Accepting a daily backtest with a Sharpe ratio above 3. The first thing to check is whether a signal and the return it earns sit on the same row.

**Keep this:** A signal must come from an earlier row than the return it earns.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## C1-10 · NaN is an empty cell, and it spreads

Concept: missing values · Card 10 · 10 min

> **Predict first.** A 200-day average needs 200 prices. How many of its first values are empty?

```text
 1  ma200 = px.rolling(200).mean()
 2  print(ma200.isna().sum())
 3  cols = ["PriceUSD", "FlowInExUSD"]
 4  two = df[cols]
 5  print(len(two), len(two.dropna()))
```

*Two ways empty cells appear: a rolling window that is not full yet, and a column that starts later than its neighbour.*

### The point

NaN, short for "not a number", is how pandas marks an empty cell. Arithmetic on a NaN gives NaN, and asking whether it is above, below or equal to something gives False. The 200-day average has 199 of them at the start, and a table that joins a long column with a shorter one has them wherever the shorter one is missing.

### How it works

| You see | With empty cells it |
| --- | --- |
| `x.mean()` in pandas | skips them without saying so |
| `np.mean(x.to_numpy())` | returns nan |
| `len(x)` | counts every row |
| `x.count()` | counts the filled rows only |
| `x.dropna()` | removes every row with an empty cell |

The same data can therefore give two different averages. A pandas column skips its empty cells. Turned into a plain numpy array, it does not.

### Worked example

Line 2 prints 199: the average is first available on 2 February 2011. Line 5 prints 5,646 and 5,366.

| Column | Filled rows to end of 2025 |
| --- | ---: |
| `PriceUSD` | 5,646 |
| `FlowInExUSD`, exchange inflow | 5,366 |
| Both, after `dropna()` | 5,366 |

The exchange inflow series starts on 24 April 2011, so `dropna()` removed 280 rows of price history. Any statistic computed afterwards describes a shorter period than the price column suggests.

For the first week of January 2024, the mean of the seven daily returns is nan as a numpy array and −0.04% as a pandas column, because the first return is empty.

> **Common mistake.** Not counting rows. A `dropna()` or a join can remove a year of data and the script still runs.

**Keep this:** Count the rows before and after every step that can drop them.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [pandas guide, working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html).</sub>

---

Next: [Day 5 · A1 · Fat tails](../../../A-statistics-and-time-series/A01-returns-and-fat-tails/lessons/02-fat-tails.md)
