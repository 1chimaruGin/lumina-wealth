"""Read a brief back as data.

`daily/*.md` is the record of what was published. The site needs its parts
(lessons, book, news, reading, principle), not one long block of HTML, so that
an empty part can be left out and each part can get its own layout.

Everything here is tolerant on purpose: ninety-odd briefs were written by
several versions of the template. A part that cannot be read, or that only holds
a "nothing was written" message, comes back empty.
"""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from .streams import split_frontmatter

_SECTION = re.compile(r"^## (?:\d+ · )?(.+?)\s*$", re.M)
_LINK = re.compile(r"\[(?P<title>.+?)\]\((?P<url>[^)\s]+)\)")
_SUB = re.compile(r"<sub>(.*?)</sub>", re.S)

# What the offline writer leaves behind. None of it is worth a reader's time.
_PLACEHOLDER = re.compile(
    r"has not been written yet|no note was written|No note yet|offline mode|"
    r"were not triaged|syllabus has no untaught", re.I)
_EXCERPT = re.compile(r"The feed's own excerpt:\*?\s*“(.+?)”?\s*$", re.S)


def _sections(body: str) -> dict[str, str]:
    marks = list(_SECTION.finditer(body))
    out: dict[str, str] = {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        out[m.group(1).strip().lower()] = body[m.end():end].strip()
    return out


def _pick(sections: dict[str, str], *names: str) -> str:
    for n in names:
        if n in sections:
            return sections[n]
    return ""


def _labelled(text: str, label: str) -> str:
    """The text after a bold label, up to the next blank line."""
    m = re.search(r"\*\*" + re.escape(label) + r"\*\*\s*(.+?)(?=\n\s*\n|\n### |\Z)", text, re.S)
    return " ".join(m.group(1).split()) if m else ""


def _before_labels(text: str) -> str:
    """The prose that comes before the first quoted or bold-labelled block."""
    return re.split(r"\n\s*(?:> \*\*|\*\*(?:Key idea|Hard truth|The catch|Verdict|Caveat|"
                    r"What it changes for you|Why it matters to you|Check it yourself|Ask yourself|Also worth))", text, maxsplit=1)[0].strip()


def _list(raw) -> list[str]:
    if isinstance(raw, list):
        return [str(x) for x in raw]
    return [s.strip() for s in str(raw or "").strip("[]").split(",") if s.strip()]


def _lessons(text: str, ids: list[str], reviewed: set[str]) -> list[dict]:
    out = []
    chunks = re.split(r"^### (?:\d+\. )?", text, flags=re.M)[1:]
    for i, chunk in enumerate(chunks):
        title, _, rest = chunk.partition("\n")
        if _PLACEHOLDER.search(rest) or i >= len(ids):
            continue
        rest = _SUB.sub("", rest, count=1).strip()
        body = _before_labels(rest)
        if not body:
            continue
        out.append({
            "id": ids[i], "title": title.strip(), "body": body,
            "key_idea": _labelled(rest, "Key idea."),
            "hard_truth": _labelled(rest, "Hard truth."),
            "relevance": _labelled(rest, "What it changes for you.") or _labelled(rest, "Why it matters to you."),
            # "Ask yourself" was dropped in September: it quoted the reader's habits.
            "check": _labelled(rest, "Check it yourself:"),
            "review": ids[i] in reviewed,
        })
    return out


def _book(text: str, book_id: str) -> dict | None:
    if not text or _PLACEHOLDER.search(text) or "### " not in text:
        return None
    title, _, rest = text.split("### ", 1)[1].partition("\n")
    rest = _SUB.sub("", rest, count=1).strip()
    argument = _before_labels(rest)
    if not argument:
        return None
    return {"id": book_id, "title": title.strip(), "argument": argument,
            "one_idea": _labelled(rest, "The one idea."),
            "verdict": _labelled(rest, "Verdict."), "caveat": _labelled(rest, "Caveat.")}


def _news(text: str) -> tuple[list[dict], str]:
    picks = []
    for m in re.finditer(r"^- \*\*(\[.+?\]\([^)\s]+\))\*\*\s*(?:<sub>(.*?)</sub>)?[ \t]*\n?(.*?)(?=^- \*\*|^<sub>|\Z)",
                         text, re.S | re.M):
        link = _LINK.match(m.group(1))
        if link:
            picks.append({"title": link["title"], "url": link["url"],
                          "source": (m.group(2) or "").strip(), "why": " ".join(m.group(3).split())})
    ignored = re.search(r"\*\*Ignored:\*\*\s*(.+?)</sub>", text, re.S)
    note = " ".join(ignored.group(1).split()) if ignored else ""
    return picks, "" if _PLACEHOLDER.search(note) else note


def _reading(text: str) -> tuple[dict | None, list[dict]]:
    main_text, _, more_text = text.partition("**Also worth a few minutes**")
    more = []
    for line in more_text.splitlines():
        link = _LINK.search(line)
        if line.startswith("- ") and link:
            sub = _SUB.search(line)
            source, _, length = (sub.group(1) if sub else "").partition(" · ")
            more.append({"title": link["title"], "url": link["url"],
                         "source": source.strip(), "length": length.strip()})
    head = re.search(r"^### (.+)$", main_text, re.M)
    link = _LINK.match(head.group(1)) if head else None
    if not link:
        return None, more
    rest = main_text[head.end():]
    sub = _SUB.search(rest)
    parts = [p.strip() for p in (sub.group(1) if sub else "").split(" · ")]
    rest = _SUB.sub("", rest, count=1).strip()
    summary = _before_labels(rest)
    excerpt = ""
    if _PLACEHOLDER.search(summary):
        m = _EXCERPT.search(summary)
        excerpt, summary = (clean_excerpt(m.group(1)) if m else ""), ""
    elif summary.startswith("From the feed:"):
        excerpt, summary = clean_excerpt(summary.split(":", 1)[1]), ""
    key = _labelled(rest, "Key idea.")
    return {"title": link["title"], "url": link["url"], "source": parts[0] if parts else "",
            "length": next((p for p in parts[1:] if re.search(r"listen|read \d|min", p)), ""),
            "summary": summary, "excerpt": excerpt,
            "key_idea": key if summary else "",
            "catch": _labelled(rest, "The catch.")}, more


def clean_excerpt(text: str) -> str:
    """Drop WordPress's "The post X appeared first on Y" and the cut-off tail."""
    text = re.sub(r"The post .+? (?:appeared|first appeared).*$", "", text, flags=re.S)
    text = re.sub(r"\s*(?:\.\.\.|…|\[…\])\s*”?\s*$", "", " ".join(text.split())).strip(" “”")
    return text if len(text.split()) >= 4 else ""


def _principle(text: str) -> dict | None:
    m = re.search(r"^### (P\d+) · (.+)$", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    sub = _SUB.search(rest)
    rest = _SUB.sub("", rest, count=1)
    return {"id": m.group(1), "title": m.group(2).strip(),
            "source": (sub.group(1).split(" · ")[0].strip() if sub else ""),
            "body": " ".join(rest.split("**Prompt:**")[0].split()),
            "prompt": _labelled(rest, "Prompt:")}


def parse_issue(path: Path) -> dict:
    meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
    meta = meta or {}
    s = _sections(body)
    day = date.fromisoformat(path.stem)
    ids = _list(meta.get("lesson_ids"))
    news, ignored = _news(_pick(s, "news"))
    reading, more = _reading(_pick(s, "today's reading", "mind"))
    book_text = next((v for k, v in s.items()
                      if k in {"book", "film", "anime", "manga", "series", "documentary"}), "")
    return {
        "date": str(day), "day": day, "week": str(meta.get("week", "")),
        "lessons": _lessons(_pick(s, "money school"), ids, set(_list(meta.get("review_ids")))),
        "book": _book(book_text, str(meta.get("book", ""))),
        "news": news, "ignored": ignored, "reading": reading, "more": more,
        "principle": _principle(_pick(s, "principle")),
        "sources_ok": int(meta.get("sources_ok") or 0),
        "sources_failed": int(meta.get("sources_failed") or 0),
    }
