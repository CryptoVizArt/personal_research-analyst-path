# Day 1 · C1 · Read a script line by line

Class C · AI engineering · C1 · Reading Python · Lesson 1 · Read a script line by line · 5 cards

[Open as a card deck](01-read-a-script-line-by-line.html) · [All lessons](../../../README.md)

This page is written by `make_markdown.py` from the HTML lesson of the same name.

---

## C1-01 · A script runs top to bottom, one line at a time

Concept: tracing · Card 1 · 9 min

> **Predict first.** The list holds Bitcoin's closes on 1, 2 and 3 January 2024. What does this script print?

```text
 1  closes = [44049, 44941, 42774]
 2  first = closes[0]
 3  last = closes[2]
 4  change = last / first - 1
 5  print(round(change, 4))
```

*Five lines of Python. Each line finishes before the next one starts.*

### The point

You can read any script by tracing it: go down one line at a time and write what each name holds after that line. Code that looks dense turns into a short table of values. This is the skill the whole module trains.

### How it works

| Line | What it does | After the line |
| --- | --- | --- |
| 1 | stores three closes in a list | `closes` holds 3 numbers |
| 2 | takes item 0 of the list | `first` is 44,049 |
| 3 | takes item 2 of the list | `last` is 42,774 |
| 4 | divides, then subtracts 1 | `change` is −0.02895 |
| 5 | rounds to 4 places and prints | −0.0289 |

### Worked example

The script prints −0.0289. In words: Bitcoin closed at \$44,049 on 1 January 2024 and at \$42,774 on 3 January, a fall of 2.9%.

Now change one character. If line 3 read `closes[1]`, `last` would be 44,941 and the script would print 0.0203, a gain of 2.0%. The output moved from a loss to a gain because of one index. A trace shows you where.

> **Common mistake.** Reading code the way you read prose, skimming for the gist. The gist of a script is the value of each name, and skimming does not give you that.

**Keep this:** After each line, say what every name holds.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, an informal introduction](https://docs.python.org/3/tutorial/introduction.html).</sub>

---

## C1-02 · A name is a label stuck on a value

Concept: assignment · Card 2 · 9 min

> **Predict first.** What does line 4 print?

```text
 1  price = 44049
 2  start = price
 3  price = 44941
 4  print(start, price)
```

*Four lines. The name price is used twice.*

### The point

The `=` sign stores. Python works out the right-hand side first and then sticks the name on the left onto the result. Line 2 gives `start` the value 44,049. When line 3 moves `price` to a new value, `start` stays where it was, so line 4 prints 44049 44941.

### How it works

| You see | It means |
| --- | --- |
| `price = 44049` | store 44049 under the name price |
| `price == 44049` | ask whether price equals 44049, giving True or False |
| `price = price * 1.02` | work out the right side with the old value, then store the result |

### Worked example

The same rule produces a common bug with units. Bitcoin returned +2.02% on 2 January 2024.

```text
 1  ret = 0.0202      # a fraction
 2  ret = ret * 100   # percent now
 3  # ... forty lines later ...
 4  print(f"{ret:.1%}")

prints: 202.0%
```

The last line formats a fraction as a percentage. By then `ret` already holds 2.02, so a 2.0% day is reported as 202.0%. Every line is valid. The name changed meaning on line 2.

> **Common mistake.** Reading `=` as "equals", and assuming a name still means what it meant when you first saw it.

**Keep this:** The = sign stores and == compares. Check where a name last changed.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, an informal introduction](https://docs.python.org/3/tutorial/introduction.html).</sub>

---

## C1-03 · The type decides what an operation does

Concept: types · Card 3 · 9 min

> **Predict first.** Line 1 stores a number and line 2 stores text. What does line 4 print?

```text
 1  a = 44049.47
 2  b = "44049.47"
 3  print(a * 2)
 4  print(b * 2)
```

*The same characters stored as a number and as text.*

### The point

Every value has a type, and the type decides what `*`, `+` and `<` do. Doubling the number gives 88098.94. Doubling the text repeats it: 44049.4744049.47. Python raises no error, because both are legal.

### How it works

| Type | Example | In market code |
| --- | --- | --- |
| `int` | 365 | counts and positions |
| `float` | 0.0202 | prices and returns |
| `str` | "2024-01-02" | labels, and anything not yet parsed |
| `bool` | True | the result of a comparison |

`type(b)` tells you which one you have. For a table, `df.dtypes` lists the type of every column.

### Worked example

Prices exported with thousands separators arrive as text. Ask for the higher of two.

```text
 1  prices = ["9,800", "44,049"]
 2  print(max(prices))

prints: 9,800
```

Text is compared character by character, and "9" comes after "4". So the "highest price" is 9,800. A sort, a maximum or a filter on such a column gives wrong answers without any warning.

The Coin Metrics file has one such column: `time` loads as text. Card 16 shows what that breaks.

> **Common mistake.** Assuming a column that looks numeric is numeric. One price written as 44,941, or one `n.a.`, turns the whole column into text. A truly empty cell does not: it becomes `nan` and the column stays numeric.

**Keep this:** Check the type before you trust the arithmetic.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, an informal introduction](https://docs.python.org/3/tutorial/introduction.html).</sub>

---

## C1-04 · A list keeps order, and counting starts at zero

Concept: positions and slices · Card 4 · 9 min

> **Predict first.** `closes` holds the seven closes of 1 to 7 January 2024. How many values does `closes[1:3]` return?

![Seven boxes holding the daily closes of 1 to 7 January 2024, numbered 0 to 6 from the left and minus 7 to minus 1 from the right](figures/C1-04.svg)

*The list closes, in thousands of dollars. Positions count from 0 on the left and from −1 on the right. The shaded boxes are closes[1:3].*

### The point

A list is a row of values in a fixed order. The first sits at position 0. A slice `[start:stop]` runs from start up to stop and leaves stop out, so `closes[1:3]` returns two values.

### How it works

| You see | It returns |
| --- | --- |
| `closes[0]` | 44,049, the first |
| `closes[-1]` | 43,844, the last |
| `closes[1:3]` | [44941, 42774] |
| `closes[:3]` | the first three |
| `closes[-3:]` | the last three |
| `len(closes)` | 7 |

### Worked example

Two scripts report the change over the week.

| Code | Compares | Result |
| --- | --- | ---: |
| `closes[-1] / closes[0] - 1` | 7 January with 1 January | −0.47% |
| `w = closes[0:6]`<br>`w[-1] / w[0] - 1` | 6 January with 1 January | −0.30% |

The second script meant "days 0 to 6" and dropped the last day, because the stop is left out. Both results look reasonable. Only the count of values gives the slip away.

> **Common mistake.** Writing or reading `[0:6]` as seven items. It is six.

**Keep this:** Positions start at zero, and a slice leaves the stop out.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [Python tutorial, an informal introduction](https://docs.python.org/3/tutorial/introduction.html).</sub>

---

## C1-05 · A dot calls a tool that belongs to the value

Concept: functions and methods · Card 5 · 10 min

> **Predict first.** `returns` holds four values. What is the first one?

```text
 1  import pandas as pd
 2  closes = pd.Series([44049, 44941,
 3                      42774, 44251])
 4  returns = closes.pct_change()
 5  print(returns.round(4).tolist())
```

*Four closes go in. The dots on lines 4 and 5 each call a tool on the value to their left.*

### The point

Most of a data script is calls. `len(closes)` hands a value to a function. `closes.pct_change()` asks the value to run one of its own tools, called a method. The parentheses make the call happen, and whatever comes back is used by the next step.

### How it works

| You see | Read it as |
| --- | --- |
| `import pandas as pd` | load the pandas toolbox and call it pd |
| `pd.Series([...])` | build a labelled column from a list |
| `closes.pct_change()` | each value ÷ the one before, minus 1 |
| `.round(4)` | round every value to 4 places |
| `.tolist()` | turn the column back into a plain list |

A chain is read left to right. Each step works on what the previous step returned.

### Worked example

The script prints `[nan, 0.0203, -0.0482, 0.0345]`.

| Position | Calculation | Return |
| --- | --- | ---: |
| 0 | no earlier close | nan |
| 1 | 44,941 ÷ 44,049 − 1 | +2.03% |
| 2 | 42,774 ÷ 44,941 − 1 | −4.82% |
| 3 | 44,251 ÷ 42,774 − 1 | +3.45% |

The first value is `nan`, pandas' mark for an empty cell, because the first close has nothing before it. Four prices make three returns.

> **Common mistake.** Missing the parentheses. `closes.mean` without them returns the tool itself, and the script carries on with something that is not a number.

**Keep this:** Read a chain left to right, and know what each step hands on.

<sub>Sources: [Coin Metrics community data](https://github.com/coinmetrics/data), Bitcoin daily prices (CC BY-NC 4.0). [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html).</sub>

---

Next: [Day 2 · A1 · From prices to returns](../../../A-statistics-and-time-series/A01-returns-and-fat-tails/lessons/01-from-prices-to-returns.md)
