# Decision log

Record every change to a contract, the dataset list, or the plan: date, decision, reason, who decided.

| Date | Decision | Reason | Status |
|---|---|---|---|
| 2026-12-04 | Project: AutoML Pipeline Builder with Meta-Learning | Chosen by the team | Decided |
| 2026-12-04 | Metric: balanced accuracy, 5-fold stratified CV, seed 42 | Fair on imbalanced data; same folds for everyone | Proposed, confirm at kickoff |
| 2026-12-04 | Datasets: OpenML-CC18, filtered to about 50k rows, 200 features, 10 classes; keep a few untouched for final tests | Runs on 8 GB laptops | Proposed, confirm at kickoff |
| 2026-12-04 | Own benchmark with fixed algorithms rather than only downloaded OpenML runs | Cleaner meta-model training data | Proposed, confirm at kickoff |
| 2026-12-04 | Contracts v0.1 in CONTRACTS.md | Lets modules build in parallel on mock data | Proposed, confirm at kickoff |
