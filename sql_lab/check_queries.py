"""Run every SQL lesson against fresh in-memory fixture data."""
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent


def main():
    schema = (ROOT / "schema.sql").read_text(encoding="utf-8")
    count = 0
    for path in sorted((ROOT / "queries").glob("*.sql")):
        source = path.read_text(encoding="utf-8")
        expected = json.loads(next(line.removeprefix("-- Expected: ") for line in source.splitlines() if line.startswith("-- Expected: ")))
        with sqlite3.connect(":memory:") as connection:
            connection.executescript(schema)
            actual = [list(row) for row in connection.execute(source).fetchall()]
        if actual != expected:
            raise AssertionError(f"{path.name}: expected {expected!r}, got {actual!r}")
        count += 1
    print(f"{count} SQL examples passed.")


if __name__ == "__main__":
    main()
