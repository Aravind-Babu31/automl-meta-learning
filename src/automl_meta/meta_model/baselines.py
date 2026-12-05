"""Baselines the meta-model has to beat."""
from __future__ import annotations

import numpy as np
import pandas as pd

from automl_meta.contracts import ALGORITHMS, SEED, validate_results


def best_scores(results: pd.DataFrame) -> pd.DataFrame:
    """Best cv_score per dataset (rows) and algorithm (columns), over configurations."""
    validate_results(results)
    ok = results[results["status"] == "ok"]
    return ok.groupby(["dataset_id", "algorithm"])["cv_score"].max().unstack("algorithm")


def relative_scores(results: pd.DataFrame) -> pd.DataFrame:
    """Score of each algorithm divided by the best algorithm's score on the same dataset."""
    best = best_scores(results)
    return best.div(best.max(axis=1), axis=0)


def global_best_ranking(results: pd.DataFrame) -> pd.DataFrame:
    """Rank algorithms by average relative score over all datasets (always pick the best)."""
    mean_rel = relative_scores(results).mean(axis=0).sort_values(ascending=False)
    return mean_rel.rename("predicted_score").rename_axis("algorithm").reset_index()


def random_ranking(algorithms: list[str] | None = None, seed: int = SEED) -> pd.DataFrame:
    """A random ordering of the algorithms."""
    algos = list(algorithms or ALGORITHMS)
    np.random.default_rng(seed).shuffle(algos)
    n = len(algos)
    return pd.DataFrame({"algorithm": algos, "predicted_score": [(n - i) / n for i in range(n)]})
