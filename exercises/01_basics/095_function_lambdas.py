"""Illustrates when lambdas provide good idiomatic solutions."""


def main() -> None:
    """Application entry point."""
    # 1. sorting a list using a custom function
    nums = [-4, 3, 7, 0, -6]
    by_abs_value = sorted(nums, key=lambda n: abs(n))  # noqa: PLW0108
    # note that the list itself is not transformed, only the way it's sorted
    assert by_abs_value == [0, 3, -4, -6, 7]

    # note also that in this case, the lambda is unnecessary, and using abs()
    # is more idiomatic
    by_abs_value = sorted(nums, key=abs)
    # note that the list itself is not transformed, only the way it's sorted
    assert by_abs_value == [0, 3, -4, -6, 7]

    print("-" * 35)

    # 2. going through tuples
    # the tuples contain the student's grades in Math, Science, and Art.
    # Need to find the tuple that has the highest score
    scores = [(93, 95, 94), (92, 95, 96), (94, 97, 91), (95, 97, 99)]

    # v0: imperative using loops
    max_score = -1
    max_tuple = -1
    for i in range(len(scores)):
        for score in scores[i]:
            if score > max_score:
                max_score = score
                max_tuple = i
    print(f"Highest score: {max_score} found in {max_tuple}")
    print("-" * 35)

    # v1: a more idiomatic solution
    max_scores = [max(t) for t in scores]
    max_score = max(max_scores)
    print(f"Highest score: {max_score} found in {max_scores.index(max_score)}")
    print("-" * 35)

    # v2: using a custom function in max()
    max_score_t = max(scores, key=max)
    print(
        f"Highest score: {max(max_score_t)} found in {scores.index(max_score_t)}"  # noqa: E501
    )
    print("-" * 35)

    # v3: the ultimate solution in terms of idiomatic solution and performance
    i, max_score = max(enumerate(scores), key=lambda pair: max(pair[1]))
    print(f"Highest score: {max(max_score)} found in {i}")
    print("=" * 50)


if __name__ == "__main__":
    main()
