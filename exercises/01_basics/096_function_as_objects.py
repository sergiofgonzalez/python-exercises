"""Using functions as objects in Python in different scenarios."""

lazy from collections.abc import Callable


def get_mean(data: list[float]) -> str:  # noqa: ARG001
    """Dummy function."""
    return "get_mean()"


def get_min(data: list[float]) -> str:  # noqa: ARG001
    """Dummy function."""
    return "get_min()"


def get_max(data: list[float]) -> str:  # noqa: ARG001
    """Dummy function."""
    return "get_max()"


def main() -> None:
    """Application entry point."""
    # 1. using functions as dict values
    funcs = {
        "mean": get_mean,
        "min": get_min,
        "max": get_max,
    }

    def process_data(
        data: list[float], action: Callable[[list[float]], str]
    ) -> str:
        """Apply the action on the data."""
        return action(data)

    assert process_data([1, 2, 3], funcs["mean"]) == "get_mean()"
    assert process_data([1, 2, 3], funcs["min"]) == "get_min()"
    assert process_data([1, 2, 3], funcs["max"]) == "get_max()"
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
