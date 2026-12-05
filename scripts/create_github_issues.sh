#!/usr/bin/env bash
# Creates labels, milestones and one issue per task using the GitHub CLI (gh).
# Run once by the team leader after pushing the repository:
#   gh auth login
#   bash scripts/create_github_issues.sh
set -uo pipefail
REPO="Aravind-Babu31/automl-meta-learning"

gh label create "module-1" --repo "$REPO" --color 2B5BA8 --description "Module 1: Data and benchmark engine" --force
gh label create "module-2" --repo "$REPO" --color 2E8B57 --description "Module 2: Meta-feature extraction" --force
gh label create "module-3" --repo "$REPO" --color B5651D --description "Module 3: Meta-model and ranking" --force
gh label create "module-4" --repo "$REPO" --color 7A3E9D --description "Module 4: Optimization and ensemble" --force
gh label create "module-5" --repo "$REPO" --color B0364B --description "Module 5: Evaluation, reporting and delivery" --force
gh label create "blocked" --repo "$REPO" --color D93F0B --force
gh label create "question" --repo "$REPO" --color D876E3 --force

gh api "repos/$REPO/milestones" -f title="Day 3: Foundations" -f description="Repo, contracts, mock data, dataset list frozen" > /dev/null || true
gh api "repos/$REPO/milestones" -f title="Day 10: First 20 datasets" -f description="First 20 datasets benchmarked" > /dev/null || true
gh api "repos/$REPO/milestones" -f title="Day 14: Benchmark complete" -f description="Full benchmark and meta-features done" > /dev/null || true
gh api "repos/$REPO/milestones" -f title="Day 20: End-to-end run" -f description="First end-to-end run of the pipeline" > /dev/null || true
gh api "repos/$REPO/milestones" -f title="Day 28: Experiments done" -f description="All comparison experiments finished" > /dev/null || true
gh api "repos/$REPO/milestones" -f title="Day 35: Final delivery" -f description="Final report, demo and reproducibility" > /dev/null || true

gh issue create --repo "$REPO" --title "M1: Dataset registry" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Dataset registry

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M1: Loader" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Loader

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M1: Shared preprocessing" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Shared preprocessing

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M1: Algorithm zoo" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Algorithm zoo

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M1: Benchmark runner" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Benchmark runner

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M1: Results store and merging" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Results store and merging

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M1: Quality report" --label "module-1" --body "$(cat <<'ISSUE_BODY_EOF'
Module 1: Data and benchmark engine
Owner: Harshit

Task: Quality report

See src/automl_meta/data_benchmark/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] At least 50 datasets benchmarked with all algorithms (first 20 by day 10)
- [ ] No missing scores; failures are logged and explained
- [ ] The script resumes after interruption and re-runs from a clean clone
- [ ] Another member has loaded results.parquet and used it successfully
ISSUE_BODY_EOF
)"

gh issue create --repo "$REPO" --title "M2: Learn the feature groups" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Learn the feature groups

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M2: Extractor function" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Extractor function

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M2: Make it robust" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Make it robust

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M2: Caching" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Caching

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M2: Clean-up" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Clean-up

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M2: Sanity check" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Sanity check

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M2: Feature dictionary" --label "module-2" --body "$(cat <<'ISSUE_BODY_EOF'
Module 2: Meta-feature extraction
Owner: Sohel Nagori

Task: Feature dictionary

See src/automl_meta/meta_features/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets
ISSUE_BODY_EOF
)"

gh issue create --repo "$REPO" --title "M3: Build the training table" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: Build the training table

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M3: Baselines first" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: Baselines first

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M3: kNN meta-model" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: kNN meta-model

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M3: Regression meta-model" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: Regression meta-model

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M3: Honest evaluation" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: Honest evaluation

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M3: Configuration suggestions" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: Configuration suggestions

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M3: Package the API" --label "module-3" --body "$(cat <<'ISSUE_BODY_EOF'
Module 3: Meta-model and ranking
Owner: Jatin Chetan Chaurawar

Task: Package the API

See src/automl_meta/meta_model/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] Leave-one-dataset-out results exist for all datasets
- [ ] Compared fairly with both baselines; result reported honestly even if the gain is small
- [ ] rank() and similar_datasets() are tested and documented
- [ ] Module 4 can call the API without changes
ISSUE_BODY_EOF
)"

gh issue create --repo "$REPO" --title "M4: Search spaces" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Search spaces

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Objective function" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Objective function

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Cold-start baseline" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Cold-start baseline

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Warm start" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Warm start

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Other baselines" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Other baselines

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Budget manager" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Budget manager

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Ensemble" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Ensemble

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M4: Orchestrator" --label "module-4" --body "$(cat <<'ISSUE_BODY_EOF'
Module 4: Optimization and ensemble
Owner: Nakti Atharv Shankar

Task: Orchestrator

See src/automl_meta/optimizer/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] fit() runs end to end on a new CSV within about 10 minutes on an 8 GB laptop
- [ ] Warm, cold, random and grid options all work with matching budgets
- [ ] Runs are reproducible with a seed; trial history is saved in the agreed format
- [ ] Module 5 can run the engine inside the experiment harness
ISSUE_BODY_EOF
)"

gh issue create --repo "$REPO" --title "M5: Repository and standards" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Repository and standards

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Contracts and mock data" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Contracts and mock data

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Experiment harness" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Experiment harness

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Metrics and statistics" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Metrics and statistics

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Plots" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Plots

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Report generator" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Report generator

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Interface" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Interface

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Integration and QA" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Integration and QA

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"
gh issue create --repo "$REPO" --title "M5: Final package" --label "module-5" --body "$(cat <<'ISSUE_BODY_EOF'
Module 5: Evaluation, reporting and delivery
Owner: Aravind Babu

Task: Final package

See src/automl_meta/evaluation/README.md and the Module Guide PDF in docs/ for what to do and how.

Module done when:
- [ ] One command reproduces the main results from a clean clone
- [ ] The per-dataset report is generated automatically
- [ ] The interface runs and has been demonstrated end to end
- [ ] The final report, README and demo are complete and reviewed
ISSUE_BODY_EOF
)"

