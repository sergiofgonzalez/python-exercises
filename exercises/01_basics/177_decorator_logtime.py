"""Illustrate how to create a decorator to log a function execution time."""

import time
from random import uniform
lazy from collections.abc import Callable

MILLIS_IN_A_SECOND = 1_000


def logtime[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Print the function execution time in milliseconds."""

    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Compute and print the function's execution time."""
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        total_seconds = time.perf_counter() - start
        total_ms = total_seconds * MILLIS_IN_A_SECOND
        print(f">>> {fn.__name__}() took {total_ms:.3f} ms")
        return result

    return wrapper


@logtime
def run_with_random_delay() -> float:
    """Sleep for a random number of seconds and finish returning the delay."""
    delay_sec = uniform(1.0, 5.0)  # noqa: S311
    print(f"Simulating workload for {delay_sec:.3f} seconds")
    time.sleep(delay_sec)
    print("done!")
    return delay_sec


@logtime
def run_with_delay(
    min_wait: float,
    max_wait: float,
    *,
    label: str | None = None,
    verbose: bool = False,
) -> None:
    """Sleep between the range of seconds given, printing a message.

    Arguments:
        min_wait: Minimum number of seconds to wait; allows fractions.
        max_wait: Maximum number of seconds to wait; allows fractions.
        label: Custom label to use in the message.
        verbose: flag to keep message more explicit when True.
    """
    delay_sec = uniform(min_wait, max_wait)  # noqa: S311
    if verbose:
        message = (
            f"Simulating workload for {delay_sec:.3f} seconds"
            if not label
            else f"{label}: {delay_sec = :.3f} seconds"
        )
    else:
        message = "working"
    print(message)
    time.sleep(delay_sec)
    print("done!")


def main() -> None:
    """Application entry point."""
    # 1. Applied to function without arguments and returning the delay, which
    # we throw away
    run_with_random_delay()

    # 2. Applied to function with arguments and returning None
    run_with_delay(1, 10, label="working", verbose=True)


if __name__ == "__main__":
    main()
