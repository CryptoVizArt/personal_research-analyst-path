# Templates

Lessons are built as HTML pages. One page is one lesson, and its cards are swiped sideways like a deck.

```mermaid
flowchart LR
  A["Card<br/>one idea<br/>about 10 min"] --> B["Lesson page<br/>5 or 6 cards<br/>one HTML file"]
  B --> C["Module<br/>lessons + lab + artifact"]
```

| File | Use it for |
| --- | --- |
| [`lesson.html`](lesson.html) | The blank lesson page. Copy it for every new lesson |
| [`sample-lesson.html`](sample-lesson.html) | Three finished cards, one from each class |
| [`figures/sample-cards-data.py`](figures/sample-cards-data.py) | The script that computes every number and chart in the sample cards from Bitcoin daily prices |

GitHub shows an HTML file as source code. The ways to open a page on a computer or a phone are in [step 3 of the main README](../README.md#step-3--open-the-pages).

## Making a lesson

1. Copy `lesson.html` to `classes/<class>/<module>/lessons/NN-short-name.html`.
2. Change the title, the search description and the heading.
3. Copy one `<section class="slide">` block per card and set the card's class to `a`, `b` or `c`.
4. Give every card its id, such as `A4-03`, and use it in the heading id and the checkbox id too.
5. Set the names at the top of every card: class, module, lesson and concept.
6. Fill the four `path:` meta tags in the head: lesson id, module id, day and title. `tracker.py` reads them to list what is built.
7. Point the "All lessons" link at `index.html` in the repo root, and end the last card with a link to the next lesson.
8. Run `python make_markdown.py` in the repo root. It writes the markdown copy of the lesson, saves each chart as an `.svg` file and updates `classes/README.md`.
9. Run `python tracker.py <yourname>` so the tracker lists the new lesson.

## Card rules

| Rule | What it means |
| --- | --- |
| Names on top | Every card prints its class, module, lesson and concept |
| Picture first | The card opens with a chart that carries the idea |
| The point | One short paragraph that states the claim, with no warm-up |
| How it works | The mechanism, with a formula in words or a small table where it helps |
| Worked example | Real market data, worked step by step: a price series, an indicator or another financial time series, with its source |
| Common mistake | The trap the card protects against |
| At most one question | A single predict-first prompt. No lists of questions at the end |
| One line to keep | The card ends with a sentence worth remembering |

## Charts

Charts are inline SVG, styled by classes in the page's stylesheet so they follow the class colour and dark mode.

| Class | Draws |
| --- | --- |
| `fill` | A bar or square in the class colour |
| `track`, `cell` | The quiet background of a bar or a grid square |
| `ghost` | A muted bar for comparison |
| `hit` | A highlighted grid square |
| `lab`, `sub`, `val` | A label, a small note, a number |
| `fill2`, `line`, `line2` | A muted bar, a line in the class colour, a dashed comparison line |
| `pt`, `pt2`, `dotp`, `band` | A marked point, a hollow point, a scatter dot, a shaded range |

A card about code uses a code figure instead of a chart: a `<pre class="code">` block with a `<span class="ln">` line number on each line, `<mark>` around a line to point at, and `<span class="out">` for what the code prints.

A chart drawn from data keeps its script in `lessons/figures/`. Data files are downloaded by the script and are not committed. To check your setup, run `python templates/figures/sample-cards-data.py` and compare its output with [step 5 of the main README](../README.md#step-5--get-the-data).

## Examples

Every worked example uses market data: prices, indicators or other financial time series. This holds in all three classes. A card about coding agents, for instance, works its example on a Bitcoin price series.

## The tick box

"I have read this card" is remembered on that device only. Your lasting record is `learners/<you>/tracker.md`, written by `tracker.py` in the repo root.
