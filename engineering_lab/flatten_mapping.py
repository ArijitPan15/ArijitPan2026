"""Flatten nested dictionaries into tuple-keyed paths without delimiter ambiguity."""

def flatten(mapping,prefix=()):
    result={}
    for key,value in mapping.items():
        path=(*prefix,key)
        if isinstance(value,dict) and value:
            result.update(flatten(value,path))
        else:
            result[path]=value
    return result


def test():
    assert flatten({"a":{"b":1},"a.b":2})=={("a","b"):1,("a.b",):2}
    assert flatten({"x":{}})=={("x",):{}}


if __name__ == "__main__":
    test()
