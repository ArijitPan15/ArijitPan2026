"""Capture previous values so a reversible state update can be undone."""

class Rename:
    def __init__(self,record,name):
        self.record=record
        self.name=name
        self.previous=None
        self.applied=False
    def execute(self):
        if self.applied:
            raise RuntimeError("already applied")
        self.previous=self.record["name"]
        self.record["name"]=self.name
        self.applied=True
    def undo(self):
        if not self.applied:
            raise RuntimeError("not applied")
        self.record["name"]=self.previous
        self.applied=False

def scenario():
    record={"name":"old"}
    command=Rename(record,"new")
    command.execute()
    changed=record["name"]
    command.undo()
    return changed,record["name"]


def test():
    assert scenario()==("new","old")


if __name__ == "__main__":
    test()
