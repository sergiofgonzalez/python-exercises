"""Illustrates the basics of classes."""


class Duck:
    """A duck that can quack."""

    def quack(self) -> None:
        """Makes the duck quack."""
        print("Duck.quack()")


def main() -> None:
    """Application entry point."""
    duck = Duck()
    duck.quack()
    print("=" * 50)


if __name__ == "__main__":
    main()
