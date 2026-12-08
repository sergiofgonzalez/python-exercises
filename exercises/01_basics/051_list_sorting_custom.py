"""Illustrates how to do custom sorting with lists."""


def main() -> None:
    """Application entry point."""
    mates = ["Eloy", "carlos", "Antonio", "ascen", "gloria"]

    # 1. default sorting
    sorted_mates = sorted(mates)
    print(f"{sorted_mates =}")
    assert sorted_mates == ["Antonio", "Eloy", "ascen", "carlos", "gloria"]
    print("-" * 35)

    # 2. custom sorting that ignores capitalization
    sorted_mates = sorted(mates, key=lambda mate: mate.lower())
    print(f"{sorted_mates =}")
    assert sorted_mates == ["Antonio", "ascen", "carlos", "Eloy", "gloria"]
    print("=" * 50)


if __name__ == "__main__":
    main()
