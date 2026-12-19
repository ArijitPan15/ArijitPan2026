"""Parse the media type and parameters from a Content-Type header."""

from email.message import Message

def parse_content_type(header):
    message=Message()
    message["Content-Type"]=header
    return message.get_content_type(),dict(message.get_params()[1:])


def test():
    assert parse_content_type("text/plain; charset=utf-8")==("text/plain",{"charset":"utf-8"})
    assert parse_content_type("application/json")==("application/json",{})


if __name__ == "__main__":
    test()
