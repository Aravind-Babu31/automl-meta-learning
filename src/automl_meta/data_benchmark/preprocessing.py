"""One shared preprocessing pipeline: missing values, categorical encoding, optional scaling."""
from __future__ import annotations

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def build_preprocessor(
    X: pd.DataFrame, categorical_mask: list[bool] | None = None, scale: bool = False
) -> ColumnTransformer:
    """Return an unfitted ColumnTransformer.

    Fit it inside each cross-validation fold (put it in a Pipeline with the model), never on the
    full dataset, to avoid data leakage. Use scale=True for kNN and logistic regression.
    """
    X = pd.DataFrame(X)
    if categorical_mask is None:
        categorical_mask = [not pd.api.types.is_numeric_dtype(X[c]) for c in X.columns]
    cat_cols = [c for c, is_cat in zip(X.columns, categorical_mask) if is_cat]
    num_cols = [c for c, is_cat in zip(X.columns, categorical_mask) if not is_cat]

    numeric_steps = [("impute", SimpleImputer(strategy="median"))]
    if scale:
        numeric_steps.append(("scale", StandardScaler()))
    categorical_steps = [
        ("impute", SimpleImputer(strategy="most_frequent")),
        (
            "onehot",
            OneHotEncoder(
                handle_unknown="infrequent_if_exist", max_categories=20, sparse_output=False
            ),
        ),
    ]
    return ColumnTransformer(
        [
            ("num", Pipeline(numeric_steps), num_cols),
            ("cat", Pipeline(categorical_steps), cat_cols),
        ]
    )
