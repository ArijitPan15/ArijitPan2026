"""Questions grounded in the CampusKit application model and jobs API."""

from practice.engine import Question, skill

FIXTURE = (
    "jobs contains IDs 1 through 50. Even IDs are applied.\nOdd IDs are saved.\n\n"
)


@skill(
    "orm-range",
    "QuerySet range",
    "Both endpoints of __range are included. Count the even IDs.",
)
def filtered(n):
    high = n + 4 + n % 9
    total = high // 2 - (n - 1) // 2
    return Question(
        "What does this Django queryset return?",
        FIXTURE + f"jobs.filter(pk__range=({n}, {high}), stage='applied').count()",
        total,
        f"Even IDs from {n} through {high} are {list(range(n + n % 2, high + 1, 2))}. Count them to get {total}.",
    )


@skill(
    "orm-exclude",
    "Excluding multiple fields",
    "One exclude call negates the conjunction of its keyword arguments.",
)
def excluded(n):
    count = 50 - n // 2
    return Question(
        "How many rows remain in the queryset?",
        FIXTURE + f"jobs.exclude(pk__lte={n}, stage='applied').count()",
        count,
        f"Only even IDs up to {n} satisfy both conditions. Remove {n // 2} rows from 50 to get {count}.",
    )


@skill(
    "orm-slice",
    "QuerySet slicing",
    "Order first. The initial slice index is zero-based.",
)
def sliced(n):
    last = n + 3 + n % 4
    result = 50 - n
    return Question(
        "Which ID is the first item in selected?",
        FIXTURE
        + f"selected = jobs.order_by('-pk').values_list('pk', flat=True)[{n}:{last}]",
        result,
        f"Descending IDs begin at 50. Skip {n} values and the next one is {result}.",
    )


@skill(
    "api-page",
    "DRF pagination",
    "Apply ownership and stage filters before splitting records into pages of 20.",
)
def page(n):
    total = 20 + 2 * n
    last = (total + 19) // 20
    count = total - 20 * (last - 1)
    return Question(
        "How many objects are in the results array? You are signed in.",
        f"Your jobs: {total} saved, 9 applied\nOther users: 17 saved\nPage size = 20\nGET /api/jobs/?stage=saved&page={last}",
        count,
        f"Only your {total} saved jobs count. The first {last - 1} page(s) use {20 * (last - 1)} of them. This leaves {count}.",
    )


@skill(
    "api-status",
    "Serializer validation",
    "A valid POST creates a record. A value longer than the role limit causes a validation error.",
)
def status(n):
    length = 107 + n
    code = 201 if length <= 120 else 400
    reason = (
        "The request creates the role"
        if code == 201
        else "The role exceeds the maximum length"
    )
    return Question(
        "What HTTP status code does the jobs API return? The session and CSRF token are valid.",
        f"POST /api/jobs/\nCompany = Example\nRole = {length} copies of the letter A\nRole limit = 120 characters\nStage = saved",
        code,
        f"{reason}. A successful creation returns 201. Invalid input returns 400.",
    )


SKILLS = (filtered, excluded, sliced, page, status)
