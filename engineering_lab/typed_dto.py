"""Map an immutable object to an explicit JSON-compatible DTO."""

from dataclasses import dataclass,asdict

@dataclass(frozen=True)
class Product:
    id:int
    name:str
    in_stock:bool

def serialize(product):
    return asdict(product)


def test():
    assert serialize(Product(1,"Pen",True))=={"id":1,"name":"Pen","in_stock":True}


if __name__ == "__main__":
    test()
