"""Topologically order dependencies and reject cycles."""

from graphlib import TopologicalSorter, CycleError

def dependency_order(dependencies):
    """Return a valid order for a mapping of task to prerequisite tasks.

    >>> order = dependency_order({"deploy": {"build"}, "build": {"test"}, "test": set()})
    >>> order.index("test") < order.index("build") < order.index("deploy")
    True
    >>> dependency_order({"a": {"b"}, "b": {"a"}})
    Traceback (most recent call last):
    ...
    ValueError: dependency cycle
    """
    try:
        return list(TopologicalSorter(dependencies).static_order())
    except CycleError:
        raise ValueError("dependency cycle") from None


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
