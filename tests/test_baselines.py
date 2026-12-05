from automl_meta.config import MOCK_DIR
from automl_meta.contracts import ALGORITHMS
from automl_meta.io import read_table
from automl_meta.meta_model.baselines import global_best_ranking, random_ranking


def test_global_best_ranking_on_mock_results():
    ranking = global_best_ranking(read_table(MOCK_DIR / "results.csv"))
    assert set(ranking["algorithm"]) == set(ALGORITHMS)
    assert ranking["predicted_score"].is_monotonic_decreasing


def test_random_ranking_is_reproducible():
    assert random_ranking(seed=1).equals(random_ranking(seed=1))
