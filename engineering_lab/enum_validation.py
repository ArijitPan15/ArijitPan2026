"""Represent a finite set of order states with an enum."""

from enum import Enum

class OrderStatus(str,Enum):
    PENDING="pending"
    PAID="paid"
    REFUNDED="refunded"

def parse_status(value):
    return OrderStatus(value.strip().lower())

def rejects():
    try:
        parse_status("unexpected")
    except ValueError:
        return True
    return False


def test():
    assert parse_status(" PAID ") is OrderStatus.PAID
    assert rejects()


if __name__ == "__main__":
    test()
