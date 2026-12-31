"""Illustrate the basics of argparse to create simple CLI apps."""

import argparse


def main() -> None:
    """Application entry point."""
    # 1. Get an ArgumentParser instance
    parser = argparse.ArgumentParser(
        description="This script returns a greeting",
        epilog="Example: %(prog)s -n Alice -t formal",
    )

    # 2. Add the arguments
    # a) -n/--name is a required argument
    parser.add_argument(
        "-n",
        "--name",
        dest="person_name",
        required=True,
        help="Name of the person to greet",
    )
    # b) -t/--type is an optional argument
    parser.add_argument(
        "-t",
        "--type",
        choices=["formal", "informal", "friendly"],
        default="friendly",
        help="Type of the message. Defaults to friendly.",
    )

    # 3. Parse the arguments
    args = parser.parse_args()

    # 4. Implement the program logic
    match args.type:
        case "formal":
            print(f"How do you do, {args.person_name}?")
        case "informal":
            print(f"Hello, {args.person_name}!")
        case "friendly":
            print(f"Heeey, {args.person_name}!!!")
        case _:
            msg = f"Unexpected message type {args.type!r}"
            raise ValueError(msg)

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
