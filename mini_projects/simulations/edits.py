"""Find a minimum-cost edit script and replay it on a changing string."""

from argparse import ArgumentParser
from dataclasses import dataclass
from typing import NamedTuple


class Change(NamedTuple):
    action: str
    index: int
    old: str
    new: str
    result: str


@dataclass(frozen=True)
class Solution:
    cost: int
    changes: tuple[Change, ...]
    matrix: list[list[int]]
    path: tuple[tuple[int, int], ...]


def solve(source, target):
    """Insertion, deletion and substitution cost one per Unicode code point."""
    if max(len(source), len(target)) > 64 or not (
        source.isprintable() and target.isprintable()
    ):
        raise ValueError("Use at most 64 printable characters per string.")
    rows, cols = len(source), len(target)
    table = [list(range(cols + 1))] + [[i] + [0] * cols for i in range(1, rows + 1)]
    for i, a in enumerate(source, 1):
        for j, b in enumerate(target, 1):
            table[i][j] = min(
                table[i - 1][j - 1] + (a != b), table[i - 1][j] + 1, table[i][j - 1] + 1
            )

    # Trace from the bottom-right cell, preferring a diagonal move on a tie.
    path = [(rows, cols)]
    i, j = rows, cols
    while i or j:
        if (
            i
            and j
            and table[i][j] == table[i - 1][j - 1] + (source[i - 1] != target[j - 1])
        ):
            i, j = i - 1, j - 1
        elif i and table[i][j] == table[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
        path.append((i, j))
    path.reverse()

    text = list(source)
    changes = []
    for (i, j), (ni, nj) in zip(path, path[1:]):
        old, new = source[i:ni], target[j:nj]
        if old == new:
            continue
        action = "Insert" if not old else "Delete" if not new else "Replace"
        # Exactly j characters of the target have already been produced.
        text[j : j + len(old)] = new
        changes.append(Change(action, j, old, new, "".join(text)))
    return Solution(table[rows][cols], tuple(changes), table, tuple(path))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", default="kitten")
    parser.add_argument("target", nargs="?", default="sitting")
    args = parser.parse_args()
    try:
        result = solve(args.source, args.target)
    except ValueError as exc:
        parser.error(str(exc))
    print("Minimum edits", result.cost)
    for step in result.changes:
        print(
            step.action,
            step.index,
            repr(step.old),
            "to",
            repr(step.new),
            "=>",
            repr(step.result),
        )


if __name__ == "__main__":
    main()
