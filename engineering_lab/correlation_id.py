"""Generate UUID-based request identifiers and parse valid identifiers."""

from uuid import uuid4,UUID

def new_request_id():
    return str(uuid4())

def parse_request_id(value):
    return str(UUID(value))


def test():
    assert parse_request_id("12345678-1234-5678-1234-567812345678")=="12345678-1234-5678-1234-567812345678"
    assert UUID(new_request_id()).version==4


if __name__ == "__main__":
    test()
