"""Python's exception hierarchy."""


class Task:
    """A ToDo task with a title."""

    def __init__(self, title: str) -> None:
        """Initialize the task with the title."""
        if isinstance(title, str):
            self.title = title
        else:
            msg = "Please instantiate Task providing a string as its title"
            raise TypeError(msg)

    def __repr__(self) -> str:
        """Return a developer facing representation of the task."""
        return f"Task(title={self.title})"


def main() -> None:
    """Application entry point."""
    # 1. Happy path with no try-except
    task = Task("Laundry")
    print(f"{task = }")
    print("-" * 35)

    # 2. Forcing the TypeError
    try:
        # pyrefly: ignore[bad-argument-type]
        task = Task(123)
    except TypeError as e:
        print(f"Error found initializing task: {e}")
    print("=" * 50)


if __name__ == "__main__":
    main()
