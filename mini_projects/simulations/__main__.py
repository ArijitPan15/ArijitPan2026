"""List the offline labs or run a worked example without setting up Django."""

import sys
from argparse import REMAINDER, ArgumentParser
from importlib import import_module

# Only these known local modules can run. Custom arguments replace the preset.
PRESETS = {
    "subnets": ("IPv4 host ranges", ["192.0.2.73/26", "--split", "28"]),
    "fragments": ("IPv4 packet fragmentation", ["3000", "500"]),
    "routes": ("Route selection", ["192.0.2.73"]),
    "vlsm": ("Unequal LAN sizes", []),
    "bucket": ("Token bucket", []),
    "cpu": ("CPU scheduling", ["rr", "--quantum", "2"]),
    "pages": ("Page replacement", ["fifo", "3"]),
    "disk": ("Disk scheduling", ["scan", "53"]),
    "tlb": ("Address translation", []),
    "waits": ("Deadlock detection", []),
    "edits": ("Edit distance", []),
    "skyline": ("Largest rectangle", []),
}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("lab", nargs="?", choices=PRESETS)
    parser.add_argument(
        "options",
        nargs=REMAINDER,
        help="Use custom simulator arguments in place of the example.",
    )
    args = parser.parse_args()
    if args.lab is None:
        print("Run a lab with python -m simulations NAME")
        for key, (name, _) in PRESETS.items():
            print(f"{key:12}{name}")
        return
    module = import_module(f"simulations.{args.lab}")
    original = sys.argv
    try:
        sys.argv = [
            f"python -m simulations {args.lab}",
            *(args.options or PRESETS[args.lab][1]),
        ]
        module.main()
    finally:
        sys.argv = original


if __name__ == "__main__":
    main()
