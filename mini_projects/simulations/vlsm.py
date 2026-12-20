"""Fit unequal IPv4 LANs into a single parent block, largest first."""

from argparse import ArgumentParser
from dataclasses import dataclass
from ipaddress import IPv4Address, IPv4Network, summarize_address_range

SAMPLE = "Library 28\nHostel 100\nOffice 12\nLab 50"


@dataclass(frozen=True)
class Allocation:
    name: str
    requested: int
    network: IPv4Network

    @property
    def spare(self):
        return self.network.num_addresses - 2 - self.requested

    @property
    def first(self):
        return self.network.network_address + 1

    @property
    def last(self):
        return self.network.broadcast_address - 1


def plan(parent, requests):
    """Reserve network and broadcast on every LAN, including one-host LANs."""
    if "/" not in parent:
        raise ValueError("Include the prefix length of the parent network.")
    network = IPv4Network(parent.strip(), strict=True)
    demands = []
    names = set()
    for line in requests.splitlines():
        parts = line.split()
        if not parts:
            continue
        if len(parts) != 2 or len(parts[0]) > 32 or not parts[1].isdecimal():
            raise ValueError("Use a short LAN name and a whole host count per row.")
        name, count = parts[0], int(parts[1])
        if name.casefold() in names:
            raise ValueError("Use a unique name for each LAN.")
        if not 1 <= count <= 2**32 - 2:
            raise ValueError("Each host count must fit in an IPv4 LAN.")
        names.add(name.casefold())
        # Smallest power of two that covers the requested hosts plus two.
        size = 1 << (count + 1).bit_length()
        demands.append((size, name, count))
    if not 1 <= len(demands) <= 64:
        raise ValueError("Enter between 1 and 64 LANs.")
    required = sum(size for size, _, _ in demands)
    if required > network.num_addresses:
        raise ValueError(
            f"Need {required:,} addresses but the parent has {network.num_addresses:,}."
        )
    cursor = int(network.network_address)
    blocks = []
    # All larger blocks are multiples of the next size, so the cursor stays aligned.
    for size, name, hosts in sorted(demands, key=lambda d: -d[0]):
        subnet = IPv4Network((cursor, 33 - size.bit_length()))
        blocks.append(Allocation(name, hosts, subnet))
        cursor += size
    free = []
    if cursor <= int(network.broadcast_address):
        free = list(
            summarize_address_range(IPv4Address(cursor), network.broadcast_address)
        )
    return blocks, free


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("parent", nargs="?", default="192.0.2.0/24")
    parser.add_argument("--lan", action="append", help='Repeat with "name hosts"')
    args = parser.parse_args()
    try:
        blocks, free = plan(args.parent, "\n".join(args.lan) if args.lan else SAMPLE)
    except ValueError as exc:
        parser.error(str(exc))
    for row in blocks:
        print(row.name, row.network, row.first, "to", row.last, "spare", row.spare)
    print("Unassigned", ", ".join(map(str, free)) or "none")


if __name__ == "__main__":
    main()
