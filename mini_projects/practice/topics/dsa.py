"""Small datasets with an independent brute-force oracle in the tests."""

from bisect import bisect_left
from heapq import heapify, heappop, heappush

from practice.engine import Question, skill


def data(n):
    return [
        n,
        (3 * n + 7) % 23 + 1,
        (n * n + 1) % 17 + 1,
        6 + n % 8,
        12,
        (n * 7) % 19 + 2,
    ]


@skill(
    "lower-bound",
    "Binary search",
    "Stop at the first number greater than or equal to the target.",
)
def lower_bound(n):
    values = sorted(data(n))
    target = n + 3
    index = bisect_left(values, target)
    return Question(
        "At which zero-based position would you insert the target before any equal items?",
        f"Sorted array = {values}\nTarget = {target}",
        index,
        f"Exactly {index} entries are less than {target}. Inserting at index {index} preserves the order.",
    )


@skill(
    "inversions",
    "Inversion count",
    "For each position count smaller values strictly to its right.",
)
def inversions(n):
    values = data(n)
    counts = [sum(v > later for later in values[i + 1 :]) for i, v in enumerate(values)]
    return Question(
        "How many pairs i < j have array[i] > array[j]?",
        f"Array = {values}",
        sum(counts),
        f"Left-to-right counts are {counts}. Their sum is {sum(counts)}.",
    )


@skill(
    "independent-sum",
    "Non-adjacent sum",
    "Compare skipping this element against taking it plus the best sum two positions back.",
)
def independent(n):
    values = data(n)
    best = [0, 0]
    for value in values:
        best.append(max(best[-1], best[-2] + value))
    return Question(
        "What is the largest sum you can get without choosing adjacent positions?",
        f"Rewards = {values}",
        best[-1],
        f"Best sums after each reward are {best[2:]}. The final value is {best[-1]}.",
    )


@skill(
    "windows",
    "Fixed sliding window",
    "Add the incoming item and subtract the outgoing item at each step.",
)
def windows(n):
    values = data(n)
    k = 2 + n % 3
    sums = [sum(values[:k])]
    for i in range(k, len(values)):
        sums.append(sums[-1] + values[i] - values[i - k])
    return Question(
        "What is the largest sum of exactly k consecutive elements?",
        f"Array = {values}\nk = {k}",
        max(sums),
        f"The possible window sums are {sums}. The maximum is {max(sums)}.",
    )


@skill(
    "merge-cost",
    "Minimum merge cost",
    "A min-heap gives you the two shortest files to merge next.",
)
def merge(n):
    values = data(n)
    heap = values.copy()
    heapify(heap)
    costs = []
    while len(heap) > 1:
        combined = heappop(heap) + heappop(heap)
        costs.append(combined)
        heappush(heap, combined)
    return Question(
        "Merging two files costs the sum of their sizes and creates one file of that size. What is the minimum total cost to leave one file?",
        f"Sizes = {values}",
        sum(costs),
        f"Merge the smallest two each time. The costs are {costs}, giving {sum(costs)}.",
    )


SKILLS = (lower_bound, inversions, independent, windows, merge)
