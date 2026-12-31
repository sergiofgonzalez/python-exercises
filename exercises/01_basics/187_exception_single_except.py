"""Illustrate how to use a single except block to catch multiple exceptions."""


def process_task(text: str) -> str:
    """Parse 'title,urgency' and set both on a string, which raises AttributeError."""  # noqa: E501
    fields = text.split(",")
    title = fields[0]
    # if the conversion fails, ValueError will be triggered
    urgency = int(fields[1])

    # this is wrong, but it is what the exercise demands
    pending_task: str = ""
    # pyrefly: ignore[bad-assignment]
    pending_task.title = title  # This will trigger an AttributeError
    # pyrefly: ignore[missing-attribute]
    pending_task.urgency = urgency
    return pending_task


def main() -> None:
    """Application entry point."""
    # 1. Sending well-crafted text raises AttributeError
    try:
        process_task("Do Homework,1")
    except (AttributeError, ValueError) as e:
        print(f"Error found: {e!r}")
    print("-" * 35)

    # 2. Sending a non-numeric urgency should raise a ValueError
    try:
        process_task("Do Homework,a")
    except (AttributeError, ValueError) as e:
        print(f"Error found: {e!r}")
    print("=" * 50)


if __name__ == "__main__":
    main()
