"""Translate virtual addresses through a fixed page table and an LRU TLB."""

from argparse import ArgumentParser
from typing import NamedTuple

SAMPLE_TABLE = "5 1 - 7 0"
SAMPLE_ADDRESSES = "0 1025 37 2048 3073 1024 4095 4096"


class Access(NamedTuple):
    address: int
    page: int
    offset: int
    physical: int | None
    source: str
    evicted: int | None
    cache: tuple[int, ...]


def translate(
    table=SAMPLE_TABLE, addresses=SAMPLE_ADDRESSES, page_size=1024, capacity=2
):
    if (
        type(page_size) is not int
        or not 1 <= page_size <= 2**20
        or page_size & (page_size - 1)
    ):
        raise ValueError("Use a power of two for page size, up to 1048576 bytes.")
    if type(capacity) is not int or not 0 <= capacity <= 32:
        raise ValueError("Use 0 to 32 TLB slots. Zero disables caching.")
    pages = table.replace(",", " ").split()
    requests = addresses.replace(",", " ").split()
    if not 1 <= len(pages) <= 256 or not 1 <= len(requests) <= 500:
        raise ValueError("Use 1 to 256 page entries and 1 to 500 addresses.")
    frames = []
    for word in pages:
        if word == "-":
            frames.append(None)
        elif word.isdecimal() and int(word) < 2**32:
            frames.append(int(word))
        else:
            raise ValueError(
                "Use a non-negative 32-bit frame number or a dash for an absent page."
            )
    cache = {}
    rows = []
    for word in requests:
        if not word.isdecimal() or int(word) >= page_size * len(frames):
            raise ValueError(
                f"Virtual addresses must be between 0 and {page_size * len(frames) - 1}."
            )
        address = int(word)
        page, offset = divmod(address, page_size)
        evicted = None
        if page in cache:
            source = "TLB hit"
            frame = cache.pop(page)
        else:
            frame = frames[page]
            source = "Page table" if frame is not None else "Page fault"
        physical = None
        if frame is not None:
            physical = frame * page_size + offset
            if capacity:
                if len(cache) == capacity:
                    evicted = next(iter(cache))
                    del cache[evicted]
                cache[page] = frame
        rows.append(
            Access(address, page, offset, physical, source, evicted, tuple(cache))
        )
    return rows


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--table", default=SAMPLE_TABLE)
    parser.add_argument("--addresses", default=SAMPLE_ADDRESSES)
    parser.add_argument("--page-size", type=int, default=1024)
    parser.add_argument("--capacity", type=int, default=2)
    try:
        rows = translate(**vars(parser.parse_args()))
    except ValueError as exc:
        parser.error(str(exc))
    for r in rows:
        print(
            r.address,
            "page",
            r.page,
            "offset",
            r.offset,
            r.source,
            "physical",
            r.physical,
            "evicted",
            r.evicted,
            "TLB",
            r.cache,
        )


if __name__ == "__main__":
    main()
