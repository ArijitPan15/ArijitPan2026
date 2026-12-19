"""Swap calculation behavior without changing the calling service."""

def cart_total(items,discount):
    subtotal=sum(price*quantity for price,quantity in items)
    return discount(subtotal)

def no_discount(total):
    return total

def ten_percent_off(total):
    return total-(total//10)


def test():
    assert cart_total([(100,2),(50,2)],no_discount)==300
    assert cart_total([(100,2),(50,2)],ten_percent_off)==270


if __name__ == "__main__":
    test()
