"""Illustrates how to create a dict with a dictionary generator."""


def main() -> None:
    """Application entry point."""
    s = "jason isaacs"

    # 1. iterative solution to get warmed up
    char_freq_map = {}
    for char in s:
        if char in char_freq_map:
            char_freq_map[char] += 1
        else:
            char_freq_map[char] = 1

    print(char_freq_map)

    assert char_freq_map == {
        " ": 1,
        "j": 1,
        "a": 3,
        "s": 3,
        "o": 1,
        "n": 1,
        "i": 1,
        "c": 1,
    }
    print("-" * 35)

    # 2. now with a dict generator
    char_freq_map = {char: s.count(char) for char in s}
    assert char_freq_map == {
        " ": 1,
        "j": 1,
        "a": 3,
        "s": 3,
        "o": 1,
        "n": 1,
        "i": 1,
        "c": 1,
    }
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
