"""The fixed algorithm list and a few starter configurations for each (config_id = list index)."""
from __future__ import annotations

from automl_meta.contracts import ALGORITHMS, SEED

# config_id 0 is always the library defaults. Module 1 owner: extend or adjust these.
DEFAULT_CONFIGS: dict[str, list[dict]] = {
    "logistic_regression": [{}, {"C": 0.1}, {"C": 10.0}],
    "random_forest": [{}, {"n_estimators": 300}, {"max_depth": 10}],
    "extra_trees": [{}, {"n_estimators": 300}, {"max_depth": 10}],
    "xgboost": [
        {},
        {"max_depth": 3, "learning_rate": 0.1},
        {"max_depth": 6, "learning_rate": 0.05},
    ],
    "lightgbm": [
        {},
        {"num_leaves": 15, "learning_rate": 0.1},
        {"num_leaves": 63, "learning_rate": 0.05},
    ],
    "knn": [{}, {"n_neighbors": 3}, {"n_neighbors": 15, "weights": "distance"}],
}


def get_estimator(name: str, params: dict | None = None, seed: int = SEED, n_jobs: int = 2):
    """Return an unfitted scikit-learn style classifier for an algorithm name."""
    params = dict(params or {})
    if name not in ALGORITHMS:
        raise ValueError(f"Unknown algorithm: {name}. Choose from {ALGORITHMS}")
    if name == "logistic_regression":
        from sklearn.linear_model import LogisticRegression

        return LogisticRegression(**{"max_iter": 1000, "random_state": seed, **params})
    if name == "random_forest":
        from sklearn.ensemble import RandomForestClassifier

        return RandomForestClassifier(**{"random_state": seed, "n_jobs": n_jobs, **params})
    if name == "extra_trees":
        from sklearn.ensemble import ExtraTreesClassifier

        return ExtraTreesClassifier(**{"random_state": seed, "n_jobs": n_jobs, **params})
    if name == "knn":
        from sklearn.neighbors import KNeighborsClassifier

        return KNeighborsClassifier(**{"n_jobs": n_jobs, **params})
    if name == "xgboost":
        from xgboost import XGBClassifier

        return XGBClassifier(**{"random_state": seed, "n_jobs": n_jobs, **params})
    from lightgbm import LGBMClassifier

    return LGBMClassifier(**{"random_state": seed, "n_jobs": n_jobs, "verbose": -1, **params})
