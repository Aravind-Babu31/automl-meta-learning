"""Run every dataset x algorithm x configuration and save the results table."""
from __future__ import annotations

import pandas as pd


def run_benchmark(dataset_ids: list[int], output_path: str, resume: bool = True) -> pd.DataFrame:
    """Benchmark the algorithms on the given datasets and write results to output_path.

    The output must follow the results contract (contracts.RESULTS_COLUMNS).

    TODO (Module 1):
      - for each dataset: load, build the pipeline, run 5-fold stratified CV with balanced accuracy
      - per-run time limit, n_jobs capped (see configs/config.yaml), catch errors and log them
      - checkpoint after every dataset so the run can resume
      - each member runs a slice of dataset ids; slices are concatenated later
    """
    raise NotImplementedError("Module 1: run_benchmark")
