"""Build the dataset registry from the OpenML-CC18 suite."""
from __future__ import annotations

import logging

import pandas as pd

from automl_meta.config import REPO_ROOT, load_config
from automl_meta.contracts import REGISTRY_COLUMNS
from automl_meta.io import write_table

logger = logging.getLogger(__name__)

# Number of eligible datasets to hold aside as spares (not in the main registry).
DEFAULT_SPARE_COUNT = 10


def _fetch_suite_metadata(suite_name: str) -> pd.DataFrame:
    """Fetch OpenML task and dataset metadata for a benchmark suite.

    Why two calls (or a merge)?
    - A suite gives us *task IDs* (`tid`), not *dataset IDs* (`did`).
    - `list_tasks` maps each `tid` to its `did` and basic stats.
    - `list_datasets` reliably provides the dataset `version` and stats
      without downloading the full feature matrix (X, y) for each dataset.
    """
    import openml

    suite = openml.study.get_suite(suite_name)
    task_ids = list(suite.tasks or [])
    if not task_ids:
        raise RuntimeError(f"OpenML suite '{suite_name}' returned no task IDs.")

    tasks_df = openml.tasks.list_tasks(task_id=task_ids, output_format="dataframe")
    if tasks_df is None or tasks_df.empty:
        raise RuntimeError(f"No task metadata found for OpenML suite '{suite_name}'.")

    # Keep only the task-to-dataset mapping columns we need.
    dataset_ids = sorted(tasks_df["did"].dropna().astype(int).unique().tolist())
    datasets_df = openml.datasets.list_datasets(
        data_id=dataset_ids, output_format="dataframe"
    )
    if datasets_df is None or datasets_df.empty:
        raise RuntimeError(f"No dataset metadata found for suite '{suite_name}'.")

    # Merge task IDs (`tid`) onto dataset metadata using the shared key `did`.
    # We keep one task per dataset (the first sorted `tid`) for reproducibility.
    task_map = (
        tasks_df[["did", "tid"]]
        .dropna()
        .sort_values("tid")
        .drop_duplicates(subset=["did"], keep="first")
    )
    merged = datasets_df.merge(task_map, on="did", how="inner")
    return merged


def _filter_metadata(
    df: pd.DataFrame,
    max_rows: int,
    max_features: int,
    max_classes: int,
) -> pd.DataFrame:
    """Filter datasets by row, feature, and class limits.

    Note: OpenML's `NumberOfFeatures` counts *all* columns including the target.
    For machine learning, input features `X` exclude the target column, so we
    compute `n_features = NumberOfFeatures - 1`.
    """
    required_cols = [
        "did",
        "name",
        "tid",
        "NumberOfInstances",
        "NumberOfFeatures",
        "NumberOfClasses",
    ]
    missing = [col for col in required_cols if col not in df.columns]
    if missing:
        raise ValueError(f"OpenML metadata is missing required columns: {missing}")

    # Copy so we don't accidentally modify the caller's DataFrame.
    out = df.copy()

    # Drop datasets missing any essential metadata before converting to int.
    out = out.dropna(subset=required_cols)

    out["dataset_id"] = out["did"].astype(int)
    out["task_id"] = out["tid"].astype(int)
    out["name"] = out["name"].astype(str)
    out["n_rows"] = out["NumberOfInstances"].astype(int)
    out["n_features"] = out["NumberOfFeatures"].astype(int) - 1
    out["n_classes"] = out["NumberOfClasses"].astype(int)

    # Boolean mask: keep rows that satisfy every eligibility rule.
    mask = (
        (out["n_rows"] > 0)
        & (out["n_rows"] <= max_rows)
        & (out["n_features"] > 0)
        & (out["n_features"] <= max_features)
        & (out["n_classes"] >= 2)
        & (out["n_classes"] <= max_classes)
    )
    return out.loc[mask].copy()


def _deduplicate_versions(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only one version of each dataset (the latest version).

    OpenML can host multiple versions of the same dataset with the same name.
    We normalize names (lowercase + strip whitespace) to group exact duplicates
    without collapsing genuinely different datasets that just look similar.
    """
    out = df.copy()
    out["_norm_name"] = out["name"].str.strip().str.lower()

    if "version" in out.columns:
        out["_sort_version"] = pd.to_numeric(out["version"], errors="coerce").fillna(-1)
        out = out.sort_values(
            by=["_norm_name", "_sort_version", "dataset_id"],
            ascending=[True, False, False],
        )
        out = out.drop_duplicates(subset=["_norm_name"], keep="first")
        out = out.drop(columns=["_norm_name", "_sort_version"])
    else:
        # Fallback if OpenML metadata does not include a version column.
        out = out.sort_values(
            by=["_norm_name", "dataset_id"],
            ascending=[True, False],
        )
        out = out.drop_duplicates(subset=["_norm_name"], keep="first")
        out = out.drop(columns=["_norm_name"])

    # Also guard against duplicate dataset_ids just in case.
    out = out.drop_duplicates(subset=["dataset_id"], keep="first")
    return out


def _split_main_and_spares(
    df: pd.DataFrame,
    spare_count: int = DEFAULT_SPARE_COUNT,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split eligible datasets into main registry and spare datasets.

    We sort deterministically by (n_rows, dataset_id) so the split is always
    reproducible across machines. If there are fewer than `spare_count + 1`
    datasets, we keep all of them in the main registry and leave spares empty.
    """
    ordered = df.sort_values(by=["n_rows", "dataset_id"], ascending=[True, True])
    ordered = ordered[REGISTRY_COLUMNS].reset_index(drop=True)

    if len(ordered) <= spare_count:
        empty_spares = pd.DataFrame(columns=REGISTRY_COLUMNS)
        return ordered, empty_spares

    main_df = ordered.iloc[:-spare_count].reset_index(drop=True)
    spare_df = ordered.iloc[-spare_count:].reset_index(drop=True)
    return main_df, spare_df


def build_registry(
    max_rows: int = 50_000,
    max_features: int = 200,
    max_classes: int = 10,
) -> pd.DataFrame:
    """Return the filtered dataset registry (columns: see contracts.REGISTRY_COLUMNS).

    Steps:
      1. Read the shared suite name and output path from `configs/config.yaml`.
      2. Fetch OpenML-CC18 task IDs and resolve them to dataset metadata.
      3. Filter by `max_rows`, `max_features`, and `max_classes`.
      4. Drop duplicate versions of the same dataset (keeping the latest).
      5. Hold ~10 eligible datasets aside in `data/spare_datasets.csv`.
      6. Save the main registry to `data/dataset_registry.csv` and return it.
    """
    cfg = load_config()
    suite_name = cfg.get("benchmark", {}).get("suite", "OpenML-CC18")
    registry_rel_path = cfg.get("paths", {}).get("registry", "data/dataset_registry.csv")
    registry_path = REPO_ROOT / registry_rel_path
    spare_path = registry_path.parent / "spare_datasets.csv"

    logger.info("Fetching OpenML suite '%s' metadata...", suite_name)
    raw_df = _fetch_suite_metadata(suite_name)

    filtered_df = _filter_metadata(
        raw_df,
        max_rows=max_rows,
        max_features=max_features,
        max_classes=max_classes,
    )
    if filtered_df.empty:
        raise RuntimeError(
            f"No datasets from '{suite_name}' matched the filter limits "
            f"(max_rows={max_rows}, max_features={max_features}, max_classes={max_classes})."
        )

    dedup_df = _deduplicate_versions(filtered_df)
    main_df, spare_df = _split_main_and_spares(dedup_df, spare_count=DEFAULT_SPARE_COUNT)

    # Save using the repo's shared helper (creates parent dirs, index=False).
    write_table(main_df, registry_path)
    write_table(spare_df, spare_path)

    logger.info(
        "Saved %d datasets to %s and %d spare datasets to %s.",
        len(main_df),
        registry_path,
        len(spare_df),
        spare_path,
    )
    return main_df
