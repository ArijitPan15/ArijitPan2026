"""Generate consecutive word tuples for simple text feature extraction."""

def ngrams(words,n):
    if n<1:
        raise ValueError("n must be positive")
    return [tuple(words[i:i+n]) for i in range(len(words)-n+1)]


def test():
    assert ngrams(["python","backend","api"],2)==[("python","backend"),("backend","api")]
    assert ngrams(["one"],2)==[]


if __name__ == "__main__":
    test()
