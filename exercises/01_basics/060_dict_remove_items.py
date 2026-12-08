"""Illustrates the different ways of removing keys from a dict."""

from pprint import pprint


def main() -> None:
    """Application entry point."""
    jason = {
        "name": "jason",
        "age": 59,
        "job": "actor",
        "city": "London",
        "nationality": "UK",
    }

    pprint(jason)
    print("-" * 35)

    # 1. removing a key with the del operator
    assert "age" in jason
    del jason["age"]
    assert "age" not in jason
    print("-" * 35)

    # 2. you can use pop() to get the value and remove the key from the dict
    value = jason.pop("city")
    print(f"key='city'; {value =}")
    assert "city" not in jason
    print("-" * 35)

    # 3. popitem() gets the (k, v) items from a dict, one at a time
    key, value = jason.popitem()
    print(f"{key = }; {value = }")
    assert key not in jason
    print("-" * 30)

    # 4. clear() clears out the whole dict
    pprint(jason)
    jason.clear()
    pprint(jason)
    print("=" * 50)


if __name__ == "__main__":
    main()
