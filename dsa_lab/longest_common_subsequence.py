"""Calculate the LCS length using rolling DP rows."""

def lcs(left,right):
    row=[0]*(len(right)+1)
    for a in left:
        next_row=[0]
        for j,b in enumerate(right,1):
            next_row.append(row[j-1]+1 if a==b else max(row[j],next_row[-1]))
        row=next_row
    return row[-1]


def test():
    assert lcs("abcde","ace")==3
    assert lcs("","a")==0


if __name__ == "__main__":
    test()
