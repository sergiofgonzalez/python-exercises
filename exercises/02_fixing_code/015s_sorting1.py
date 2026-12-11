"""Warm-up sorting1: sorted, key functions, stability.

Fix `by_age` and implement the other two with `sorted(..., key=...)`.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def by_age(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """people: list of (name, age).

    Youngest first; equal ages keep their original order.
    Return a new list; don't change `people`.
    """
    return sorted(people, key=lambda p: p[1])


def by_age_desc_then_name_v0(
    people: list[tuple[str, int]],
) -> list[tuple[str, int]]:
    """Oldest first; equal ages sorted by name A to Z."""

    # using a named function to clarify intent
    def age_then_name(item: tuple[str, int]) -> tuple[int, str]:
        name, age = item
        return -age, name

    return sorted(people, key=age_then_name)


def by_age_desc_then_name_v1(
    people: list[tuple[str, int]],
) -> list[tuple[str, int]]:
    """Oldest first; equal ages sorted by name A to Z."""
    # using a lambda for a more idiomatic solution
    return sorted(people, key=lambda item: (-item[1], item[0]))


def top_scores_v0(scores: dict[str, int], n: int) -> list[str]:
    """scores: {name: score}. Names of the n highest scores, highest first; ties by name A to Z."""  # noqa: E501

    # v0: using a named function to make sense of what we're doing
    def highest_score_then_name(item: tuple[str, int]) -> tuple[int, str]:
        name, score = item
        return -score, name

    sorted_items = sorted(scores.items(), key=highest_score_then_name)
    sorted_names = [name for name, score in sorted_items]
    return sorted_names[:n]


def top_scores_v1(scores: dict[str, int], n: int) -> list[str]:
    """scores: {name: score}. Names of the n highest scores, highest first; ties by name A to Z."""  # noqa: E501
    # v1: using a more idiomatic and compact approach
    sorted_items = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    return [name for name, score in sorted_items][:n]


def top_scores_v2(scores: dict[str, int], n: int) -> list[str]:
    """scores: {name: score}. Names of the n highest scores, highest first; ties by name A to Z."""  # noqa: E501
    # v2: realizing that invoking items() is not needed
    return sorted(scores, key=lambda name: (-scores[name], name))[:n]


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


PEOPLE = [("cid", 30), ("ann", 25), ("bob", 30), ("dan", 25)]


def test_by_age() -> None:
    """Test by_age() function."""
    people = list(PEOPLE)
    assert by_age(people) == [
        ("ann", 25),
        ("dan", 25),
        ("cid", 30),
        ("bob", 30),
    ]
    assert people == PEOPLE


def test_by_age_desc_then_name_v0() -> None:
    """Test the by_age_desc_then_name() function."""
    assert by_age_desc_then_name_v0(PEOPLE) == [
        ("bob", 30),
        ("cid", 30),
        ("ann", 25),
        ("dan", 25),
    ]


def test_by_age_desc_then_name_v1() -> None:
    """Test the by_age_desc_then_name() function."""
    assert by_age_desc_then_name_v1(PEOPLE) == [
        ("bob", 30),
        ("cid", 30),
        ("ann", 25),
        ("dan", 25),
    ]


def test_top_scores_v0() -> None:
    """Test the top_scores_v0() function."""
    scores = {"ann": 90, "bob": 95, "cid": 90, "dan": 70}
    assert top_scores_v0(scores, 3) == ["bob", "ann", "cid"]


def test_top_scores_v1() -> None:
    """Test the top_scores_v1() function."""
    scores = {"ann": 90, "bob": 95, "cid": 90, "dan": 70}
    assert top_scores_v1(scores, 3) == ["bob", "ann", "cid"]


def test_top_scores_v2() -> None:
    """Test the top_scores_v2() function."""
    scores = {"ann": 90, "bob": 95, "cid": 90, "dan": 70}
    assert top_scores_v2(scores, 3) == ["bob", "ann", "cid"]
