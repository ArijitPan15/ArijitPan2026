"""Compute precision and recall from binary classifier labels."""

def precision_recall(truth, predictions):
    """Compute metrics for positive label 1; use zero for undefined ratios.

    >>> precision_recall([1, 1, 0, 0], [1, 0, 1, 0])
    (0.5, 0.5)
    >>> precision_recall([0], [0])
    (0.0, 0.0)
    """
    if len(truth) != len(predictions):
        raise ValueError("label lists must match")
    if any(x not in (0, 1) for x in [*truth, *predictions]):
        raise ValueError("expected binary labels")
    tp = sum(t == p == 1 for t, p in zip(truth, predictions))
    predicted = sum(predictions)
    actual = sum(truth)
    return (tp / predicted if predicted else 0.0, tp / actual if actual else 0.0)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
