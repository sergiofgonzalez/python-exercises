"""Warm-up classes1: __init__, attributes, __repr__.

Fix Point and add a __repr__.
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


class Point:
    """A point in the 2D plane.

    Point(3, 4) has .x and .y, repr(Point(3, 4)) == "Point(x=3, y=4)",
    and p.distance_to(other) is the straight-line distance.

    Attributes:
        x: The horizontal coordinate of the point.
        y: The vertical coordinate of the point.
    """

    def __init__(self, x: int, y: int) -> None:
        """Initialize a point with its x and y coordinates."""
        self.x = x
        self.y = y

    def distance_to(self, other: Point) -> float:
        """Return the distance between this point and the one given.

        Args:
            other: The point to calculate the distance to.
        """
        return ((other.x - self.x) ** 2 + (other.y - self.y) ** 2) ** 0.5

    def __repr__(self) -> str:
        """Return the developer-facing version of the point."""
        class_name = type(self).__name__
        fields = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{class_name}({fields})"


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_attributes() -> None:
    """Test the class instantiation and attributes of Point."""
    p = Point(3, 4)
    assert (p.x, p.y) == (3, 4)


def test_repr() -> None:
    """Test the Point's repr() implementation."""
    assert repr(Point(3, 4)) == "Point(x=3, y=4)"
    assert str([Point(1, 2)]) == "[Point(x=1, y=2)]"


def test_distance() -> None:
    """Test the distance_to() function."""
    assert Point(0, 0).distance_to(Point(3, 4)) == 5.0  # noqa: PLR2004
    assert Point(1, 1).distance_to(Point(4, 5)) == 5.0  # noqa: PLR2004
