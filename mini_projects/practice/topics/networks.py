"""Offline addressing, routing and packet arithmetic."""

from practice.engine import Question, skill
from simulations.fragments import fragment
from simulations.routes import matching
from simulations.subnets import describe


@skill(
    "address-block",
    "IPv4 network boundary",
    "Compute the block size, then round the last octet down to a multiple of it.",
)
def boundary(n):
    octet = 7 * n + 12
    prefix = 26 + n % 5
    address = f"192.0.2.{octet}/{prefix}"
    block = 1 << (32 - prefix)
    network = describe(address)["Network"]
    result = int(network.split("/")[0].split(".")[-1])
    return Question(
        "What is the last octet of the network address?",
        address,
        result,
        f"The block size is {block}. Rounding {octet} down to a block boundary gives {network}.",
    )


@skill(
    "host-capacity",
    "Subnet capacity",
    "Count host bits, reserve network and broadcast addresses, then subtract devices already using addresses.",
)
def remaining(n):
    prefix = 23 + n % 5
    used = n + 3
    capacity = describe(f"10.0.0.0/{prefix}")["Usable addresses"]
    return Question(
        "How many more devices can be assigned an IPv4 address in this conventional subnet?",
        f"Prefix = /{prefix}\nAddresses in use = {used}",
        capacity - used,
        f"With {32 - prefix} host bits, 2^{32 - prefix} − 2 = {capacity} addresses are usable. Subtract {used} to get {capacity - used}.",
    )


def datagram(n):
    return 1050 + 137 * n, 320 + 13 * (n % 9), 20 + 4 * (n % 3)


def parameters(n):
    size, mtu, header = datagram(n)
    return f"Datagram (header included) = {size} bytes\nMTU = {mtu} bytes\nHeader on each fragment = {header} bytes"


@skill(
    "packet-count",
    "Fragment count",
    "Align every non-final payload down to a multiple of eight. The final payload may use the full available space.",
)
def count(n):
    size, mtu, header = datagram(n)
    parts = fragment(size, mtu, header)
    return Question(
        "How many fragments will this IPv4 datagram produce? Fragmentation is allowed.",
        parameters(n),
        len(parts),
        f"There are {size - header} payload bytes. Send {len(parts) - 1} blocks of {parts[0].payload} bytes and a final {parts[-1].payload} bytes.",
    )


@skill(
    "packet-offset",
    "IPv4 fragment offset",
    "The offset counts the original payload bytes before this fragment, divided by eight.",
)
def offset(n):
    parts = fragment(*datagram(n))
    return Question(
        "What value goes in the final IPv4 fragment's offset field?",
        parameters(n),
        parts[-1].offset,
        f"The preceding {len(parts) - 1} payloads carry {parts[-1].start} bytes. Divide by eight to get {parts[-1].offset}.",
    )


@skill(
    "routing-metric",
    "Longest prefix match",
    "First compare matching prefix lengths. Compare metrics only for equally specific matches.",
)
def route(n):
    address = f"192.0.2.{(n * 39) % 256}"
    table = f"0.0.0.0/0 default 1\n192.0.2.0/24 local {n + 3}\n192.0.2.0/25 north {n + 17}\n192.0.2.0/25 backup {n + 28}\n192.0.2.128/26 east {n + 55}"
    winner = matching(address, table)[0]
    return Question(
        "What is the metric of the selected route?",
        f"Destination = {address}\n\nNetwork, link and metric\n{table}",
        winner.metric,
        f"The most specific match is {winner.network}. The preferred link is {winner.link} with metric {winner.metric}.",
    )


SKILLS = (boundary, remaining, count, offset, route)
