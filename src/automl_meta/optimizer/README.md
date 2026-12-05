# Module 4: Optimization and ensemble

**Owner:** Nakti Atharv Shankar

The AutoML engine: tunes the recommended algorithms with Optuna (warm-started) and builds the final ensemble.

## Tasks

1. Search spaces
2. Objective function
3. Cold-start baseline
4. Warm start
5. Other baselines
6. Budget manager
7. Ensemble
8. Orchestrator

## You receive

- rank() and similar_datasets() from Module 3 (use a stub at first)
- Preprocessing, folds and algorithm list from Module 1

## You hand over

- AutoMLPipeline.fit(X, y)
- Leaderboard table
- Trial history files for warm, cold, random and grid runs
- Saved final model

## Done when

- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness

## First three days

Write a toy Optuna objective for random forest on one dataset, with cold start working.

Full details for each task (what to do and how) are in the Module Guide PDF in `docs/`.
File formats and function signatures are in `CONTRACTS.md`.
