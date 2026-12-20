"""Inspect a single IPv4 subnet without enumerating its addresses."""

from argparse import ArgumentParser
from ipaddress import IPv4Interface


def describe(cidr):
    if "/" not in cidr:
        raise ValueError("Include a prefix length such as /26.")
    interface = IPv4Interface(cidr.strip())
    network = interface.network
    # Both endpoints of a /31 point-to-point link can be addressed.
    offset = 1 if network.prefixlen < 31 else 0
    return {
        "Network": str(network),
        "Mask": str(network.netmask),
        "Broadcast": str(network.broadcast_address) if offset else "None",
        "First host": str(network.network_address + offset),
        "Last host": str(network.broadcast_address - offset),
        "Usable addresses": network.num_addresses - 2 * offset,
        "Address role": (
            "network"
            if offset and interface.ip == network.network_address
            else "broadcast"
            if offset and interface.ip == network.broadcast_address
            else "host"
        ),
    }


def split(cidr, prefix, limit=64):
    """Return a bounded set of equal subnets, even for very large prefixes."""
    if "/" not in cidr:
        raise ValueError("Supply an IPv4 address with a prefix.")
    net = IPv4Interface(cidr.strip()).network
    if not net.prefixlen <= prefix <= 32:
        raise ValueError(f"New prefix must be between {net.prefixlen} and 32.")
    count = 1 << (prefix - net.prefixlen)
    if count > limit:
        raise ValueError(f"That would create {count:,} subnets. The limit is {limit}.")
    return [str(subnet) for subnet in net.subnets(new_prefix=prefix)]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cidr", help="Example 192.0.2.73/26")
    parser.add_argument("--split", type=int, metavar="PREFIX")
    args = parser.parse_args()
    try:
        report = describe(args.cidr)
        children = split(args.cidr, args.split) if args.split is not None else []
    except ValueError as exc:
        parser.error(str(exc))
    for label, value in report.items():
        print(f"{label:<20} {value}")
    for child in children:
        print(child)


if __name__ == "__main__":
    main()
