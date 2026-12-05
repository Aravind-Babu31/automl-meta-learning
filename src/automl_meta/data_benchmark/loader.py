"""Load one benchmark dataset by OpenML id, with local caching."""
from __future__ import annotations

import pandas as pd


def load_dataset(dataset_id: int) -> tuple[pd.DataFrame, pd.Series, list[bool]]:
    """Return X, y and the categorical mask for an OpenML dataset.

    TODO (Module 1): openml.datasets.get_dataset(dataset_id).get_data(...), cache downloads under
    data/cache/, and use the same stratified 5-fold splits (seed 42) everywhere.
    """
    raise NotImplementedError("Module 1: load_dataset")
