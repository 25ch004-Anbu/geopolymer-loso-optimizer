from geopolymer_loso.audit import run_loso_audit


def test_loso_exposes_lower_r2_than_random():
    r = run_loso_audit()
    assert r["R2_LOSO_group"] < r["R2_random_kfold"]
    assert r["optimism_gap"] > 0.05
