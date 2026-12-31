"""Illustrate the basics of regex quantifiers."""

import re


def main() -> None:
    """Application entry point."""
    test_str = "h hi hii hiii hiiii"

    # 1. "hi?" -> 'h' followed by zero or one 'i'; greedy
    assert re.findall(r"hi?", test_str) == ["h", "hi", "hi", "hi", "hi"]
    print(f"{re.findall(r"hi?", test_str) = }")
    print("-" * 35)

    # 2. "hi*" -> 'h' followed by zero or more 'i'; greedy
    assert re.findall(r"hi*", test_str) == ["h", "hi", "hii", "hiii", "hiiii"]
    print(f"{re.findall(r"hi*", test_str) = }")
    print("-" * 35)

    # 3. "hi+" -> 'h' followed by one or more 'i'; greedy
    assert re.findall(r"hi+", test_str) == ["hi", "hii", "hiii", "hiiii"]
    print(f"{re.findall(r"hi+", test_str) = }")
    print("-" * 35)

    # 4. "hi{3}" -> 'h' followed by exactly three 'i'
    assert re.findall(r"hi{3}", test_str) == ["hiii", "hiii"]
    print(f"{re.findall(r"hi{3}", test_str) = }")
    print("-" * 35)

    # 5. "hi{2,3}" -> 'h' followed by two to three 'i'; greedy
    assert re.findall(r"hi{2,3}", test_str) == ["hii", "hiii", "hiii"]
    print(f"{re.findall(r"hi{2,3}", test_str) = }")
    print("-" * 35)

    # 6. "hi{2,}" -> 'h' followed by two or more 'i'; greedy
    assert re.findall(r"hi{2,}", test_str) == ["hii", "hiii", "hiiii"]
    print(f"{re.findall(r"hi{2,}", test_str) = }")
    print("-" * 35)

    # 7. "hi??" -> 'h' followed by zero or one 'i'; not greedy (lazy)
    assert re.findall(r"hi??", test_str) == ["h", "h", "h", "h", "h"]
    print(f"{re.findall(r"hi??", test_str) = }")
    print("-" * 35)

    # 8. "hi*?" -> 'h' followed by zero or more 'i'; not greedy (lazy)
    assert re.findall(r"hi*?", test_str) == ["h", "h", "h", "h", "h"]
    print(f"{re.findall(r"hi*?", test_str) = }")
    print("-" * 35)

    # 9. "hi+?" -> 'h' followed by one or more 'i'; not greedy (lazy)
    assert re.findall(r"hi+?", test_str) == ["hi", "hi", "hi", "hi"]
    print(f"{re.findall(r"hi+?", test_str) = }")
    print("-" * 35)

    # 10. "hi{2,}?" -> 'h' followed by two or more 'i'; not greedy (lazy)
    assert re.findall(r"hi{2,}?", test_str) == ["hii", "hii", "hii"]
    print(f"{re.findall(r"hi{2,}?", test_str) = }")
    print("-" * 35)

    # 11. Print report
    test_str = "h hi hii hiii hiiii"
    patterns = [
        r"hi?",
        r"hi*",
        r"hi+",
        r"hi{3}",
        r"hi{2,3}",
        r"hi{2,}",
        r"hi??",
        r"hi*?",
        r"hi+?",
        r"hi{2,}?",
    ]
    max_len = max(len(repr(p)) for p in patterns)
    for pattern in patterns:
        print(f"{pattern!r:{max_len}} ==> {re.findall(pattern, test_str)}")
    print("=" * 50)


if __name__ == "__main__":
    main()
