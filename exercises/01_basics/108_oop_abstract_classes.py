"""Illustrates the basics of abstract classes."""

from abc import ABC, abstractmethod
from math import pi
from typing import Self


class Shape(ABC):
    """A geometric shape with the features all shapes share.."""

    __hash__ = None

    @abstractmethod
    def area(self) -> float:
        """Returns the area of the geometric shape."""

    @abstractmethod
    def scale(self, factor: float) -> Self:
        """Returns a new Shape scaled by the given factor."""

    def __mul__(self, factor: float) -> Self:
        """Enables to scale a shape using the syntax Shape() * 2."""
        return self.scale(factor)

    def __rmul__(self, factor: float) -> Self:
        """Enables to scale a shape using the syntax 2 * Shape()."""
        return self.scale(factor)

    def __eq__(self, other: object) -> bool:
        """Checks for equality between this Shape and any other object."""
        if not isinstance(other, Shape):
            return NotImplemented
        return self.__dict__ == other.__dict__

    def __repr__(self) -> str:
        """Returns the developer-facing representation of the shape."""
        class_name = type(self).__name__
        fields = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{class_name}({fields})"


class Rectangle(Shape):
    """A rectangle with width and height that inherits from Shape.

    Attributes:
        width: The rectangle's width.
        height: The rectangle's height.
    """

    def __init__(self, width: float, height: float) -> None:
        """Initializes a Rectangle instance."""
        self.width = width
        self.height = height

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
        """Returns the developer-facing representation of the Square."""
        # it needs an override to hide the fact it inherits from Rectangle
        return f"Square(side={self.side})"


class Circle(Shape):
    """A circle with radius that inherits from Shape.

    Attributes:
        radius: The circle's radius.
    """

    def __init__(self, radius: float) -> None:
        """Initializes a Circle instance."""
        self.radius = radius

    def area(self) -> float:
        """Returns the area of the circle."""
        return pi * self.radius**2

    def scale(self, factor: float) -> Circle:
        """Returns a Circle in which the radius has been scaled by factor."""
        return Circle(self.radius * factor)


def main() -> None:  # noqa: PLR0915
    """Application entry point."""
    ## Shape
    # 0. Shape can't be instantiated
    try:
        # pyrefly: ignore[bad-instantiation]
        Shape()
    except Exception as e:  # noqa: BLE001
        print(f"Expected exception: {e} ({type(e).__name__})")
    else:
        msg = "Shape should be allowed to be instantiated"
        raise AssertionError(msg)

    ## Rectangle
    # 1. Rectangle instantiation
    r_1 = Rectangle(2, 3)
    print("-" * 35)

    # 2. Inherited: Check Rectangle.repr()
    print(f"{r_1 = }")
    # test isn't flaky: __dict__ honors the assignment order in __init__
    assert repr(r_1) == "Rectangle(width=2, height=3)"
    print("-" * 35)

    # 3. check Rectangle.scale()
    r_2 = r_1.scale(2)
    assert r_2.width == 4  # noqa: PLR2004
    assert r_2.height == 6  # noqa: PLR2004
    print(f"{r_2 = }")
    print("-" * 35)

    # 4. check Rectangle.area()
    assert r_1.area() == 6  # noqa: PLR2004
    print("-" * 35)

    # 5. Inherited __eq__
    r_3 = r_1  # aliasing
    r_4 = Rectangle(2, 3)  # Rectangle of same size
    assert r_1 != r_2
    assert r_1 is not r_2
    assert r_1 == r_3
    assert r_1 == r_4
    # identity check
    assert r_1 is r_3
    assert r_1 is not r_4
    print("-" * 35)

    # 6. Inherited __mul__ and __rmul__
    r_5 = 2 * Rectangle(1, 2)
    assert r_5.width == 2  # noqa: PLR2004
    assert r_5.height == 4  # noqa: PLR2004

    ## Square
    # 7. instantiation
    sq_1 = Square(1)
    sq_2 = Square(2)

    # 8. check repr()
    print(f"{sq_1 = }")
    print(f"{sq_2 = }")
    assert repr(sq_1) == "Square(side=1)"
    print("-" * 35)

    # 9. check scale(): scale() requires its own implementation in Square class
    sq_3 = sq_1.scale(3)
    print(f"{sq_3 = }")
    assert sq_3.side == 3  # noqa: PLR2004
    print("-" * 35)

    # 10. check area()
    print(f"{sq_1.area() = }")
    print(f"{sq_2.area() = }")
    print(f"{sq_3.area() = }")
    assert sq_3.area() == 9  # noqa: PLR2004
    print("-" * 35)

    # 11. check equality and identity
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
    # Rectangles and Squares comparison
    r_6 = Rectangle(width=6, height=6)
    sq_6 = Square(side=6)
    assert sq_6 == r_6  # this is ok geometrically, weird in OOP terms :)
    print("-" * 35)

    # 12. check operator overloading for `*`
    sq_7 = 2 * Square(7)
    assert sq_7.side == 14  # noqa: PLR2004
    print("-" * 35)

    ## Circle
    # 13. instantiation
    c_1 = Circle(1)

    # 14. __repr__
    print(f"{c_1 = }")
    assert repr(c_1) == "Circle(radius=1)"
    print("-" * 35)

    # 15. scale()
    c_2 = c_1.scale(2)
    assert c_2.radius == 2  # noqa: PLR2004

    # 16. area()
    assert c_1.area() == pi

    # 17. mul and rmul
    c_3 = 2 * c_1
    c_4 = c_1 * 2
    assert c_3.radius == 2  # noqa: PLR2004
    assert c_4.radius == 2  # noqa: PLR2004

    # 18. equality
    c_5 = Circle(1)
    c_6 = c_1
    assert c_5 == c_1
    assert c_5 is not c_1
    assert c_6 is c_1
    print("=" * 50)


if __name__ == "__main__":
    main()
