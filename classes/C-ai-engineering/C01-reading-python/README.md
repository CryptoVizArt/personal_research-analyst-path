# C1 · Reading Python

Class C · AI engineering · 15 hours · [master plan](../../../README.md#what-each-module-holds)

| | |
| --- | --- |
| **You own** | Trace a function and predict its output. Spot date, index and shift errors. Reading, with a few hand-written drills. |
| **Lab** | Annotate an agent-written script line by line and find three planted bugs. |
| **Artifact** | Code-reading field guide. |

## Lessons

Each lesson is five cards. The lesson link opens it as a page on GitHub. The card deck is the same lesson as an HTML page to swipe through: open it from your clone, or see [how to open the pages](../../../README.md#step-3--open-the-pages).

| Day | Lesson | Cards |
| --- | --- | --- |
| 1 | [1. Read a script line by line](lessons/01-read-a-script-line-by-line.md)<br>[card deck](lessons/01-read-a-script-line-by-line.html) | `C1-01` A script runs top to bottom, one line at a time<br>`C1-02` A name is a label stuck on a value<br>`C1-03` The type decides what an operation does<br>`C1-04` A list keeps order, and counting starts at zero<br>`C1-05` A dot calls a tool that belongs to the value |
| 4 | [2. Reading tables in pandas](lessons/02-reading-tables-in-pandas.md)<br>[card deck](lessons/02-reading-tables-in-pandas.html) | `C1-06` A DataFrame is a table whose rows have labels<br>`C1-07` loc selects by label and keeps the end label<br>`C1-08` A condition in brackets is a filter<br>`C1-09` shift moves the values and leaves the dates<br>`C1-10` NaN is an empty cell, and it spreads |
| 7 | [3. Functions, loops and branches](lessons/03-functions-loops-and-branches.md)<br>[card deck](lessons/03-functions-loops-and-branches.html) | `C1-11` A function takes inputs and hands back one value<br>`C1-12` Indentation decides what is inside<br>`C1-13` A loop repeats its block once per item<br>`C1-14` if picks one branch, and missing data picks for you<br>`C1-15` One line can hide a whole loop |
| 10 | [4. Dates, joins and the classic bugs](lessons/04-dates-joins-and-the-classic-bugs.md)<br>[card deck](lessons/04-dates-joins-and-the-classic-bugs.html) | `C1-16` A date is text until you parse it<br>`C1-17` A join matches labels exactly, or not at all<br>`C1-18` Resampling picks which price stands for the period<br>`C1-19` Count the rows: 365 prices make 364 returns<br>`C1-20` Five questions for any script you are handed |

## Numbers and charts

Every number on these cards comes from [`lessons/figures/C01-data.py`](lessons/figures/C01-data.py). It downloads its own data and prints the values.

```bash
python lessons/figures/C01-data.py
```

## Not built yet

- The lab: `lab/spec.md`, `lab/agent-brief.md` and `lab/tests/`
- The artifact: `artifact/index.html`
- `checks.md` and `resources.md`
