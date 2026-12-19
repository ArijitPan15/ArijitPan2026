"""Find the waiting time until each next warmer observation."""

def warmer_days(temperatures):
    result=[0]*len(temperatures)
    stack=[]
    for index,value in enumerate(temperatures):
        while stack and temperatures[stack[-1]]<value:
            earlier=stack.pop()
            result[earlier]=index-earlier
        stack.append(index)
    return result


def test():
    assert warmer_days([73,74,75,71,69,72,76,73])==[1,1,4,2,1,1,0,0]


if __name__ == "__main__":
    test()
