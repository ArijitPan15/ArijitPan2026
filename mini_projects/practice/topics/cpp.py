"""C++17 trace exercises verified by the native build check."""

from bisect import bisect_right

from practice.engine import Question, skill


@skill(
    "cpp-references",
    "Copies and references",
    "A plain int stores a copy. An int& shares the original variable.",
)
def references(n):
    delta = n % 6 + 1
    return Question(
        "What integer is printed by C++17?",
        f"int x = {n};\nint copy = x;\nint& alias = x;\nalias += {delta};\nstd::cout << x + copy << '\\n';",
        2 * n + delta,
        f"The copy stays {n}. The alias changes x to {n + delta}. Their sum is {2 * n + delta}.",
    )


@skill("cpp-bounds", "Upper bound", "Count entries less than or equal to the target.")
def bounds(n):
    values = sorted([2, 7, 11, 16, 19, 24, n, n])
    index = bisect_right(values, n)
    return Question(
        "What zero-based offset does the C++ program print?",
        "std::vector<int> a = {"
        + ", ".join(map(str, values))
        + "};\n"
        + f"auto it = std::upper_bound(a.begin(), a.end(), {n});\nstd::cout << (it - a.begin()) << '\\n';",
        index,
        f"upper_bound passes all entries equal to {n}. Exactly {index} entries are at most {n}.",
    )


@skill(
    "cpp-unique",
    "Removing adjacent duplicates",
    "std::unique collapses only consecutive equal values.",
)
def unique(n):
    values = [n, n, n % 4 + 1, 2, 2, n, 3, n % 6 + 1]
    count = 1 + sum(x != y for x, y in zip(values, values[1:]))
    return Question(
        "What is the logical length returned by this operation without sorting?",
        "std::vector<int> a = {"
        + ", ".join(map(str, values))
        + "};\nauto it = std::unique(a.begin(), a.end());\nstd::cout << (it - a.begin()) << '\\n';",
        count,
        f"There are {count} consecutive groups. The iterator points just past those groups.",
    )


@skill("cpp-stack", "Stack order", "The last element pushed is the first removed.")
def stack(n):
    a = n * 2 - 1
    b = n + 4
    return Question(
        "What value does the final line print?",
        f"std::stack<int> s;\ns.push({a});\ns.push({b});\nint x = s.top();\ns.pop();\ns.push(x + s.top());\nstd::cout << s.top() << '\\n';",
        a + b,
        f"Popping {b} exposes {a}. The new top is {b} + {a} = {a + b}.",
    )


@skill(
    "cpp-map",
    "Map insertion",
    "Indexing a missing key inserts a zero-initialized integer.",
)
def maps(n):
    key = n % 7
    other = (n * 3 + 1) % 7
    result = n + 4 if key == other else 4
    return Question(
        "What value is stored at the key being printed?",
        f"std::map<int, int> m;\nm[{key}] = {n};\nm[{other}] += 4;\nstd::cout << m[{other}] << '\\n';",
        result,
        f"Key {other} started with {result - 4}. Adding 4 gives {result}.",
    )


SKILLS = (references, bounds, unique, stack, maps)
