"""Illustrate how to check the type of a class instance with isinstance()."""


class Vehicle:
    """A vehicle."""


class Car(Vehicle):
    """A car as a subtype of vehicle."""


def main() -> None:
    """Application entry point."""
    vehicle = Vehicle()
    car = Car()

    assert isinstance(vehicle, Vehicle)
    assert isinstance(car, Car)
    assert isinstance(car, Car)
    assert not isinstance(vehicle, Car)

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
