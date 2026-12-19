"""Using issubclass() to check if a class is a subclass of another."""


class Vehicle:
    """A vehicle."""


class Car(Vehicle):
    """A car as a subtype of vehicle."""


def main() -> None:
    """Application entry point."""
    # 1. Basic checks
    # Note that a class is a subclass of itself!
    assert issubclass(Car, Vehicle)
    assert issubclass(Vehicle, Vehicle)
    assert issubclass(Car, Car)
    assert not issubclass(Vehicle, Car)

    # 2. using subclass when you have instances
    vehicle = Vehicle()
    car = Car()
    assert issubclass(car.__class__, Vehicle)
    assert issubclass(Car, vehicle.__class__)
    assert issubclass(car.__class__, vehicle.__class__)

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
