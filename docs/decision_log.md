# Decision log

Record every change to a contract, the dataset list, or the plan: date, decision, reason, who decided.

| Date | Decision | Reason | Status |
|---|---|---|---|
| 2026-12-04 | Project: AutoML Pipeline Builder with Meta-Learning | Chosen by the team | Decided |
| 2026-12-04 | Metric: balanced accuracy, 5-fold stratified CV, seed 42 | Fair on imbalanced data; same folds for everyone | Proposed, confirm at kickoff |
| 2026-12-04 | Datasets: OpenML-CC18, filtered to about 50k rows, 200 features, 10 classes; keep a few untouched for final tests | Runs on 8 GB laptops | Proposed, confirm at kickoff |
| 2026-12-04 | Own benchmark with fixed algorithms rather than only downloaded OpenML runs | Cleaner meta-model training data | Proposed, confirm at kickoff |
| 2026-12-04 | Contracts v0.1 in CONTRACTS.md | Lets modules build in parallel on mock data | Proposed, confirm at kickoff |
| 2027-01-01 | Final OpenML-CC18 registry: 44 datasets in `data/dataset_registry.csv` + 10 largest spares in `data/spare_datasets.csv` (54 eligible total after filtering to `max_rows=50000`, `max_features=200` excluding target, `max_classes=10`, deduplicating versions by latest). Sorted deterministically by `(n_rows, dataset_id)`. Test datasets: 6 held out (`held_out_datasets: 6` in `configs/config.yaml`) kept untouched for final Module 5 evaluation; remaining datasets evaluated with leave-one-dataset-out CV in Module 3. | Reproducible split, fast benchmarking first, largest datasets kept as spares | Decided (Module 1, Harshit) |
