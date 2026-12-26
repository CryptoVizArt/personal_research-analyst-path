#!/usr/bin/env python3
"""Writes a markdown copy of every lesson page.

    python make_markdown.py

GitHub shows an HTML file as source code, and an HTML page is heavy to load into an AI conversation.
So for each  classes/<class>/<module>/lessons/NN-name.html  this script writes

    NN-name.md               the same cards as markdown, readable on github.com
    figures/<card-id>.svg    each chart as a standalone picture

and it writes classes/README.md, the list of built lessons in reading order.

The HTML page is the source. Edit the page, then run this again. Needs Python 3.8 or later, no packages.
"""
import html
import os
import pathlib
import re
import sys
import xml.dom.minidom

ROOT = pathlib.Path(__file__).resolve().parent
COLOUR = {"a": "#1c6c88", "b": "#a2540e", "c": "#6a4c93"}
PLAIN = (("var(--ink)", "#17211d"), ("var(--muted)", "#56645e"), ("var(--line)", "#d2dad5"), ("var(--surface)", "#ffffff"),
         ("var(--body)", "system-ui,-apple-system,'Segoe UI',sans-serif"), ("var(--mono)", "ui-monospace,Menlo,Consolas,monospace"))
BLOCK = re.compile(r'(<p class="say">.*?</p>|<p>.*?</p>|<div class="scroll"><table>.*?</table></div>|<ol>.*?</ol>|<pre class="code">.*?</pre>|<svg.*?</svg>)', re.S)


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def inline(s, cell=False):
    """Inline HTML to markdown. Code spans keep their characters; elsewhere a dollar sign is escaped so GitHub does not read it as maths."""
    out = []
    for part in re.split(r"(<code>.*?</code>)", s, flags=re.S):
        if part.startswith("<code>"):
            out.append("`" + html.unescape(part[6:-7]) + "`")
        else:
            part = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", part, flags=re.S)
            part = re.sub(r"</?b>", "**", part)
            part = re.sub(r"</?i>", "*", part)
            out.append(part.replace("$", "\\$"))
    s = re.sub(r"\s*\n\s*", " ", "".join(out)).strip()
    return s.replace("|", "\\|") if cell else s


def table(b):
    head = re.findall(r"<th( class=n)?>(.*?)</th>", b, re.S)
    lines = ["| " + " | ".join(inline(h, True) or " " for _, h in head) + " |", "| " + " | ".join("---:" if n else "---" for n, _ in head) + " |"]
    for row in re.findall(r"<tr>(.*?)</tr>", b.split("<tbody>")[1], re.S):
        lines.append("| " + " | ".join(inline(c, True) for c in re.findall(r"<td(?: class=n)?>(.*?)</td>", row, re.S)) + " |")
    return "\n".join(lines)


def codeblock(b):
    body = b[len('<pre class="code">'):-len("</pre>")]
    printed = re.search(r'\n<span class="out">(.*?)</span>$', body, re.S)
    if printed:
        body = body[:printed.start()]
    text = "\n".join(strip_tags(line) for line in body.split("\n"))
    if printed:
        text += "\n\n" + "\n".join("prints: " + p.strip() for p in strip_tags(printed[1]).split("\n"))
    return "```text\n" + text + "\n```"


def standalone(svg, css):
    """An inline chart as a file of its own: namespace, a white background and the chart styles with plain colours."""
    w, h = (float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    label = re.search(r'aria-label="([^"]*)"', svg)[1]
    pad = 10
    body = re.sub(r"^\s*<svg[^>]*>", "", svg).rsplit("</svg>", 1)[0]
    label, body = (re.sub(r"&(?!#?\w+;)", "&amp;", t) for t in (label, body))      # a bare & is not valid in a standalone picture
    out = (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {w + 2 * pad:g} {h + 2 * pad:g}" '
           f'width="{(w + 2 * pad) * 1.5:g}" height="{(h + 2 * pad) * 1.5:g}" role="img" aria-label="{label}">\n<style>{css}</style>\n'
           f'<rect x="{-pad}" y="{-pad}" width="{w + 2 * pad:g}" height="{h + 2 * pad:g}" fill="#ffffff"/>{body}</svg>\n')
    xml.dom.minidom.parseString(out.encode("utf-8"))        # fails loudly if the picture is not well formed
    return out, html.unescape(label)


class Page:
    def __init__(self, f):
        self.file = f
        self.src = f.read_text(encoding="utf-8")
        meta = dict(re.findall(r'<meta name="path:(\w+)" content="([^"]*)"', self.src))
        self.ok = "lesson" in meta
        if not self.ok:
            return
        self.id, self.module, self.day, self.title = meta["lesson"], meta.get("module", ""), int(meta.get("day") or 0), html.unescape(meta.get("title", ""))
        self.cards = re.findall(r'<article class="card (\w)" id="([^"]+)"(.*?)</article>', self.src, re.S)
        css = re.search(r"/\* chart parts.*?\*/(.*?)/\* code figures", self.src, re.S)
        self.css = css[1].strip() if css else ""
        self.md = f.with_suffix(".md")
        self.svgs = 0

    def chart(self, svg, cls, cid, n):
        css = self.css.replace("var(--k)", COLOUR.get(cls, COLOUR["a"]))
        for var, val in PLAIN:
            css = css.replace(var, val)
        out, label = standalone(svg, css)
        name = f"{cid}.svg" if n == 0 else f"{cid}-{n + 1}.svg"
        (self.file.parent / "figures").mkdir(exist_ok=True)
        (self.file.parent / "figures" / name).write_text(out, encoding="utf-8")
        self.svgs += 1
        return f"![{label}](figures/{name})"

    def blocks(self, s, cls, cid):
        out, n = [], 0
        left = BLOCK.sub("", s).strip()
        if left:
            sys.exit(f"{self.file.name} {cid}: content outside a known block: {left[:80]!r}")
        for b in BLOCK.findall(s):
            if b.startswith('<p class="say">'):
                out.append("```text\n" + strip_tags(b[15:-4]) + "\n```")
            elif b.startswith("<p>"):
                out.append(inline(b[3:-4]))
            elif b.startswith("<div"):
                out.append(table(b))
            elif b.startswith("<ol>"):
                out.append("\n".join(f"{i}. {inline(li)}" for i, li in enumerate(re.findall(r"<li>(.*?)</li>", b, re.S), 1)))
            elif b.startswith("<pre"):
                out.append(codeblock(b))
            else:
                out.append(self.chart(b, cls, cid, n))
                n += 1
        return "\n\n".join(out)

    def write(self, nxt):
        first = self.cards[0][2]
        get = lambda pat, s: (re.search(pat, s, re.S) or ["", ""])[1]
        course, module, lesson = (inline(get(rf'<span class="{k}">(.*?)</span>', first)) for k in ("course", "module", "lesson"))
        up = os.path.relpath(ROOT / "classes" / "README.md", self.file.parent).replace(os.sep, "/")
        out = [f"# Day {self.day} · {self.module} · {self.title}", "",
               f"{course} · {module} · {lesson} · {len(self.cards)} cards", "",
               f"[Open as a card deck]({self.file.name}) · [All lessons]({up})", "",
               "This page is written by `make_markdown.py` from the HTML lesson of the same name."]
        for cls, cid, body in self.cards:
            out += ["", "---", "", f"## {cid} · {inline(get(r'<h2 id=[^>]*>(.*?)</h2>', body))}", "",
                    f"{inline(get(r'<span class=.concept.>(.*?)</span>', body))} · {inline(get(r'<span class=.min.>(.*?)</span>', body))}"]
            predict = get(r'<p class="predict"><b>Predict first.</b> (.*?)</p>', body)
            if predict:
                out += ["", f"> **Predict first.** {inline(predict)}"]
            out += ["", self.blocks(get(r"<figure>(.*?)<figcaption>", body), cls, cid), "", f"*{inline(get(r'<figcaption>(.*?)</figcaption>', body))}*"]
            for title, pat in (("The point", r"<h3>The point</h3>(.*?)<h3>How it works</h3>"), ("How it works", r"<h3>How it works</h3>(.*?)<h3>Worked example</h3>"),
                               ("Worked example", r'<h3>Worked example</h3>(.*?)<p class="mistake">')):
                out += ["", f"### {title}", "", self.blocks(get(pat, body), cls, cid + "-" + title.split()[0].lower())]
            out += ["", f"> **Common mistake.** {inline(get(r'<p class=.mistake.><b>Common mistake.</b> (.*?)</p>', body))}", "",
                    f"**Keep this:** {inline(get(r'<p class=.keep.><span>Keep this</span>(.*?)</p>', body))}", "",
                    f"<sub>Sources: {inline(get(r'<p class=.src.>Sources: (.*?)</p>', body))}</sub>"]
        out += ["", "---", ""]
        if nxt:
            rel = os.path.relpath(nxt.md, self.file.parent).replace(os.sep, "/")
            out.append(f"Next: [Day {nxt.day} · {nxt.module} · {nxt.title}]({rel})")
        else:
            out.append(f"This is the last lesson built so far. [All lessons]({up})")
        text = "\n".join(out) + "\n"
        stray = re.search(r"<(?!/?sub>|/?sup>|br>)[A-Za-z/][^>]*>", re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S))
        if stray:
            sys.exit(f"{self.file.name}: HTML left in the markdown: {stray[0]}")
        self.md.write_text(text, encoding="utf-8")


def main():
    pages = sorted((p for p in (Page(f) for f in ROOT.glob("classes/*/*/lessons/*.html")) if p.ok), key=lambda p: (p.day, p.id))
    for i, p in enumerate(pages):
        p.write(pages[i + 1] if i + 1 < len(pages) else None)
        print(f"day {p.day:>2}  {p.id:<6} {len(p.cards)} cards  {p.svgs} charts  {p.md.relative_to(ROOT).as_posix()}")
    rows = ["# Lessons built so far", "",
            f"{len(pages)} lessons, {sum(len(p.cards) for p in pages)} cards. One lesson a day, in this order. The classes take turns.", "",
            "**Read here** opens the lesson as a page on GitHub. **Card deck** is the same lesson as an HTML page to swipe through, which GitHub shows as source: "
            "open it from a clone, or see [how to open the pages](../README.md#step-3--open-the-pages).", "",
            "| Day | Module | Lesson | Read here | Card deck |", "| --- | --- | --- | --- | --- |"]
    for p in pages:
        rel = p.file.relative_to(ROOT / "classes").as_posix()
        name = inline((re.search(r'<span class="module">(.*?)</span>', p.src) or ["", ""])[1])
        rows.append(f"| {p.day} | {name} | {p.title} | [{p.id}]({rel[:-5]}.md) | [html]({rel}) |")
    rows += ["", "The plan these lessons belong to is in the [README](../README.md). This list is written by `make_markdown.py`.", ""]
    (ROOT / "classes" / "README.md").write_text("\n".join(rows), encoding="utf-8")
    print(f"classes/README.md  {len(pages)} lessons")


if __name__ == "__main__":
    main()
