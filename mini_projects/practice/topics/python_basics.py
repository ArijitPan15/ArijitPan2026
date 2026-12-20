"""Trace Python values without executing code in the web server."""

from practice.engine import Question, skill


@skill(
    "slicing",
    "Slice boundaries",
    "The stop index is excluded. Count the jumps from the start.",
)
def slicing(n):
    size = n + 8
    step = n % 4 + 2
    start = n % 3
    selected = list(range(start, size - 1, step))
    return Question(
        "What number is printed?",
        f"items = list(range({size}))\nprint(sum(items[{start}:-1:{step}]))",
        sum(selected),
        f"The slice selects {selected}. Their sum is {sum(selected)}.",
    )


@skill(
    "sharing",
    "Shared list references",
    "Multiplication repeats a reference to the same inner list.",
)
def sharing(n):
    rows = 2 + n % 4
    index = n % rows
    total = rows * (1 + n)
    return Question(
        "What is the printed sum?",
        f"rows = [[1]] * {rows}\nrows[{index}].append({n})\nprint(sum(map(sum, rows)))",
        total,
        f"All {rows} rows refer to [1, {n}]. Each contributes {n + 1}, giving {total}.",
    )


@skill(
    "groups",
    "Group totals",
    "The dictionary stores a running total for each remainder.",
)
def grouping(n):
    limit = n + 8
    mod = 2 + n % 4
    key = n % mod
    values = [x for x in range(1, limit) if x % mod == key]
    return Question(
        "What is the value printed for the selected key?",
        f"groups = {{}}\nfor x in range(1, {limit}):\n    k = x % {mod}\n    groups[k] = groups.get(k, 0) + x\nprint(groups[{key}])",
        sum(values),
        f"Numbers with remainder {key} are {values}. Add them to get {sum(values)}.",
    )


@skill(
    "generators",
    "Generator consumption",
    "Every call to next removes one value from the remaining stream.",
)
def generators(n):
    first = n + 1
    stop = n + 6 + n % 3
    total = sum(i * i for i in range(first + 2, stop))
    return Question(
        "What does the final line print?",
        f"stream = (x*x for x in range({first}, {stop}))\nnext(stream)\nnext(stream)\nprint(sum(stream))",
        total,
        f"Two squares have been consumed. The remaining squares start at {first + 2}² and end at {stop - 1}², totalling {total}.",
    )


@skill(
    "closures", "Closure binding", "The functions read the outer variable at call time."
)
def closures(n):
    stop = n + 2
    size = n % 4 + 2
    amount = (stop - 1) * size
    return Question(
        "What does this code print?",
        f"funcs = [lambda: i for i in range({stop})]\nprint(sum(f() for f in funcs[:{size}]))",
        amount,
        f"The same variable i is captured by each function. Its final value is {stop - 1}, used {size} times.",
    )


SKILLS = (slicing, sharing, grouping, generators, closures)
