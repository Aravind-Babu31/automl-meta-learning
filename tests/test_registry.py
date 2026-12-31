"""Unit tests for Module 1 dataset registry builder (mocked OpenML API)."""
from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd
import pytest

openml = pytest.importorskip("openml")

from automl_meta.contracts import REGISTRY_COLUMNS  # noqa: E402
from automl_meta.data_benchmark import registry  # noqa: E402


def _make_mock_openml_data() -> tuple[SimpleNamespace, pd.DataFrame, pd.DataFrame]:
    """Build small fake OpenML suite, tasks, and datasets tables for testing."""
    suite = SimpleNamespace(tasks=[101, 102, 103, 104, 105, 106])

    tasks_df = pd.DataFrame(
        [
            {"tid": 101, "did": 1},
            {"tid": 102, "did": 2},  # duplicate version of dataset "iris"
            {"tid": 103, "did": 3},  # too many rows
            {"tid": 104, "did": 4},  # too many features (201 input features)
            {"tid": 105, "did": 5},  # too many classes
            {"tid": 106, "did": 6},  # valid distinct dataset
        ]
    )

    datasets_df = pd.DataFrame(
        [
            {
                "did": 1,
                "name": "iris",
                "version": 1,
                "NumberOfInstances": 150,
                "NumberOfFeatures": 5,  # 4 input features + 1 target
                "NumberOfClasses": 3,
            },
            {
                "did": 2,
                "name": "Iris",
                "version": 2,  # newer version -> should win over did=1
                "NumberOfInstances": 150,
                "NumberOfFeatures": 5,
                "NumberOfClasses": 3,
            },
            {
                "did": 3,
                "name": "huge_ds",
                "version": 1,
                "NumberOfInstances": 60_000,  # exceeds max_rows=50_000
                "NumberOfFeatures": 10,
                "NumberOfClasses": 2,
            },
            {
                "did": 4,
                "name": "wide_ds",
                "version": 1,
                "NumberOfInstances": 500,
                "NumberOfFeatures": 202,  # 201 input features > max_features=200
                "NumberOfClasses": 2,
            },
            {
                "did": 5,
                "name": "many_classes_ds",
                "version": 1,
                "NumberOfInstances": 500,
                "NumberOfFeatures": 10,
                "NumberOfClasses": 12,  # exceeds max_classes=10
            },
            {
                "did": 6,
                "name": "wine",
                "version": 1,
                "NumberOfInstances": 178,
                "NumberOfFeatures": 14,  # 13 input features + 1 target
                "NumberOfClasses": 3,
            },
        ]
    )
    return suite, tasks_df, datasets_df


def test_build_registry_filters_deduplicates_and_saves(tmp_path):
    suite, tasks_df, datasets_df = _make_mock_openml_data()
    fake_cfg = {
        "benchmark": {"suite": "OpenML-CC18"},
        "paths": {"registry": "data/dataset_registry.csv"},
    }

    with (
        patch.object(registry, "REPO_ROOT", tmp_path),
        patch.object(registry, "load_config", return_value=fake_cfg),
        patch.object(openml.study, "get_suite", return_value=suite),
        patch.object(openml.tasks, "list_tasks", return_value=tasks_df),
        patch.object(openml.datasets, "list_datasets", return_value=datasets_df),
    ):
        df = registry.build_registry(max_rows=50_000, max_features=200, max_classes=10)

    # Returns a valid DataFrame with exact contract columns
    assert isinstance(df, pd.DataFrame)
    assert list(df.columns) == REGISTRY_COLUMNS

    # Only the latest "iris" (did=2) and "wine" (did=6) should remain
    assert df["dataset_id"].tolist() == [2, 6]
    assert df["task_id"].tolist() == [102, 106]
    assert df["n_features"].tolist() == [4, 13]

    # CSV file is written at the expected location without an index column
    saved_path = tmp_path / "data" / "dataset_registry.csv"
    assert saved_path.exists()
    reloaded = pd.read_csv(saved_path)
    assert list(reloaded.columns) == REGISTRY_COLUMNS
    assert len(reloaded) == 2


def test_split_main_and_spares_keeps_spares_separate():
    rows = [
        {
            "dataset_id": i,
            "name": f"ds_{i}",
            "task_id": 1000 + i,
            "n_rows": 100 + i,
            "n_features": 5,
            "n_classes": 2,
        }
        for i in range(15)
    ]
    df = pd.DataFrame(rows)
    main_df, spare_df = registry._split_main_and_spares(df, spare_count=10)

    assert len(main_df) == 5
    assert len(spare_df) == 10
    assert set(main_df["dataset_id"]).isdisjoint(set(spare_df["dataset_id"]))
