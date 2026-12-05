# Contributing

## Team and ownership

| Module | Owner | GitHub username |
|---|---|---|
| 1. Data and benchmark engine | Harshit | _add username_ |
| 2. Meta-feature extraction | Sohel Nagori | _add username_ |
| 3. Meta-model and ranking | Jatin Chetan Chaurawar | _add username_ |
| 4. Optimization and ensemble | Nakti Atharv Shankar | _add username_ |
| 5. Evaluation, reporting and delivery | Aravind Babu | _add username_ |

Team leader and integrator: Aravind Babu. Work inside your own module folder. If you need to change
another module's folder, `CONTRACTS.md` or `configs/config.yaml`, open an issue and tell the leader first.

## Setup (once)

```bash
git clone https://github.com/Aravind-Babu31/automl-meta-learning.git
cd automl-meta-learning
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
pytest -q
```

## Working on a task

```bash
git checkout main && git pull
git checkout -b module1/dataset-registry        # module number / short task name
# ... work ...
git add .
git commit -m "feat(m1): add dataset registry builder"
git push -u origin module1/dataset-registry
```

Then open a **Pull Request** on GitHub, request a review, fix the comments, and use **Squash and merge**.
Delete the branch afterwards and run `git pull` on `main`.

## Rules

1. Nobody pushes straight to `main`. Everything goes through a pull request with one reviewer.
2. Small, frequent pull requests (under a day of work) avoid painful merge conflicts. Pull `main` at the start of each day.
3. Use clear commit prefixes: `feat`, `fix`, `docs`, `test`, `chore`, with the module in brackets, for example `feat(m2): cache meta-features`.
4. No datasets, models, secrets or large files in Git. Keep keys in a `.env` file (ignored). Share big files such as `results.parquet` through a GitHub Release or the shared drive folder.
5. Every function that another module calls needs a docstring and at least one test using mock data.
6. Run `ruff check .` and `pytest -q` before opening a pull request. CI runs the same checks.
7. Contract or dataset-list changes go in `docs/decision_log.md` with the date and the reason.
8. Daily update (message or standup): done, next, blocked. Blockers are raised the same day.
9. Friday demo: everyone shows something that runs.

## If you get a merge conflict

```bash
git pull origin main        # while on your branch
# open the files Git marks with <<<<<<<, keep the correct lines, then:
git add .
git commit
```

If it looks messy, ask the leader for a short call. That is faster than guessing.

## Cut list (if we fall behind)

Ensemble polish, then interface, then extra algorithms, then extra datasets. The warm-start comparison is never cut.

## Your first three days

- **Module 1 (Harshit):** Draft the registry filter and a loader stub that returns data for one dataset.
- **Module 2 (Sohel Nagori):** Install pymfe and extract features for three datasets into a dictionary.
- **Module 3 (Jatin Chetan Chaurawar):** Work on the mock tables in data/mock. The two baselines already exist; add the leave-one-dataset-out evaluation loop.
- **Module 4 (Nakti Atharv Shankar):** Write a toy Optuna objective for random forest on one dataset, with cold start working.
- **Module 5 (Aravind Babu):** Get CI green, finalise CONTRACTS.md, mock data and schema tests, and create the empty report template.
