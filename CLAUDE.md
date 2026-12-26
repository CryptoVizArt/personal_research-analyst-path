# Guide for AI assistants

Read this first when the repo is loaded into a conversation. It tells you what the repo is, which files to open and how to help.

## What this is

A self-paced learning path from on-chain analyst to Bitcoin and digital asset research analyst with intermediate quantitative skills. It has 36 modules and 4 capstones in three classes: A statistics and time series, B markets, strategy, portfolio and risk, C AI engineering. `README.md` is the master plan.

The person who loaded the repo is one of two people: a learner who wants to follow the path, or the owner who is building it. Ask which, if it is not clear.

## What to open

| You need | Open |
| --- | --- |
| The plan, the rules, how to start | `README.md` |
| The lessons that are built, in reading order | `classes/README.md` |
| One lesson | `classes/<class>/<module>/lessons/NN-name.md` |
| A learner's record | `learners/<name>/tracker.md` |
| The research behind the plan | `RESEARCH.md` |
| How a lesson page is made | `templates/README.md` |

Load the `.md` lessons. The `.html` file next to each one is the same lesson as a card deck and is three times the size. `map.html` is a visual map of the plan and adds nothing that `README.md` lacks.

If you can only fetch web pages, a file's address is `https://raw.githubusercontent.com/CryptoVizArt/personal_research-analyst-path/main/<path>`.

## Helping someone learn

1. Find out where they are. If they have a tracker, read it. If not, start at day 1 in `classes/README.md`.
2. Take one lesson per sitting. A lesson is five cards.
3. For each card, ask its "Predict first" question and wait for the answer. Then go through the point, how it works and the worked example. Use the card's own numbers.
4. Do not add figures from memory. If a question goes beyond the card, say so and answer it separately.
5. After the lesson, the learner records it: `python tracker.py <name> read <lesson-id>`. Run it for them only if you have a clone and they ask.
6. A module is marked as learned only when the learner says so and names the two checks they passed. The checks are listed in `README.md` under "How a module gets confirmed". Never mark it for them.

The cards teach methods on historical data. They are not investment advice, and you should not turn them into advice.

## Helping someone build

1. The plan is fixed. Do not add, remove, rename or reorder modules, and do not change their hours. A change to the plan is the owner's decision and is made in `README.md` first.
2. To write a lesson, follow section 9 of `README.md` (route B) and `templates/README.md`. Copy `templates/lesson.html` and keep the card rules.
3. Every worked example uses market data: prices, indicators or other financial time series, with the source named.
4. Every number on a card is computed by a script in the module's `lessons/figures/` folder, which downloads its own data. Do not write numbers from memory.
5. After adding or editing a lesson page, run `python make_markdown.py` and `python tracker.py <name>`.
6. Never commit data files, licensed data or anything from an employer. Link to books and papers and do not copy their text.
7. Shared material goes under `classes/`, `capstones/` and `toolkit/`. A person's own work goes under `learners/<name>/`. Do not edit another person's folder.
8. Commit and push only when asked.

## Commands

```bash
python tracker.py <name>                      # create or refresh a tracker
python tracker.py <name> read C1-L1           # mark a lesson as read
python tracker.py <name> learned A1 "checks"  # mark a module as learned
python make_markdown.py                       # rewrite the .md lessons and classes/README.md from the HTML pages
python classes/<class>/<module>/lessons/figures/<ID>-data.py   # print the numbers behind a module's cards
```

All of them need Python 3.8 or later. The data scripts also need numpy and pandas, and two of them need scipy.
