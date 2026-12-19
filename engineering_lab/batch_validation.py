"""Report row-level validation errors without silently dropping which rows failed."""

def validate_rows(rows):
    accepted=[]
    errors=[]
    for index,row in enumerate(rows):
        name=row.get("name")
        if not isinstance(name,str) or not name.strip():
            errors.append({"index":index,"error":"invalid name"})
        else:
            accepted.append({"name":name.strip()})
    return accepted,errors


def test():
    assert validate_rows([{"name":" A "},{"name":""},{"name":"B"}])==([{"name":"A"},{"name":"B"}],[{"index":1,"error":"invalid name"}])


if __name__ == "__main__":
    test()
