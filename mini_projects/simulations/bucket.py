"""Trace a token bucket that admits or drops arrivals without queueing."""

from argparse import ArgumentParser
from typing import NamedTuple

SAMPLE = "0 800\n0 300\n125 250\n250 100\n2625 1050\n2625 1000"


class Decision(NamedTuple):
    time_ms: int
    size: int
    before: int
    after: int
    result: str


def trace(packets, capacity=1000, rate=400):
    """Use thousandths of a byte so that short intervals never lose a refill."""
    if any(type(v) is not int or not 1 <= v <= 10**9 for v in (capacity, rate)):
        raise ValueError(
            "Capacity and refill rate must be positive and at most one billion."
        )
    clock = 0
    available = capacity * 1000
    rows = []
    for line in packets.splitlines():
        parts = line.split()
        if not parts:
            continue
        if len(parts) != 2 or not all(v.isdecimal() for v in parts):
            raise ValueError(
                "Use an arrival time in milliseconds and a packet size in bytes."
            )
        time_ms, size = map(int, parts)
        if not clock <= time_ms <= 10**9:
            raise ValueError(
                "Use non-decreasing arrival times from 0 through 1000000000."
            )
        if not 1 <= size <= 10**9:
            raise ValueError("Enter a positive packet size up to one billion bytes.")
        before = min(capacity * 1000, available + rate * (time_ms - clock))
        clock = time_ms
        available = before
        if size > capacity:
            result = "Oversize"
        elif size * 1000 > before:
            result = "Drop"
        else:
            result = "Pass"
            available -= size * 1000
        rows.append(Decision(time_ms, size, before, available, result))
        if len(rows) > 500:
            raise ValueError("Use at most 500 arrivals.")
    if not rows:
        raise ValueError("Enter at least one packet.")
    return rows


def balance(units):
    """Format a scaled integer without floating point rounding."""
    return f"{units // 1000}.{units % 1000:03d}"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--capacity", type=int, default=1000, help="Burst size in bytes"
    )
    parser.add_argument("--rate", type=int, default=400, help="Bytes per second")
    parser.add_argument(
        "--packet", action="append", help='Repeat with "milliseconds bytes"'
    )
    args = parser.parse_args()
    try:
        rows = trace(
            "\n".join(args.packet) if args.packet else SAMPLE, args.capacity, args.rate
        )
    except ValueError as exc:
        parser.error(str(exc))
    for r in rows:
        print(
            r.time_ms,
            "ms",
            r.size,
            "bytes",
            balance(r.before),
            "to",
            balance(r.after),
            r.result,
        )
    print("Bytes admitted", sum(r.size for r in rows if r.result == "Pass"))


if __name__ == "__main__":
    main()
