#!/usr/bin/env python3
"""Tracks what is built, what you have read and what you have learned.

One file per learner: learners/<name>/tracker.md

    python tracker.py <name>                           create or refresh your tracker
    python tracker.py <name> read C1-L1                mark a lesson as read today
    python tracker.py <name> read C1-L1 2026-12-27     ... or on a given date
    python tracker.py <name> learned A1 "explain it back, known answer"
                                                       mark a module as learned, with the two checks you passed

Built    is read from the repo: lesson pages under classes/, each module's lab and artifact.
Read     and Learned are yours. A refresh keeps what you entered. To undo an entry, edit its cell
         in the file back to "not yet".
The module list comes from README.md, which is the master plan. Needs Python 3.8 or later, no packages.
"""
import datetime
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
EMPTY = "not yet"
NOTES = "## Notes"


def plan():
    """Modules and capstones as README.md lists them."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    items = [dict(id=m[1], name=m[2], hours=int(m[3]), folder=m[4].rstrip("/"))
             for m in re.finditer(r"^\*\*([ABC]\d+) (.+?)\*\* · (\d+) h · `(classes/[^`]+)`", text, re.M)]
    items += [dict(id=m[1], name=m[2], hours=int(m[3]), folder=m[4].rstrip("/"))
              for m in re.finditer(r"^\| \*\*(CP\d+)\*\* (.+?) \|.*\| (\d+) \| `(capstones/[^`]+)` \|\s*$", text, re.M)]
    if not items:
        sys.exit("No modules found in README.md. Run this from the repo root.")
    return items


def lessons():
    """Lesson pages found under classes/, read from their path: meta tags."""
    found = []
    for f in sorted(ROOT.glob("classes/*/*/lessons/*.html")):
        page = f.read_text(encoding="utf-8")
        meta = dict(re.findall(r'<meta name="path:(\w+)" content="([^"]*)"', page))
        if "lesson" not in meta:
            continue
        found.append(dict(id=meta["lesson"], module=meta.get("module", ""), day=int(meta.get("day") or 0), title=html.unescape(meta.get("title", "")),
                          cards=len(re.findall(r'<article class="card', page)), path=f.relative_to(ROOT).as_posix()))
    return sorted(found, key=lambda l: (l["day"], l["id"]))


def previous(path):
    """What the learner entered in an existing tracker: read dates, learned dates, checks and notes."""
    read, learned, checks, notes = {}, {}, {}, ""
    if not path.exists():
        return read, learned, checks, notes
    text = path.read_text(encoding="utf-8")
    if NOTES in text:
        notes = text.split(NOTES, 1)[1].strip("\n")
    for line in text.split(NOTES, 1)[0].splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        m = re.search(r"\b([ABC]\d+-L\d+)\b", cells[1])
        if m and re.fullmatch(r"\d+", cells[0]):
            read[m[1]] = cells[-1]
            continue
        m = re.match(r"(?:\*\*)?([ABC]\d+|CP\d+)\b", cells[0])
        if m and len(cells) >= 8:
            learned[m[1]], checks[m[1]] = cells[-2], cells[-1]
    return read, learned, checks, notes


def filled(cell):
    return bool(cell) and cell.lower() not in (EMPTY, "no", "-")


def bar(done, total, width=20):
    k = round(width * done / total) if total else 0
    if done and not k:
        k = 1
    return "█" * k + "░" * (width - k)


def render(name, read, learned, checks, notes):
    items, ls = plan(), lessons()
    by_module = {}
    for l in ls:
        by_module.setdefault(l["module"], []).append(l)
    mods = [i for i in items if not i["id"].startswith("CP")]
    caps = [i for i in items if i["id"].startswith("CP")]
    hours = sum(i["hours"] for i in items)
    read_ls = [l for l in ls if filled(read.get(l["id"], ""))]
    learned_items = [i for i in items if filled(learned.get(i["id"], ""))]
    with_lessons = [m for m in mods if m["id"] in by_module]
    today = datetime.date.today().isoformat()
    up = "../../"

    out = [f"# Tracker · {name}", "",
           f"Refreshed {today} with `python tracker.py {name}`.", "",
           "| Column | Where it comes from |", "| --- | --- |",
           "| **Built** | Read from the repo. A refresh updates it |",
           f"| **Read** | Yours. `python tracker.py {name} read C1-L1` after you finish a lesson |",
           f"| **Learned** | Yours. Two checks passed and your own say-so, then `python tracker.py {name} learned A1 \"the two checks\"` |", "",
           "## Where things stand", "",
           "```",
           f"Built    {bar(len(with_lessons), len(mods))}  {len(with_lessons)} of {len(mods)} modules have lessons",
           f"Read     {bar(len(read_ls), len(ls))}  {len(read_ls)} of {len(ls)} lessons built",
           f"Learned  {bar(sum(i['hours'] for i in learned_items), hours)}  {sum(i['hours'] for i in learned_items)} of {hours} hours",
           "```", "",
           "| | Built | Read | Learned |", "| --- | --- | --- | --- |",
           f"| Lessons | {len(ls)} | {len(read_ls)} | |",
           f"| Cards | {sum(l['cards'] for l in ls)} | {sum(l['cards'] for l in read_ls)} | |",
           f"| Labs | {sum((ROOT / m['folder'] / 'lab' / 'spec.md').exists() for m in mods)} of {len(mods)} | | |",
           f"| Artifacts | {sum((ROOT / m['folder'] / 'artifact' / 'index.html').exists() for m in mods)} of {len(mods)} | | |",
           f"| Modules | {len(with_lessons)} with lessons | | {sum(1 for i in learned_items if not i['id'].startswith('CP'))} of {len(mods)} |",
           f"| Capstones | {sum((ROOT / c['folder']).exists() for c in caps)} of {len(caps)} | | {sum(1 for i in learned_items if i['id'].startswith('CP'))} of {len(caps)} |", "",
           "## Lessons, in reading order", "",
           "| Day | Lesson | Title | Cards built | Read on |", "| --- | --- | --- | --- | --- |"]
    for l in ls:
        page = l["path"][:-5] + ".md" if (ROOT / (l["path"][:-5] + ".md")).exists() else l["path"]
        out.append(f"| {l['day']} | {l['id']} | [{l['title']}]({up}{page}) | {l['cards']} | {read.get(l['id']) or EMPTY} |")
    if not ls:
        out.append("| | | No lesson is built yet | | |")

    out += ["", "## Modules", "",
            "Lessons, Lab and Artifact say what is built. Read counts the lessons you have read out of those built."]
    groups = [("Class A · Statistics and time series", "A"), ("Class B · Markets, strategy, portfolio and risk", "B"), ("Class C · AI engineering", "C"), ("Capstones", "CP")]
    for title, key in groups:
        out += ["", f"### {title}", "", "| Module | Hours | Lessons | Lab | Artifact | Read | Learned on | Checks passed |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for i in items:
            if not (i["id"].startswith(key) and (key == "CP" or not i["id"].startswith("CP"))):
                continue
            mls = by_module.get(i["id"], [])
            folder = ROOT / i["folder"]
            if key == "CP":
                built, lab, art, rd = ("yes" if folder.exists() else "no"), "", "", ""
            else:
                built = str(len(mls))
                lab = "yes" if (folder / "lab" / "spec.md").exists() else "no"
                art = "yes" if (folder / "artifact" / "index.html").exists() else "no"
                rd = f"{sum(1 for l in mls if filled(read.get(l['id'], '')))} of {len(mls)}" if mls else ""
            out.append(f"| {i['id']} {i['name']} | {i['hours']} | {built} | {lab} | {art} | {rd} | {learned.get(i['id']) or EMPTY} | {checks.get(i['id']) or ''} |")
    out += ["", NOTES, "", notes or "Anything written under this heading is kept on refresh. Use it for re-entry notes: the module, where you stopped, the prediction still open, the next step.", ""]
    return "\n".join(out)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    name = argv[1]
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        sys.exit("Use a simple name: letters, digits, dash or underscore.")
    path = ROOT / "learners" / name / "tracker.md"
    read, learned, checks, notes = previous(path)
    if len(argv) > 2:
        cmd, args = argv[2], argv[3:]
        is_date = lambda s: bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s))
        when = args.pop() if args and is_date(args[-1]) else datetime.date.today().isoformat()
        if cmd == "read" and len(args) == 1:
            ids = {l["id"] for l in lessons()}
            if args[0] not in ids:
                sys.exit(f"No built lesson has the id {args[0]}. Built: {', '.join(sorted(ids)) or 'none'}.")
            read[args[0]] = when
        elif cmd == "learned" and len(args) == 2:
            ids = {i["id"] for i in plan()}
            if args[0] not in ids:
                sys.exit(f"README.md has no module with the id {args[0]}.")
            learned[args[0]], checks[args[0]] = when, args[1].replace("|", "/")
        else:
            sys.exit(__doc__)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(name, read, learned, checks, notes), encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv)
