"""Find the largest rectangle under unit-width bars using an increasing stack."""

from argparse import ArgumentParser
from typing import NamedTuple

SAMPLE = "2 1 5 6 2 3"


class Rectangle(NamedTuple):
    start: int
    stop: int
    height: int

    @property
    def area(self):
        return (self.stop - self.start) * self.height

    @property
    def rank(self):
        return self.area, -self.start, self.stop


class Step(NamedTuple):
    boundary: int
    candidate: Rectangle
    best: Rectangle


def analyse(heights):
    if not 1 <= len(heights) <= 500 or any(
        type(h) is not int or not 0 <= h <= 1000000 for h in heights
    ):
        raise ValueError("Provide 1 to 500 bar heights between 0 and 1000000.")
    stack = []
    events = []
    best = Rectangle(0, 0, 0)
    # A zero-height sentinel closes every remaining positive-height span.
    for right, height in enumerate([*heights, 0]):
        left = right
        while stack and stack[-1][1] > height:
            left, previous = stack.pop()
            current = Rectangle(left, right, previous)
            if current.rank > best.rank:
                best = current
            events.append(Step(right, current, best))
        if height and (not stack or height > stack[-1][1]):
            stack.append((left, height))
    return best, events


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "heights", type=int, nargs="*", default=list(map(int, SAMPLE.split()))
    )
    try:
        result, trace = analyse(parser.parse_args().heights)
    except ValueError as exc:
        parser.error(str(exc))
    for event in trace:
        print(
            "Boundary",
            event.boundary,
            "closed",
            event.candidate,
            "area",
            event.candidate.area,
            "best",
            event.best.area,
        )
    print("Largest area", result.area, result)


if __name__ == "__main__":
    main()
