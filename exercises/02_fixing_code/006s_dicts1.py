"""Warm-up dicts1: dict.get, setdefault, merging.

Fix the functions so the tests pass.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

from collections import defaultdict


def count_words(text: str) -> dict[str, int]:
    """'a b a' -> {'a': 2, 'b': 1} (No Counter here: practise dict methods)."""
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def group_by_length_v0(words: list[str]) -> dict[int, list[str]]:
    """['hi', 'yo', 'hey'] -> {2: ['hi', 'yo'], 3: ['hey']}."""
    groups = {}
    for word in words:
        word_length = len(word)
        if word_length in groups:
            groups[word_length].append(word)
        else:
            groups[word_length] = [word]

    return groups


def group_by_length_v1(words: list[str]) -> dict[int, list[str]]:
    """['hi', 'yo', 'hey'] -> {2: ['hi', 'yo'], 3: ['hey']}."""
    groups = {}
    for word in words:
        group = groups.get(len(word), [])
        group.append(word)
        groups[len(word)] = group

    return groups


def group_by_length_v2(words: list[str]) -> dict[int, list[str]]:
    """['hi', 'yo', 'hey'] -> {2: ['hi', 'yo'], 3: ['hey']}."""
    # groups defined as a dict whose default value invokes list() to create an
    # empty list
    groups = defaultdict(list)
    for word in words:
        groups[len(word)].append(word)
    # need to convert to a regular dict instead of a defaultdict
    return dict(groups)


def group_by_length_v3(words: list[str]) -> dict[int, list[str]]:
    """['hi', 'yo', 'hey'] -> {2: ['hi', 'yo'], 3: ['hey']}."""
    # using setdefault which is not very easy to understand because it does
    # too many things
    groups = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)

    return groups


def invert(d: dict) -> dict:
    """{'a': 1, 'b': 2} -> {1: 'a', 2: 'b'}."""
    return {v: k for k, v in d.items()}


def merge_settings_v0(defaults: dict, overrides: dict) -> dict:
    """A NEW dict: defaults updated with overrides. `defaults` must not change."""  # noqa: E501
    # doing a copy so that defaults is not mutated
    result = defaults.copy()
    result.update(overrides)
    return result


def merge_settings_v1(defaults: dict, overrides: dict) -> dict:
    """A NEW dict: defaults updated with overrides. `defaults` must not change."""  # noqa: E501
    # using the dict-unpack `**` operator in comprehensions (introduced in
    # Python 3.15): merges the layers in order, later ones win.
    layers = [defaults, overrides]
    return {**items for items in layers}


def merge_settings_v2(defaults: dict, overrides: dict) -> dict:
    """A NEW dict: defaults updated with overrides. `defaults` must not change."""  # noqa: E501
    # using the dict1 | dict2 operator that returns a new dict with the keys
    # of both without mutating anything
    return defaults | overrides


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_count_words() -> None:
    """Test the count_words() function."""
    assert count_words("a b a c a") == {"a": 3, "b": 1, "c": 1}
    assert count_words("") == {}


def test_group_by_length() -> None:
    """Test the group_by_length() function."""
    assert group_by_length_v0(["hi", "yo", "hey", "a"]) == {
        2: ["hi", "yo"],
        3: ["hey"],
        1: ["a"],
    }

    assert group_by_length_v1(["hi", "yo", "hey", "a"]) == {
        2: ["hi", "yo"],
        3: ["hey"],
        1: ["a"],
    }

    assert group_by_length_v2(["hi", "yo", "hey", "a"]) == {
        2: ["hi", "yo"],
        3: ["hey"],
        1: ["a"],
    }

    assert group_by_length_v3(["hi", "yo", "hey", "a"]) == {
        2: ["hi", "yo"],
        3: ["hey"],
        1: ["a"],
    }


def test_invert() -> None:
    """Test the invert() function."""
    assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_merge_settings_does_not_mutate() -> None:
    """Test the merge_settings() function,  confirming it does not mutate."""
    defaults = {"debug": False, "port": 80}

    # v0 test
    result = merge_settings_v0(defaults, {"port": 8080})
    assert result == {"debug": False, "port": 8080}
    assert defaults == {"debug": False, "port": 80}

    # v1 test
    result = merge_settings_v1(defaults, {"port": 8080})
    assert result == {"debug": False, "port": 8080}
    assert defaults == {"debug": False, "port": 80}

    # v2 test
    result = merge_settings_v2(defaults, {"port": 8080})
    assert result == {"debug": False, "port": 8080}
    assert defaults == {"debug": False, "port": 80}
