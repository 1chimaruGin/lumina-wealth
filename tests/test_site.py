"""The website build: every page is there, every link works, nothing private
gets out, and an empty day never shows an empty section."""

import re
from html import unescape

import pytest

from lumina.public import _PRIVATE, airy, public_text
from lumina.site import build_site, collect_data
from lumina.tools import TOOLS


@pytest.fixture(scope="module")
def site(cfg, tmp_path_factory):
    out = tmp_path_factory.mktemp("site")
    build_site(cfg, out)
    return out


def _pages(site):
    return sorted(site.rglob("*.html"))


def _text(html):
    html = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S)
    return unescape(re.sub(r"<[^>]+>", " ", html))


def test_every_internal_link_leads_somewhere(site):
    broken = set()
    for page in _pages(site):
        html = page.read_text(encoding="utf-8")
        for href in re.findall(r'(?:href|src)="([^"]+)"', html):
            if re.match(r"https?:|mailto:|#", href):
                continue
            path, _, anchor = href.partition("#")
            target = (page.parent / path.split("?")[0]).resolve()
            if not target.exists():
                broken.add((page.name, href))
            elif anchor and f'id="{anchor}"' not in target.read_text(encoding="utf-8"):
                broken.add((page.name, href))
    assert not broken, sorted(broken)[:10]


def test_every_brief_has_a_page(site, cfg):
    for brief in cfg.daily_dir.glob("20*.md"):
        assert (site / "day" / f"{brief.stem}.html").exists()


def test_nothing_about_the_owner_reaches_a_page(site):
    """Lessons written before December quote the owner's savings, hours and
    habits. Links and book titles are other people's words, so only our own
    prose is checked."""
    for page in _pages(site):
        for para in re.findall(r"<(?:p|aside|h1|h2|b|span)[^>]*>(.*?)</(?:p|aside|h1|h2|b|span)>",
                               page.read_text(encoding="utf-8"), re.S):
            text = _text(para)
            assert not re.search(r"scattered[_ -]focus|present_bias|you have zero (?:capital|yen|spare)|zero spare capital|"
                                 r"hiring\?|full-time engineering role", text, re.I), (page.name, text[:160])


def test_no_page_shows_the_machinery(site):
    for page in _pages(site):
        text = _text(page.read_text(encoding="utf-8"))
        assert not re.search(r"offline mode|no note was written|not been written yet|syllabus\.yaml|"
                             r"stop_sequence|Undefined", text, re.I), page.name


def test_every_page_has_one_title_and_one_h1(site):
    for page in _pages(site):
        html = page.read_text(encoding="utf-8")
        assert html.count("<title>") == 1 and len(re.findall(r"<h1\b", html)) == 1, page.name
        assert 'lang="en"' in html


def test_ids_are_unique_on_a_page(site):
    for page in _pages(site):
        ids = re.findall(r'\sid="([^"]+)"', page.read_text(encoding="utf-8"))
        assert len(ids) == len(set(ids)), page.name


def test_site_builds_from_an_empty_repo(tmp_cfg):
    for sub in ("lessons", "notes"):
        for f in (tmp_cfg.root / "curriculum" / sub).glob("*.md"):
            f.unlink()
    index = build_site(tmp_cfg, tmp_cfg.root / "site")
    assert "No lessons yet" in index.read_text(encoding="utf-8")


def test_old_pages_do_not_linger(tmp_cfg):
    out = tmp_cfg.root / "site"
    (out / "lesson").mkdir(parents=True)
    (out / "lesson" / "gone.html").write_text("old")
    build_site(tmp_cfg, out)
    assert not (out / "lesson" / "gone.html").exists()


def test_subjects_cover_the_whole_syllabus(cfg):
    data = collect_data(cfg)
    assert len(data["tracks"]) == 9
    for t in data["tracks"]:
        assert len(t["written"]) + len(t["waiting"]) == t["total"] == len(t["cells"])


def test_every_tool_has_its_sums_and_a_subject(cfg):
    js = (cfg.template_dir / "site" / "static" / "tools.js").read_text(encoding="utf-8")
    subjects = {t["key"] for t in collect_data(cfg)["tracks"]}
    assert len(TOOLS) >= 8
    for tool in TOOLS:
        assert re.search(rf"^    {tool['key']}: function \(v\)", js, re.M), tool["key"]
        assert tool["tracks"] and set(tool["tracks"]) <= subjects
        body = js.split(f"    {tool['key']}: function (v)", 1)[1].split("\n    }", 1)[0]
        for c in tool["controls"]:
            assert f"{c['id']}:" in body, f"{tool['key']} never shows {c['id']}"
    assert {k for t in TOOLS for k in t["tracks"]} == subjects, "a subject has no tool"


def test_private_sentences_go_and_the_rest_stays():
    text = "Fees compound. You have zero capital, so wait.\n\nWith 8 hours a week, pick one.\n\nBonds pay interest."
    assert public_text(text) == "Fees compound.\n\nBonds pay interest."
    assert not _PRIVATE.search("A fund charges a fee every year.")
    assert public_text("A salaried engineer in Tokyo pays this tax.") == "A salaried worker pays this tax."


def test_long_paragraphs_are_broken_between_sentences():
    para = " ".join(f"Sentence number {i} has exactly these eight words." for i in range(12))
    parts = airy(para).split("\n\n")
    assert len(parts) > 1 and " ".join(parts) == para
    assert all(p.endswith(".") for p in parts)
    assert airy("- a list\n- stays") == "- a list\n- stays"
