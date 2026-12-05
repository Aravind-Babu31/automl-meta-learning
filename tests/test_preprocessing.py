import numpy as np
import pandas as pd

from automl_meta.data_benchmark.algorithms import DEFAULT_CONFIGS, get_estimator
from automl_meta.data_benchmark.preprocessing import build_preprocessor


def test_preprocessor_handles_missing_and_categorical():
    X = pd.DataFrame({"a": [1.0, np.nan, 3.0, 4.0], "b": ["x", "y", None, "x"]})
    out = build_preprocessor(X, scale=True).fit_transform(X)
    assert out.shape[0] == 4
    assert not np.isnan(out).any()


def test_sklearn_estimators_can_be_created():
    for name in ["logistic_regression", "random_forest", "extra_trees", "knn"]:
        assert hasattr(get_estimator(name), "fit")


def test_every_algorithm_has_a_default_config():
    for configs in DEFAULT_CONFIGS.values():
        assert configs[0] == {}
