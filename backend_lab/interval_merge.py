"""Combine overlapping time ranges into disjoint sorted ranges."""

def merge_intervals(intervals):
    """Merge touching or overlapping inclusive intervals.

    >>> merge_intervals([(4, 8), (1, 3), (2, 5), (10, 11)])
    [(1, 8), (10, 11)]
    >>> merge_intervals([])
    []
    """
    output = []
    for start, end in sorted(intervals):
        if start > end:
            raise ValueError("interval start exceeds end")
        if output and start <= output[-1][1]:
            output[-1] = (output[-1][0], max(output[-1][1], end))
        else:
            output.append((start, end))
    return output


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
