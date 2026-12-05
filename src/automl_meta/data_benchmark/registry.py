"""Build the dataset registry from the OpenML-CC18 suite."""
from __future__ import annotations

import pandas as pd


def build_registry(
    max_rows: int = 50_000, max_features: int = 200, max_classes: int = 10
) -> pd.DataFrame:
    """Return the filtered dataset registry (columns: see contracts.REGISTRY_COLUMNS).

    TODO (Module 1):
      1. suite = openml.study.get_suite("OpenML-CC18")
      2. list the datasets and filter by rows, features and classes
      3. drop duplicate versions of the same dataset
      4. keep about 10 spare datasets in a separate list
      5. save the result to data/dataset_registry.csv and commit it
    """
    raise NotImplementedError("Module 1: build_registry")
