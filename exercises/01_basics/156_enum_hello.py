"""Illustrates the basics of enums."""

from enum import Enum


class State(Enum):
    """State of the capability."""

    DISABLED = 0
    ENABLED = 1


def main() -> None:
    """Application entry point."""
    # 1. Referring to the enum's defined values:
    # a) using the name
    print(f"{State.ENABLED = }")

    # b) using the value
    print(f"{State(1) = }")

    # c) using the dict syntax
    print(f"{State['ENABLED'] = }")

    print("-" * 35)

    # 2. Accessing the value using .value
    feature_flag_state = State.DISABLED
    print(
        f"{feature_flag_state = } (type: {type(feature_flag_state).__name__})"
    )
    feature_flag_state_value = feature_flag_state.value
    assert feature_flag_state_value == 0
    print("-" * 35)

    # 3. Getting the list of available values in the enum
    available_enum_values = list(State)
    print(f"{available_enum_values = }")
    assert available_enum_values == [State.DISABLED, State.ENABLED]
    print("-" * 35)

    available_values = [s.value for s in State]
    print(f"{available_values = }")
    assert available_values == [0, 1]
    print("-" * 35)

    # 4. Getting the number of values in the enum
    state_len = len(State)
    print(f"{state_len}")
    assert len(State) == state_len
    print("-" * 35)

    # 5. Additional misc things
    # a) a member of the enum is not its value
    enabled = State.ENABLED
    assert enabled != 1
    assert enabled == State.ENABLED

    # b) every member of the enum is truthy (even if it has zero as value)
    disabled = State.DISABLED
    # pyrefly: ignore[redundant-condition]
    if disabled:
        print(f"{disabled = } is truthy")
    else:
        print(f"{disabled = } is falsy")

    # c) you can compare with is
    state = State.ENABLED
    if state is State.ENABLED:
        print("ENABLED")
    else:
        print("DISABLED")

    # d) failed lookups and the exceptions they raise
    try:
        State(-1)
    except ValueError as e:
        print(f"Oops: failed lookup: {e}")

    try:
        # pyrefly: ignore[bad-index]
        State["2"]
    except KeyError as e:
        print(f"Oops: failed lookup: {e}")

    # e) Apart from value, you can get the associated name
    names_and_values = [(member.name, member.value) for member in State]
    print(f"{names_and_values = }")


if __name__ == "__main__":
    main()
