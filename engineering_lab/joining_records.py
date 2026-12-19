"""Join records through a hash index rather than quadratic nested loops."""

def join_records(left,right,left_key,right_key):
    index={}
    for row in right:
        key=row[right_key]
        index.setdefault(key,[]).append(row)
    result=[]
    for row in left:
        for related in index.get(row[left_key],()):
            result.append((row,related))
    return result


def test():
    assert join_records([{"id":1},{"id":2}],[{"owner":1,"x":"a"},{"owner":1,"x":"b"}],"id","owner")==[({"id":1},{"owner":1,"x":"a"}),({"id":1},{"owner":1,"x":"b"})]


if __name__ == "__main__":
    test()
