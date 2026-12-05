# Module 2: Meta-feature extraction

**Owner:** Sohel Nagori

Turns each dataset into a numeric fingerprint that describes what the data looks like.

## Tasks

1. Learn the feature groups
2. Extractor function
3. Make it robust
4. Caching
5. Clean-up
6. Sanity check
7. Feature dictionary

## You receive

- load_dataset() from Module 1 (use data/mock until ready)
- Shared preprocessing

## You hand over

- meta_features.parquet (one row per dataset)
- extract_meta_features(X, y)
- Feature dictionary
- Dataset similarity plots

## Done when

- [ ] All datasets processed with no NaN columns
- [ ] Extraction takes about a minute or less per dataset
- [ ] Nearest-neighbour datasets look sensible in the plots
- [ ] The same function is used for benchmark and new datasets

## First three days

Install pymfe and extract features for three datasets into a dictionary.

Full details for each task (what to do and how) are in the Module Guide PDF in `docs/`.
File formats and function signatures are in `CONTRACTS.md`.
