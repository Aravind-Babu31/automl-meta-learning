from automl_meta.config import MOCK_DIR
from automl_meta.evaluation.stats import trials_to_fraction_of_best
from automl_meta.io import read_table


def test_trials_to_fraction_of_best_on_mock_history():
    out = trials_to_fraction_of_best(read_table(MOCK_DIR / "history.csv"))
    assert set(out["method"]) == {"warm", "cold"}
    assert (out["trials_to_target"] >= 1).all()
