# Templates

Lessons are built as HTML pages. One page is one lesson, and its cards are swiped sideways like a deck.

```mermaid
flowchart LR
  A["Card<br/>one idea<br/>5 to 10 min"] --> B["Lesson page<br/>5 or 6 cards<br/>one HTML file"]
  B --> C["Module<br/>lessons + lab + artifact"]
```

| File | Use it for |
| --- | --- |
| [`lesson.html`](lesson.html) | The blank lesson page. Copy it for every new lesson |
| [`sample-lesson.html`](sample-lesson.html) | Three finished cards, one from each class |

GitHub shows an HTML file as source code. To see a page, download it and open it in a browser, or open the web page linked from the module's `README.md`.

## Making a lesson

1. Copy `lesson.html` to `classes/<class>/<module>/lessons/NN-short-name.html`.
2. Change the title, the search description and the heading.
3. Copy one `<section class="slide">` block per card and set the card's class to `a`, `b` or `c`.
4. Give every card its id, such as `A4-03`, and use it in the heading id and the checkbox id too.

## Card rules

| Rule | What it means |
| --- | --- |
| Picture first | The card opens with a chart that carries the idea |
| To the point | The point takes three sentences or fewer, with no warm-up |
| One real example | Real numbers, with a link to their source |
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

A chart drawn from data keeps its script in `lessons/figures/`.

## The tick box

"I have read this card" is remembered on that device only. Your lasting record is `learners/<you>/progress.md`.
