# AutoML Pipeline Builder with Meta-Learning

![CI](https://github.com/Aravind-Babu31/automl-meta-learning/actions/workflows/ci.yml/badge.svg)

An AutoML system that uses **meta-learning** to recommend the best machine learning algorithms for a new
tabular dataset, based on results from past OpenML benchmarks. It tunes the recommended models with
**warm-started Bayesian optimisation (Optuna)**, combines the best into an ensemble, and reports how it
compares with cold-start Optuna, random search and grid search.

## How it works

**Phase A (offline, once):** pick 50-70 OpenML classification datasets, compute meta-features for each,
run a fixed set of algorithms on every dataset, and train a meta-model on the results.

**Phase B (every new dataset):** compute its meta-features, let the meta-model rank the algorithms,
tune the top candidates with warm-started Optuna, build an ensemble, and generate a comparison report.

## Repository layout

```
automl-meta-learning/
  README.md  CONTRACTS.md  CONTRIBUTING.md
  requirements.txt  requirements-ci.txt  pyproject.toml
  configs/config.yaml             shared settings (seed, metric, dataset filters)
  data/mock/                      small fake tables so every module can start on day 1
  docs/                           decision log, task list, module guide
  src/automl_meta/
    contracts.py  config.py  io.py         shared code (do not edit without telling the leader)
    data_benchmark/    Module 1
    meta_features/     Module 2
    meta_model/        Module 3
    optimizer/         Module 4
    evaluation/        Module 5
  experiments/  notebooks/  app/  scripts/  tests/
```

## Quick start

```bash
git clone https://github.com/Aravind-Babu31/automl-meta-learning.git
cd automl-meta-learning
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
pytest -q
```

If one heavy package fails to install (`pymfe` is the most likely), tell the leader. The tests and
the starter code need only the packages in `requirements-ci.txt`.

## Team and module ownership

| Module | Folder | Owner |
|---|---|---|
| 1. Data and benchmark engine | `src/automl_meta/data_benchmark/` | Harshit |
| 2. Meta-feature extraction | `src/automl_meta/meta_features/` | Sohel Nagori |
| 3. Meta-model and ranking | `src/automl_meta/meta_model/` | Jatin Chetan Chaurawar |
| 4. Optimization and ensemble | `src/automl_meta/optimizer/` | Nakti Atharv Shankar |
| 5. Evaluation, reporting and delivery | `src/automl_meta/evaluation/` | Aravind Babu |

Read `CONTRIBUTING.md` for the working rules and `CONTRACTS.md` for the file formats and function
signatures that connect the modules.

## Status

Foundations (repository, contracts, mock data, CI). Modules are at the starter stage.
