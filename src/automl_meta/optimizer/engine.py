"""The AutoML engine: tune the recommended algorithms with Optuna and build an ensemble."""
from __future__ import annotations

import numpy as np
import pandas as pd


class AutoMLPipeline:
    """AutoMLPipeline(budget=40, top_k=3, warm_start=True, seed=42).fit(X, y)

    After fit:
      leaderboard_  DataFrame with rank, pipeline, cv_score, trials_to_best, fit_time
      history_      trial history in the format of contracts.HISTORY_COLUMNS
    """

    def __init__(self, budget: int = 40, top_k: int = 3, warm_start: bool = True, seed: int = 42):
        self.budget = budget
        self.top_k = top_k
        self.warm_start = warm_start
        self.seed = seed

    def fit(self, X: pd.DataFrame, y: pd.Series) -> AutoMLPipeline:
        """TODO (Module 4): meta-features, rank(), warm-started Optuna per algorithm, ensemble.

        Steps: define search spaces, objective (5-fold CV score), cold start, warm start with
        study.enqueue_trial(), budget manager, then a small ensemble (voting or stacking).
        """
        raise NotImplementedError("Module 4: AutoMLPipeline.fit")

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        raise NotImplementedError("Module 4: AutoMLPipeline.predict")
