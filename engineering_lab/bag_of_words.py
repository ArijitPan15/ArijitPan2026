"""Fit a token vocabulary and count features in a consistent column order."""

from collections import Counter

class BagOfWords:
    def __init__(self,documents):
        self.vocabulary=sorted({word for doc in documents for word in doc})
    def transform(self,document):
        counts=Counter(document)
        return [counts[word] for word in self.vocabulary]


def test():
    assert BagOfWords([["a","b"],["b","c"]]).transform(["b","b","x"])==[0,2,0]
    assert BagOfWords([]).transform(["a"])==[]


if __name__ == "__main__":
    test()
