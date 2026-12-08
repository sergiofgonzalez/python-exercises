"""Illustrate how to do set operations."""


def main() -> None:
    """Application entry point."""
    sample_space = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
    evt_a = {0, 2, 4, 6, 8}
    evt_b = {1, 3, 5, 7, 9}
    evt_c = {2, 3, 4, 5}
    evt_d = {1, 6, 7}

    # union: A ∪ C  # noqa: RUF003
    assert evt_a.union(evt_c) == {0, 2, 3, 4, 5, 6, 8}
    assert evt_a | evt_c == {0, 2, 3, 4, 5, 6, 8}

    # intersection: A ∩ B
    assert evt_a.intersection(evt_b) == set()
    assert evt_a & evt_b == set()

    # complement: C'
    assert sample_space.difference(evt_c) == {0, 1, 6, 7, 8, 9}
    assert sample_space - evt_c == {0, 1, 6, 7, 8, 9}

    # (C' ∩ D) ∪ B  # noqa: RUF003
    assert (sample_space.difference(evt_c)).intersection(evt_d).union(
        evt_b
    ) == {
        1,
        3,
        5,
        6,
        7,
        9,
    }
    assert ((sample_space - evt_c) & evt_d) | evt_b == {
        1,
        3,
        5,
        6,
        7,
        9,
    }

    # (S ∩ C)'
    assert sample_space.difference(sample_space.intersection(evt_c)) == {
        0,
        1,
        6,
        7,
        8,
        9,
    }
    assert sample_space - (sample_space & evt_c) == {0, 1, 6, 7, 8, 9}

    # A ∩ C ∩ D'
    assert evt_a.intersection(evt_c).intersection(
        sample_space.difference(evt_d)
    ) == {2, 4}
    assert evt_a & evt_c & (sample_space - evt_d) == {2, 4}
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
