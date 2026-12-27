"""Illustrate the basics of partial functions."""

import functools


def run_stats_model(dataset: str, model: str, output_path: str) -> str:
    """Print the arguments it receives.

    The function resembles a very generic function with a somewhat complex
    signature as you always have to send all the params for each experiment.
    """
    print(f"run_stats_model({dataset=}, {model=}, {output_path=})")
    return "some stats"


def run_stats_model_a(dataset: str) -> str:
    """Delegate the call to run_stats_model with fixed arguments."""
    return run_stats_model(dataset, "model_a", "project_a/stats/")


def main() -> None:
    """Application entry point."""
    # 1. A few calls simulating the experiments
    run_stats_model("dataset_a1", "model_a", "project_a/stats/")
    run_stats_model("dataset_a2", "model_a", "project_a/stats/")
    run_stats_model("dataset_b1", "model_b", "project_b/stats/")
    run_stats_model("dataset_b2", "model_b", "project_b/stats/")
    print("-" * 35)

    # 2. Simplifying using a poor man's solution
    run_stats_model_a("dataset_a1")
    run_stats_model_a("dataset_a2")
    print("-" * 35)

    # 3. The more idiomatic solution using functools.partial
    run_stats_model_a_partial = functools.partial(
        run_stats_model, model="model_a", output_path="project_a/stats/"
    )
    run_stats_model_b_partial = functools.partial(
        run_stats_model, model="model_b", output_path="project_b/stats/"
    )
    run_stats_model_a_partial("dataset_a1")
    run_stats_model_a_partial("dataset_a2")
    run_stats_model_b_partial("dataset_b1")
    run_stats_model_b_partial("dataset_b2")
    print("=" * 50)


if __name__ == "__main__":
    main()
