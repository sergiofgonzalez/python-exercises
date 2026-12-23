"""Warm-up properties1: @property with validation.

Make fahrenheit always match celsius (read and write), and reject
temperatures below absolute zero.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

import math

import pytest

MIN_TEMP_CELSIUS = -273.15


class Temperature:
    """Temperature(25).celsius == 25 and .fahrenheit == 77.0.

    Setting .fahrenheit changes .celsius and the other way round.
    A celsius value below -273.15 raises ValueError (also in __init__).

    Attributes:
        celsius: The temperature in degrees Celsius.
        fahrenheit: The temperature in degrees Fahrenheit.

    Raises:
        ValueError: When trying to set a temperature below -273.15 °C
    """

    # Declaring instance variables
    # (will be handled through the properties)
    _celsius: float

    def __init__(self, celsius: float) -> None:
        """Initialize a temperature instance with the given temp in Celsius."""
        self.celsius = celsius

    @staticmethod
    def _to_celsius(fahrenheit: float) -> float:
        """Convert a Fahrenheit temperature to Celsius."""
        return (fahrenheit - 32) * 5 / 9

    @staticmethod
    def _to_fahrenheit(celsius: float) -> float:
        """Convert a Celsius temperature to Fahrenheit."""
        return celsius * 9 / 5 + 32

    @property
    def celsius(self) -> float:
        """Get the temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, celsius: float) -> None:
        """Set the temperature in Celsius.

        Raises:
            ValueError: When trying to set a temperature below -273.15 °C
        """
        if celsius < MIN_TEMP_CELSIUS:
            msg = f"Temperature cannot be set below {MIN_TEMP_CELSIUS} °C"
            raise ValueError(msg)
        self._celsius = celsius

    @property
    def fahrenheit(self) -> float:
        """Get the temperature in Fahrenheit."""
        return self._to_fahrenheit(self.celsius)

    @fahrenheit.setter
    def fahrenheit(self, fahrenheit: float) -> None:
        """Set the temperature in Fahrenheit.

        Raises:
            ValueError: When trying to set a temperature below -273.15 °C
        """
        self.celsius = self._to_celsius(fahrenheit)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_fahrenheit_follows_celsius() -> None:
    """Test the Temperature class and the basic °F and °C logic conversion."""
    t = Temperature(0)
    assert t.fahrenheit == 32  # noqa: PLR2004
    t.celsius = 100
    assert t.fahrenheit == 212  # noqa: PLR2004


def test_set_fahrenheit() -> None:
    """Test the Temperature class when using °F after initialization."""
    t = Temperature(0)
    t.fahrenheit = 212
    assert math.isclose(t.celsius, 100)


def test_validation() -> None:
    """Test the Temperature class when trying to set temp below 0K."""
    with pytest.raises(
        ValueError,
        match="Temperature cannot be set below",
    ):
        Temperature(-300)

    t = Temperature(10)
    with pytest.raises(
        ValueError,
        match="Temperature cannot be set below",
    ):
        t.celsius = -274
    assert t.celsius == 10  # noqa: PLR2004
