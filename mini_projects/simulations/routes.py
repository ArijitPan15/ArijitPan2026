"""Choose a next hop from a local IPv4 routing table. No packets are sent."""

from argparse import ArgumentParser
from dataclasses import dataclass
from ipaddress import IPv4Address, IPv4Network


@dataclass(frozen=True)
class Route:
    network: IPv4Network
    link: str
    metric: int

    @classmethod
    def parse(cls, line):
        parts = line.split()
        if len(parts) != 3:
            raise ValueError("Use network/prefix, link label and metric on each line.")
        prefix, link, metric = parts
        if "/" not in prefix or not metric.isdecimal() or int(metric) > 65535:
            raise ValueError("Supply a prefix and a metric from 0 to 65535.")
        if len(link) > 32:
            raise ValueError("Use at most 32 characters in the link label.")
        return cls(IPv4Network(prefix, strict=True), link, int(metric))


def matching(destination, table):
    """Prefer longer prefixes, then lower metrics, then earlier input."""
    address = IPv4Address(destination.strip())
    lines = [line for line in table.splitlines() if line.strip()]
    if not 1 <= len(lines) <= 100:
        raise ValueError("Provide between 1 and 100 routes.")
    routes = [Route.parse(line) for line in lines]
    return sorted(
        (r for r in routes if address in r.network),
        key=lambda r: (-r.network.prefixlen, r.metric),
    )


SAMPLE = """0.0.0.0/0 gateway 1
192.0.2.0/24 campus 10
192.0.2.64/26 backup 40
192.0.2.64/26 lab 20"""


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ip")
    parser.add_argument(
        "--route",
        action="append",
        help='Repeat for each row, e.g. "192.0.2.0/24 campus 5"',
    )
    args = parser.parse_args()
    try:
        choices = matching(args.ip, "\n".join(args.route) if args.route else SAMPLE)
    except ValueError as e:
        parser.error(str(e))
    if not choices:
        print("No matching route")
    for i, route in enumerate(choices):
        print(
            "Selected" if i == 0 else "Fallback",
            route.network,
            route.link,
            route.metric,
        )


if __name__ == "__main__":
    main()
