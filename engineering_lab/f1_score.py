"""Compute binary F1 directly from true positives, false positives, and false negatives."""

def f1_score(tp,fp,fn):
    if min(tp,fp,fn)<0:
        raise ValueError("negative count")
    denominator=2*tp+fp+fn
    return 2*tp/denominator if denominator else 0.0


def test():
    assert f1_score(2,1,1)==2/3
    assert f1_score(0,0,0)==0.0


if __name__ == "__main__":
    test()
