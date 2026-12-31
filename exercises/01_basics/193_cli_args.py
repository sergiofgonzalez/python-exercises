"""Illustrate how to handle arguments in CLI programs."""

import sys

EXPECTED_ARGS_COUNT = 3


def main() -> None:
    """Application entry point."""
    print(f"{len(sys.argv) = }")
    if len(sys.argv) != EXPECTED_ARGS_COUNT + 1:
        sys.exit(f"Error: expected {EXPECTED_ARGS_COUNT} argument(s)")

    # argv[0] is the script itself, the args are placed in
    # 1..EXPECTED_ARGS_COUNT
    print(f"{sys.argv = }")
    for i, arg in enumerate(sys.argv):
        print(f"{i} : {arg}")

    print("=" * 50)


if __name__ == "__main__":
    main()
