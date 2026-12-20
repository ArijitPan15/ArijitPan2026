"""Browse SQL prompts and test queries against two small SQLite datasets."""

import argparse
from collections import Counter
from contextlib import closing
from dataclasses import dataclass
import json
from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Exercise:
    key: str
    task: str
    columns: list[str]
    ordered: bool
    sample: list[tuple]
    extended: list[tuple]
    solution: str

    @classmethod
    def read(cls, path):
        header, query = path.read_text(encoding="utf-8").split("\n\n", 1)
        meta = dict(line.removeprefix("-- ").split(": ", 1) for line in header.splitlines())
        key = path.parent.name.split("_")[0] + "/" + path.stem
        if meta["Order"] not in {"required", "any"}:
            raise ValueError(f"{key} has invalid ordering metadata")
        return cls(key, meta["Task"], json.loads(meta["Columns"]),
                   meta["Order"] == "required",
                   list(map(tuple, json.loads(meta["Sample"]))),
                   list(map(tuple, json.loads(meta["Extended"]))), query)


def chapters(number=None):
    paths = sorted(p for p in ROOT.glob("[0-9][0-9]_*") if p.is_dir())
    if number is not None:
        paths = [p for p in paths if p.name.startswith(number.zfill(2) + "_")]
    if not paths:
        raise ValueError("Unknown chapter. Run 'list' for chapter numbers.")
    return paths


def lessons(folder):
    files = sorted(folder.glob("[0-9][0-9].sql"))
    if not files:
        raise ValueError(f"No queries in {folder.name}")
    return [Exercise.read(p) for p in files]


def locate(key):
    chapter, sep, query = key.partition("/")
    if not sep or not query.isdecimal():
        raise ValueError("Use chapter/exercise, for example 01/03")
    folder, = chapters(chapter)
    for lesson in lessons(folder):
        if lesson.key.endswith("/" + query.zfill(2)):
            return folder, lesson
    raise ValueError(f"Unknown exercise {key}")


def fixture(folder, extended):
    data = (folder / "sample.sql").read_text(encoding="utf-8")
    if extended:
        data += "\n" + (folder / "extra.sql").read_text(encoding="utf-8")
    return data


def execute(data, query):
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(data)
        db.execute("PRAGMA query_only = ON")
        allowed = {sqlite3.SQLITE_READ, sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION,
                   sqlite3.SQLITE_RECURSIVE}
        db.set_authorizer(lambda op, *_: sqlite3.SQLITE_OK if op in allowed
                          else sqlite3.SQLITE_DENY)
        steps = iter(range(2000))
        db.set_progress_handler(lambda: next(steps, None) is None, 1000)
        cursor = db.execute(query)
        if not cursor.description:
            raise ValueError("Expected a query that returns rows")
        rows = cursor.fetchmany(1001)
        if len(rows) > 1000:
            raise ValueError("Over 1000 rows. Check your joins.")
        return [c[0] for c in cursor.description], rows


def matches(actual, expected, ordered):
    return actual == expected if ordered else Counter(actual) == Counter(expected)


def verify(folder, lesson, submitted=None):
    query = lesson.solution if submitted is None else submitted
    for label, expected in [("sample", lesson.sample), ("extended", lesson.extended)]:
        columns, rows = execute(fixture(folder, label == "extended"), query)
        if len(columns) != len(lesson.columns):
            raise ValueError(f"{lesson.key} expects columns {lesson.columns}, got {columns}")
        if submitted is None and columns != lesson.columns:
            raise ValueError(f"{lesson.key} solution column names have changed")
        if not matches(rows, expected, lesson.ordered):
            raise ValueError(f"{lesson.key} failed on {label} data\n"
                             f"Expected {expected}\nReceived {rows}")


def check(number=None):
    count = 0
    for folder in chapters(number):
        for lesson in lessons(folder):
            verify(folder, lesson)
            count += 1
    print(f"{count} queries passed on two datasets each ({count * 2} checks).")


def main(args=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for action in ("list", "check"):
        commands.add_parser(action).add_argument("chapter", nargs="?")
    for action in ("show", "solve", "answer"):
        sub = commands.add_parser(action)
        sub.add_argument("exercise", help="chapter/exercise, for example 01/03")
        if action == "solve":
            sub.add_argument("file", help="SQL file, or - for standard input")
    opts = parser.parse_args(args)
    if opts.command == "check":
        check(opts.chapter)
    elif opts.command == "list":
        for folder in chapters(opts.chapter):
            title = fixture(folder, False).splitlines()[0].removeprefix("-- ")
            print(folder.name[:2], title)
            if opts.chapter:
                for lesson in lessons(folder):
                    print(" ", lesson.key, lesson.task)
    else:
        folder, lesson = locate(opts.exercise)
        if opts.command == "show":
            print(fixture(folder, False))
            print(lesson.key, lesson.task)
            print("Return", ", ".join(lesson.columns))
            print("Row order matters." if lesson.ordered else "Any row order is fine.")
            print("Sample result", lesson.sample)
        elif opts.command == "answer":
            print(lesson.solution.rstrip())
        else:
            query = (sys.stdin.read() if opts.file == "-" else
                     Path(opts.file).read_text(encoding="utf-8"))
            verify(folder, lesson, query)
            print(lesson.key, "passed both datasets.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, sqlite3.Error) as error:
        sys.exit(str(error))
