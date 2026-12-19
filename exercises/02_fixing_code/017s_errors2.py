"""Warm-up errors2: custom exceptions and raise ... from.

Make InsufficientFundsError a useful exception, and chain ConfigError to the
original error.
"""

import json

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the account balance.

    Raised by Account.withdraw. Must have .balance and .amount attributes,
    and str(error) must mention both numbers.

    Attributes:
        balance: The balance at the time of the withdrawal.
        amount: The amount requested.
    """

    def __init__(self, balance: float, amount: float) -> None:
        """Initialize the error with the balance and the requested amount."""
        super().__init__(
            f"Insufficient funds: amount requested is {amount:,.2f} "
            f"but balance was {balance:,.2f}."
        )
        self.balance = balance
        self.amount = amount


class ConfigError(Exception):
    """Raised when configuration text can't be parsed."""


class Account:
    """A financial account that tracks a balance and allows withdrawals.

    Attributes:
        balance: The current balance.
    """

    def __init__(self, balance: float) -> None:
        """Initialize an account with an initial balance."""
        self.balance = balance

    def withdraw(self, amount: float) -> float:
        """Withdraw an amount from the account.

        Arguments:
            amount: The amount to withdraw.

        Returns:
            The remaining balance.

        Raises:
            InsufficientFundsError: if amount exceeds the balance.
        """
        if amount > self.balance:
            raise InsufficientFundsError(balance=self.balance, amount=amount)
        self.balance -= amount
        return self.balance


def load_config(text: str) -> object:
    """Parse configuration text as a JSON object.

    Bad JSON -> ConfigError, chained to the original error with
    `raise ... from ...` (so error.__cause__ is the JSONDecodeError).

    Args:
        text: The JSON text to parse.

    Returns:
        The parsed value.

    Raises:
        ConfigError: if text isn't valid JSON. The original JSONDecodeError is
            chained as its __cause__.
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        msg = "invalid config"
        raise ConfigError(msg) from e


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_withdraw_ok() -> None:
    """Test the Account.withdraw() method happy path."""
    assert Account(100).withdraw(30) == 70  # noqa: PLR2004


def test_insufficient_funds() -> None:
    """Test the Account.withdraw() method error path."""
    account = Account(50)
    with pytest.raises(InsufficientFundsError) as exc_info:
        account.withdraw(80)
    error = exc_info.value
    assert (error.balance, error.amount) == (50, 80)
    assert "50" in str(error)
    assert "80" in str(error)
    assert account.balance == 50  # noqa: PLR2004


def test_config_error_is_chained() -> None:
    """Test the load_config() function chains the underlying exception."""
    assert load_config('{"a": 1}') == {"a": 1}
    with pytest.raises(ConfigError) as exc_info:
        load_config("{not json")
    assert isinstance(exc_info.value.__cause__, json.JSONDecodeError)
