import numpy as np
import pandas as pd

from automl_meta.meta_features.extractor import extract_meta_features


def test_extract_meta_features_returns_numbers():
    X = pd.DataFrame({"a": np.arange(20.0), "b": ["u", "v"] * 10})
    y = pd.Series([0, 1] * 10)
    feats = extract_meta_features(X, y)
    assert feats["n_classes"] == 2.0
    assert abs(feats["class_entropy"] - 1.0) < 1e-9
    assert feats["pct_categorical"] == 0.5
    assert all(isinstance(v, float) for v in feats.values())
