"""Illustrates how to copy files matching a wildcard, renaming the copies."""

from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def main() -> None:
    """Application entry point."""
    source_path = DATA_DIR / "in" / "132_copying_and_renaming_files"
    destination_path = DATA_DIR / "out" / "132_copying_and_renaming_files"
    prefix_pattern = "photo"
    wildcard = "IMG*.jpg"

    for i, matching_file in enumerate(
        sorted(source_path.glob(wildcard)),
        start=1,
    ):
        dst_path = (
            destination_path / f"{prefix_pattern}_{i:03}{matching_file.suffix}"
        )
        matching_file.copy(dst_path, preserve_metadata=True)
        print(f"{matching_file.name} -> {dst_path.name}")


if __name__ == "__main__":
    main()
