"""Illustrates the use of input() and getpass()."""

# A vault that keeps usernames and their favorite color (as a secret).
from getpass import getpass

VAULT = frozendict({"inma": "blue", "adri": "red", "mary": "pink"})

MAX_ATTEMPTS = 3


def main() -> None:
    """Application entry point."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"Try {attempt}/{MAX_ATTEMPTS}:")
        username = input("Type your username: ")
        fave_color = getpass("Type your favorite color (hidden): ")
        if VAULT.get(username.lower()) == fave_color.lower():
            print(f"Hello, {username}! You're in!")
            break
        print()
    else:
        # only runs when the loop finishes without a break
        print("You're not in and your account is locked!")


if __name__ == "__main__":
    main()
