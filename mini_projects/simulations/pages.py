"""Trace page faults, hits and evictions under four replacement policies."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from typing import NamedTuple


class Step(NamedTuple):
    page: int
    frames: tuple
    hit: bool
    evicted: int | None


POLICIES = {
    "fifo": "First in, first out",
    "lru": "Least recently used",
    "clock": "Clock",
    "opt": "Optimal (future known)",
}
SAMPLE = "1 2 3 4 1 2 5 1 2 3 4 5"


def simulate(pages, capacity, policy):
    if policy not in POLICIES or not 1 <= capacity <= 32:
        raise ValueError("Choose a policy and 1 to 32 frames.")
    if not 1 <= len(pages) <= 1000 or any(p < 0 for p in pages):
        raise ValueError("Use 1 to 1000 non-negative page numbers.")
    future = defaultdict(deque)
    for i, page in enumerate(pages):
        future[page].append(i)

    frames = []
    last_used = {}
    referenced = [False] * capacity
    hand = 0
    trace = []
    for i, page in enumerate(pages):
        future[page].popleft()
        hit = page in frames
        evicted = None
        if hit:
            slot = frames.index(page)
        elif len(frames) < capacity:
            slot = len(frames)
            frames.append(page)
        else:
            if policy == "lru":
                slot = min(range(capacity), key=lambda pos: last_used[frames[pos]])
            elif policy == "opt":

                def next_use(pos):
                    occurrences = future[frames[pos]]
                    return occurrences[0] if occurrences else len(pages)

                slot = max(range(capacity), key=next_use)
            else:
                # FIFO ignores reference bits. Clock gives each set bit one pass.
                while policy == "clock" and referenced[hand]:
                    referenced[hand] = False
                    hand = (hand + 1) % capacity
                slot = hand
                hand = (hand + 1) % capacity
            evicted = frames[slot]
            frames[slot] = page
        last_used[page] = i
        referenced[slot] = True
        trace.append(Step(page, tuple(frames), hit, evicted))
    return trace


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("policy", choices=POLICIES)
    parser.add_argument("capacity", type=int)
    parser.add_argument("pages", nargs="*", type=int)
    args = parser.parse_args()
    try:
        trace = simulate(
            args.pages or list(map(int, SAMPLE.split())), args.capacity, args.policy
        )
    except ValueError as e:
        parser.error(str(e))
    for step in trace:
        print(
            step.page,
            step.frames,
            "hit" if step.hit else "fault",
            "evicted",
            step.evicted,
        )
    print("Page faults", sum(not row.hit for row in trace))


if __name__ == "__main__":
    main()
