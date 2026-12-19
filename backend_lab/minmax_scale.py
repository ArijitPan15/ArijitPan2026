"""Fit a feature scaling interval on training values only."""

class MinMax:
    """A simple fitted one-dimensional scaler.

    >>> scaler = MinMax([10, 20, 30])
    >>> scaler.transform([10, 25, 40])
    [0.0, 0.75, 1.5]
    """
    def __init__(self, training):
        if not training:
            raise ValueError("empty training set")
        self.minimum, self.maximum = min(training), max(training)

    def transform(self, values):
        span = self.maximum - self.minimum
        return [(value - self.minimum) / span if span else 0.0 for value in values]


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
