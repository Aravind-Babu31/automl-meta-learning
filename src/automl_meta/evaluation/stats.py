"""Metrics for comparing warm-start, cold-start, random and grid search."""
from __future__ import annotations

import pandas as pd

from automl_meta.contracts import validate_history


def trials_to_fraction_of_best(history: pd.DataFrame, fraction: float = 0.95) -> pd.DataFrame:
    """Number of trials needed to reach `fraction` of the final best score.

    One row per (method, dataset_id, seed). Lower is better.
    """
    validate_history(history)
    rows = []
    for (method, dataset_id, seed), g in history.groupby(["method", "dataset_id", "seed"]):
        g = g.sort_values("trial")
        target = fraction * g["best_so_far"].iloc[-1]
        hit = g[g["best_so_far"] >= target]
        rows.append(
            {
                "method": method,
                "dataset_id": dataset_id,
                "seed": seed,
                "trials_to_target": int(hit["trial"].iloc[0]),
            }
        )
    return pd.DataFrame(rows)
