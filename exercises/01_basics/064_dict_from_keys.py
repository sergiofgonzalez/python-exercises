"""Using dict.from_keys to create a dictionary with keys given in a list."""

from pprint import pprint


def main() -> None:
    """Application entry point."""
    keys = ["status", "urgency", "content"]

    # 1. No default value given, set the values as None
    tasks = dict.fromkeys(keys)
    pprint(tasks)

    # 2. You can pas a default value
    tasks = dict.fromkeys(keys, "N/A")
    pprint(tasks)
    print("=" * 50)


if __name__ == "__main__":
    main()
