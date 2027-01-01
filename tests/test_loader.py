"""Unit tests for Module 1 dataset loader (fake openml module for CI)."""
from __future__ import annotations

import sys
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from automl_meta.data_benchmark import loader


def _make_fake_openml(target: str = "class") -> tuple[SimpleNamespace, MagicMock]:
    """Build a small fake `openml` module so tests run on GitHub CI without openml."""
    X = pd.DataFrame(
        {
            "age": [25, 30, 35, 40],
            "city": pd.Categorical(["a", "b", "a", "b"]),
        }
    )
    y = pd.Series([0, 1, 0, 1], name=target)
    categorical_indicator = [False, True]

    def get_data(target=None, dataset_format="dataframe"):
        return X, y, categorical_indicator, list(X.columns)

    fake_ds = SimpleNamespace(default_target_attribute=target, get_data=get_data)
    mock_cache = MagicMock()
    fake_openml = SimpleNamespace(
        config=SimpleNamespace(set_root_cache_directory=mock_cache),
        datasets=SimpleNamespace(get_dataset=lambda *args, **kwargs: fake_ds),
    )
    return fake_openml, mock_cache


def test_load_dataset_returns_x_y_and_mask(tmp_path, monkeypatch):
    fake_openml, mock_cache = _make_fake_openml()
    monkeypatch.setitem(sys.modules, "openml", fake_openml)

    with patch.object(loader, "CACHE_DIR", tmp_path / "cache"):
        X, y, cat_mask = loader.load_dataset(61)

    mock_cache.assert_called_once()
    assert isinstance(X, pd.DataFrame)
    assert isinstance(y, pd.Series)
    assert cat_mask == [False, True]
    assert len(cat_mask) == X.shape[1]


def test_load_dataset_raises_when_target_missing(tmp_path, monkeypatch):
    fake_openml, _ = _make_fake_openml(target="")
    monkeypatch.setitem(sys.modules, "openml", fake_openml)

    with patch.object(loader, "CACHE_DIR", tmp_path / "cache"):
        with pytest.raises(ValueError, match="default target attribute"):
            loader.load_dataset(999)
