"""These Java 17 snippets are verified together by the standalone build check."""

from practice.engine import Question, skill


@skill(
    "java-division",
    "Integer division",
    "Division of integers truncates toward zero in Java.",
)
def division(n):
    num = 3 * n + 1
    by = n % 4 + 2
    return Question(
        "What does this Java code print?",
        f"int x = -{num};\nSystem.out.println(x / {by});",
        -(num // by),
        f"Ignore the fraction in {num} / {by}, then restore the negative sign. This gives {-(num // by)}.",
    )


@skill(
    "java-alias",
    "Array aliasing",
    "Copying the reference makes two names point to the same array.",
)
def alias(n):
    return Question(
        "What is the printed value after the update?",
        f"int[] a = {{{n}, 4}};\nint[] b = a;\nb[0] += a[1];\nSystem.out.println(a[0] + b[0]);",
        2 * (n + 4),
        f"Both first elements now read {n + 4}. Adding them gives {2 * (n + 4)}.",
    )


@skill(
    "java-list",
    "List removal overloads",
    "Passing an int selects an index. Passing Integer.valueOf selects a value.",
)
def remove(n):
    changed = n + 4
    return Question(
        "With java.util imported, what does the final line print?",
        f"var xs = new ArrayList<>(List.of(2, {changed}, 1, 2));\nxs.remove(2);\nxs.remove(Integer.valueOf(2));\nSystem.out.println(xs.get(0));",
        changed,
        f"Removing index 2 deletes 1. Removing the first value 2 leaves [{changed}, 2].",
    )


@skill(
    "java-stream",
    "Stream operations",
    "The filter runs before the map. Only even integers contribute.",
)
def streams(n):
    stop = 3 * n + 4
    scale = n % 4 + 2
    evens = stop // 2
    result = evens * (evens + 1) * scale
    return Question(
        "What is the value of this Java stream reduction?",
        f"int total = java.util.stream.IntStream.rangeClosed(1, {stop})\n    .filter(x -> x % 2 == 0)\n    .map(x -> x * {scale})\n    .sum();\nSystem.out.println(total);",
        result,
        f"The first {evens} positive even numbers sum to {evens * (evens + 1)}. Multiply by {scale} for {result}.",
    )


@skill(
    "java-queue",
    "Priority queues",
    "The default PriorityQueue removes its smallest element first.",
)
def heap(n):
    values = [n + 10, 2 * n + 1, 20, 43 - n]
    result = sorted(values)[1]
    return Question(
        "With java.util imported, which number does the queue print?",
        "var q = new PriorityQueue<>(List.of("
        + ", ".join(map(str, values))
        + "));\nq.poll();\nSystem.out.println(q.peek());",
        result,
        f"In ascending order the items are {sorted(values)}. The smallest was removed, leaving {result} at the head.",
    )


SKILLS = (division, alias, remove, streams, heap)
