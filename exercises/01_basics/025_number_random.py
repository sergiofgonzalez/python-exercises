"""Using random to generate random numbers."""

from random import randint, uniform


def main() -> None:
    """Application entry point."""
    random_int = randint(0, 10)  # noqa: S311
    random_fp = uniform(7.5, 10.5)  # noqa: S311

    print(f"random int: {random_int}")
    print(f"random floating-point: {random_fp}")
    print(f"{'done':=^50}")


if __name__ == "__main__":
    main()
