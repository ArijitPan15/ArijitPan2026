"""Predict one integer result for small, fixed SQLite datasets."""

from practice.engine import Question, skill


def rows(n):
    return [
        (1, "red", n),
        (2, "blue", 3 + n % 7),
        (3, "red", None),
        (4, "blue", 8),
        (5, "red", n % 5),
        (6, "green", 2 * n),
        (7, "blue", n // 2),
    ]


def question(n, query, answer, why):
    table = "scores(id, team, points)\n" + "\n".join(
        f"{key}  {name:<6}  {points if points is not None else 'NULL'}"
        for key, name, points in rows(n)
    )
    return Question(
        "What single integer does this SQLite query return?",
        table + "\n\n" + query,
        answer,
        why,
    )


@skill(
    "sql-nulls",
    "Conditional counts",
    "COUNT(column) ignores NULL even when the row passes the filter.",
)
def conditional(n):
    cutoff = 1 + n % 8
    keys = [i for i, t, p in rows(n) if p is not None and (t == "red" or p >= cutoff)]
    return question(
        n,
        f"SELECT COUNT(points) FROM scores\nWHERE team = 'red' OR points >= {cutoff};",
        len(keys),
        f"Non-null matching IDs are {keys}. The red row with NULL contributes nothing.",
    )


@skill(
    "sql-group",
    "Grouped sums",
    "Compute the sum within each team before applying HAVING.",
)
def grouped(n):
    threshold = n + 8
    totals = {"red": n + n % 5, "blue": 3 + n % 7 + 8 + n // 2, "green": 2 * n}
    answer = sum(v >= threshold for v in totals.values())
    return question(
        n,
        "SELECT COUNT(*) FROM (\n  SELECT team FROM scores\n  GROUP BY team\n"
        + f"  HAVING SUM(points) >= {threshold}\n) AS eligible;",
        answer,
        f"Team totals are red {totals['red']}, blue {totals['blue']} and green {totals['green']}. Exactly {answer} meet the threshold.",
    )


@skill(
    "sql-pairs",
    "Self join pairs",
    "The ID comparison keeps only one ordering of each same-team pair.",
)
def pairs(n):
    total = n + 9
    matches = [
        (i, j)
        for i, t, a in rows(n)
        for j, u, b in rows(n)
        if i < j and t == u and a is not None and b is not None and a + b >= total
    ]
    return question(
        n,
        "SELECT COUNT(*) FROM scores a\nJOIN scores b ON a.team = b.team AND a.id < b.id\n"
        + f"WHERE a.points + b.points >= {total};",
        len(matches),
        f"The qualifying ID pairs are {matches}. Pairs containing NULL do not satisfy the comparison.",
    )


@skill(
    "sql-rank",
    "Nth distinct value",
    "Remove NULL and duplicates before counting positions from zero.",
)
def rank(n):
    distinct = sorted({p for _, _, p in rows(n) if p is not None}, reverse=True)
    return question(
        n,
        "SELECT DISTINCT points FROM scores\nWHERE points IS NOT NULL\nORDER BY points DESC\nLIMIT 1 OFFSET 1;",
        distinct[1],
        f"The distinct values are {distinct}. Skip one row to get {distinct[1]}.",
    )


@skill(
    "sql-window",
    "Running totals",
    "Sort by id. The current row and its immediate predecessor form the window.",
)
def running(n):
    target = 2 + n % 6
    values = [r[2] or 0 for r in rows(n)[target - 2 : target]]
    return question(
        n,
        "SELECT total FROM (\n  SELECT id, SUM(COALESCE(points, 0)) OVER (\n    ORDER BY id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW\n  ) AS total FROM scores\n) AS rolling\n"
        + f"WHERE id = {target};",
        sum(values),
        f"Rows {target - 1} and {target} contribute {values[0]} and {values[1]}. The result is {sum(values)}.",
    )


SKILLS = (conditional, grouped, pairs, rank, running)
