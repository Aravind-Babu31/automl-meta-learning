# Contracts between modules

These are the agreed file formats and function signatures. Every module builds against **mock data**
(`data/mock/`) until the real output arrives. Do not change a contract without telling the leader; log
the change in `docs/decision_log.md`. The code version of these rules is `src/automl_meta/contracts.py`.

Shared settings: metric **balanced accuracy**, **5-fold stratified** cross-validation, seed **42**
(see `configs/config.yaml`).

Algorithm names (use exactly these strings): `logistic_regression`, `random_forest`, `extra_trees`,
`xgboost`, `lightgbm`, `knn`.

## Files

| File | Produced by | Used by | Columns |
|---|---|---|---|
| `data/dataset_registry.csv` | Module 1 | 2, 3, 4, 5 | `dataset_id`, `name`, `task_id`, `n_rows`, `n_features`, `n_classes` |
| `results.parquet` | Module 1 | 3, 4, 5 | `dataset_id`, `algorithm`, `config_id`, `params_json`, `cv_score`, `fit_time`, `status` |
| `meta_features.parquet` | Module 2 | 3, 4 | `dataset_id` plus numeric feature columns (no NaN, no duplicate dataset) |
| trial history (`history.parquet`) | Module 4 | 5 | `method`, `dataset_id`, `seed`, `trial`, `algorithm`, `score`, `best_so_far` |

Notes:
- `status` is one of `ok`, `failed`, `timeout`. Rows with `status = ok` must have a `cv_score` between 0 and 1.
- `params_json` is the hyperparameter dictionary as a JSON string, so Module 3 can hand configurations to Module 4 for warm starting.
- `method` in the trial history is one of `warm`, `cold`, `random`, `grid`. `trial` starts at 1 and `best_so_far` never decreases.
- Mock versions of these tables are in `data/mock/` (CSV with the same columns). Use `automl_meta.io.read_table`, which reads both CSV and parquet.

## Functions

```python
# Module 1  (src/automl_meta/data_benchmark)
load_dataset(dataset_id: int) -> tuple[pd.DataFrame, pd.Series, list[bool]]   # X, y, categorical_mask
build_preprocessor(X, categorical_mask=None, scale=False) -> ColumnTransformer
get_estimator(name: str, params: dict | None = None, seed: int = 42)           # sklearn-style model

# Module 2  (src/automl_meta/meta_features)
extract_meta_features(X: pd.DataFrame, y: pd.Series) -> dict[str, float]

# Module 3  (src/automl_meta/meta_model)
rank(meta_features: dict, top_k: int | None = None) -> pd.DataFrame
    # columns: algorithm, predicted_score (sorted, best first)
similar_datasets(meta_features: dict, k: int = 5) -> pd.DataFrame
    # columns: dataset_id, distance (closest first)
warm_start_configs(algorithm: str, dataset_ids: list[int], n: int = 3) -> list[dict]
    # best known hyperparameter dictionaries for that algorithm on those datasets

# Module 4  (src/automl_meta/optimizer)
AutoMLPipeline(budget: int = 40, top_k: int = 3, warm_start: bool = True, seed: int = 42)
    .fit(X, y) -> self
    .predict(X) -> np.ndarray
    .leaderboard_  # DataFrame: rank, pipeline, cv_score, trials_to_best, fit_time
    .history_      # DataFrame in the trial history format above

# Module 5  (src/automl_meta/evaluation)
generate_report(run_dir: str) -> str   # path of the generated HTML report
```

## Rules

1. Add new columns only at the end, and tell the leader.
2. Never rename or remove a column or function without a decision log entry.
3. If your output does not match this page, it is a bug in your module, not in the next one.
