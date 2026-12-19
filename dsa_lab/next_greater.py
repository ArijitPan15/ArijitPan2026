"""Find the next strictly greater value to the right with a monotonic stack."""

def next_greater(values):
    result=[None]*len(values)
    stack=[]
    for i,value in enumerate(values):
        while stack and values[stack[-1]]<value:
            result[stack.pop()]=value
        stack.append(i)
    return result


def test():
    assert next_greater([2,1,2,4,3])==[4,2,4,None,None]
    assert next_greater([])==[]


if __name__ == "__main__":
    test()
