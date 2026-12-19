"""Build a confusion matrix from an explicit ordered label vocabulary."""

def confusion_matrix(truth,predicted,labels):
    if len(truth)!=len(predicted) or len(labels)!=len(set(labels)):
        raise ValueError("invalid labels")
    positions={label:i for i,label in enumerate(labels)}
    matrix=[[0]*len(labels) for _ in labels]
    for actual,guess in zip(truth,predicted):
        matrix[positions[actual]][positions[guess]]+=1
    return matrix


def test():
    assert confusion_matrix(["a","a","b"],["a","b","b"],["a","b"])==[[1,1],[0,1]]


if __name__ == "__main__":
    test()
