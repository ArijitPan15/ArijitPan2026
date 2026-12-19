"""Build a minimal explicit log-event object from approved fields."""

import json

def log_event(event,request_id,status):
    return json.dumps({"event":event,"request_id":request_id,"status":status},sort_keys=True)


def test():
    assert json.loads(log_event("request_done","abc",200))=={"event":"request_done","request_id":"abc","status":200}


if __name__ == "__main__":
    test()
