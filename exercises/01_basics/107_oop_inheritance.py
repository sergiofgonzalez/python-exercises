"""Illustrates the basics of inheritance."""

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


class Square(Rectangle):
    """A square modeled as a rectangle whose width and height are always equal.

    Attributes:
        side: The square's side, kept in sync with width and height.
    """

    def __init__(self, side: float) -> None:
        """Initializes a Square instance."""
        super().__init__(side, side)

    @property
    def side(self) -> float:
        """Returns this square's side."""
        return self.width

    @side.setter
    def side(self, side: float) -> None:
        """Sets this square's side."""
        self.width = side
        self.height = side

    def scale(self, factor: float) -> Square:
        """Returns a new square scaled by the given factor."""
        return Square(self.side * factor)

    def __repr__(self) -> str:
        """Returns the developer-facing representation of the rectangle."""
        return f"Square(side={self.side})"


def main() -> None:
    """Application entry point."""
    # 0. instantiation
    sq_1 = Square(1)
    sq_2 = Square(2)

    # 1. check repr()
    print(f"{sq_1 = }")
    print(f"{sq_2 = }")
    assert repr(sq_1) == "Square(side=1)"
    print("-" * 35)

    # 2. check scale(): scale() requires its own implementation in Square class
    sq_3 = sq_1.scale(3)
    print(f"{sq_3 = }")
    assert sq_3.side == 3  # noqa: PLR2004
    print("-" * 35)

    # 3. check area()
    print(f"{sq_1.area() = }")
    print(f"{sq_2.area() = }")
    print(f"{sq_3.area() = }")
    assert sq_3.area() == 9  # noqa: PLR2004
    print("-" * 35)

    # 4. check equality and identity
    sq_4 = sq_1  # aliasing
    sq_5 = Square(3)
    assert sq_1 != sq_2  # == for Squares of different side -> False
    assert sq_3 == sq_5  # == Squares of same side -> True
    assert (
        sq_1 is not sq_2
    )  # identity for different Squares of different side -> False
    assert (
        sq_3 is not sq_5
    )  # identity for different Squares of same side -> False
    assert sq_1 is sq_4  # identity for aliased Squares -> True
    print("-" * 35)

    # 5. check operator overloading for `*`: this also requires override
    # because of type hints, or you can silence the type checker
    sq_6 = 2 * Square(3)
    # pyrefly: ignore[missing-attribute]
    assert sq_6.side == 6  # noqa: PLR2004
    print("=" * 50)


if __name__ == "__main__":
    main()
