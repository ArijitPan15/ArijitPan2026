"""Use Decimal to avoid binary rounding for monetary examples."""

from decimal import Decimal, ROUND_HALF_UP

def total_amount(unit_price, quantity):
    """Multiply a string price by an integer and round to cents.

    >>> total_amount("19.995", 2)
    Decimal('39.99')
    >>> total_amount("0.10", 3)
    Decimal('0.30')
    """
    price = Decimal(unit_price)
    if not price.is_finite() or price < 0 or not isinstance(quantity, int) or quantity < 0:
        raise ValueError("invalid price or quantity")
    return (price * quantity).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
