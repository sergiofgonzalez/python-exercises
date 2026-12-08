"""Illustrates how to remove duplicates with sets."""

import time
from random import randint


def get_num_turns_to_get_numbers() -> int:
    """Return the number of turns needed to obtain numbers 0-9 with randint."""
    num_turns = 0
    unique_nums = set()
    while len(unique_nums) < 10:  # noqa: PLR2004
        unique_nums.add(randint(0, 9))  # noqa: S311
        num_turns += 1
    return num_turns


def main() -> None:
    """Application entry point."""
    # 1. generate a list of 100 random ints in the range 0-9
    nums = []
    for _ in range(100):
        nums.append(randint(0, 9))  # noqa: PERF401, S311
    assert len(nums) == 100  # noqa: PLR2004

    # list comprehensions are far more idiomatic
    nums = [randint(0, 9) for _ in range(100)]  # noqa: S311
    assert len(nums) == 100  # noqa: PLR2004

    # create the sublist of unique numbers
    unique_nums = list(set(nums))
    print(f"{unique_nums = }")
    print("-" * 35)

    # get how many random numbers you need to obtain the numbers 0-9 on avg
    t_start = time.perf_counter()
    num_turns = [get_num_turns_to_get_numbers() for _ in range(1000)]
    elapsed_ms = (time.perf_counter() - t_start) * 1000
    print("== Number of turns needed to get the numbers 0-9 using randint ==")
    print(f"{min(num_turns) = }")
    print(f"{max(num_turns) = }")
    print(f"avg = {sum(num_turns) / len(num_turns)}")
    print(f"elapsed time: {elapsed_ms:.2f} msec")
    print("=" * 50)


if __name__ == "__main__":
    main()
