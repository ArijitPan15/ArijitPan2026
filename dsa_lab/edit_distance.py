"""Compute Levenshtein distance using one dynamic-programming row."""

def edit_distance(left,right):
    row=list(range(len(right)+1))
    for i,a in enumerate(left,1):
        next_row=[i]
        for j,b in enumerate(right,1):
            next_row.append(min(next_row[-1]+1,row[j]+1,row[j-1]+(a!=b)))
        row=next_row
    return row[-1]


def test():
    assert edit_distance("kitten","sitting")==3
    assert edit_distance("","abc")==3


if __name__ == "__main__":
    test()
