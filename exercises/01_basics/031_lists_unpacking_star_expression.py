"""More examples about unpacking using the star expression."""


def main() -> None:
    """Application entry point."""
    scores = [6.1, 6.5, 6.8, 7.1, 7.3, 7.6, 8.2, 8.9]

    # Note that the scores are sorted
    min_score, *_ = scores
    assert min_score == 6.1  # noqa: PLR2004

    *_, max_score = scores
    assert max_score == 8.9  # noqa: PLR2004

    # using slicing is trivial
    middle_scores = scores[1:-1]
    assert middle_scores == [6.5, 6.8, 7.1, 7.3, 7.6, 8.2]

    # using the star operator is very pythonic
    _, *middle_scores, _ = scores
    assert middle_scores == [6.5, 6.8, 7.1, 7.3, 7.6, 8.2]

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
