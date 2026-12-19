"""Find the maximum rectangle area beneath nonnegative histogram bars."""

def largest_rectangle(heights):
    if any(height<0 for height in heights):
        raise ValueError("negative height")
    stack=[]
    best=0
    for right,height in enumerate([*heights,0]):
        start=right
        while stack and stack[-1][1]>height:
            start,previous=stack.pop()
            best=max(best,(right-start)*previous)
        stack.append((start,height))
    return best


def test():
    assert largest_rectangle([2,1,5,6,2,3])==10
    assert largest_rectangle([])==0


if __name__ == "__main__":
    test()
