"""Split an IPv4 datagram into fragments for a given MTU (offline)."""

from argparse import ArgumentParser
from dataclasses import dataclass


@dataclass(frozen=True)
class Fragment:
    start: int
    payload: int
    header: int
    more: bool

    @property
    def offset(self):
        return self.start // 8

    @property
    def size(self):
        return self.header + self.payload


def fragment(total, mtu, header=20, dont_fragment=False):
    """Assume identical headers, no existing fragments and no link-layer bytes."""
    if not 20 <= header <= 60 or header % 4:
        raise ValueError("Header must be 20 to 60 bytes in steps of four.")
    if not header <= total <= 65535:
        raise ValueError(
            "Datagram length must include the header and fit in 65535 bytes."
        )
    if not header <= mtu <= 65535:
        raise ValueError("MTU must fit the header and be at most 65535.")
    if total <= mtu:
        return [Fragment(0, total - header, header, False)]
    if dont_fragment:
        raise ValueError("The datagram is too large and the DF bit is set.")
    space = mtu - header
    aligned = (space // 8) * 8
    if not aligned:
        raise ValueError("A non-final fragment needs at least eight payload bytes.")
    result = []
    remaining = total - header
    start = 0
    while remaining > space:
        result.append(Fragment(start, aligned, header, True))
        remaining -= aligned
        start += aligned
    result.append(Fragment(start, remaining, header, False))
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("total", type=int)
    parser.add_argument("mtu", type=int)
    parser.add_argument("--header", type=int, default=20)
    parser.add_argument("--df", action="store_true")
    args = parser.parse_args()
    try:
        parts = fragment(args.total, args.mtu, args.header, args.df)
    except ValueError as exc:
        parser.error(str(exc))
    print("  Start  Payload   Total   Offset  MF")
    for part in parts:
        print(
            f"{part.start:7} {part.payload:8} {part.size:7} {part.offset:8} {int(part.more):3}"
        )


if __name__ == "__main__":
    main()
