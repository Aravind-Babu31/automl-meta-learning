# Module 3: Meta-model and ranking

**Owner:** Jatin Chetan Chaurawar

Learns which algorithms suit which kind of data and recommends a ranked shortlist for a new dataset.

## Tasks

1. Build the training table
2. Baselines first
3. kNN meta-model
4. Regression meta-model
5. Honest evaluation
6. Configuration suggestions
7. Package the API

## You receive

- results.parquet from Module 1
- meta_features.parquet from Module 2 (mock versions at first)

## You hand over

- meta_model.joblib
- rank(meta_features)
- similar_datasets(meta_features, k)
- Evaluation table and plots (meta-model vs baselines)

## Done when

- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes

## First three days

Work on the mock tables in data/mock. The two baselines already exist; add the leave-one-dataset-out evaluation loop.

Full details for each task (what to do and how) are in the Module Guide PDF in `docs/`.
File formats and function signatures are in `CONTRACTS.md`.
