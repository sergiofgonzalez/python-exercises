"""Illustrates how to copy a dict."""


def main() -> None:
    """Application entry point."""
    spain = {
        "name": "Spain",
        "capital": "Madrid",
    }

    # 1. copy the dictionary using the copy method
    spain_copy = spain.copy()
    assert spain == spain_copy

    # 2. mutating the copied dict
    spain_copy["capital"] = "León"
    print(f"{spain = }")
    print(f"{spain_copy = }")

    # 3. checking memory addresses are different with id()
    print(f"{'id(spain)':<15} = {id(spain):#x}")
    print(f"{'id(spain_copy)':<15} = {id(spain_copy):#x}")

    # Note that it can't be aligned using =, but the format spec supports it
    print(f"{id(spain) = :<#15x}")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
