#!/usr/bin/env python3
"""Rebuild lesson and book-note files from the briefs that already show them.

For five weeks the workflows committed `daily/` but not `curriculum/`, so every
lesson written in CI was published once and then thrown away. The text is still
in the briefs. This puts it back in `curriculum/`, and then corrects the
progress files: a topic only counts as taught if its lesson exists.

    python scripts/recover.py            # recover, then fix the progress files
    python scripts/recover.py --dry-run  # say what it would do

Safe to run again. It never overwrites a lesson or a note that is on file.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lumina.books import BookNote, BookState, load_note, load_study, save_note  # noqa: E402
from lumina.config import load_config  # noqa: E402
from lumina.curriculum import (CurriculumState, Lesson, load_lesson, load_syllabus,  # noqa: E402
                               save_lesson)
from lumina.issue import parse_issue  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    cfg = load_config()
    syllabus = load_syllabus(cfg.root / cfg.get("curriculum.syllabus", "curriculum/syllabus.yaml"))
    study = {b.id: b for b in load_study(cfg.root)}
    lessons = notes = 0

    for path in sorted(cfg.daily_dir.glob("*.md")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem):
            continue
        issue = parse_issue(path)
        for item in issue["lessons"]:
            topic = syllabus.topic(item["id"])
            if not topic or load_lesson(cfg.root, topic):
                continue
            lessons += 1
            if not args.dry_run:
                save_lesson(cfg.root, Lesson(
                    topic=topic, body=item["body"], key_idea=item["key_idea"],
                    hard_truth=item["hard_truth"], check=item["check"],
                    relevance=item["relevance"], written_by="claude-code"))
        b = issue["book"]
        if b and b.get("argument") and b["id"] in study and not load_note(cfg.root, study[b["id"]]):
            notes += 1
            if not args.dry_run:
                save_note(cfg.root, BookNote(
                    book=study[b["id"]], argument=b["argument"], one_idea=b["one_idea"],
                    verdict=b["verdict"], caveat=b["caveat"], written_by="claude-code"))

    print(f"{'would recover' if args.dry_run else 'recovered'} {lessons} lessons and {notes} notes")
    if args.dry_run:
        return 0

    cstate = CurriculumState.load(cfg.data_dir)
    on_file = {t.id for t in syllabus.all_topics if load_lesson(cfg.root, t)}
    dropped = [k for k in cstate.taught if k not in on_file]
    for k in dropped:
        del cstate.taught[k]
    cstate.save()

    bstate = BookState.load(cfg.data_dir)
    unread = [k for k in bstate.read if not (k in study and load_note(cfg.root, study[k]))]
    for k in unread:
        del bstate.read[k]
    bstate.save()
    print(f"{len(dropped)} topics and {len(unread)} books were marked done with nothing written; reopened")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
