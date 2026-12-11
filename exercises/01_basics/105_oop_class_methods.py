"""Illustrates the basics of class methods."""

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
    r_1 = Rectangle(2, 4)
    r_2 = Rectangle(1, 2)

    # 1. check repr()
    print(f"{r_1 = }")
    print(f"{r_2 = }")
    print("-" * 35)

    # 2. check scale()
    r_3 = r_2.scale(2)
    print(f"{r_3 = }")
    print("-" * 35)

    # 3. check area()
    print(f"{r_1.area() = }")
    print(f"{r_2.area() = }")
    print(f"{r_3.area() = }")
    print("-" * 35)

    # 4. check equality and identity
    r_4 = r_1  # aliasing
    assert r_1 != r_2
    assert r_1 == r_3
    assert r_1 == r_4
    assert r_1 is not r_2
    assert r_1 is not r_3
    assert r_1 is r_4
    print("-" * 35)

    # 5. check operator overloading for `*`
    r_5 = 2 * Rectangle(2, 3)
    assert r_5.width == 4  # noqa: PLR2004
    assert r_5.height == 6  # noqa: PLR2004

    r_6 = Rectangle(3, 2) * 2
    assert r_6.width == 6  # noqa: PLR2004
    assert r_6.height == 4  # noqa: PLR2004
    print("-" * 35)

    # 6. check the square() class method
    sq_1 = Rectangle.square(2)
    assert sq_1.width == 2  # noqa: PLR2004
    assert sq_1.height == 2  # noqa: PLR2004
    assert isinstance(sq_1, Rectangle)

    print("=" * 50)


if __name__ == "__main__":
    main()
