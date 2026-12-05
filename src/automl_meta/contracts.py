"""Shared data contracts. CONTRACTS.md is the human-readable version of this file."""
from __future__ import annotations

import pandas as pd

ALGORITHMS = ["logistic_regression", "random_forest", "extra_trees", "xgboost", "lightgbm", "knn"]
METRIC = "balanced_accuracy"
CV_FOLDS = 5
SEED = 42

REGISTRY_COLUMNS = ["dataset_id", "name", "task_id", "n_rows", "n_features", "n_classes"]
RESULTS_COLUMNS = [
    "dataset_id", "algorithm", "config_id", "params_json", "cv_score", "fit_time", "status",
]
HISTORY_COLUMNS = ["method", "dataset_id", "seed", "trial", "algorithm", "score", "best_so_far"]
METHODS = ["warm", "cold", "random", "grid"]
STATUSES = ["ok", "failed", "timeout"]


class ContractError(ValueError):
    """Raised when a table does not follow CONTRACTS.md."""


def _require_columns(df: pd.DataFrame, columns: list[str], name: str) -> None:
    missing = [c for c in columns if c not in df.columns]
    if missing:
        raise ContractError(f"{name} is missing columns: {missing}")


def validate_results(df: pd.DataFrame) -> pd.DataFrame:
    """Check the benchmark results table (Module 1 output)."""
    _require_columns(df, RESULTS_COLUMNS, "results")
    bad_status = set(df["status"]) - set(STATUSES)
    if bad_status:
        raise ContractError(f"results has unknown status values: {sorted(bad_status)}")
    unknown = set(df["algorithm"]) - set(ALGORITHMS)
    if unknown:
        raise ContractError(f"results has unknown algorithm names: {sorted(unknown)}")
    ok = df[df["status"] == "ok"]
    if ok["cv_score"].isna().any():
        raise ContractError("results has a missing cv_score for a row with status 'ok'")
    if ((ok["cv_score"] < 0) | (ok["cv_score"] > 1)).any():
        raise ContractError("results has cv_score outside 0-1")
    return df


def validate_meta_features(df: pd.DataFrame) -> pd.DataFrame:
    """Check the meta-feature table (Module 2 output)."""
    _require_columns(df, ["dataset_id"], "meta_features")
    if df["dataset_id"].duplicated().any():
        raise ContractError("meta_features has duplicate dataset_id values")
    feats = df.drop(columns=["dataset_id"])
    non_numeric = [c for c in feats.columns if not pd.api.types.is_numeric_dtype(feats[c])]
    if non_numeric:
        raise ContractError(f"meta_features has non-numeric columns: {non_numeric}")
    if feats.isna().any().any():
        raise ContractError("meta_features contains NaN values")
    return df


def validate_history(df: pd.DataFrame) -> pd.DataFrame:
    """Check the trial history table (Module 4 output)."""
    _require_columns(df, HISTORY_COLUMNS, "history")
    bad = set(df["method"]) - set(METHODS)
    if bad:
        raise ContractError(f"history has unknown method values: {sorted(bad)}")
    if (df["trial"] < 1).any():
        raise ContractError("history trial numbers must start at 1")
    for _, g in df.groupby(["method", "dataset_id", "seed"]):
        if (g.sort_values("trial")["best_so_far"].diff().dropna() < 0).any():
            raise ContractError("history best_so_far must never decrease")
    return df
