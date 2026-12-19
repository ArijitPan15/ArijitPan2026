"""Export ordered columns with CSV quoting handled by the standard library."""

import csv
import io

def export_csv(records,columns):
    buffer=io.StringIO(newline="")
    writer=csv.DictWriter(buffer,fieldnames=columns,extrasaction="ignore")
    writer.writeheader()
    writer.writerows(records)
    return buffer.getvalue()


def test():
    assert list(csv.reader(io.StringIO(export_csv([{"id":1,"name":"a,b","private":0}],["id","name"]))))==[["id","name"],["1","a,b"]]


if __name__ == "__main__":
    test()
