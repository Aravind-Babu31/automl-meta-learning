import pandas as pd
import pytest

from automl_meta.config import MOCK_DIR
from automl_meta.contracts import (
    ContractError,
    validate_history,
    validate_meta_features,
    validate_results,
)
from automl_meta.io import read_table


def test_mock_tables_follow_the_contracts():
    validate_results(read_table(MOCK_DIR / "results.csv"))
    validate_meta_features(read_table(MOCK_DIR / "meta_features.csv"))
    validate_history(read_table(MOCK_DIR / "history.csv"))


def test_results_missing_column_is_rejected():
    df = read_table(MOCK_DIR / "results.csv").drop(columns=["params_json"])
    with pytest.raises(ContractError):
        validate_results(df)


def test_results_unknown_algorithm_is_rejected():
    df = read_table(MOCK_DIR / "results.csv")
    df.loc[0, "algorithm"] = "deep_magic"
    with pytest.raises(ContractError):
        validate_results(df)


def test_meta_features_nan_is_rejected():
    df = read_table(MOCK_DIR / "meta_features.csv")
    df.loc[0, "class_entropy"] = float("nan")
    with pytest.raises(ContractError):
        validate_meta_features(df)


def test_history_best_so_far_must_not_decrease():
    df = pd.DataFrame(
        {"method": ["warm"] * 2, "dataset_id": [1, 1], "seed": [42, 42], "trial": [1, 2],
         "algorithm": ["knn", "knn"], "score": [0.8, 0.7], "best_so_far": [0.8, 0.7]}
    )
    with pytest.raises(ContractError):
        validate_history(df)
