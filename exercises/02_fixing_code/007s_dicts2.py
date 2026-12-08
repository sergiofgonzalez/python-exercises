"""Warm-up dicts2: Counter and defaultdict.

Implement both functions using `collections.Counter` and
`collections.defaultdict`.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

from collections import Counter, defaultdict


def top_n_words_v0(text: str, n: int) -> list[str]:
    """The n most common words (case-insensitive), most common first.

    Ties: the word that appeared first comes first.
    v0: mostly imperative, little-by-little
    """
    freq_map = defaultdict(int)
    for word in text.split():
        freq_map[word.lower()] += 1
    sorted_freq_map_tuples = sorted(
        freq_map.items(), key=lambda item: item[1], reverse=True
    )
    return [word for word, _count in sorted_freq_map_tuples[:n]]


def top_n_words_v1(text: str, n: int) -> list[str]:
    """The n most common words (case-insensitive), most common first.

    Ties: the word that appeared first comes first.
    v1: using Counter
    """
    freq_map = Counter([word.lower() for word in text.split()])
    return [word for word, _count in freq_map.most_common(n)]


def top_n_words_v2(text: str, n: int) -> list[str]:
    """The n most common words (case-insensitive), most common first.

    Ties: the word that appeared first comes first.
    v2: using Counter, even more optimized and idiomatic
    """
    freq_map = Counter(text.lower().split())
    return [word for word, _count in freq_map.most_common(n)]


def index_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """['apple', 'banana', 'avocado'] -> {'a': ['apple', 'avocado'], 'b': ['banana']}.

    Use defaultdict(list), but return a plain dict.
    """  # noqa: E501
    result_dict = defaultdict(list)
    for word in words:
        result_dict[word[0]].append(word)
    return dict(result_dict)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_top_n_words() -> None:
    """Test the top_n_words() function."""
    # v0 tests
    text = "the cat and the hat and THE bat"
    assert top_n_words_v0(text, 2) == ["the", "and"]
    assert top_n_words_v0("b a", 2) == ["b", "a"]
    # v1 tests
    text = "the cat and the hat and THE bat"
    assert top_n_words_v1(text, 2) == ["the", "and"]
    assert top_n_words_v1("b a", 2) == ["b", "a"]
    # v2 tests
    text = "the cat and the hat and THE bat"
    assert top_n_words_v2(text, 2) == ["the", "and"]
    assert top_n_words_v2("b a", 2) == ["b", "a"]


def test_index_by_first_letter() -> None:
    """Test the index_by_first_letter() function."""
    result = index_by_first_letter(["apple", "banana", "avocado"])
    assert result == {"a": ["apple", "avocado"], "b": ["banana"]}
    assert type(result) is dict
