"""Illustrate how to add type hints to dicts."""


def main() -> None:
    """Application entry point."""
    my_dict: dict[str, float] = {"1": 1.0, "2": 2.0}
    print(f"{my_dict = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
