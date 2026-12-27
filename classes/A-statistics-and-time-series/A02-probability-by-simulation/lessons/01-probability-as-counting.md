# Day 8 · A2 · Probability as counting

Class A · Statistics and time series · A2 · Probability by simulation · Lesson 1 · Probability as counting · 5 cards

[Open as a card deck](01-probability-as-counting.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## A2-01 · A probability is a count divided by a count

Concept: base rate · Card 1 · 9 min

> **Predict first.** On what share of days from 2018 to 2025 did Bitcoin close higher than the day before?

![Share of up days per year for Bitcoin from 2018 to 2025, shown as the distance from 50 percent](figures/A2-01.svg)

*Share of days Bitcoin closed up, by year, measured from 50%.*

### The point

Bitcoin closed up on 1,518 of 2,922 days, which is 52.0%. That long-run frequency is the base rate. It is the answer you give before you know anything else about the day, and the number any signal has to beat.

### How it works

```text
probability = days it happened ÷ days it could have happened
```

| Count | Days |
| --- | ---: |
| Up days | 1,518 |
| All days | 2,922 |
| Share | 52.0% |

### Worked example

By year the share ran from 48.2% in 2022 to 57.7% in 2020. Even in 2022, a year of deep losses, nearly half the days were up. How often Bitcoin rises says little about how far it moves.

Most of that spread is noise. A fair coin flipped 365 times lands between 47% and 53% heads in about two years out of three. Only 2020 sits clearly outside that band.

> **Common mistake.** Quoting a rate without its counts. A "70% win rate" from 10 trades is 7 trades.

**Keep this:** Every probability is a count over a count. Ask for both.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Seeing Theory](https://seeing-theory.brown.edu/), chapter 1.</sub>

---

## A2-02 · A condition changes which days you count

Concept: conditional probability · Card 2 · 10 min

> **Predict first.** Bitcoin rose on 52% of days. After an up day, is the chance of another up day above or below 52%?

![Chance that Bitcoin closes up: on all days, after an up day, and after a down day](figures/A2-02.svg)

*Chance of an up day for Bitcoin, 2018 to 2025, on all days and split by what happened the day before.*

### The point

A conditional probability keeps only the days that meet a condition and counts again. The answer can sit above or below the base rate, and the size of the gap is what the condition tells you.

### How it works

```text
P(up, given up yesterday) = days with both ÷ days after an up day
```

| Condition | Days counted | Up days | Chance |
| --- | ---: | ---: | ---: |
| None | 2,922 | 1,518 | 52.0% |
| Up yesterday | 1,519 | 738 | 48.6% |
| Down yesterday | 1,403 | 780 | 55.6% |

### Worked example

An up day was followed by another up day less often than a down day was, a gap of 7 points. Size carries over far more strongly. Call a move of more than 5% in either direction a big day.

| Condition | Days counted | Big days | Chance |
| --- | ---: | ---: | ---: |
| None | 2,922 | 327 | 11.2% |
| Big day yesterday | 328 | 72 | 22.0% |

A big day doubles the chance of another one. Large moves arrive in clusters, and module A8 builds volatility models on that fact.

> **Common mistake.** Turning 48.6% against 55.6% into a trading rule on sight. A gap found in one sample is a hypothesis. Module A4 shows how to test it.

**Keep this:** A condition changes the denominator. Say which days you counted.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Seeing Theory](https://seeing-theory.brown.edu/), chapter 2, for conditional probability and Bayes' rule.</sub>

---

## A2-03 · Compare every signal with the base rate

Concept: base rates and signals · Card 3 · 10 min

> **Predict first.** 46% of Bitcoin's crash days came while price was under its 200-day average. How much does being under the average raise the chance of a crash tomorrow?

![Chance of a crash day for Bitcoin: on any day, when price is below its 200-day average, and when it is above](figures/A2-03.svg)

*Chance that Bitcoin falls more than 5% in a day, 2018 to 2025, by where yesterday's close stood against its 200-day average.*

### The point

A signal is worth what it adds to the base rate. Bitcoin fell more than 5% on 5.5% of all days. On days that began below the 200-day average the figure was 5.8%. The signal moved the odds by 0.3 of a percentage point.

### How it works

The headline figure sounds strong because it leaves out how often the signal is on. Price was below its 200-day average on 43.3% of all days. A warning that is on that often will sit in front of about that share of anything, crashes included.

| Question | Answer |
| --- | ---: |
| How often is the signal on? | 43.3% |
| What share of crash days did it precede? | 45.6% |

### Worked example

The full count, with "below" fixed from the previous day's close so that it was known in advance.

| Yesterday's close | Crash days | Other days | Crash chance |
| --- | ---: | ---: | ---: |
| Below the average | 73 | 1,192 | 5.8% |
| Above the average | 87 | 1,570 | 5.3% |
| All days | 160 | 2,762 | 5.5% |

73 crashes in 1,265 days against 87 in 1,657. Module A4 will ask whether a gap that small is distinguishable from chance.

> **Common mistake.** Reporting that an indicator "flagged 46% of crashes" without saying it was switched on 43% of the time. An alarm that never stops ringing catches every fire.

**Keep this:** Before you credit a signal, compare it with the base rate.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

## A2-04 · The chance of A given B is not the chance of B given A

Concept: reversing a condition · Card 4 · 9 min

![Two different questions about the same days: the chance price was below its average given a crash, and the chance of a crash given price was below its average](figures/A2-04.svg)

*Both bars are built on the same 73 days. Only the group they are divided by changes.*

### The point

"Given a crash, price was below its average" and "given price below its average, a crash" sound alike and differ by a factor of eight. Research notes often report the first. A position needs the second.

### How it works

The same 73 days sit on top of both fractions. The first divides by the 160 crash days, the second by the 1,265 days below the average. Bayes' rule converts one into the other.

```text
P(crash, given below) = P(below, given crash) × P(crash) ÷ P(below)
```

45.6% × 5.5% ÷ 43.3% = 5.8%. A rare event stays rare unless the signal is far more common before it than at other times.

### Worked example

Read the table across for one question and down for the other.

|   | Crash day | Other day | Total |
| --- | ---: | ---: | ---: |
| Below the average | 73 | 1,192 | 1,265 |
| Above the average | 87 | 1,570 | 1,657 |
| Total | 160 | 2,762 | 2,922 |

Across the first row: 73 ÷ 1,265 = 5.8%. Down the first column: 73 ÷ 160 = 45.6%.

> **Common mistake.** Reading "this pattern preceded 90% of market tops" as "this pattern means a 90% chance of a top". The sentence says how tops looked, and nothing about how often the pattern appears without one.

**Keep this:** Check which way the "given" points.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Seeing Theory](https://seeing-theory.brown.edu/), chapter 2, for conditional probability and Bayes' rule.</sub>

---

## A2-05 · When the count is hard, simulate

Concept: simulation · Card 5 · 10 min

> **Predict first.** You buy Bitcoin today. What is the chance that at some point in the next 90 days it trades 30% below your entry?

![Chance that Bitcoin trades 20, 30 or 40 percent below entry within 90 days: counted from history and estimated by simulation](figures/A2-05.svg)

*Chance of trading 20%, 30% or 40% below entry within 90 days. Colour is counted from 2018 to 2025 history, grey is a simulation.*

### The point

Some probabilities have no neat formula, because they depend on the whole path and not only on where it ends. A simulation builds thousands of possible paths and counts. For a 30% fall within 90 days it gives 19.2%, against 19.6% counted from history.

### How it works

The recipe is short.

1. Draw 90 daily returns at random from the 2,922 that happened.
2. Compound them into a path and record its lowest point.
3. Repeat 20,000 times.
4. The share of paths that touched −30% is the estimate.

This method is called a bootstrap, because it reuses the data it already has.

### Worked example

The check against history uses all 2,832 overlapping 90-day windows from 2018 to 2025.

| Fall within 90 days | History | Simulation |
| --- | ---: | ---: |
| 20% or more | 34.3% | 37.6% |
| 30% or more | 19.6% | 19.2% |
| 40% or more | 11.3% | 7.9% |

The two agree at 30%. The simulation gives more 20% falls than history and fewer 40% falls. That is what you would expect from shuffling, which breaks up the clusters of large days seen on card 2. The history column is soft too: 2,832 overlapping windows hold only about 31 that do not share days.

A simulation also has its own noise. With 2,000 paths instead of 20,000, twenty repeat runs gave answers from 17.6% to 20.5%.

> **Common mistake.** Reporting a simulated probability without the number of paths and the assumption behind the draws. Here the assumption is that each day is independent of the last.

**Keep this:** A simulation answers the question you coded, under the assumption you coded.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

Next: [Day 9 · B1 · One table for all assets](../../../B-markets-strategy-portfolio-risk/B01-asset-classes-and-return-drivers/lessons/03-one-table-for-all-assets.md)
