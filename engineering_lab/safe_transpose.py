"""Transpose rectangular rows and reject ragged input."""

def transpose(rows):
    if not rows:
        return []
    if any(len(row)!=len(rows[0]) for row in rows):
        raise ValueError("ragged matrix")
    return [list(column) for column in zip(*rows)]


def test():
    assert transpose([[1,2,3],[4,5,6]])==[[1,4],[2,5],[3,6]]
    assert transpose([])==[]


if __name__ == "__main__":
    test()
