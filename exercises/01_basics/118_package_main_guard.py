"""Illustrates the concept of __main__ guard in modules."""

# kept for its potential side-effects
import utils.db_module  # noqa: F401


def main() -> None:
    """Application entry point."""
    print("Importing the module does not execute the __main__ guard")
    print("=" * 50)


if __name__ == "__main__":
    main()
