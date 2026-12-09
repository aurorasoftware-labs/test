"""Small invoice calculator used for an intentionally faulty repair demo."""


def invoice_total(line_items: list[tuple[float, int]], discount_percent: float = 0) -> float:
    """Return the invoice total after a percentage discount, rounded to cents."""
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    subtotal = sum(price * quantity for price, quantity in line_items)
    return round(subtotal - discount_percent, 2)
