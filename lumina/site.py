"""Build the website into site/: plain HTML pages, no framework.

Every lesson, day and week is its own page with its own address, so a page is
short, can be linked to, and works without JavaScript. Scripts add the line
art, the interactive tools, search and the theme switch.

All links are relative, so the folder also works opened straight from disk.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import date, timedelta
from pathlib import Path

from jinja2 import Environment
from markupsafe import Markup

from .books import BookState, load_note, load_study
from .config import Config
from .curriculum import CurriculumState, load_lesson, load_syllabus
from .issue import parse_issue
from .markdown import render as render_md
from .public import airy, minutes, public_text
from .score import headline_is_noise
from .streams import load_stream, split_frontmatter
from .tools import TOOLS, tool_for
from .util import log, now, read_jsonl, today, write_text

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
# Adverts for jobs are not project ideas, and a public page should not suggest
# its owner is looking for one.
_JOB_AD = re.compile(r"who is hiring|who wants to be hired|full-time|job boards?|unemployed|interview", re.I)


def pretty(d: date | str, weekday: bool = True, year: bool = True) -> str:
    d = date.fromisoformat(d) if isinstance(d, str) else d
    text = f"{d.day} {MONTHS[d.month - 1]}"
    return (f"{d:%A} " if weekday else "") + text + (f" {d.year}" if year else "")


def _html(md: str) -> Markup:
    return Markup(render_md(airy(public_text(md))))


def _lesson_view(tid: str, title: str, track: str, body: str, key: str, hard: str, check: str) -> dict:
    body = public_text(body)
    return {
        "id": tid, "title": title, "track": track,
        "html": Markup(render_md(airy(body))),
        "key_idea": public_text(key), "hard_truth": public_text(hard), "check": public_text(check),
        "minutes": minutes(body), "words": body,
    }


def _digest_ideas(cfg: Config, week: str) -> list[dict]:
    path = cfg.digest_dir / f"{week}.md"
    if not path.exists():
        return []
    _, body = split_frontmatter(path.read_text(encoding="utf-8"))
    rows = re.findall(r"^\| \d+ \| \[(.+?)\]\((\S+?)\) \| `(.+?)` \| \*\*([\d.]+)\*\*/10 \| (\S+) \|$", body, re.M)
    return [{"title": t, "url": u, "score": s, "found": d} for t, u, _, s, d in rows if not _JOB_AD.search(t)]


def collect_data(cfg: Config) -> dict:
    d = today()
    syllabus = load_syllabus(cfg.root / cfg.get("curriculum.syllabus", "curriculum/syllabus.yaml"))
    cstate = CurriculumState.load(cfg.data_dir)

    # --- subjects and lessons ---
    lessons: dict[str, dict] = {}
    tracks = []
    for key, track in syllabus.tracks.items():
        written, waiting = [], []
        for topic in track.topics:
            lesson = load_lesson(cfg.root, topic)
            if not lesson or lesson.is_placeholder:
                waiting.append({"id": topic.id, "title": topic.title, "n": topic.position + 1})
                continue
            view = _lesson_view(topic.id, topic.title, key, lesson.body, lesson.key_idea,
                                lesson.hard_truth, lesson.check)
            view.update(n=topic.position + 1, first=cstate.taught.get(topic.id, ""))
            written.append(view)
            lessons[topic.id] = view
        for i, view in enumerate(written):
            view["prev"] = written[i - 1] if i else None
            view["next"] = written[i + 1] if i + 1 < len(written) else None
        tracks.append({"key": key, "name": track.name, "question": track.question,
                       "total": len(track.topics), "written": written, "waiting": waiting,
                       "cells": [t.id if t.id in lessons else "" for t in track.topics]})

    # --- books and films ---
    study = {b.id: b for b in load_study(cfg.root)}
    bstate = BookState.load(cfg.data_dir)
    books = []
    for b in study.values():
        note = load_note(cfg.root, b)
        if not note or note.is_placeholder:
            continue
        books.append({"id": b.id, "title": b.title, "author": b.author, "year": b.year or "",
                      "track": b.track if b.track in syllabus.tracks else "history",
                      "kind": b.kind_label, "screen": b.is_screen,
                      "argument": _html(note.argument), "one_idea": public_text(note.one_idea),
                      "verdict": public_text(note.verdict), "caveat": public_text(note.caveat),
                      "first": bstate.read.get(b.id, "")})
    books.sort(key=lambda b: (b["first"], b["id"]), reverse=True)
    by_book = {b["id"]: b for b in books}

    # --- one entry per day ---
    issues = []
    for path in sorted(cfg.daily_dir.glob("*.md")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem):
            continue
        issue = parse_issue(path)
        shown = []
        for item in issue["lessons"]:
            view = lessons.get(item["id"])
            if view:
                shown.append({**view, "review": item["review"]})
        issue["lessons"] = shown
        issue["book"] = by_book.get(issue["book"]["id"]) if issue["book"] else None
        # A headline nobody explained has to earn its place by itself.
        issue["news"] = [n for n in issue["news"] if n["why"] or not headline_is_noise(n["title"])]
        r = issue["reading"]
        if r:
            r["summary"] = _html(r["summary"]) if r["summary"] else ""
            r["key_idea"], r["catch"] = public_text(r["key_idea"]), public_text(r["catch"])
        if issue["principle"]:
            issue["principle"]["body"] = _html(issue["principle"]["body"])
        track = shown[0]["track"] if shown else ""
        issue.update(number=len(issues) + 1, track=track, tool=tool_for(track, issue["day"]),
                     pretty=pretty(issue["day"]), short=pretty(issue["day"], weekday=False, year=False),
                     fresh=any(not l["review"] for l in shown))
        issues.append(issue)
    for i, issue in enumerate(issues):
        issue["older"] = issues[i - 1] if i else None
        issue["newer"] = issues[i + 1] if i + 1 < len(issues) else None
    issues.reverse()

    # --- weeks, built from their days ---
    weeks = []
    for issue in issues:
        if not weeks or weeks[-1]["id"] != issue["week"]:
            weeks.append({"id": issue["week"], "issues": []})
        weeks[-1]["issues"].insert(0, issue)
    for i, w in enumerate(weeks):
        first, last = w["issues"][0]["day"], w["issues"][-1]["day"]
        reads = [x["reading"] for x in w["issues"] if x["reading"] and x["reading"]["key_idea"]]
        w.update(
            label=(f"{first.day} to {pretty(last, weekday=False)}" if first.month == last.month
                   else f"{pretty(first, weekday=False, year=False)} to {pretty(last, weekday=False)}"),
            number=int(w["id"][-2:]) if w["id"] else 0,
            lessons=[(x, l) for x in w["issues"] for l in x["lessons"] if not l["review"]],
            best=max(reads, key=lambda r: len(r["key_idea"])) if reads else None,
            principles=[x["principle"] for x in w["issues"] if x["principle"]],
            ideas=_digest_ideas(cfg, w["id"]),
            newer=weeks[i - 1] if i else None, older=weeks[i + 1] if i + 1 < len(weeks) else None)

    # --- the calendar: whole months, with blanks before the first ---
    months: list[dict] = []
    by_day = {x["day"]: x for x in issues}
    if issues:
        cursor = issues[0]["day"].replace(day=1)
        while cursor >= issues[-1]["day"].replace(day=1):
            after = (cursor.replace(day=28) + timedelta(days=4)).replace(day=1)
            days = [cursor + timedelta(days=n) for n in range((after - cursor).days)]
            months.append({"name": f"{MONTHS[cursor.month - 1]} {cursor.year}", "blanks": cursor.weekday(),
                           "days": [{"n": x.day, "issue": by_day.get(x)} for x in days]})
            cursor = (cursor - timedelta(days=1)).replace(day=1)

    # --- everything worth reading that ever came up, once each ---
    reading, seen = [], set()
    for issue in issues:
        for r, main in [(issue["reading"], True)] + [(m, False) for m in issue["more"]]:
            if r and r["url"] not in seen:
                seen.add(r["url"])
                reading.append({"title": r["title"], "url": r["url"], "source": r["source"],
                                "length": r.get("length", ""), "date": issue["date"], "short": issue["short"],
                                "idea": r.get("key_idea", "") if main else ""})

    # --- how the machinery is doing ---
    runs = [r for r in read_jsonl(cfg.data_dir / "runs.jsonl")]
    last_run = runs[-1] if runs else {}
    fresh_days = [x["date"] for x in issues if x["fresh"]]
    failed = set(last_run.get("failed") or [])
    stream = load_stream(cfg.active_stream_file)

    return {
        "title": cfg.get("site.title", "Lumina Wealth"), "tagline": cfg.get("site.tagline", ""),
        "url": str(cfg.get("site.url", "")).rstrip("/") + "/", "repo": cfg.get("site.repo", ""),
        "sister": cfg.get("site.sister") or {},
        "today": d, "built": now(), "built_text": f"{pretty(now().date())}, {now():%H:%M} Japan time",
        "tracks": tracks, "track": {t["key"]: t for t in tracks}, "lessons": lessons, "books": books,
        "issues": issues, "weeks": weeks, "months": months, "reading": reading,
        "tools": TOOLS, "total": sum(t["total"] for t in tracks),
        "status": {
            "writer_ok": bool(fresh_days) and (d - date.fromisoformat(fresh_days[0])).days <= 2,
            "last_new": pretty(fresh_days[0], weekday=False) if fresh_days else "",
            "last_run": pretty(last_run["at"]) if last_run.get("at") else "",
            "sources": [{"name": s.name, "ok": s.id not in failed,
                         "kind": {"news": "news", "mind": "reading"}.get(s.section, "projects")}
                        for s in cfg.enabled_sources()],
            "off": [s.name for s in cfg.disabled_sources()],
        },
        # Progress only. Revenue and the goal are the owner's business.
        "project": {"name": stream.name, "day": stream.day_number(d) or 0, "cycle": stream.cycle_days}
        if stream.active else None,
    }


def _search_index(data: dict) -> list[list[str]]:
    """[kind, title, text, page, subject] rows for the search box."""
    rows = [["Lesson", l["title"], l["key_idea"] or l["words"][:140], f"lesson/{l['id']}.html", l["track"]]
            for l in data["lessons"].values()]
    rows += [["Tool", t["title"], t["ask"], f"try/{t['key']}.html", t["tracks"][0]] for t in data["tools"]]
    rows += [[b["kind"], b["title"], b["one_idea"] or b["author"], f"books.html#{b['id']}", b["track"]]
             for b in data["books"]]
    rows += [["Reading", r["title"], r["source"], r["url"], ""] for r in data["reading"]]
    return rows


def build_site(cfg: Config, out: Path | None = None) -> Path:
    """Write every page. Returns the path of index.html."""
    from .compose import env_for

    out = Path(out) if out else cfg.root / "site"
    data = collect_data(cfg)
    env: Environment = env_for(cfg)
    env.autoescape = True
    env.filters["pretty"] = pretty

    if out.exists():
        # Pages for days or lessons that no longer exist must not linger.
        for sub in ("lesson", "day", "week", "try", "static"):
            shutil.rmtree(out / sub, ignore_errors=True)
    static = cfg.template_dir / "site" / "static"
    (out / "static").mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    for f in sorted(static.iterdir()):
        shutil.copy(f, out / "static" / f.name)
        digest.update(f.read_bytes())
    index_js = "window.LUMINA_INDEX=" + json.dumps(_search_index(data), ensure_ascii=False,
                                                   separators=(",", ":")).replace("</", "<\\/") + ";"
    digest.update(index_js.encode())
    write_text(out / "static" / "search-index.js", index_js)
    version = digest.hexdigest()[:10]

    count = 0

    def page(template: str, path: str, **ctx) -> None:
        nonlocal count
        root = "../" * path.count("/")
        html = env.get_template(f"site/{template}").render(
            data=data, root=root, path=path, version=version, **ctx)
        write_text(out / path, html)
        count += 1

    page("today.html.j2", "index.html", issue=data["issues"][0] if data["issues"] else None, nav="today")
    page("lessons.html.j2", "lessons.html", nav="lessons")
    page("try.html.j2", "try.html", nav="try")
    page("books.html.j2", "books.html", nav="books")
    page("archive.html.j2", "archive.html", nav="archive")
    page("about.html.j2", "about.html", nav="about")
    page("404.html.j2", "404.html", nav="")
    for lesson in data["lessons"].values():
        page("lesson.html.j2", f"lesson/{lesson['id']}.html", lesson=lesson, nav="lessons",
             tool=tool_for(lesson["track"], date.fromordinal(lesson["n"] + 1)))
    for tool in data["tools"]:
        page("tool.html.j2", f"try/{tool['key']}.html", tool=tool, nav="try",
             related=[l for t in data["tracks"] if t["key"] in tool["tracks"] for l in t["written"][:4 // len(tool["tracks"])]][:4])
    for issue in data["issues"]:
        page("day.html.j2", f"day/{issue['date']}.html", issue=issue, nav="archive")
    for week in data["weeks"]:
        page("week.html.j2", f"week/{week['id']}.html", week=week, nav="archive")
    write_text(out / ".nojekyll", "")

    log.info("built %d pages in %s", count, out)
    return out / "index.html"
