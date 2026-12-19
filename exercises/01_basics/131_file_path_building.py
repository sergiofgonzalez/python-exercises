"""Illustrates how to build paths with pathlib."""

from pathlib import Path


def main() -> None:
    """Application entry point."""
    # / is overloaded in pathlib, which allows this fluent syntax when building
    #  paths:
    path = Path("path") / "to" / "file.ext"
    print(f"{path = } ({type(path).__name__})")
    print("=" * 50)


if __name__ == "__main__":
    main()
