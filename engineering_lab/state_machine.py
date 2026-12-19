"""Use explicit allowed transitions for a task lifecycle."""

TRANSITIONS={"pending":{"running","cancelled"},"running":{"completed","failed"},"completed":set(),"failed":set(),"cancelled":set()}

def transition(current,target):
    if target not in TRANSITIONS.get(current,set()):
        raise ValueError("invalid transition")
    return target

def rejects():
    try:
        transition("completed","running")
    except ValueError:
        return True
    return False


def test():
    assert transition("pending","running")=="running"
    assert rejects()


if __name__ == "__main__":
    test()
