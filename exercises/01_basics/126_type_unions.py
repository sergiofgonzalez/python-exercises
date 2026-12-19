"""Illustrates how to add type hints to type unions."""

lazy from pathlib import Path


def load_model(name: str, cache: Path | None = None) -> None:
    """Print the arguments received."""
    print(f">>> {name = }")
    print(f">>> {cache = }")


def load_model_legacy(name: str, cache: Path | None = None) -> None:
    """Print the arguments received."""
    print(f">>> {name = }")
    print(f">>> {cache = }")


def main() -> None:
    """Application entry point."""
    print(f"{load_model('model_name') = }")
    print(f"{load_model('model_name', Path()) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
