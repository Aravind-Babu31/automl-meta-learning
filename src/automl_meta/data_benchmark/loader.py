"""Load one benchmark dataset by OpenML id, with local caching."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from automl_meta.config import REPO_ROOT

# Local cache folder for OpenML downloads (already listed in .gitignore).
CACHE_DIR = REPO_ROOT / "data" / "cache"


def _configure_openml_cache(cache_dir: Path = CACHE_DIR) -> Path:
    """Ensure the OpenML cache directory exists and point OpenML to it."""
    import openml

    cache_dir.mkdir(parents=True, exist_ok=True)
    openml.config.set_root_cache_directory(str(cache_dir))
    return cache_dir


def load_dataset(dataset_id: int) -> tuple[pd.DataFrame, pd.Series, list[bool]]:
    """Return (X, y, categorical_mask) for an OpenML dataset.

    Args:
        dataset_id: The OpenML dataset ID (from `data/dataset_registry.csv`).

    Returns:
        X: Input features DataFrame (target column excluded).
        y: Target column Series.
        categorical_mask: List of booleans aligned with `X.columns`, where
            True means the column is categorical.
    """
    import openml

    _configure_openml_cache()

    dataset = openml.datasets.get_dataset(
        dataset_id,
        download_data=True,
        download_qualities=False,
        download_features_meta_data=False,
    )

    target = dataset.default_target_attribute
    if not target:
        raise ValueError(
            f"OpenML dataset {dataset_id} does not define a default target attribute."
        )

    X, y, categorical_indicator, _ = dataset.get_data(
        target=target,
        dataset_format="dataframe",
    )

    if y is None:
        raise ValueError(f"OpenML dataset {dataset_id} returned no target column '{target}'.")

    # Convert to plain Python bools so downstream code gets exact list[bool].
    categorical_mask = [bool(is_cat) for is_cat in categorical_indicator]

    if len(categorical_mask) != X.shape[1]:
        raise ValueError(
            f"Dataset {dataset_id}: categorical_mask length ({len(categorical_mask)}) "
            f"does not match number of feature columns ({X.shape[1]})."
        )

    return X, y, categorical_mask
