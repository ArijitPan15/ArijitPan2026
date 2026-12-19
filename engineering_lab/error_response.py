"""Translate a small domain exception taxonomy into HTTP-shaped error payloads."""

class MissingRecord(Exception):
    pass

class Conflict(Exception):
    pass

def error_response(error):
    if isinstance(error,MissingRecord):
        return 404,{"error":"not_found"}
    if isinstance(error,Conflict):
        return 409,{"error":"conflict"}
    return 500,{"error":"internal_error"}


def test():
    assert error_response(MissingRecord())==(404,{"error":"not_found"})
    assert error_response(RuntimeError("private details"))==(500,{"error":"internal_error"})


if __name__ == "__main__":
    test()
