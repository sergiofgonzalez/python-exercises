"""Illustrates the __dict__ property on classes and class instances."""

from pprint import pprint
from typing import Self


class Rectangle:
    """A rectangle with width and height.

    Attributes:
        width: The rectangle's width.
        height: The rectangle's height.
    """

    __hash__ = None  # explicitly unhashable

    def __init__(self, width: float, height: float) -> None:
        """Initializes a Rectangle instance."""
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side: float) -> Self:
        """Creates a square, a Rectangle with equal width and height."""
        return cls(side, side)

    def scale(self, factor: float) -> Rectangle:
        """Returns a new rectangle scaled by the given factor.

        Args:
            factor: Multiplier applied to both width and height.

        Returns:
            A new Rectangle. This one is left unchanged.
        """
        return Rectangle(self.width * factor, self.height * factor)

    def area(self) -> float:
        """Returns the area of the rectangle, in square units of its sides."""
        return self.width * self.height

    def __mul__(self, factor: int) -> Rectangle:
        """Enables Rectangle(2, 3) * 2 to scale a Rectangle."""
        return self.scale(factor)

    def __rmul__(self, factor: int) -> Rectangle:
        """Enables 2 * Rectangle(2, 3) to scale a Rectangle."""
        return self.scale(factor)

    def __eq__(self, other: object) -> bool:
        """Checks for equality between this Rectangle and any other object."""
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.width == other.width and self.height == other.height

    def __repr__(self) -> str:
        """Returns the developer-facing representation of the rectangle."""
        return f"Rectangle(width={self.width}, height={self.height})"


def main() -> None:
    """Application entry point."""
    r = Rectangle(2, 4)
    print(f"{r.__dict__ = }")
    pprint(Rectangle.__dict__)

    print("=" * 50)


if __name__ == "__main__":
    main()
