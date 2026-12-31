"""Refund calculation."""

from .models import Order
from .pricing import with_tax

REFUND_WINDOW_DAYS = 30


def refund_total(order: Order, percent: int) -> int:
    """Return the refund for a share of an order, tax included, in cents."""
    return with_tax(order.total_cents * percent // 100)


def can_refund(days_since_purchase: int) -> bool:
    """Tell whether the order is still inside the refund window."""
    return days_since_purchase < REFUND_WINDOW_DAYS


def split_refund(order: Order, parts: int) -> list[int]:
    """Split a full refund into equal parts, in cents."""
    total = refund_total(order, 100)
    return [total // parts for _ in range(parts)]
