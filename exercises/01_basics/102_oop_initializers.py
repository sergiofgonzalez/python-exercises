"""Illustrates how to define initializers."""


class Duck:
    """A named, colored duck that can quack.

    Attributes:
        name: The duck's display name.
        color: The duck's color.
    """

    def __init__(self, name: str, color: str) -> None:
        """Initializes a duck instance.

        Args:
            name: The duck's display name.
            color: The duck's color.
        """
        self.name = name
        self.color = color

    def quack(self) -> None:
        """Makes the duck quack by printing a message to stdout."""
        print(f"The {self.color} duck named {self.name} says: quack!")


def main() -> None:
    """Application entry point."""
    daffy = Duck("Daffy", "black")
    daffy.quack()
    print(f"{daffy.name = }; {daffy.color = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
