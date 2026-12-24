"""What must happen on a day when the writer does not answer.

From 2 November every model call failed. Topics were used up, book notes came
out blank and the page said so in seven places. These pin the fixes.
"""

from datetime import date

import pytest

from lumina import run as run_module
from lumina.books import BookNote, BookState, load_study, reread_note, save_note
from lumina.claude_cli import failure_reason
from lumina.curriculum import CurriculumState, load_lesson, load_syllabus, review_lessons
from lumina.issue import clean_excerpt, parse_issue
from lumina.score import HeuristicScorer


@pytest.fixture
def quiet_run(tmp_cfg, monkeypatch):
    monkeypatch.setattr(run_module, "collect_all", lambda *a, **k: [])
    lessons = {p.stem[:6] for p in (tmp_cfg.root / "curriculum" / "lessons").glob("*.md")}
    state = CurriculumState.load(tmp_cfg.data_dir)
    for i, tid in enumerate(sorted(lessons)):
        state.taught[tid] = f"2026-10-{i % 28 + 1:02d}"
    state.save()
    return tmp_cfg


def test_a_failed_writer_does_not_use_up_topics(quiet_run):
    before = dict(CurriculumState.load(quiet_run.data_dir).taught)
    run_module.run_daily(quiet_run, date(2026, 12, 24), use_llm=False)
    after = CurriculumState.load(quiet_run.data_dir)
    assert after.taught == before
    assert len(after.reviewed) == 3


def test_a_failed_writer_still_gives_a_full_day(quiet_run):
    result = run_module.run_daily(quiet_run, date(2026, 12, 24), use_llm=False)
    issue = parse_issue(result.path)
    assert len(issue["lessons"]) == 3
    assert all(l["review"] and l["body"] and l["key_idea"] for l in issue["lessons"])
    assert issue["book"] and issue["book"]["argument"]
    assert "offline" not in result.text.lower().split("**run notes.**")[0]


def test_the_next_day_shows_other_lessons(quiet_run):
    a = run_module.run_daily(quiet_run, date(2026, 12, 24), use_llm=False)
    b = run_module.run_daily(quiet_run, date(2026, 12, 25), use_llm=False)
    ids = lambda r: {l["id"] for l in parse_issue(r.path)["lessons"]}
    assert not ids(a) & ids(b)
    assert parse_issue(a.path)["book"]["id"] != parse_issue(b.path)["book"]["id"]


def test_reviews_cover_different_subjects_first(cfg):
    syllabus = load_syllabus(cfg.root / "curriculum/syllabus.yaml")
    state = CurriculumState.load(cfg.data_dir)
    picked = review_lessons(cfg.root, syllabus, state, date(2027, 1, 1), 3)
    assert len({l.topic.track for l in picked}) == 3


def test_every_topic_marked_taught_has_a_lesson(cfg):
    syllabus = load_syllabus(cfg.root / "curriculum/syllabus.yaml")
    for tid in CurriculumState.load(cfg.data_dir).taught:
        assert load_lesson(cfg.root, syllabus.topic(tid)), f"{tid} is marked taught but not on file"


def test_a_reread_goes_to_the_back_of_the_queue(tmp_cfg, tmp_path):
    state = BookState(path=tmp_path / "b.json", read={})
    items = load_study(tmp_cfg.root)
    first = reread_note(tmp_cfg.root, items, state, date(2026, 12, 1))
    state.mark(first.book.id, date(2026, 12, 1))
    second = reread_note(tmp_cfg.root, items, state, date(2026, 12, 2))
    assert first.book.id != second.book.id


def test_the_cli_error_says_why():
    out = '{"duration_api_ms":0,"stop_reason":"stop_sequence","is_error":true,"result":"OAuth token has expired"}'
    assert failure_reason(out, "") == "OAuth token has expired"
    assert failure_reason("", "boom\nlast line") == "last line"
    assert failure_reason("", "") == "no output"


def test_offline_news_drops_questions_and_gossip(cfg):
    from tests.test_pipeline import _item

    items = [_item("Should I retire at 50?"),
             _item("PwC boss downs whiskey on stage"),
             _item("Bank of Japan raises interest rates to 1.25%")]
    picks, ignored = HeuristicScorer(cfg).triage_news(items)
    assert [i.title for i, _ in picks] == ["Bank of Japan raises interest rates to 1.25%"]
    assert ignored == ""


def test_excerpts_lose_the_wordpress_tail():
    assert clean_excerpt("My favourite books from the year. The post Books appeared first on Blog. ...") \
        == "My favourite books from the year."
    assert clean_excerpt("Too short") == ""
