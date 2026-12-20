"""Compare disk scheduling by physical head movement on numbered cylinders."""

from argparse import ArgumentParser
from typing import NamedTuple

POLICIES = {
    "fcfs": "First come, first served",
    "sstf": "Shortest seek time first",
    "look": "LOOK",
    "clook": "C-LOOK",
    "scan": "SCAN",
    "cscan": "C-SCAN",
}
SAMPLE = "98 183 37 122 14 124 65 67"


class Move(NamedTuple):
    start: int
    end: int
    reason: str
    distance: int


def schedule(requests, head, policy, cylinders=200, direction="up"):
    if policy not in POLICIES or direction not in ("up", "down"):
        raise ValueError("Choose a valid policy and direction.")
    if not 1 <= len(requests) <= 500 or not 1 <= cylinders <= 100000:
        raise ValueError("Use 1 to 500 requests and 1 to 100000 cylinders.")
    if any(not 0 <= n < cylinders for n in [head, *requests]):
        raise ValueError("Each position must be from zero through the last cylinder.")

    moves = []

    def visit(n, reason="Service"):
        nonlocal head
        moves.append(Move(head, n, reason, abs(n - head)))
        head = n

    if policy == "fcfs":
        for n in requests:
            visit(n)
    elif policy == "sstf":
        pending = list(requests)
        while pending:
            # min preserves input order on ties.
            chosen = min(pending, key=lambda n: abs(head - n))
            pending.remove(chosen)
            visit(chosen)
    else:
        up = direction == "up"
        forward = sorted(
            (n for n in requests if n == head or (n > head) == up), reverse=not up
        )
        behind = sorted(
            (n for n in requests if n != head and (n > head) != up), reverse=up
        )
        for n in forward:
            visit(n)
        if behind:
            # Stop immediately after the last request. Count physical wraps.
            end, begin = (cylinders - 1, 0) if up else (0, cylinders - 1)
            if policy in ("scan", "cscan") and head != end:
                visit(end, "Boundary")
            if policy == "cscan":
                visit(begin, "Wrap")
            if policy in ("clook", "cscan"):
                behind.reverse()
            for n in behind:
                visit(n)
    return moves


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("policy", choices=POLICIES)
    parser.add_argument("head", type=int)
    parser.add_argument("requests", type=int, nargs="*")
    parser.add_argument("--cylinders", type=int, default=200)
    parser.add_argument("--direction", choices=["up", "down"], default="up")
    args = parser.parse_args()
    try:
        moves = schedule(
            args.requests or list(map(int, SAMPLE.split())),
            args.head,
            args.policy,
            args.cylinders,
            args.direction,
        )
    except ValueError as exc:
        parser.error(str(exc))
    for move in moves:
        print(*move, sep="\t")
    print("Total movement", sum(m.distance for m in moves))


if __name__ == "__main__":
    main()
