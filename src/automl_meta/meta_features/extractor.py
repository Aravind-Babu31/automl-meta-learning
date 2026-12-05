"""Dataset meta-features (the numeric fingerprint of a dataset)."""
from __future__ import annotations

import numpy as np
import pandas as pd


def simple_meta_features(X: pd.DataFrame, y: pd.Series) -> dict[str, float]:
    """A few cheap features that work without extra libraries (a starting point)."""
    X = pd.DataFrame(X)
    y = pd.Series(y)
    n_rows, n_features = X.shape
    counts = y.value_counts()
    p = counts / counts.sum()
    n_categorical = sum(not pd.api.types.is_numeric_dtype(X[c]) for c in X.columns)
    return {
        "log_n_instances": float(np.log10(n_rows)),
        "log_n_features": float(np.log10(max(n_features, 1))),
        "n_classes": float(len(counts)),
        "class_entropy": float(-(p * np.log2(p)).sum()),
        "imbalance_ratio": float(counts.max() / counts.min()),
        "pct_missing": float(X.isna().mean().mean()),
        "pct_categorical": float(n_categorical / n_features) if n_features else 0.0,
    }


def extract_meta_features(X: pd.DataFrame, y: pd.Series) -> dict[str, float]:
    """Return the meta-feature dictionary for one dataset (one function for benchmark AND new data).

    TODO (Module 2): add statistical, information-theoretic and landmarking features with pymfe:
        MFE(groups=[...], summary=["mean", "sd"]).fit(X, y).extract()
    Handle failures with try/except and a timeout, cache the results, and remove constant,
    mostly-NaN and strongly correlated features. Aim for about 20-50 features in the final table.
    """
    return simple_meta_features(X, y)
