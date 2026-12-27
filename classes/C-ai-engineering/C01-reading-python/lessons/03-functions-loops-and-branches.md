# Day 7 · C1 · Functions, loops and branches

Class C · AI engineering · C1 · Reading Python · Lesson 3 · Functions, loops and branches · 5 cards

[Open as a card deck](03-functions-loops-and-branches.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## C1-11 · A function takes inputs and hands back one value

Concept: functions · Card 11 · 9 min

> **Predict first.** Bitcoin closed at \$44,049 on 1 January 2024 and at \$93,390 on 31 December 2024. What does this script print?

```text
 1  def simple_return(p0, p1):
 2      change = p1 / p0 - 1
 3      return change
 4  
 5  r = simple_return(44049, 93390)
 6  print(round(r, 4))
```

*Lines 1 to 3 define a function. Line 5 calls it with two closes.*

### The point

A function is a named piece of code with inputs. Nothing inside it runs until it is called. A call copies the arguments into the parameter names, runs the body, and comes back with whatever follows `return`.

### How it works

| Part | In this script |
| --- | --- |
| Name | `simple_return` |
| Parameters | `p0` and `p1`, filled in order |
| Body | the indented lines 2 and 3 |
| Return value | the value of `change` |
| Call | line 5, with 44049 and 93390 |

Names created inside a function, such as `change`, exist only while it runs.

### Worked example

The script prints 1.1201, a gain of 112.0% from the first close of 2024 to the last. The return for the calendar year is usually measured from the last close of 2023, \$42,217, which gives +121.2%. The function is the same and the inputs decide what it measures.

Now swap the two arguments.

| Call | Result |
| --- | ---: |
| `simple_return(44049, 93390)` | +112.0% |
| `simple_return(93390, 44049)` | −52.8% |
| `simple_return(p0=44049, p1=93390)` | +112.0% |

Arguments are matched by position, so the swapped call measures the year backwards and reports a loss. Naming them, as in the third row, removes the risk.

> **Common mistake.** Overlooking a missing `return`. A function without one hands back `None`, even if it printed the right number on the way.

**Keep this:** Find the return line first. It tells you what the function is for.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, control flow and functions](https://docs.python.org/3/tutorial/controlflow.html).</sub>

---

## C1-12 · Indentation decides what is inside

Concept: indentation · Card 12 · 9 min

> **Predict first.** Called on five Bitcoin closes from 2021, this function returns 0.0. Which line is wrong?

```text
 1  def worst_fall(prices):
 2      peak = prices[0]
 3      worst = 0.0
 4      for p in prices:
 5          peak = max(peak, p)
 6          dd = p / peak - 1
 7          worst = min(worst, dd)
 8          return worst
```

*A function meant to return the largest fall from a running peak.*

### The point

Python does not mark blocks with braces. The indentation of a line says which block it belongs to. Lines 5 to 8 are indented under `for`, so they repeat on every pass. Line 8 should not be among them: a `return` inside the loop ends the function on the first pass.

### How it works

| Indented under | Lines | Runs |
| --- | --- | --- |
| `def` | 2 to 8 | once per call |
| `for` | 5 to 8 | once per price |

The fix is four spaces. Move line 8 left to line up with `for`, and it runs once, after the loop has seen every price.

### Worked example

Call both versions on `[63446, 37643, 32395, 29767, 66062]`, five closes from April to October 2021.

| Version | Returns | Why |
| --- | ---: | --- |
| As written | 0.0 | stops after the first price, which is its own peak |
| Line 8 moved left | −0.5308 | sees all five prices |

The correct answer is a fall of 53.1%. The broken version reports no drawdown at all, and inside a larger report a 0.0 in one cell is easy to pass over.

> **Common mistake.** Checking the logic and skipping the layout. In Python the layout is part of the logic.

**Keep this:** Check which block each line sits in, starting with return.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, control flow and functions](https://docs.python.org/3/tutorial/controlflow.html).</sub>

---

## C1-13 · A loop repeats its block once per item

Concept: loops · Card 13 · 10 min

> **Predict first.** The fifth close is a new high. What is `worst` after the fifth pass?

| Pass | p | peak | dd | worst |
| --- | ---: | ---: | ---: | ---: |
| 1 | 63,446 | 63,446 | 0 | 0 |
| 2 | 37,643 | 63,446 | −40.7% | −40.7% |
| 3 | 32,395 | 63,446 | −48.9% | −48.9% |
| 4 | 29,767 | 63,446 | −53.1% | −53.1% |
| 5 | 66,062 | 66,062 | 0 | −53.1% |

*A trace of the corrected worst_fall: one row per pass, showing each name after the pass.*

### The point

`for p in prices:` takes the items one at a time, in order, and runs the indented block for each. Names set before the loop, here `peak` and `worst`, carry their values from one pass to the next. A trace table with one row per pass shows exactly what the loop does.

### How it works

The block has three lines, and each pass runs them in order.

```text
 1  peak = max(peak, p)
 2  dd = p / peak - 1
 3  worst = min(worst, dd)
```

The first keeps the highest price seen so far. The second measures how far the current price sits below it. The third keeps the largest fall seen so far.

### Worked example

| Pass | Date | What changes |
| --- | --- | --- |
| 1 | 13 April 2021 | the first price is the peak |
| 2 | 19 May 2021 | price below the peak, fall of 40.7% |
| 3 | 22 June 2021 | lower again, 48.9% |
| 4 | 20 July 2021 | the low, 53.1% |
| 5 | 20 October 2021 | new high: peak moves up, dd is 0 |

On pass 5 the price sets a new peak and `dd` goes back to 0. `worst` is the smaller of −53.1% and 0, so it stays at −53.1%. The loop remembers the fall after the price has recovered.

> **Common mistake.** Putting a starting value inside the loop. If `worst = 0.0` sat in the block, it would be wiped on every pass and only the last price would count.

**Keep this:** Write one row per pass and the loop explains itself.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, control flow and functions](https://docs.python.org/3/tutorial/controlflow.html).</sub>

---

## C1-14 · if picks one branch, and missing data picks for you

Concept: branches · Card 14 · 9 min

> **Predict first.** On what share of days from 2018 to 2025 did Bitcoin close above its 200-day average?

![Days from 2018 to 2025 on which Bitcoin closed above and below its 200-day average](figures/C1-14.svg)

*Bitcoin daily closes, 2018 to 2025, sorted by one if statement.*

### The point

An `if` runs its block when the condition is True and the `else` block otherwise. Bitcoin closed above its 200-day average on 1,656 of 2,922 days, or 56.7%. The interesting question in any branch is what lands in `else`.

### How it works

```text
 1  if price > ma200:
 2      regime = "above"
 3  else:
 4      regime = "below"
```

| Operator | True when |
| --- | --- |
| `>` and `>=` | greater, or greater or equal |
| `<` and `<=` | less, or less or equal |
| `==` and `!=` | equal, or not equal |
| any of them with NaN | never, except `!=`, which is always True |

### Worked example

The last row is the trap. A 200-day average is empty for its first 199 days. On those days `price > ma200` is False, so the code above labels them "below".

| Days | True state | Label given |
| --- | --- | --- |
| First 199 days of the price history | unknown | "below" |
| Every later day | above or below | correct |

No error is raised and 199 days are filed under the wrong regime. The count on this card starts in 2018, after the average exists, so it is not affected. A script run on the full history would be.

> **Common mistake.** Letting `else` catch everything that is not True. Missing values need their own branch, tested first.

**Keep this:** For every branch, ask what happens at the boundary and when the value is missing.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, control flow and functions](https://docs.python.org/3/tutorial/controlflow.html).</sub>

---

## C1-15 · One line can hide a whole loop

Concept: vectorised code · Card 15 · 10 min

> **Predict first.** Line 2 does the work of the loop on card 13. What does `px.cummax()` hold on 20 July 2021?

```text
 1  px = px["2020":"2021"]
 2  dd = px / px.cummax() - 1
 3  print(round(dd.min(), 4))
 4  print(dd.idxmin().date())
```

*The drawdown calculation in pandas. No loop is written, and one still runs.*

### The point

pandas applies an operation to a whole column at once. `px.cummax()` is the running peak, `px / peak − 1` is the fall on every day, and `.min()` is the worst of them. On 20 July 2021 the running peak is \$63,446, set on 13 April 2021.

### How it works

To read a line like this, expand it into the columns it creates.

| Date | px | px.cummax() | dd |
| --- | ---: | ---: | ---: |
| 04-13 | 63,446 | 63,446 | 0 |
| 05-19 | 37,643 | 63,446 | −40.7% |
| 06-22 | 32,395 | 63,446 | −48.9% |
| 07-20 | 29,767 | 63,446 | −53.1% |
| 10-20 | 66,062 | 66,062 | 0 |

These are the same five dates and the same numbers as the trace on card 13. The loop and the one-liner are two spellings of one calculation.

### Worked example

The script prints -0.5308 and 2021-07-20. Now change only the dates on line 1.

| Window | Worst fall | Peak and trough |
| --- | ---: | --- |
| 2020 to 2021 | −53.1% | \$63,446 to \$29,767, April to July 2021 |
| 2018 to 2025 | −81.4% | \$17,104 to \$3,185, January to December 2018 |

The running peak restarts on the first day of the window. Bitcoin's high before the 2018 fall came in December 2017, outside the second window, so that window measures the fall from a lower starting point than the real top.

> **Common mistake.** Trusting a one-liner you cannot expand. If you cannot say what each intermediate column holds, you have not read the line.

**Keep this:** Expand a one-liner into its columns before you believe it.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0).</sub>

---

Next: [Day 8 · A2 · Probability as counting](../../../A-statistics-and-time-series/A02-probability-by-simulation/lessons/01-probability-as-counting.md)
