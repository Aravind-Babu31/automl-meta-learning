"""Experiment harness: warm vs cold vs random vs grid on the held-out datasets (Module 5).

TODO: loop over held-out dataset ids and several seeds with identical budgets and folds, and write
the trial histories in the format of CONTRACTS.md.
"""
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the comparison experiments")
    parser.add_argument("--budget", type=int, default=40)
    parser.add_argument("--seeds", type=int, default=5)
    parser.parse_args()
    raise NotImplementedError("Module 5: experiment harness")


if __name__ == "__main__":
    main()
