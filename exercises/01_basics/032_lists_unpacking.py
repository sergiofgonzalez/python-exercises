"""Illustrates how to use `_` while unpacking."""


def main() -> None:
    """Application entry point."""
    task = (1001, "Laundry", "Wash Clothes", "completed")
    task_id, *_, status = task
    assert task_id == 1001  # noqa: PLR2004
    assert status == "completed"


if __name__ == "__main__":
    main()
