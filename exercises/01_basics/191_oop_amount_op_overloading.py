"""Demonstrate how to implement operator overloading on an Amount class."""


class Amount:
    """An object with an amount and its corresponding currency.

    Attributes:
        amount: The amount as a float.
        currency: The corresponding currency as a string.
    """

    def __init__(self, amount: float, currency: str) -> None:
        """Initialize an instance with an amount and corresponding currency."""
        self.amount = amount
        self.currency = currency

    def __gt__(self, other: object) -> bool:
        """Return whether this amount is greater than other.

        Compares this amount with other if they are amounts and with the same
        currency. Otherwise, if comparing an Amount with something different
        NotImplemented is returned; if comparing two Amounts of different
        currencies a ValueError is raised.

        Raises:
            ValueError: If currencies differ
        """
        if not isinstance(other, Amount):
            return NotImplemented
        if self.currency != other.currency:
            msg = f"Can't compare {self.currency} to {other.currency}"
            raise ValueError(msg)
        return self.amount > other.amount


def main() -> None:
    """Application entry point."""
    # 1. Checking when different object types
    amount1 = Amount(100, "€")
    amount2 = 100.0
    try:
        amount1 > amount2  # noqa: B015
    except Exception as e:  # noqa: BLE001
        print(f"Expected exception caught: {e!r}")
    finally:
        print(">>> will continue")
    print("-" * 35)

    # 2. Check when same type, different currencies
    amount1 = Amount(100, "€")
    amount2 = Amount(100, "$")
    try:
        amount1 > amount2  # noqa: B015
    except ValueError as e:
        print(f"Expected exception caught: {e!r}")
    finally:
        print(">>> will continue")
    print("-" * 35)

    # 3. Check same type and currency, amount1.amount < amount2.amount
    amount1 = Amount(100, "€")
    amount2 = Amount(200, "€")
    print(f"{amount1 > amount2 = }")
    assert not (amount1 > amount2)
    print("-" * 35)

    # 4. Check same type and currency, amount1.amount > amount2.amount
    amount1 = Amount(100, "€")
    amount2 = Amount(50, "€")
    print(f"{amount1 > amount2 = }")
    assert amount1 > amount2
    print("-" * 35)

    # 5. Note that < also works automagically:
    # Python tries amount2.__lt__(amount1), then falls back to
    # amount1.__gt__(amount2)  # noqa: ERA001
    amount1 = Amount(100, "€")
    amount2 = Amount(50, "€")
    print(f"{amount2 < amount1 = }")
    assert amount2 < amount1
    print("-" * 50)


if __name__ == "__main__":
    main()
