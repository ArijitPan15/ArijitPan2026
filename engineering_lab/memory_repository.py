"""Demonstrate CRUD operations through a small in-memory repository."""

class Repository:
    def __init__(self):
        self.records={}
        self.next_id=1
    def create(self,name):
        identifier=self.next_id
        self.next_id+=1
        self.records[identifier]=name
        return identifier
    def get(self,identifier):
        return self.records[identifier]
    def update(self,identifier,name):
        if identifier not in self.records:
            raise KeyError(identifier)
        self.records[identifier]=name
    def delete(self,identifier):
        del self.records[identifier]

def scenario():
    repo=Repository()
    key=repo.create("initial")
    repo.update(key,"updated")
    value=repo.get(key)
    repo.delete(key)
    return value,repo.records


def test():
    assert scenario()==("updated",{})


if __name__ == "__main__":
    test()
