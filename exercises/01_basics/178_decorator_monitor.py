"""A @monitor decorator that prints a marker before and after a call."""

import random
import time
lazy from collections.abc import Callable


def monitor[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Print a marker before and after the call."""

    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Print a marker before and after the function call."""
        print(f">>> {fn.__name__} invoked")
        try:
            return fn(*args, **kwargs)
        finally:
            print(f">>> {fn.__name__} complete")

    return wrapper


@monitor
def run_with_random_delay() -> float:
    """Sleep for a random delay between 1 and 5 simulating a workload.

    Returns:
        The number of seconds it slept; as a float.
    """
    delay = random.uniform(1.0, 5.0)  # noqa: S311
    time.sleep(delay)
    return delay


@monitor
def run_with_delay(
    min_wait: float,
    max_wait: float,
    *,
    label: str | None = None,
    verbose: bool = False,
) -> None:
    """Sleep for a delay between the range given, printing a message.

    Args:
        min_wait: Minimum number of seconds to wait; as a float.
        max_wait: Maximum number of seconds to wait; as a float.
        label: Custom label to use in the message.
        verbose: Print the delay and label instead of a short message.
    """
    delay = random.uniform(min_wait, max_wait)  # noqa: S311
    if verbose:
        msg = (
            f"{label}: Processing for {delay:.3f} s"
            if label
            else f"Processing for {delay:.3f} s"
        )
    else:
        msg = "Processing..."
    print(msg)
    time.sleep(delay)


def main() -> None:
    """Application entry point."""
    # 1. Function with no args
    delay_sec = run_with_random_delay()
    print(f"run_with_random_delay() worked for {delay_sec:.3f} s")
    print("-" * 35)

    # 2. Function with args
    run_with_delay(2.5, 3.5, label="(2.5, 3.5)", verbose=True)
    print("=" * 50)


if __name__ == "__main__":
    main()
