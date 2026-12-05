"""The public API of the meta-model (Module 4 calls these functions)."""
from __future__ import annotations

import pandas as pd


def rank(meta_features: dict, top_k: int | None = None) -> pd.DataFrame:
    """Rank algorithms for a new dataset. Columns: algorithm, predicted_score (best first).

    TODO (Module 3): load the trained meta-model and predict a relative score per algorithm.
    """
    raise NotImplementedError("Module 3: rank")


def similar_datasets(meta_features: dict, k: int = 5) -> pd.DataFrame:
    """The k most similar benchmark datasets. Columns: dataset_id, distance (closest first)."""
    raise NotImplementedError("Module 3: similar_datasets")


def warm_start_configs(algorithm: str, dataset_ids: list[int], n: int = 3) -> list[dict]:
    """Best known hyperparameter dictionaries for an algorithm on the given datasets.

    Look them up in results.parquet (params_json column).
    """
    raise NotImplementedError("Module 3: warm_start_configs")
