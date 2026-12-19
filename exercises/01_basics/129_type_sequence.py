"""Using the sequence type."""

lazy from collections.abc import Sequence


def print_sequence_elems(sequence: Sequence[object]) -> None:
    """Print the elements in the sequence."""
    for i, elem in enumerate(sequence):
        print(f"{i:<3}: {elem}")


def main() -> None:
    """Application entry point."""
    print_sequence_elems(["uno", "dos", "tres", "catorce"])
    print("=" * 50)


if __name__ == "__main__":
    main()
