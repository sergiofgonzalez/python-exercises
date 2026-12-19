"""Illustrates Python's convention for private fields."""


class Vehicle:
    """A vehicle with a protected wheel count and a private engine flag."""

    def __init__(self, num_wheels: int, has_engine: bool) -> None:  # noqa: FBT001
        """Initialize a vehicle."""
        self._num_wheels = num_wheels
        self.__has_engine = has_engine

    def __repr__(self) -> str:
        """Return a developer-facing representation of a vehicle."""
        class_name = type(self).__name__
        fields = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{class_name}({fields})"


class Car(Vehicle):
    """A vehicle with fout wheels and an engine."""

    def __init__(self) -> None:
        """Initialize a car with four wheels and an engine."""
        super().__init__(num_wheels=4, has_engine=True)

    def print_state(self) -> None:
        """Print car's state as seen from a subclass.

        `_num_wheels` is readable, but `__has_engine` raises an AttributeError.
        """
        print("Printing car state:")
        print(f"{self._num_wheels = }")
        try:
            # pyrefly: ignore[no-access]
            print(f"{self.__has_engine = }")
        except Exception as e:  # noqa: BLE001
            print(f"Expected error caught: {type(e).__name__}: {e}")


def main() -> None:
    """Application entry point."""
    car = Car()
    car.print_state()


if __name__ == "__main__":
    main()
