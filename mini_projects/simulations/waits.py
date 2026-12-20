"""Classify one-owner wait chains and distinguish cycle members from dependants."""

import re
from argparse import ArgumentParser
from dataclasses import dataclass

SAMPLE = "P1 P2\nP2 P3\nP3 P1\nP4 P2\nP5 P6"


@dataclass(frozen=True)
class Report:
    cycles: tuple[tuple[str, ...], ...]
    rows: tuple[tuple[str, str, str, str], ...]


def analyse(edges):
    """Each worker waits for at most one owner. A dash means it can run."""
    waits = {}
    nodes = set()
    for line in edges.splitlines():
        if not line.strip():
            continue
        fields = line.split()
        if len(fields) != 2:
            raise ValueError("Provide one process and one owner per line.")
        process, owner = fields
        for label in (process, owner):
            if not re.fullmatch(r"[a-zA-Z0-9_]{1,24}", label) and label != "-":
                raise ValueError("Use short IDs with letters, digits or underscores.")
        if process == "-" or process in waits:
            raise ValueError("Each process must have one distinct row and a valid ID.")
        waits[process] = None if owner == "-" else owner
        nodes.add(process)
        if owner != "-":
            nodes.add(owner)
    if not 1 <= len(nodes) <= 128:
        raise ValueError("Include between 1 and 128 distinct processes.")

    # Walk a chain once. A previously resolved tail inherits its known outcome.
    outcome = {}
    members = set()
    cycles = []
    for start in sorted(nodes):
        path = []
        position = {}
        node = start
        while (
            node not in outcome and node not in position and waits.get(node) is not None
        ):
            position[node] = len(path)
            path.append(node)
            node = waits[node]
        if node in position:
            loop = path[position[node] :]
            pivot = loop.index(min(loop))
            cycle = tuple(loop[pivot:] + loop[:pivot])
            cycles.append(cycle)
            members.update(cycle)
            target = (True, cycle[0])
        elif node in outcome:
            target = outcome[node]
        else:
            target = outcome[node] = (False, node)
        for visited in path:
            outcome[visited] = target

    rows = []
    for process in sorted(nodes):
        stuck, root = outcome[process]
        owner = waits.get(process)
        if process in members:
            state = "Deadlock"
        elif stuck:
            state = "Blocked by cycle"
        else:
            state = "Waiting" if owner else "Runnable"
        rows.append(
            (process, owner or "—", state, f"Cycle at {root}" if stuck else root)
        )
    return Report(tuple(sorted(cycles)), tuple(rows))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--wait", action="append", help='Repeat with "worker owner" or "worker -"'
    )
    args = parser.parse_args()
    try:
        report = analyse("\n".join(args.wait) if args.wait else SAMPLE)
    except ValueError as exc:
        parser.error(str(exc))
    for cycle in report.cycles:
        print("Cycle", " -> ".join((*cycle, cycle[0])))
    for row in report.rows:
        print(*row)


if __name__ == "__main__":
    main()
