"""Warm-up dataclasses1: dataclasses: default_factory, frozen.

This file doesn't even import yet. Fix the dataclasses.
"""

from dataclasses import FrozenInstanceError, dataclass, field

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


@dataclass
class Order:
    """Order(1) has its own empty items list; Order(1, ["x"]) keeps the given list.

    Attributes:
        id: The order id.
        items: The list of items of the order.
    """  # noqa: E501

    id: int
    items: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Money:
    """Immutable: assigning .amount raises FrozenInstanceError. Usable as a dict key.

    Attributes:
        amount: The amount of money.
        currency: The currency of the amount.
    """  # noqa: E501

    amount: int
    currency: str


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_order_items_are_independent() -> None:
    """Test that Order items are independent."""
    a, b = Order(1), Order(2)
    a.items.append("x")
    assert b.items == []
    assert Order(3, ["y"]).items == ["y"]


def test_order_generated_methods() -> None:
    """Test the Order generated methods __init__ and repr()."""
    assert Order(1) == Order(1)
    assert repr(Order(1)) == "Order(id=1, items=[])"


def test_money_is_frozen_and_hashable() -> None:
    """Test the Money dataclass ensuring it's Frozen and hashable."""
    m = Money(100, "USD")
    with pytest.raises(FrozenInstanceError):
        # pyrefly: ignore[read-only]
        m.amount = 5
    assert {m: "ok"}[Money(100, "USD")] == "ok"
