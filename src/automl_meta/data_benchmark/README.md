# Module 1: Data and benchmark engine

**Owner:** Harshit

Builds the foundation: selects and prepares the OpenML datasets and runs every algorithm on every dataset.

## Tasks

1. Dataset registry
2. Loader
3. Shared preprocessing
4. Algorithm zoo
5. Benchmark runner
6. Results store and merging
7. Quality report

## You receive

- Dataset selection rules (configs/config.yaml)
- Agreed metric: balanced accuracy

## You hand over

- data/dataset_registry.csv
- load_dataset(dataset_id)
- build_preprocessor(...)
- results.parquet (see CONTRACTS.md)

## Done when

- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully

## First three days

Draft the registry filter and a loader stub that returns data for one dataset.

Full details for each task (what to do and how) are in the Module Guide PDF in `docs/`.
File formats and function signatures are in `CONTRACTS.md`.
Demo test by Harshit
